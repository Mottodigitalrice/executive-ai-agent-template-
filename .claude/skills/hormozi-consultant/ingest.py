#!/usr/bin/env python3
"""
Hormozi Book Content Ingestion Script

Converts a plain text or markdown book file into structured chapter files
for the Hormozi Consultant RAG skill.

Usage:
    python3 ingest.py --book 100m-offers --input /path/to/book.txt
    python3 ingest.py --book 100m-leads --input /path/to/book.md
    python3 ingest.py --book 100m-models --input /path/to/book.txt --chapter-pattern "CHAPTER"

The script looks for chapter boundaries in the input file and splits
them into individual markdown files in the appropriate book directory.
"""

import argparse
import os
import re
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).parent
BOOKS_DIR = SCRIPT_DIR / "books"

# Default chapter boundary patterns (case-insensitive)
DEFAULT_PATTERNS = [
    r"^#{1,2}\s+chapter\s+\d+",       # ## Chapter 1, # Chapter 12
    r"^chapter\s+\d+[\s:.\-]",         # Chapter 1:, Chapter 1 -, Chapter 1.
    r"^CHAPTER\s+\d+",                 # CHAPTER 1
    r"^#{1,2}\s+\d+[\s:.\-]",         # ## 1: Title, # 1. Title
    r"^SECTION\s+[IVX\d]+",           # SECTION I, SECTION 1
    r"^#{1,2}\s+Section\s+[IVX\d]+",  # ## Section I
    r"^PART\s+[IVX\d]+",              # PART I, PART 1
]


def find_chapter_breaks(text: str, custom_pattern: str = None) -> list[tuple[int, str]]:
    """Find chapter boundaries in text. Returns list of (line_index, heading_text)."""
    patterns = [custom_pattern] if custom_pattern else DEFAULT_PATTERNS
    lines = text.split("\n")
    breaks = []

    for i, line in enumerate(lines):
        stripped = line.strip()
        if not stripped:
            continue
        for pattern in patterns:
            if re.match(pattern, stripped, re.IGNORECASE):
                breaks.append((i, stripped))
                break

    return breaks


def slugify(text: str) -> str:
    """Convert chapter title to a filename-friendly slug."""
    # Remove markdown heading markers
    text = re.sub(r"^#+\s*", "", text)
    # Remove chapter number prefix
    text = re.sub(r"^(chapter|section|part)\s+[\dIVX]+[\s:.\-]*", "", text, flags=re.IGNORECASE)
    # Convert to lowercase, replace non-alphanumeric with hyphens
    text = re.sub(r"[^a-z0-9]+", "-", text.lower())
    # Clean up
    text = text.strip("-")
    return text[:60] if text else "untitled"


def extract_chapter_number(heading: str) -> str:
    """Extract chapter number from heading text."""
    match = re.search(r"(\d+)", heading)
    return match.group(1).zfill(2) if match else "00"


def split_into_chapters(text: str, custom_pattern: str = None) -> list[dict]:
    """Split text into chapters based on heading patterns."""
    lines = text.split("\n")
    breaks = find_chapter_breaks(text, custom_pattern)

    if not breaks:
        print("WARNING: No chapter boundaries found. The entire text will be treated as one chapter.")
        print("Try specifying a custom pattern with --chapter-pattern")
        return [{"number": "01", "title": "Full Content", "content": text}]

    chapters = []
    for i, (line_idx, heading) in enumerate(breaks):
        # Get content from this heading to the next (or end of file)
        end_idx = breaks[i + 1][0] if i + 1 < len(breaks) else len(lines)
        content = "\n".join(lines[line_idx:end_idx]).strip()

        chapter_num = extract_chapter_number(heading)
        slug = slugify(heading)

        chapters.append({
            "number": chapter_num,
            "title": heading,
            "slug": slug,
            "content": content,
        })

    # Capture any content before the first chapter as a preface
    if breaks[0][0] > 0:
        preface_content = "\n".join(lines[: breaks[0][0]]).strip()
        if preface_content and len(preface_content) > 100:  # Only if substantial
            chapters.insert(0, {
                "number": "00",
                "title": "Preface / Introduction",
                "slug": "preface",
                "content": preface_content,
            })

    return chapters


def write_chapters(book_name: str, chapters: list[dict], overwrite: bool = False):
    """Write chapter content to markdown files."""
    book_dir = BOOKS_DIR / book_name
    if not book_dir.exists():
        print(f"ERROR: Book directory not found: {book_dir}")
        print(f"Available books: {', '.join(d.name for d in BOOKS_DIR.iterdir() if d.is_dir())}")
        sys.exit(1)

    written = 0
    skipped = 0

    for chapter in chapters:
        filename = f"{chapter['number']}-{chapter['slug']}.md"
        filepath = book_dir / filename

        if filepath.exists() and not overwrite:
            # Check if it's a placeholder
            existing = filepath.read_text()
            if "CONTENT NOT YET LOADED" not in existing:
                print(f"  SKIP: {filename} (already has content, use --overwrite to replace)")
                skipped += 1
                continue

        # Ensure chapter content starts with a proper heading
        content = chapter["content"]
        if not content.startswith("#"):
            content = f"# {chapter['title']}\n\n{content}"

        filepath.write_text(content + "\n")
        print(f"  WROTE: {filename} ({len(content)} chars)")
        written += 1

    return written, skipped


def main():
    parser = argparse.ArgumentParser(
        description="Ingest book content into Hormozi Consultant skill"
    )
    parser.add_argument(
        "--book",
        required=True,
        choices=["100m-offers", "100m-leads", "100m-models"],
        help="Which book to ingest",
    )
    parser.add_argument(
        "--input",
        required=True,
        help="Path to the input text/markdown file",
    )
    parser.add_argument(
        "--chapter-pattern",
        help="Custom regex pattern for chapter boundaries",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite existing chapter files that already have content",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show what would be done without writing files",
    )

    args = parser.parse_args()

    # Read input file
    input_path = Path(args.input)
    if not input_path.exists():
        print(f"ERROR: Input file not found: {input_path}")
        sys.exit(1)

    print(f"Reading: {input_path}")
    text = input_path.read_text(encoding="utf-8", errors="replace")
    print(f"  {len(text)} characters, {len(text.splitlines())} lines")

    # Split into chapters
    print(f"\nFinding chapter boundaries...")
    chapters = split_into_chapters(text, args.chapter_pattern)
    print(f"  Found {len(chapters)} chapters")

    if args.dry_run:
        print("\n--- DRY RUN ---")
        for ch in chapters:
            print(f"  {ch['number']}-{ch.get('slug', 'untitled')}.md  ({len(ch['content'])} chars)")
            print(f"    Title: {ch['title']}")
        return

    # Write chapters
    print(f"\nWriting to: {BOOKS_DIR / args.book}/")
    written, skipped = write_chapters(args.book, chapters, args.overwrite)
    print(f"\nDone: {written} written, {skipped} skipped")


if __name__ == "__main__":
    main()
