---
name: xlsx
description: Create and edit Excel spreadsheets using openpyxl. Use when the user asks to create spreadsheets, data tables, charts, or .xlsx files.
---

# Excel Spreadsheet Creator

Create professional Excel spreadsheets using `openpyxl`.

## Quick Start

```python
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, LineChart, PieChart, Reference
from openpyxl.utils import get_column_letter

wb = Workbook()
ws = wb.active
ws.title = "Sheet1"
```

## Writing Data

```python
# Single cell
ws["A1"] = "Header"
ws.cell(row=1, column=1, value="Header")

# Row of data
ws.append(["Name", "Value", "Date"])
ws.append(["Item 1", 100, "2026-02-18"])

# Bulk data
data = [["A", 1], ["B", 2], ["C", 3]]
for row in data:
    ws.append(row)
```

## Styling

### Fonts and Fills
```python
header_font = Font(name="Calibri", size=12, bold=True, color="FFFFFF")
header_fill = PatternFill(start_color="1A1A2E", end_color="1A1A2E", fill_type="solid")
thin_border = Border(
    left=Side(style="thin"), right=Side(style="thin"),
    top=Side(style="thin"), bottom=Side(style="thin")
)

for cell in ws[1]:  # Style header row
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = Alignment(horizontal="center")
    cell.border = thin_border
```

### Column Widths and Row Heights
```python
ws.column_dimensions["A"].width = 20
ws.row_dimensions[1].height = 25

# Auto-width (approximate)
for col in ws.columns:
    max_length = max(len(str(cell.value or "")) for cell in col)
    ws.column_dimensions[get_column_letter(col[0].column)].width = max_length + 2
```

### Number Formats
```python
cell.number_format = "#,##0"       # Integer with commas
cell.number_format = "#,##0.00"    # 2 decimal places
cell.number_format = "0.0%"        # Percentage
cell.number_format = "$#,##0.00"   # Currency
cell.number_format = "YYYY-MM-DD"  # Date
```

## Formulas

```python
ws["B10"] = "=SUM(B2:B9)"
ws["C10"] = "=AVERAGE(C2:C9)"
ws["D2"] = '=IF(B2>100,"High","Low")'
```

## Charts

### Bar Chart
```python
chart = BarChart()
chart.title = "Sales by Quarter"
chart.x_axis.title = "Quarter"
chart.y_axis.title = "Revenue"
data = Reference(ws, min_col=2, min_row=1, max_row=5)
cats = Reference(ws, min_col=1, min_row=2, max_row=5)
chart.add_data(data, titles_from_data=True)
chart.set_categories(cats)
chart.style = 10
ws.add_chart(chart, "E2")
```

### Pie Chart
```python
chart = PieChart()
chart.title = "Distribution"
data = Reference(ws, min_col=2, min_row=1, max_row=5)
cats = Reference(ws, min_col=1, min_row=2, max_row=5)
chart.add_data(data, titles_from_data=True)
chart.set_categories(cats)
ws.add_chart(chart, "E2")
```

## Multiple Sheets

```python
ws2 = wb.create_sheet("Summary")
ws3 = wb.create_sheet("Raw Data")
```

## Saving

```python
output_path = "/workspaces/Exectuive/working-files/spreadsheet.xlsx"
wb.save(output_path)
print(f"Saved to {output_path}")
```

Always save to `working-files/` directory. Tell the user the file path when done.

## Reading Existing Files

```python
wb = load_workbook("existing.xlsx")
ws = wb.active
for row in ws.iter_rows(min_row=1, max_row=5, values_only=True):
    print(row)
```

## Important Notes

- Run all code via `python3 script.py` in bash
- openpyxl writes `.xlsx` format only (not `.xls`)
- Formulas are written as strings — they calculate when opened in Excel
- Charts render only in Excel/LibreOffice, not in the library itself
