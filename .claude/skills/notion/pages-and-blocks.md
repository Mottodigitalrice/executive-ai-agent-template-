# Page & Block Operations

Page read/update, block operations, and the Deliverable Protocol.

## Fetch Any Page

```bash
curl -s -H "X-API-Key: $API_KEY" "{API_URL}/page/PAGE_ID"
```

## Update Any Page Properties

```bash
curl -s -X PATCH "{API_URL}/page/PAGE_ID" \
  -H "X-API-Key: $API_KEY" -H "Content-Type: application/json" \
  -d '{"Status": {"status": {"name": "IN PROGRESS"}}}'
```

See `SKILL.md` for full property format reference.

## Get Block Children

```
Tool: mcp__notion__API-get-block-children
block_id: "PAGE_OR_BLOCK_ID"
```

## Append Block Children

```
Tool: mcp__notion__API-patch-block-children
block_id: "PAGE_OR_BLOCK_ID"
children: [...]
```

### Block Format Examples

**Paragraph:**
```json
{"type": "paragraph", "paragraph": {"rich_text": [{"type": "text", "text": {"content": "Text here"}}]}}
```

**Heading 2:**
```json
{"type": "heading_2", "heading_2": {"rich_text": [{"type": "text", "text": {"content": "Heading"}}]}}
```

**Bulleted List Item:**
```json
{"type": "bulleted_list_item", "bulleted_list_item": {"rich_text": [{"type": "text", "text": {"content": "Item"}}]}}
```

**Toggle Heading 3:**
```json
{"type": "heading_3", "heading_3": {"rich_text": [{"type": "text", "text": {"content": "Toggle Title"}}], "is_toggleable": true, "children": [...]}}
```

**Callout:**
```json
{"type": "callout", "callout": {"rich_text": [{"type": "text", "text": {"content": "Callout text"}}], "icon": {"type": "emoji", "emoji": "📋"}, "color": "green_background"}}
```

## Update Callout Block (MCP Bug Workaround)

The MCP tool `mcp__notion__API-update-a-block` has a bug with callout blocks — it doesn't correctly pass the callout schema. Use the direct Notion API instead:

```bash
curl -s -X PATCH "https://api.notion.com/v1/blocks/CALLOUT_BLOCK_ID" \
  -H "Authorization: Bearer $NOTION_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Notion-Version: 2022-06-28" \
  -d '{
    "callout": {
      "rich_text": [{"type": "text", "text": {"content": "Updated callout text"}}],
      "icon": {"type": "emoji", "emoji": "📋"},
      "color": "green_background"
    }
  }'
```

This is the ONLY approved use of the direct Notion API (`api.notion.com`).

---

## Deliverable Protocol

ALL deliverables go into the **Deliverable toggle** on the task page. NEVER create local files.

Task pages use a standard template with toggle sections (Context, Ideal Outcome, Tone/Format, Reference, Deliverable). **Read the template sections first** to understand what the founder wants. Then write output into the **Deliverable toggle**.

### Finding the Deliverable Toggle

1. Read the task page blocks via `mcp__notion__API-get-block-children`
2. Find the `heading_2` block with text "Deliverable" that is toggleable
3. Append your content as children of that block

### Short Deliverables (< 2000 words)

Write directly into the Deliverable toggle:
```
Tool: mcp__notion__API-patch-block-children
block_id: "DELIVERABLE_TOGGLE_BLOCK_ID"
children: [{"type": "paragraph", "paragraph": {"rich_text": [{"type": "text", "text": {"content": "Content here..."}}]}}]
```

### Long Deliverables (> 2000 words)

Create a Notion resource (see `resources.md` for the two-step process), then link from the Deliverable toggle:
```
Tool: mcp__notion__API-patch-block-children
block_id: "DELIVERABLE_TOGGLE_BLOCK_ID"
children: [{"type": "paragraph", "paragraph": {"rich_text": [{"type": "text", "text": {"content": "Deliverable: "}}, {"type": "text", "text": {"content": "Resource Name", "link": {"url": "RESOURCE_NOTION_URL"}}}]}}]
```

### Code Deliverables

OK as repo files, but MUST also be linked from the task page.

### NEVER

- Create markdown files in `working-files/`
- Create any document/analysis/report as a local file
- Put deliverable content only in the chat
- Dump deliverable text into the page body outside the Deliverable toggle
