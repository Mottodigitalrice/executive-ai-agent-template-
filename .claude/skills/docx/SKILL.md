---
name: docx
description: Create and edit Word documents using python-docx. Use when the user asks to create reports, documents, letters, or .docx files.
---

# Word Document Creator

Create professional Word documents using `python-docx`.

## Quick Start

```python
from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

doc = Document()
```

## Adding Content

### Headings
```python
doc.add_heading("Document Title", level=0)  # Title
doc.add_heading("Section", level=1)         # Heading 1
doc.add_heading("Subsection", level=2)      # Heading 2
```

### Paragraphs
```python
doc.add_paragraph("Regular paragraph text.")

# With formatting
p = doc.add_paragraph()
run = p.add_run("Bold text")
run.bold = True
run = p.add_run(" and ")
run = p.add_run("italic text")
run.italic = True
```

### Bullet and Numbered Lists
```python
doc.add_paragraph("First item", style="List Bullet")
doc.add_paragraph("Second item", style="List Bullet")

doc.add_paragraph("Step one", style="List Number")
doc.add_paragraph("Step two", style="List Number")
```

### Tables
```python
table = doc.add_table(rows=3, cols=3, style="Light Grid Accent 1")

# Header row
hdr = table.rows[0].cells
hdr[0].text = "Name"
hdr[1].text = "Value"
hdr[2].text = "Status"

# Data rows
row = table.rows[1].cells
row[0].text = "Item A"
row[1].text = "100"
row[2].text = "Active"

# Style header
for cell in table.rows[0].cells:
    for p in cell.paragraphs:
        for run in p.runs:
            run.font.bold = True
```

### Images
```python
doc.add_picture("image.png", width=Inches(4))
```

### Page Breaks
```python
doc.add_page_break()
```

## Formatting

### Paragraph Alignment
```python
p = doc.add_paragraph("Centered text")
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
# Options: LEFT, CENTER, RIGHT, JUSTIFY
```

### Font Styling
```python
run = p.add_run("Styled text")
run.font.name = "Calibri"
run.font.size = Pt(12)
run.font.color.rgb = RGBColor(0x1A, 0x1A, 0x2E)
run.font.bold = True
run.font.italic = True
run.font.underline = True
```

### Paragraph Spacing
```python
from docx.shared import Pt
pf = p.paragraph_format
pf.space_before = Pt(6)
pf.space_after = Pt(12)
pf.line_spacing = 1.5
```

## Page Setup

```python
from docx.shared import Inches
section = doc.sections[0]
section.page_width = Inches(8.5)
section.page_height = Inches(11)
section.left_margin = Inches(1)
section.right_margin = Inches(1)
section.top_margin = Inches(1)
section.bottom_margin = Inches(1)
```

## Common Table Styles

| Style Name | Look |
|-----------|------|
| `Table Grid` | Simple borders |
| `Light Grid Accent 1` | Light blue grid |
| `Light Shading Accent 1` | Alternating shading |
| `Medium Shading 1 Accent 1` | Header emphasis |

## Saving

```python
output_path = "/workspaces/Exectuive/working-files/document.docx"
doc.save(output_path)
print(f"Saved to {output_path}")
```

Always save to `working-files/` directory. Tell the user the file path when done.

## Reading Existing Files

```python
doc = Document("existing.docx")
for para in doc.paragraphs:
    print(para.text)
for table in doc.tables:
    for row in table.rows:
        print([cell.text for cell in row.cells])
```

## Important Notes

- Run all code via `python3 script.py` in bash
- python-docx writes `.docx` format only (not `.doc`)
- Headers/footers are supported but more complex — use `section.header` / `section.footer`
- No built-in PDF conversion — use the `pdf` skill for PDF output
