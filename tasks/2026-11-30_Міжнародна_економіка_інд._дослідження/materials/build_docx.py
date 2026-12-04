from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile
import xml.etree.ElementTree as ET

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PKG = "http://schemas.openxmlformats.org/package/2006/relationships"
CT = "http://schemas.openxmlformats.org/package/2006/content-types"
DC = "http://purl.org/dc/elements/1.1/"
CP = "http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
ET.register_namespace("w", W)
ET.register_namespace("r", R)
ET.register_namespace("", CT)

BASE, TEXT, MUTED, RULE = "191724", "000000", "000000", "403D52"
GOLD, SURFACE, LINK = "F6C177", "26233A", "000000"
TABLE_TEXT = "E0DEF4"
FONT = "Times New Roman"


def el(parent, name, attrs=None, ns=W):
    return ET.SubElement(parent, f"{{{ns}}}{name}", attrs or {})


def set_run_style(run, size=28, color=TEXT, bold=False, italic=False):
    props = el(run, "rPr")
    el(props, "rFonts", {f"{{{W}}}ascii": FONT, f"{{{W}}}hAnsi": FONT, f"{{{W}}}eastAsia": FONT})
    el(props, "sz", {f"{{{W}}}val": str(size)})
    el(props, "szCs", {f"{{{W}}}val": str(size)})
    el(props, "color", {f"{{{W}}}val": color})
    if bold:
        el(props, "b")
    if italic:
        el(props, "i")
    return props


def text_run(parent, text, *, size=28, color=TEXT, bold=False, italic=False):
    run = el(parent, "r")
    set_run_style(run, size, color, bold, italic)
    t = el(run, "t")
    if text[:1].isspace() or text[-1:].isspace():
        t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    t.text = text
    return run


def inline(parent, text, size=28, color=TEXT):
    pattern = re.compile(r"(\*\*.+?\*\*|\*.+?\*|<https?://[^>]+>)")
    pos = 0
    for match in pattern.finditer(text):
        if match.start() > pos:
            text_run(parent, text[pos:match.start()], size=size, color=color)
        token = match.group()
        if token.startswith("**"):
            text_run(parent, token[2:-2], size=size, color=color, bold=True)
        elif token.startswith("*"):
            text_run(parent, token[1:-1], size=size, color=color, italic=True)
        else:
            url = token[1:-1]
            text_run(parent, url, size=size - 2, color=LINK, italic=True)
        pos = match.end()
    if pos < len(text):
        text_run(parent, text[pos:], size=size, color=color)


def paragraph(parent, text="", *, style=None, size=28, color=TEXT, bold=False,
              italic=False, align=None, before=0, after=100, line=360,
              first_indent=0, keep=False, page_break=False):
    p = el(parent, "p")
    pp = el(p, "pPr")
    if style:
        el(pp, "pStyle", {f"{{{W}}}val": style})
    spacing = {f"{{{W}}}before": str(before), f"{{{W}}}after": str(after), f"{{{W}}}line": str(line), f"{{{W}}}lineRule": "auto"}
    el(pp, "spacing", spacing)
    if first_indent:
        el(pp, "ind", {f"{{{W}}}firstLine": str(first_indent)})
    if align:
        el(pp, "jc", {f"{{{W}}}val": align})
    if keep:
        el(pp, "keepNext")
    if page_break:
        run = el(p, "r")
        el(run, "br", {f"{{{W}}}type": "page"})
    if text:
        inline(p, text, size=size, color=color)
    return p


def make_title_page(body, title, detail_lines):
    # Match the supplied university title-page sample: centered institution and
    # assignment title, a left-aligned student/instructor block, monochrome.
    paragraph(body, "Міністерство освіти і науки України", size=28, color=TEXT,
              align="center", before=100, after=40, line=300)
    paragraph(body, "Харківський національний університет імені В.Н. Каразіна",
              size=28, color=TEXT, align="center", after=0, line=300)
    paragraph(body, "", after=420)
    paragraph(body, "Економічний факультет", size=28, color=TEXT,
              align="center", after=30, line=300)
    paragraph(body, "Кафедра міжнародної економіки та світового господарства",
              size=28, color=TEXT, align="center", after=0, line=300)
    paragraph(body, "", after=1250)
    paragraph(body, "ІНДИВІДУАЛЬНЕ ДОСЛІДЖЕННЯ", size=32, color=TEXT,
              bold=True, align="center", after=0, line=340)
    paragraph(body, "з дисципліни «Міжнародна економіка»", size=32, color=TEXT,
              align="center", after=0, line=340)
    paragraph(body, "", after=420)
    paragraph(body, f"на тему: «{title}»", size=36, color=TEXT,
              bold=True, align="center", after=1450, line=380)
    for line in detail_lines:
        paragraph(body, line, size=28, color=TEXT, align="left", after=0, line=310)
        if line == "Євтухова Єлизавета Володимирівна":
            paragraph(body, "", after=260)
    paragraph(body, "", after=650)
    paragraph(body, "Харків 2026", size=28, color=TEXT, align="center", after=0, line=300)
    paragraph(body, page_break=True, after=0)


