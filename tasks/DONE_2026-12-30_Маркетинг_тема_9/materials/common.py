from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.oxml.ns import qn

AI = "* Під час виконання я використала ШІ Claude: він {}."

def new(n, title, context):
    d = Document()
    s = d.sections[0]
    s.page_height, s.page_width = Cm(29.7), Cm(21)
    s.left_margin, s.right_margin, s.top_margin, s.bottom_margin = Cm(2.2), Cm(1.5), Cm(1.8), Cm(1.8)
    for name, size in (("Normal", 11), ("Title", 15), ("Heading 1", 13), ("Heading 2", 11.5),
                       ("List Bullet", 11), ("List Number", 11)):
        st = d.styles[name]
        st.font.name = "Times New Roman"; st.font.size = Pt(size)
        st.font.color.rgb = RGBColor(0, 0, 0)
        rf = st.element.get_or_add_rPr().get_or_add_rFonts()
        for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            rf.set(qn(a), "Times New Roman")
        for a in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
            rf.attrib.pop(qn(a), None)
        st.paragraph_format.space_after = Pt(4)
    pPr = d.styles["Title"].element.get_or_add_pPr()
    for b in pPr.findall(qn("w:pBdr")):
        pPr.remove(b)
    d.add_paragraph(f"Практичне завдання {n}. {title}", style="Title")
    d.add_paragraph("Єлизавета Євтухова EM31 · варіант 8")
    d.add_paragraph(context)
    return d

def p(d, text):
    par = d.add_paragraph()
    if text.startswith("**"):
        label, rest = text[2:].split("**", 1)
        par.add_run(label).bold = True
        par.add_run(rest)
    else:
        par.add_run(text)
    return par

def h(d, t, level=1): d.add_heading(t, level)
def bl(d, items):
    for i in items: d.add_paragraph(i, style="List Bullet")

def nl(d, items):
    for k, i in enumerate(items, 1):
        par = d.add_paragraph(f"{k}. {i}")
        par.paragraph_format.left_indent = Cm(0.6)

def table(d, caption, rows, widths=None, bold_last=0):
    if caption: d.add_paragraph(caption).paragraph_format.keep_with_next = True
    t = d.add_table(rows=len(rows), cols=len(rows[0]))
    t.style = "Table Grid"
    for r, row in enumerate(rows):
        for c, v in enumerate(row):
            cell = t.cell(r, c)
            cell.text = str(v)
            if widths: cell.width = Cm(widths[c])
            for par in cell.paragraphs:
                par.paragraph_format.space_after = 0
                for run in par.runs:
                    run.font.size = Pt(9.5)
                    run.bold = r == 0 or r >= len(rows) - bold_last
    hdr = t.rows[0]._tr.get_or_add_trPr()
    e = hdr.makeelement(qn("w:tblHeader"), {}); hdr.append(e)
    d.add_paragraph()

def questions(d, qa):
    h(d, "Відповіді на контрольні питання")
    nl(d, [f"{q} — {a}" for q, a in qa])
