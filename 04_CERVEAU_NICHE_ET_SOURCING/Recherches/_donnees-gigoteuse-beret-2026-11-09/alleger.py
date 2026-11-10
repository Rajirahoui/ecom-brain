import openpyxl, sys, os, copy
from openpyxl.utils import get_column_letter
src = openpyxl.load_workbook(sys.argv[1]); s = src.active
wb = openpyxl.Workbook(); d = wb.active; d.title = s.title
MAXR, MAXC = 16, 11
for r in range(1, MAXR + 1):
    for c in range(1, MAXC + 1):
        a = s.cell(r, c); b = d.cell(r, c)
        if a.value is not None: b.value = a.value
        if a.has_style:
            b.font = copy.copy(a.font); b.fill = copy.copy(a.fill); b.border = copy.copy(a.border)
            b.alignment = copy.copy(a.alignment); b.number_format = a.number_format
for m in s.merged_cells.ranges:
    if m.max_row <= MAXR and m.max_col <= MAXC: d.merge_cells(str(m))
for k, v in s.column_dimensions.items():
    if v.width and openpyxl.utils.column_index_from_string(k) <= MAXC: d.column_dimensions[k].width = v.width
for r in range(1, MAXR + 1):
    h = s.row_dimensions[r].height
    if h: d.row_dimensions[r].height = h
d.sheet_view.showGridLines = s.sheet_view.showGridLines
wb.save(sys.argv[2]); print(os.path.getsize(sys.argv[2]))
