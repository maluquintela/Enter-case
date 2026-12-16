from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import sys
D='/tmp/claude-0/s/575521320198/scratchpad/c/'
OUT=sys.argv[1] if len(sys.argv)>1 else D+'doc.docx'
BODY=float(sys.argv[2]) if len(sys.argv)>2 else 11
doc=Document()
sec=doc.sections[0]; sec.page_width=Inches(8.5); sec.page_height=Inches(11)
from docx.shared import Cm
for m in ('left_margin','right_margin','top_margin','bottom_margin'): setattr(sec,m,Cm(2.5))
st=doc.styles['Normal']; st.font.name='Arial'; st.font.size=Pt(BODY)
st.element.rPr.rFonts.set(qn('w:eastAsia'),'Arial')
st.paragraph_format.space_after=Pt(4); st.paragraph_format.space_before=Pt(0); st.paragraph_format.line_spacing=1.15
for n,sz in (('Heading 1',16),('Heading 2',12.5)):
    h=doc.styles[n]; h.font.name='Arial'; h.font.size=Pt(sz); h.font.bold=True; h.font.color.rgb=RGBColor(0x22,0x22,0x22)
    rf=h.element.rPr.rFonts
    for a in ('w:asciiTheme','w:hAnsiTheme','w:eastAsiaTheme','w:cstheme'):
        if rf.get(qn(a)) is not None: del rf.attrib[qn(a)]
    rf.set(qn('w:ascii'),'Arial'); rf.set(qn('w:hAnsi'),'Arial')
    h.paragraph_format.space_before=Pt(8 if n=='Heading 2' else 0); h.paragraph_format.space_after=Pt(3)
def P(t,style=None,after=None,italic=False,size=None,bullet=False):
    p=doc.add_paragraph(style='List Bullet' if bullet else style)
    r=p.add_run(t); r.italic=italic
    if size: r.font.size=Pt(size)
    if after is not None: p.paragraph_format.space_after=Pt(after)
    return p
def CAP(t,cell=None):
    p=cell.add_paragraph() if cell is not None else doc.add_paragraph()
    r=p.add_run(t); r.italic=True; r.font.size=Pt(8); r.font.color.rgb=RGBColor(0x55,0x55,0x55)
    p.paragraph_format.space_after=Pt(4); p.paragraph_format.line_spacing=1.0; return p
def noborder(tbl):
    tblPr=tbl._tbl.tblPr; b=OxmlElement('w:tblBorders')
    for e in ('top','left','bottom','right','insideH','insideV'):
        x=OxmlElement(f'w:{e}'); x.set(qn('w:val'),'nil'); b.append(x)
    tblPr.append(b)
def pair(items):
    # items: list of (png,width_in,caption) or ('table',...)
    t=doc.add_table(rows=1,cols=2); noborder(t); t.alignment=WD_TABLE_ALIGNMENT.CENTER
    for c,(img,w,cap) in zip(t.rows[0].cells,items):
        c.width=Inches(3.25)
        p=c.paragraphs[0]; p.paragraph_format.space_after=Pt(1)
        if img: p.add_run().add_picture(D+img,width=Inches(w))
        if cap: CAP(cap,c)
    return t
def single(img,w,cap):
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after=Pt(1)
    p.add_run().add_picture(D+img,width=Inches(w)); CAP(cap)
def shade(cell,hexc):
    tcPr=cell._tc.get_or_add_tcPr(); s=OxmlElement('w:shd'); s.set(qn('w:val'),'clear'); s.set(qn('w:fill'),hexc); tcPr.append(s)
def table(rows,widths,fs=8.5,cell=None,hdr=True):
    t=cell.add_table(rows=len(rows),cols=len(rows[0])) if cell is not None else doc.add_table(rows=len(rows),cols=len(rows[0]))
    t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.autofit=False
    for j,wd in enumerate(widths): t.columns[j].width=Inches(wd)
    for i,row in enumerate(rows):
        for j,v in enumerate(row):
            c=t.rows[i].cells[j]; c.width=Inches(widths[j]); p=c.paragraphs[0]; p.paragraph_format.space_after=Pt(0)
            p.paragraph_format.keep_with_next=True; p.paragraph_format.line_spacing=1.0
            r=p.add_run(v); r.font.size=Pt(fs); r.bold=(i==0 and hdr)
            if j>0: p.alignment=WD_ALIGN_PARAGRAPH.CENTER
            if i==0 and hdr: shade(c,'F6C744')
    return t

exec(open(D+'texto.py').read())
for t in doc.tables:
    for row in t.rows:
        trPr=row._tr.get_or_add_trPr(); cs=OxmlElement('w:cantSplit'); trPr.append(cs)
doc.save(OUT)
