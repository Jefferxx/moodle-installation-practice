import shutil, os
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC = 'C:/Users/jeffe/Documents/PAO7/Eva_s/PracticaInstalacion/Informe_Practica_JeffersonJordan_v2.docx'

doc = Document(SRC)

def set_font(run, size=11, bold=False):
    run.font.size = Pt(size)
    run.font.bold = bold

def clear_cell(cell):
    for p in cell.paragraphs:
        p.clear()
    while len(cell.paragraphs) > 1:
        cell.paragraphs[-1]._element.getparent().remove(cell.paragraphs[-1]._element)

def write_cell(cell, label, value, label_size=11, value_size=11):
    """Write label on first line, value on second line."""
    clear_cell(cell)
    # Label line
    p1 = cell.paragraphs[0]
    p1.paragraph_format.space_after = Pt(2)
    r1 = p1.add_run(label)
    set_font(r1, size=label_size, bold=True)
    # Value line
    p2 = cell.add_paragraph()
    p2.paragraph_format.space_after = Pt(4)
    r2 = p2.add_run(value)
    set_font(r2, size=label_size, bold=False)

# ── Rebuild Table 1 (Datos Generales) ────────────────────────────────────────
# Target layout (2 cols):
# Row 0: NOMBRE: / Jefferson...   |  CÓDIGO: / 7343
# Row 1: GRUPO No.: No aplica     |  (merged)
# Row 2: FECHA DE REALIZACIÓN: /  |  FECHA DE ENTREGA: /
#         16/04/2026              |   16/04/2026

t = doc.tables[1]

# Delete old table and rebuild with 2 columns
tbl = t._tbl
parent = tbl.getparent()
idx = list(parent).index(tbl)

# Remove old table
parent.remove(tbl)

# Insert new table at same position
from docx.oxml.table import CT_Tbl
new_tbl_xml = '''<w:tbl xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:tblPr>
    <w:tblW w:w="0" w:type="auto"/>
    <w:tblBorders>
      <w:top w:val="none" w:sz="0" w:space="0" w:color="auto"/>
      <w:left w:val="none" w:sz="0" w:space="0" w:color="auto"/>
      <w:bottom w:val="none" w:sz="0" w:space="0" w:color="auto"/>
      <w:right w:val="none" w:sz="0" w:space="0" w:color="auto"/>
      <w:insideH w:val="none" w:sz="0" w:space="0" w:color="auto"/>
      <w:insideV w:val="none" w:sz="0" w:space="0" w:color="auto"/>
    </w:tblBorders>
  </w:tblPr>
  <w:tblGrid>
    <w:gridCol w:w="4819"/>
    <w:gridCol w:w="4819"/>
  </w:tblGrid>
  <w:tr>
    <w:tc><w:tcPr><w:tcW w:w="4819" w:type="dxa"/></w:tcPr><w:p><w:r><w:t></w:t></w:r></w:p></w:tc>
    <w:tc><w:tcPr><w:tcW w:w="4819" w:type="dxa"/></w:tcPr><w:p><w:r><w:t></w:t></w:r></w:p></w:tc>
  </w:tr>
  <w:tr>
    <w:tc><w:tcPr><w:tcW w:w="4819" w:type="dxa"/><w:gridSpan w:val="2"/></w:tcPr><w:p><w:r><w:t></w:t></w:r></w:p></w:tc>
  </w:tr>
  <w:tr>
    <w:tc><w:tcPr><w:tcW w:w="4819" w:type="dxa"/></w:tcPr><w:p><w:r><w:t></w:t></w:r></w:p></w:tc>
    <w:tc><w:tcPr><w:tcW w:w="4819" w:type="dxa"/></w:tcPr><w:p><w:r><w:t></w:t></w:r></w:p></w:tc>
  </w:tr>
</w:tbl>'''

from lxml import etree
new_tbl = etree.fromstring(new_tbl_xml)
parent.insert(idx, new_tbl)

# Re-load doc to work with the new table
doc.save(SRC)
doc = Document(SRC)
t = doc.tables[1]

# Row 0: NOMBRE + CÓDIGO
write_cell(t.cell(0, 0), 'NOMBRE:', 'Jefferson Jahyr Jordan Cabrera')
write_cell(t.cell(0, 1), 'CÓDIGO:', '7343')

# Row 1: GRUPO (spans 2 cols - single cell)
cell_grupo = t.cell(1, 0)
clear_cell(cell_grupo)
p = cell_grupo.paragraphs[0]
p.paragraph_format.space_after = Pt(4)
r = p.add_run('GRUPO No.:  ')
set_font(r, bold=True)
r2 = p.add_run('No aplica')
set_font(r2, bold=False)

# Row 2: FECHAS
write_cell(t.cell(2, 0), 'FECHA DE REALIZACIÓN:', '16/04/2026')
write_cell(t.cell(2, 1), 'FECHA DE ENTREGA:', '16/04/2026')

doc.save(SRC)
print(f'Listo: {SRC}')
