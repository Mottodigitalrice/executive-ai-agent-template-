---
name: pdf
description: Generate PDF documents and reports using ReportLab. Use when the user asks to create PDFs, invoices, reports, or formatted printable documents.
---

# PDF Document Generator

Create professional PDF documents using `reportlab`.

## Quick Start

```python
from reportlab.lib.pagesizes import A4, letter
from reportlab.lib.units import inch, cm, mm
from reportlab.lib.colors import HexColor, black, white, grey
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY
```

## Two Approaches

### Approach 1: Platypus (High-Level — Preferred)

Best for reports, documents with flowing text. Handles page breaks automatically.

```python
output_path = "/workspaces/Exectuive/working-files/report.pdf"
doc = SimpleDocTemplate(output_path, pagesize=A4,
    leftMargin=72, rightMargin=72, topMargin=72, bottomMargin=72)

styles = getSampleStyleSheet()
story = []

# Title
story.append(Paragraph("Report Title", styles["Title"]))
story.append(Spacer(1, 12))

# Body text
story.append(Paragraph("This is body text that flows naturally.", styles["Normal"]))
story.append(Spacer(1, 12))

# Build the PDF
doc.build(story)
```

### Approach 2: Canvas (Low-Level)

Best for precise positioning — invoices, forms, certificates.

```python
from reportlab.pdfgen import canvas

c = canvas.Canvas(output_path, pagesize=A4)
width, height = A4

c.setFont("Helvetica-Bold", 24)
c.drawString(72, height - 72, "Title")

c.setFont("Helvetica", 12)
c.drawString(72, height - 120, "Body text here")

c.showPage()  # New page
c.save()
```

## Custom Styles

```python
styles = getSampleStyleSheet()

heading_style = ParagraphStyle(
    "CustomHeading",
    parent=styles["Heading1"],
    fontSize=20,
    textColor=HexColor("#1A1A2E"),
    spaceAfter=12,
)

body_style = ParagraphStyle(
    "CustomBody",
    parent=styles["Normal"],
    fontSize=11,
    leading=16,
    textColor=HexColor("#333333"),
    alignment=TA_JUSTIFY,
)
```

## Tables

```python
data = [
    ["Name", "Qty", "Price", "Total"],
    ["Widget A", "10", "$5.00", "$50.00"],
    ["Widget B", "5", "$12.00", "$60.00"],
    ["", "", "Subtotal", "$110.00"],
]

table = Table(data, colWidths=[200, 60, 80, 80])
table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), HexColor("#1A1A2E")),
    ("TEXTCOLOR", (0, 0), (-1, 0), white),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("FONTSIZE", (0, 0), (-1, 0), 11),
    ("ALIGN", (1, 0), (-1, -1), "CENTER"),
    ("GRID", (0, 0), (-1, -1), 0.5, grey),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [white, HexColor("#F5F5F5")]),
    ("FONTNAME", (0, -1), (-1, -1), "Helvetica-Bold"),
]))

story.append(table)
```

## Images

```python
# In Platypus
story.append(Image("logo.png", width=2*inch, height=1*inch))

# On Canvas
c.drawImage("logo.png", 72, height - 200, width=150, height=75)
```

## Headers and Footers (Canvas Callback)

```python
def add_header_footer(canvas_obj, doc):
    canvas_obj.saveState()
    # Header
    canvas_obj.setFont("Helvetica", 9)
    canvas_obj.drawString(72, A4[1] - 40, "Company Name")
    canvas_obj.drawRightString(A4[0] - 72, A4[1] - 40, "Confidential")
    # Footer
    canvas_obj.drawString(72, 30, f"Page {doc.page}")
    canvas_obj.drawRightString(A4[0] - 72, 30, "2026")
    canvas_obj.restoreState()

doc.build(story, onFirstPage=add_header_footer, onLaterPages=add_header_footer)
```

## Available Fonts (Built-in)

`Helvetica`, `Helvetica-Bold`, `Helvetica-Oblique`, `Times-Roman`, `Times-Bold`, `Courier`, `Courier-Bold`

## Page Sizes

`A4` (595 x 842 pts), `letter` (612 x 792 pts), `legal`, `A3`, `A5`

## Saving

Always save to `working-files/` directory:

```python
output_path = "/workspaces/Exectuive/working-files/document.pdf"
```

Tell the user the file path when done.

## Important Notes

- Run all code via `python3 script.py` in bash
- Use Platypus for documents with flowing text (reports, letters)
- Use Canvas for precise layouts (invoices, certificates, forms)
- ReportLab has no HTML-to-PDF — for that, consider `weasyprint` (not installed by default)
- Images must exist on disk before referencing them
