---
name: pptx
description: Create and edit PowerPoint presentations using python-pptx. Use when the user asks to create slides, presentations, or .pptx files.
---

# PowerPoint Presentation Creator

Create professional PowerPoint presentations using `python-pptx`.

## Quick Start

```python
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

prs = Presentation()
```

## Slide Layouts

Access layouts from `prs.slide_layouts`:

| Index | Layout Name | Use For |
|-------|------------|---------|
| 0 | Title Slide | First slide, title + subtitle |
| 1 | Title and Content | Standard content slide |
| 5 | Blank | Custom layouts, full control |
| 6 | Title Only | Title + custom content below |

## Common Patterns

### Title Slide
```python
slide = prs.slides.add_slide(prs.slide_layouts[0])
slide.shapes.title.text = "Presentation Title"
slide.placeholders[1].text = "Subtitle text"
```

### Content Slide with Bullets
```python
slide = prs.slides.add_slide(prs.slide_layouts[1])
slide.shapes.title.text = "Slide Title"
tf = slide.placeholders[1].text_frame
tf.text = "First bullet"
p = tf.add_paragraph()
p.text = "Second bullet"
p.level = 1  # Indented sub-bullet
```

### Blank Slide with Custom Text Box
```python
slide = prs.slides.add_slide(prs.slide_layouts[5])
txBox = slide.shapes.add_textbox(Inches(1), Inches(1), Inches(8), Inches(1))
tf = txBox.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "Custom positioned text"
p.font.size = Pt(24)
p.font.bold = True
p.font.color.rgb = RGBColor(0x1A, 0x1A, 0x2E)
```

### Table
```python
rows, cols = 4, 3
table = slide.shapes.add_table(rows, cols, Inches(1), Inches(2), Inches(8), Inches(3)).table
table.columns[0].width = Inches(3)
table.cell(0, 0).text = "Header"
```

### Image
```python
slide.shapes.add_picture("image.png", Inches(1), Inches(2), width=Inches(4))
```

## Styling Tips

- **Slide dimensions**: Default is 10" x 7.5" (widescreen 13.33" x 7.5" via `prs.slide_width = Inches(13.33)`)
- **Consistent colors**: Define an RGBColor palette at the top and reuse
- **Font sizes**: Titles 28-36pt, body 18-24pt, captions 12-14pt
- **Margins**: Keep content within Inches(0.5) from edges

## Saving

```python
output_path = "/workspaces/Exectuive/working-files/presentation.pptx"
prs.save(output_path)
print(f"Saved to {output_path}")
```

Always save to `working-files/` directory. Tell the user the file path when done.

## Important Notes

- Run all code via `python3 script.py` in bash
- If adding many slides, build a helper function to reduce repetition
- For complex layouts, use blank slides (layout 5) with manual positioning
- The library does NOT support animations or transitions