def add_table(body, rows):
    tbl = el(body, "tbl")
    pr = el(tbl, "tblPr")
    el(pr, "tblW", {f"{{{W}}}w": "9360", f"{{{W}}}type": "dxa"})
    el(pr, "tblLayout", {f"{{{W}}}type": "fixed"})
    borders = el(pr, "tblBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el(borders, side, {f"{{{W}}}val": "single", f"{{{W}}}sz": "5", f"{{{W}}}color": RULE})
    for idx, row in enumerate(rows):
        tr = el(tbl, "tr")
        trpr = el(tr, "trPr")
        el(trpr, "cantSplit")
        for value in row:
            tc = el(tr, "tc")
            tcpr = el(tc, "tcPr")
            widths = [1650, 1800, 1850, 2300, 1760] if len(row) == 5 else [9360 // len(row)] * len(row)
            el(tcpr, "tcW", {f"{{{W}}}w": str(widths[len(tr.findall(f"{{{W}}}tc")) - 1]), f"{{{W}}}type": "dxa"})
            shade = GOLD if idx == 0 else SURFACE
            el(tcpr, "shd", {f"{{{W}}}fill": shade, f"{{{W}}}val": "clear"})
            p = el(tc, "p")
            pp = el(p, "pPr")
            el(pp, "spacing", {f"{{{W}}}before": "60", f"{{{W}}}after": "60", f"{{{W}}}line": "300", f"{{{W}}}lineRule": "auto"})
            inline(p, value.strip(), size=22, color=BASE if idx == 0 else TABLE_TEXT)
    return tbl


def source_blocks(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    # This is a working draft. Keep the study and bibliography; leave its internal
    # checklist of remaining drafting work out of the formatted document.
    end = next((i for i, line in enumerate(lines) if line.startswith("## Що зробити, щоб дотягнути")), len(lines))
    return lines[:end]


def build(source, output):
    lines = source_blocks(source)
    title_match = next((line[2:].strip() for line in lines if line.startswith("# ")), "Шерінгова економіка як глобальний феномен")
    details = [
        "Виконала:",
        "Студентка 3 курсу, групи ЕМ-31",
        "першого (бакалаврського) рівня вищої освіти",
        "денної форми здобуття освіти",
        "спеціальності 051 Економіка",
        "освітня програма «Міжнародна економіка»",
        "Євтухова Єлизавета Володимирівна",
        "Викладач:",
        "к.е.н., доц. Шуба М.В.",
    ]

    doc = ET.Element(f"{{{W}}}document")
    body = el(doc, "body")
    make_title_page(body, title_match.split("«")[-1].rstrip("»"), details)
    paragraph(body, "ЗМІСТ", size=32, color=TEXT, bold=True, align="center", before=100, after=300, line=360)
    toc = [
        ("Вступ", "3"), ("Розділ 1. Теоретичні засади", "4"),
        ("Розділ 2. Сучасний стан і тенденції", "9"),
        ("Розділ 3. Український контекст і перспективи", "16"),
        ("Висновки", "20"), ("Список використаних джерел", "21"),
    ]
    for label, page in toc:
        paragraph(body, f"{label} ........................................................ {page}", size=24, color=TEXT, after=190, line=320)
    paragraph(body, page_break=True, after=0)

    i = 0
    in_content = False
    while i < len(lines):
        line = lines[i].strip()
        if not in_content:
            if line == "## Вступ":
                in_content = True
            else:
                i += 1
                continue
        if not line or line.startswith("# ") or line == "---":
            i += 1
            continue
        if line.startswith("**Таблиця ") and line.endswith("**"):
            paragraph(body, line, size=28, color=TEXT, align="center", before=100, after=100, line=360)
            i += 1
            continue
        if line.startswith("| "):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                row = [cell.strip() for cell in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{3,}:?", cell) for cell in row):
                    rows.append(row)
                i += 1
            add_table(body, rows)
            paragraph(body, "", after=50)
            continue
        if line.startswith("## "):
            heading = line[3:].strip()
            chapter = heading.startswith("Розділ ") or heading == "Висновки"
            paragraph(body, heading, style="Heading1", size=32, color=TEXT,
                      bold=True, before=440, after=220, line=360, keep=True,
                      page_break=chapter)
            i += 1
            continue
        if line.startswith("### "):
            paragraph(body, line[4:].strip(), style="Heading2", size=29,
                      color=TEXT, bold=True, before=300, after=150, line=340, keep=True)
            i += 1
            continue
        if re.match(r"^\d+\.\s+", line):
            p = paragraph(body, line, size=28, color=TEXT, after=100, line=360)
            ppr = p.find(f"{{{W}}}pPr")
            el(ppr, "ind", {f"{{{W}}}left": "420", f"{{{W}}}hanging": "360"})
            i += 1
            continue
        paragraph(body, line, size=28, color=TEXT, after=100, line=360, first_indent=420)
        i += 1

    sect = el(body, "sectPr")
    pg = el(sect, "pgSz", {f"{{{W}}}w": "11906", f"{{{W}}}h": "16838"})
    el(sect, "pgMar", {f"{{{W}}}top": "1134", f"{{{W}}}right": "1134", f"{{{W}}}bottom": "1134", f"{{{W}}}left": "1417", f"{{{W}}}header": "567", f"{{{W}}}footer": "567", f"{{{W}}}gutter": "0"})
    cols = el(sect, "cols", {f"{{{W}}}space": "720"})

    styles = ET.Element(f"{{{W}}}styles")
    normal = el(styles, "style", {f"{{{W}}}type": "paragraph", f"{{{W}}}default": "1", f"{{{W}}}styleId": "Normal"})
    el(normal, "name", {f"{{{W}}}val": "Normal"})
    np = el(normal, "pPr"); el(np, "spacing", {f"{{{W}}}after": "100", f"{{{W}}}line": "420", f"{{{W}}}lineRule": "auto"})
    nr = el(normal, "rPr"); el(nr, "rFonts", {f"{{{W}}}ascii": FONT, f"{{{W}}}hAnsi": FONT}); el(nr, "sz", {f"{{{W}}}val": "28"}); el(nr, "color", {f"{{{W}}}val": TEXT})
    for sid, name, color, size in (("Heading1", "Heading 1", TEXT, "32"), ("Heading2", "Heading 2", TEXT, "29")):
        st = el(styles, "style", {f"{{{W}}}type": "paragraph", f"{{{W}}}styleId": sid})
        el(st, "name", {f"{{{W}}}val": name}); el(st, "basedOn", {f"{{{W}}}val": "Normal"})
        pp = el(st, "pPr"); el(pp, "keepNext"); el(pp, "spacing", {f"{{{W}}}before": "300", f"{{{W}}}after": "150"})
        rp = el(st, "rPr"); el(rp, "b"); el(rp, "color", {f"{{{W}}}val": color}); el(rp, "sz", {f"{{{W}}}val": size})
    settings = ET.Element(f"{{{W}}}settings")
    el(settings, "displayBackgroundShape")
    el(settings, "defaultTabStop", {f"{{{W}}}val": "720"})

    numbering = ET.Element(f"{{{W}}}numbering")
    font_table = ET.Element("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}fontTable")
    font = el(font_table, "font", {f"{{{W}}}name": FONT})

    app = ET.Element("{http://schemas.openxmlformats.org/officeDocument/2006/extended-properties}Properties")
    ET.SubElement(app, "{http://schemas.openxmlformats.org/officeDocument/2006/extended-properties}Application").text = "Microsoft Office Word"
    core = ET.Element(f"{{{CP}}}coreProperties")
    ET.SubElement(core, f"{{{DC}}}title").text = title_match
    ET.SubElement(core, f"{{{DC}}}creator").text = ""
    ET.SubElement(core, f"{{{DC}}}subject").text = "Індивідуальне дослідження з міжнародної економіки"
    types = ET.Element(f"{{{CT}}}Types")
    ET.SubElement(types, f"{{{CT}}}Default", {"Extension": "rels", "ContentType": "application/vnd.openxmlformats-package.relationships+xml"})
    ET.SubElement(types, f"{{{CT}}}Default", {"Extension": "xml", "ContentType": "application/xml"})
    for part, ctype in (("/word/document.xml", "application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"), ("/word/styles.xml", "application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"), ("/word/settings.xml", "application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"), ("/word/numbering.xml", "application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"), ("/docProps/core.xml", "application/vnd.openxmlformats-package.core-properties+xml"), ("/docProps/app.xml", "application/vnd.openxmlformats-officedocument.extended-properties+xml")):
        ET.SubElement(types, f"{{{CT}}}Override", {"PartName": part, "ContentType": ctype})
    rootrels = ET.Element(f"{{{PKG}}}Relationships")
    ET.SubElement(rootrels, f"{{{PKG}}}Relationship", {"Id": "rId1", "Type": "http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument", "Target": "word/document.xml"})
    ET.SubElement(rootrels, f"{{{PKG}}}Relationship", {"Id": "rId2", "Type": "http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties", "Target": "docProps/core.xml"})
    ET.SubElement(rootrels, f"{{{PKG}}}Relationship", {"Id": "rId3", "Type": "http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties", "Target": "docProps/app.xml"})
    docrels = ET.Element(f"{{{PKG}}}Relationships")
    for rid, target, typ in (("rId1", "styles.xml", "styles"), ("rId2", "settings.xml", "settings"), ("rId3", "numbering.xml", "numbering"), ("rId4", "fontTable.xml", "fontTable")):
        ET.SubElement(docrels, f"{{{PKG}}}Relationship", {"Id": rid, "Type": f"http://schemas.openxmlformats.org/officeDocument/2006/relationships/{typ}", "Target": target})

    parts = {
        "[Content_Types].xml": ET.tostring(types, encoding="utf-8", xml_declaration=True),
        "_rels/.rels": ET.tostring(rootrels, encoding="utf-8", xml_declaration=True),
        "word/document.xml": ET.tostring(doc, encoding="utf-8", xml_declaration=True),
        "word/styles.xml": ET.tostring(styles, encoding="utf-8", xml_declaration=True),
        "word/settings.xml": ET.tostring(settings, encoding="utf-8", xml_declaration=True),
        "word/numbering.xml": ET.tostring(numbering, encoding="utf-8", xml_declaration=True),
        "word/fontTable.xml": ET.tostring(font_table, encoding="utf-8", xml_declaration=True),
        "word/_rels/document.xml.rels": ET.tostring(docrels, encoding="utf-8", xml_declaration=True),
        "docProps/core.xml": ET.tostring(core, encoding="utf-8", xml_declaration=True),
        "docProps/app.xml": ET.tostring(app, encoding="utf-8", xml_declaration=True),
    }
    # Reuse the valid package shell of the existing draft DOCX. Replacing only
    # the main document part avoids emitting a hand-built package manifest that
    # office suites may reject.
    template = source.parent / "ІНДЗ_Шерінгова_економіка_чернетка.docx"
    with ZipFile(template, "r") as original:
        package = {name: original.read(name) for name in original.namelist()}
    package["word/document.xml"] = ET.tostring(doc, encoding="utf-8", xml_declaration=True)
    settings_root = ET.fromstring(package["word/settings.xml"])
    for node in list(settings_root):
        if node.tag == f"{{{W}}}displayBackgroundShape":
            settings_root.remove(node)
    package["word/settings.xml"] = ET.tostring(settings_root, encoding="utf-8", xml_declaration=True)
    core_root = ET.fromstring(package["docProps/core.xml"])
    for node in core_root:
        if node.tag.endswith("}title"):
            node.text = title_match
    package["docProps/core.xml"] = ET.tostring(core_root, encoding="utf-8", xml_declaration=True)
    with ZipFile(output, "w", ZIP_DEFLATED) as zf:
        for name, data in package.items():
            zf.writestr(name, data)


if __name__ == "__main__":
    task = Path(__file__).resolve().parents[1]
    output = task / "DONE-DOC-2026-12-04_ІНДЗ_Шерінгова_економіка.docx"
    build(task / "DONE-MD-2026-12-04_ІНДЗ_Шерінгова_економіка.md", output)
    print(output)
