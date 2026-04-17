import copy, shutil, os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from lxml import etree

BASE      = 'C:/Users/jeffe/Documents/PAO7/Eva_s/PracticaInstalacion'
SRC       = BASE + '/Informe_Practica_JeffersonJordan.docx'
DST       = BASE + '/Informe_Practica_JeffersonJordan_v2.docx'
LOGO_FIE  = BASE + '/logo_facultad_Fie.jpg'
LOGO_ESP  = 'C:/Users/jeffe/AppData/Local/Microsoft/Windows/INetCache/IE/R0QYQXYN/ESPOCH[1].png'

shutil.copy2(SRC, DST)
doc = Document(DST)

# ── helpers ───────────────────────────────────────────────────────────────────
def clear_cell(cell):
    for p in cell.paragraphs:
        for run in p.runs:
            run.text = ''
        p.clear()
    # Remove extra paragraphs keeping one
    while len(cell.paragraphs) > 1:
        p = cell.paragraphs[-1]._element
        p.getparent().remove(p)

def set_cell_border(cell, **kwargs):
    """Set cell borders. kwargs: top, bottom, left, right = (size, color, val)"""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBdr = OxmlElement('w:tcBdr')
    for edge in ('top','left','bottom','right'):
        if edge in kwargs:
            sz, color, val = kwargs[edge]
            tag = OxmlElement(f'w:{edge}')
            tag.set(qn('w:val'),   val)
            tag.set(qn('w:sz'),    str(sz))
            tag.set(qn('w:space'), '0')
            tag.set(qn('w:color'), color)
            tcBdr.append(tag)
    tcPr.append(tcBdr)

def no_border_cell(cell):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBdr = OxmlElement('w:tcBdr')
    for edge in ('top','left','bottom','right','insideH','insideV'):
        tag = OxmlElement(f'w:{edge}')
        tag.set(qn('w:val'),   'none')
        tag.set(qn('w:sz'),    '0')
        tag.set(qn('w:space'), '0')
        tag.set(qn('w:color'), 'auto')
        tcBdr.append(tag)
    tcPr.append(tcBdr)

def add_pic_to_cell(cell, img_path, width_cm, align=WD_ALIGN_PARAGRAPH.CENTER):
    clear_cell(cell)
    p = cell.paragraphs[0]
    p.alignment = align
    if os.path.exists(img_path):
        run = p.add_run()
        run.add_picture(img_path, width=Cm(width_cm))

def add_text_para(cell, text, size=11, bold=False, italic=False,
                   align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=2):
    p = cell.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after  = Pt(space_after)
    run = p.add_run(text)
    run.font.size   = Pt(size)
    run.font.bold   = bold
    run.font.italic = italic
    return p

# ── Rebuild Table 0 (header) ──────────────────────────────────────────────────
t = doc.tables[0]

# Fix column widths to match template: ~3cm | ~11cm | ~3cm
tbl  = t._tbl
tblGrid = tbl.find(qn('w:tblGrid'))
cols = tblGrid.findall(qn('w:gridCol'))
widths = [1701, 6237, 1701]   # twips  (1cm ≈ 567 twips)
for col, w in zip(cols, widths):
    col.set(qn('w:w'), str(w))
# Also update each cell width
for i, cell in enumerate(t.rows[0].cells):
    tcW = cell._tc.get_or_add_tcPr().find(qn('w:tcW'))
    if tcW is None:
        tcW = OxmlElement('w:tcW')
        cell._tc.get_or_add_tcPr().append(tcW)
    tcW.set(qn('w:w'), str(widths[i]))
    tcW.set(qn('w:type'), 'dxa')

# ── Left cell: ESPOCH logo ────────────────────────────────────────────────────
cell_left = t.cell(0, 0)
no_border_cell(cell_left)
cell_left._tc.get_or_add_tcPr().append(
    etree.fromstring('<w:vAlign xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:val="center"/>'))
add_pic_to_cell(cell_left, LOGO_ESP, width_cm=2.5)

# ── Center cell: institution text ─────────────────────────────────────────────
cell_mid = t.cell(0, 1)
no_border_cell(cell_mid)
cell_mid._tc.get_or_add_tcPr().append(
    etree.fromstring('<w:vAlign xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:val="center"/>'))
clear_cell(cell_mid)

p1 = cell_mid.paragraphs[0]
p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
p1.paragraph_format.space_before = Pt(0)
p1.paragraph_format.space_after  = Pt(2)
r1 = p1.add_run('ESCUELA SUPERIOR POLITÉCNICA DE\nCHIMBORAZO')
r1.font.size   = Pt(13)
r1.font.bold   = True
r1.font.italic = True

add_text_para(cell_mid, 'FACULTAD DE INFORMÁTICA Y ELECTRÓNICA',
              size=10, bold=True, space_after=2)
add_text_para(cell_mid, 'CARRERA DE INGENIERÍA EN SISTEMAS',
              size=10, bold=True, space_after=0)

# ── Right cell: faculty logo in bordered box ───────────────────────────────────
cell_right = t.cell(0, 2)
# Set border (box around the cell)
set_cell_border(cell_right,
    top=    (6, '000000', 'single'),
    bottom= (6, '000000', 'single'),
    left=   (6, '000000', 'single'),
    right=  (6, '000000', 'single'),
)
cell_right._tc.get_or_add_tcPr().append(
    etree.fromstring('<w:vAlign xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:val="center"/>'))
add_pic_to_cell(cell_right, LOGO_FIE, width_cm=2.4)

# ── Bottom border on entire table row ─────────────────────────────────────────
# Add a bottom border to the table itself
tblPr = tbl.find(qn('w:tblPr'))
tblBorders = OxmlElement('w:tblBorders')
bot = OxmlElement('w:bottom')
bot.set(qn('w:val'),   'single')
bot.set(qn('w:sz'),    '6')
bot.set(qn('w:space'), '0')
bot.set(qn('w:color'), '000000')
tblBorders.append(bot)
tblPr.append(tblBorders)

# ── Fix the 3 centered lines after the table ─────────────────────────────────
# Paragraphs 0-3 in the document body (after header table)
# P0 is empty spacer, P1=guide name, P2=paralelo, P3=practica
for i, para in enumerate(doc.paragraphs[:4]):
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for run in para.runs:
        run.font.bold = True
        run.font.size = Pt(11)

doc.save(DST)
print(f'Guardado: {DST}')
print(f'Tamaño: {os.path.getsize(DST)/1024/1024:.2f} MB')
