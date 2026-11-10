# Réécrit un xlsx (plage B1:K16) en XML minimal : styles dédupliqués, chaînes partagées, sans thème.
import openpyxl, sys, zipfile, os
from xml.sax.saxutils import escape
from openpyxl.utils import get_column_letter
ws = openpyxl.load_workbook(sys.argv[1]).active
MAXR, MAXC = 16, 11
fonts, fills, borders, numfmts, xfs = [], [], [], {}, []
def idx(lst, v):
    if v not in lst: lst.append(v)
    return lst.index(v)
idx(fonts, ('Arial', 10, None)); fills += ['none', 'gray125']; idx(borders, (None,) * 4); idx(xfs, (0, 0, 0, 0, None, None, None))
BUILTIN = {'General': 0, '0%': 9, '#,##0': 3}
def nf(code):
    if code in BUILTIN: return BUILTIN[code]
    if code not in numfmts: numfmts[code] = 164 + len(numfmts)
    return numfmts[code]
def side(s): return s.style if s is not None and s.style else None
cells, strings = {}, []
for r in range(1, MAXR + 1):
    for c in range(1, MAXC + 1):
        x = ws.cell(r, c)
        f = (x.font.name or 'Arial', x.font.sz or 10, (x.font.color.rgb if x.font.color is not None and isinstance(x.font.color.rgb, str) else None))
        fl = x.fill.fgColor.rgb if x.fill.fill_type == 'solid' else 'none'
        b = x.border; bd = (side(b.left), side(b.top), side(b.right), side(b.bottom))
        al = (x.alignment.horizontal, x.alignment.vertical, bool(x.alignment.wrap_text))
        xf = (idx(fonts, f), (fills.index(fl) if fl in fills else (fills.append(fl) or len(fills) - 1)), idx(borders, bd), nf(x.number_format), *al)
        s = idx(xfs, xf)
        if x.value is not None or s: cells[(r, c)] = (x.value, s)
def font_xml(f):
    col = f'<color rgb="{f[2]}"/>' if f[2] else ''
    return f'<font><sz val="{f[1]:g}"/>{col}<name val="{f[0]}"/></font>'
def fill_xml(fl):
    if fl in ('none', 'gray125'): return f'<fill><patternFill patternType="{fl}"/></fill>'
    return f'<fill><patternFill patternType="solid"><fgColor rgb="{fl}"/><bgColor indexed="64"/></patternFill></fill>'
def border_xml(bd):
    out = ''.join(f'<{n} style="{s}"><color rgb="FF000000"/></{n}>' if s else f'<{n}/>' for n, s in zip(('left', 'right', 'top', 'bottom'), (bd[0], bd[2], bd[1], bd[3])))
    return f'<border>{out}<diagonal/></border>'
def xf_xml(x):
    f, fl, b, n, h, v, w = x
    al = ''.join([f' horizontal="{h}"' if h else '', f' vertical="{v}"' if v else '', ' wrapText="1"' if w else ''])
    return f'<xf numFmtId="{n}" fontId="{f}" fillId="{fl}" borderId="{b}" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyNumberFormat="1"' + (f' applyAlignment="1"><alignment{al}/></xf>' if al else '/>')
nfx = ''.join(f'<numFmt numFmtId="{i}" formatCode="{escape(c, {chr(34): "&quot;"})}"/>' for c, i in numfmts.items())
styles = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
  + (f'<numFmts count="{len(numfmts)}">{nfx}</numFmts>' if numfmts else '')
  + f'<fonts count="{len(fonts)}">' + ''.join(map(font_xml, fonts)) + '</fonts>'
  + f'<fills count="{len(fills)}">' + ''.join(map(fill_xml, fills)) + '</fills>'
  + f'<borders count="{len(borders)}">' + ''.join(map(border_xml, borders)) + '</borders>'
  + '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>'
  + f'<cellXfs count="{len(xfs)}">' + ''.join(map(xf_xml, xfs)) + '</cellXfs>'
  + '<cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles></styleSheet>')
rows_xml = []
for r in range(1, MAXR + 1):
    cs = []
    for c in range(1, MAXC + 1):
        if (r, c) not in cells: continue
        v, s = cells[(r, c)]; ref = f'{get_column_letter(c)}{r}'
        if v is None: cs.append(f'<c r="{ref}" s="{s}"/>')
        elif isinstance(v, (int, float)): cs.append(f'<c r="{ref}" s="{s}"><v>{v}</v></c>')
        else: cs.append(f'<c r="{ref}" s="{s}" t="s"><v>{idx(strings, str(v))}</v></c>')
    h = ws.row_dimensions[r].height
    ha = f' ht="{h}" customHeight="1"' if h else ''
    rows_xml.append(f'<row r="{r}"{ha}>' + ''.join(cs) + '</row>')
cols = ''.join(f'<col min="{i}" max="{i}" width="{ws.column_dimensions[get_column_letter(i)].width}" customWidth="1"/>' for i in range(1, MAXC + 1) if ws.column_dimensions[get_column_letter(i)].width)
merges = [str(m) for m in ws.merged_cells.ranges]
sheet = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
  + f'<cols>{cols}</cols><sheetData>' + ''.join(rows_xml) + '</sheetData>'
  + (f'<mergeCells count="{len(merges)}">' + ''.join(f'<mergeCell ref="{m}"/>' for m in merges) + '</mergeCells>' if merges else '') + '</worksheet>')
sst = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><sst xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" count="%d" uniqueCount="%d">' % (len(strings), len(strings))
  + ''.join(f'<si><t xml:space="preserve">{escape(s)}</t></si>' for s in strings) + '</sst>')
M = 'http://schemas.openxmlformats.org/'
parts = {
 '[Content_Types].xml': f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="{M}package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/><Override PartName="/xl/sharedStrings.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sharedStrings+xml"/></Types>',
 '_rels/.rels': f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="{M}package/2006/relationships"><Relationship Id="rId1" Type="{M}officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>',
 'xl/workbook.xml': f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><workbook xmlns="{M}spreadsheetml/2006/main" xmlns:r="{M}officeDocument/2006/relationships"><sheets><sheet name="NICHE" sheetId="1" r:id="rId1"/></sheets></workbook>',
 'xl/_rels/workbook.xml.rels': f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="{M}package/2006/relationships"><Relationship Id="rId1" Type="{M}officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/><Relationship Id="rId2" Type="{M}officeDocument/2006/relationships/styles" Target="styles.xml"/><Relationship Id="rId3" Type="{M}officeDocument/2006/relationships/sharedStrings" Target="sharedStrings.xml"/></Relationships>',
 'xl/worksheets/sheet1.xml': sheet, 'xl/styles.xml': styles, 'xl/sharedStrings.xml': sst}
with zipfile.ZipFile(sys.argv[2], 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for n, t in parts.items(): z.writestr(n, t)
print(os.path.getsize(sys.argv[2]), 'octets,', len(xfs), 'styles')
