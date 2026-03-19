---
name: youtube-transcript
description: Extract transcripts from YouTube videos for research and analysis. Use when user says 'get the transcript', 'watch this video', 'summarize this YouTube video', 'what does this video say', or pastes a YouTube URL for analysis.
---

# YouTube Transcript Extractor

Extract transcripts from YouTube videos and optionally analyze/summarize the content. Uses `yt-dlp` which bypasses YouTube's cloud IP blocking via the Android VR player API.

## Trigger Phrases
- "Get the transcript from [URL]"
- "What does this video say?" + YouTube URL
- "Summarize this video" + YouTube URL
- "Watch this" + YouTube URL
- `/youtube-transcript [URL]`
- Any YouTube URL pasted with a research/analysis request

## Pre-flight Check

```bash
which yt-dlp && echo "yt-dlp: OK" || echo "yt-dlp: MISSING — pip install yt-dlp"
```

If missing, install: `pip install yt-dlp`

## Step 1: Extract Transcript

Given a YouTube URL, extract the transcript using yt-dlp:

```bash
# Set up temp directory
WORK_DIR="/tmp/yt-transcript-$(date +%s)"
mkdir -p "$WORK_DIR"

# Extract video ID for naming
VIDEO_URL="<the-youtube-url>"

# Download auto-generated subtitles (SRT format for text extraction)
yt-dlp --no-check-certificates \
  --write-auto-sub \
  --sub-lang en \
  --skip-download \
  --sub-format srt \
  -o "$WORK_DIR/transcript" \
  "$VIDEO_URL" 2>&1
```

### Critical Flags
| Flag | Why |
|------|-----|
| `--no-check-certificates` | Required — SSL cert chain issue in this environment |
| `--write-auto-sub` | Gets auto-generated captions (most videos don't have manual subs) |
| `--sub-lang en` | English subtitles. Change to `ja` for Japanese, `en,ja` for both |
| `--skip-download` | Don't download the video file — subtitles only |
| `--sub-format srt` | SRT is easiest to parse into clean text |

### If English subs aren't available
Try listing available subtitle languages:
```bash
yt-dlp --no-check-certificates --list-subs "$VIDEO_URL" 2>&1
```
Then retry with the correct `--sub-lang` value.

## Step 2: Clean the Transcript

SRT files contain timestamps and duplicate lines (from overlapping auto-caption segments). Clean them:

```bash
SRT_FILE=$(ls "$WORK_DIR"/*.srt 2>/dev/null | head -1)

if [ -z "$SRT_FILE" ]; then
  echo "ERROR: No subtitle file found. Video may not have captions."
else
  # Remove line numbers, timestamps, blank lines, HTML tags; deduplicate; join into flowing text
  sed '/^[0-9]*$/d; /^[0-9][0-9]:/d; /^$/d; s/<[^>]*>//g' "$SRT_FILE" | \
    perl -ne 'print unless $seen{$_}++' | \
    tr '\n' ' ' | sed 's/  */ /g' > "$WORK_DIR/clean-transcript.txt"

  WORD_COUNT=$(wc -w < "$WORK_DIR/clean-transcript.txt")
  CHAR_COUNT=$(wc -c < "$WORK_DIR/clean-transcript.txt")
  echo "Transcript extracted: $WORD_COUNT words / $CHAR_COUNT characters"
fi
```

**Note:** Uses `perl` for dedup instead of `awk` — this environment has `mawk` which doesn't support `!seen[$0]++` syntax.

Read the clean transcript from `$WORK_DIR/clean-transcript.txt`.

## Step 3: Analyze (Based on User Request)

After extraction, act on what the user asked for:

| User wants | Action |
|------------|--------|
| **Just the transcript** | Output the clean text (or save to `working-files/`) |
| **Summary** | Summarize key points, takeaways, structure |
| **Research / analysis** | Extract insights relevant to the user's question |
| **Write deliverable** | Use transcript as source material for a task deliverable |
| **LinkedIn post** | Feed key insights to the `linkedin-post-writer` skill |
| **Compare videos** | Extract multiple transcripts, then compare |

### Summary Format (when summarizing)

```
## Video Summary: [Title]

**Source:** [URL]
**Duration:** ~[estimated from transcript length]
**Speaker(s):** [if identifiable]

### Key Points
1. Point one
2. Point two
3. Point three

### Notable Quotes
> "Direct quote from the video"

### Takeaways for {COMPANY_NAME}
- How this relates to our work
- Actionable insights
```

## Output Options

### For task deliverables
Write the analysis directly into the task's Deliverable toggle per the handoff protocol. See `.claude/skills/notion/pages-and-blocks.md`.

### For research / working notes
Save to `working-files/` as temporary reference, then migrate key findings to Notion.

### For quick reference
Output directly in chat — no file needed for short summaries.

## Alternative: JSON3 Format (Timed Segments)

If word-level timestamps are needed (e.g., for video production, subtitle syncing):

```bash
yt-dlp --no-check-certificates \
  --write-auto-sub \
  --sub-lang en \
  --skip-download \
  --sub-format json3 \
  -o "$WORK_DIR/transcript" \
  "$VIDEO_URL" 2>&1
```

JSON3 produces a large JSON file with word-level timing data — useful for the `produce-video` skill.

## Troubleshooting

| Problem | Solution |
|---------|----------|
| No subtitles found | Check `--list-subs` — video may have no captions at all |
| Wrong language | Use `--sub-lang ja` or check available languages |
| SSL errors | `--no-check-certificates` should handle this |
| yt-dlp outdated | `pip install -U yt-dlp` — YouTube changes frequently |
| Very long video (>2hr) | Transcript will be large — summarize in sections |
| `RequestBlocked` or bot detection | Should not happen with yt-dlp (uses Android API), but if it does, update yt-dlp |

## Rules

1. **Always use yt-dlp** — Python youtube-transcript-api, Node packages, and curl all fail from cloud IPs
2. **Always use `--no-check-certificates`** — Required in this environment
3. **Default to SRT** for text extraction, JSON3 only when timestamps needed
4. **Clean the transcript** before analysis — raw SRT has duplicate lines and markup
5. **Don't store transcripts permanently** — `working-files/` or `/tmp/`, migrate insights to Notion
6. **Respect the deliverable rule** — If this is for a task, write output to the task page, not a file
