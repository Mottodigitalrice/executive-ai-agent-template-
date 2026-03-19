# Hormozi Consultant — RAG Skill

A Claude Code skill that acts as an Alex Hormozi business consultant, powered by searchable book content.

## How It Works

The skill uses Claude's built-in Grep and Read tools to search through the book content stored as structured markdown files. No vector database or embedding infrastructure needed — Claude itself handles the semantic understanding.

## Setup: Loading Book Content

The chapter files in `books/` are currently **placeholder templates**. You need to replace them with actual book content from your own copies.

### Quick Setup

1. Open each chapter file (e.g., `books/100m-offers/06-value-equation.md`)
2. Replace the `## CONTENT NOT YET LOADED` section with the actual chapter text
3. Keep the `# Chapter Title` heading — this helps with search results
4. Preserve markdown structure (headings, lists) for better searchability

### Using the Ingestion Script

For bulk loading, use the helper script:

```bash
# Process a plain text file into chapter markdown files
python3 .claude/skills/hormozi-consultant/ingest.py \
  --book 100m-offers \
  --input /path/to/100m-offers-text.txt
```

The script splits on chapter boundaries and creates properly formatted files.

### Content Format Tips

- Use markdown headings (`##`, `###`) for sections within chapters
- Keep key quotes and frameworks clearly formatted
- Bold key terms and framework names
- Use lists for step-by-step processes
- Include any diagrams as text descriptions

## Using the Skill

Invoke in Claude Code:

```
/hormozi-consultant
```

Then ask questions like:
- "How should I price my new service?"
- "What does Hormozi say about guarantees?"
- "Help me create a Grand Slam Offer for my agency"
- "I'm struggling with lead gen — where should I start?"
- "What would Hormozi think about my business model?"

## Book Content Directory Structure

```
books/
├── 100m-offers/          # $100M Offers (2021)
│   ├── 00-overview.md    # Book summary and chapter index
│   ├── 01-how-we-got-here.md
│   ├── ...
│   └── 16-execution.md
├── 100m-leads/           # $100M Leads (2023)
│   ├── 00-overview.md
│   ├── 01-the-problem.md
│   ├── ...
│   └── 16-conclusion.md
└── 100m-models/          # $100M Models
    ├── 00-overview.md
    ├── 01-operators-trap.md
    ├── ...
    └── 10-operator-to-owner.md
```

## Content Status

| Book | Chapters | Status |
|------|----------|--------|
| $100M Offers | 16 + overview | Placeholders — needs content |
| $100M Leads | 16 + overview | Placeholders — needs content |
| $100M Models | 10 + overview | Placeholders — needs content |
