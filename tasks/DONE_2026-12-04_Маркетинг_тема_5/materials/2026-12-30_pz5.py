# ПЗ5: ABC/XYZ, варіант 8. Запуск: python3 pz5.py <умова.docx> <вихід.xlsx>
import sys, statistics as st, xml.etree.ElementTree as ET
from zipfile import ZipFile
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill

src, out = sys.argv[1], sys.argv[2]
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
data = {}
for tbl in ET.fromstring(ZipFile(src).read("word/document.xml")).iter(W + "tbl"):
    rows = [["".join(t.text or "" for t in c.iter(W + "t")).strip() for c in r.findall(W + "tc")]
            for r in tbl.findall(W + "tr")]
    if not rows or rows[0][0] != "Товар": continue
    variants = [int(x.split()[-1]) for x in rows[1][1:]]
    for r in rows[2:]:
        if r[0].startswith("Товар "):
            data.setdefault(r[0], {}).update(zip(variants, map(int, r[1:])))
items = sorted(((n, [v[i] for i in range(8, 20)]) for n, v in data.items()), key=lambda x: -sum(x[1]))
total = sum(sum(v) for _, v in items)
assert len(items) == 20 and total == 1499520, (len(items), total)

thin = Side(style="thin"); box = Border(left=thin, right=thin, top=thin, bottom=thin)
bold = Font(name="Times New Roman", bold=True); norm = Font(name="Times New Roman")
def put(ws, r, c, v, fmt=None, b=False, border=True):
    x = ws.cell(r, c, v); x.font = bold if b else norm
    x.alignment = Alignment(wrap_text=True, vertical="top")
    if border: x.border = box
    if fmt: x.number_format = fmt
def page(ws):
    ws.page_setup.orientation = "landscape"; ws.page_setup.paperSize = 9
    ws.sheet_properties.pageSetUpPr.fitToPage = True; ws.page_setup.fitToHeight = 0

wb = Workbook(); ws = wb.active; ws.title = "Розрахунки"; page(ws)
put(ws, 1, 1, "Таблиця 5.2 – ABC та XYZ аналіз асортименту, варіант 8 (доходи, тис. грн). Єлизавета Євтухова EM31", b=True, border=False)
head = ["Товар"] + [f"Місяць {i} (вар. {i+7})" for i in range(1, 13)] + [
    "Дохід за рік", "Питома вага", "Кумулятивна вага", "ABC", "Коефіцієнт варіації", "XYZ", "Група"]
for c, v in enumerate(head, 1): put(ws, 2, c, v, b=True)
cum = 0; res = []
for r, (name, v) in enumerate(items, 3):
    put(ws, r, 1, name)
    for c, x in enumerate(v, 2): put(ws, r, c, x, "#,##0")
    put(ws, r, 14, f"=SUM(B{r}:M{r})", "#,##0")
    put(ws, r, 15, f"=N{r}/$N$23", "0.00%")
    put(ws, r, 16, f"=O{r}" if r == 3 else f"=P{r-1}+O{r}", "0.00%")
    put(ws, r, 17, f'=IF(P{r}<0.5,"A",IF(P{r}<0.8,"B","C"))')
    put(ws, r, 18, f"=STDEVP(B{r}:M{r})/AVERAGE(B{r}:M{r})", "0.000")
    put(ws, r, 19, f'=IF(R{r}<0.1,"X",IF(R{r}<0.25,"Y","Z"))')
    put(ws, r, 20, f"=Q{r}&S{r}")
    cum += sum(v) / total; cv = st.pstdev(v) / st.mean(v)
    abc = "A" if cum < .5 else "B" if cum < .8 else "C"
    xyz = "X" if cv < .1 else "Y" if cv < .25 else "Z"
    res.append((name, sum(v), abc, xyz, cv))
put(ws, 23, 1, "Усього", b=True)
for c in range(2, 21):
    L = ws.cell(2, c).column_letter
    put(ws, 23, c, f"=SUM({L}3:{L}22)" if c <= 15 else None, "0.00%" if c == 15 else "#,##0", True)
ws.column_dimensions["A"].width = 11
for c in range(2, 21): ws.column_dimensions[ws.cell(2, c).column_letter].width = 10.5
ws.freeze_panes = "B3"

names = lambda a, x: ", ".join(n for n, _, A, X, _ in res if A == a and X == x) or "—"
m = wb.create_sheet("Матриця"); page(m)
put(m, 1, 1, "Таблиця 5.3 – Матриця ABC та XYZ аналізу", b=True, border=False)
for c, v in enumerate(["Доходність / стабільність", "X (висока)", "Y (середня)", "Z (низька)"], 1): put(m, 2, c, v, b=True)
for r, (a, lab) in enumerate([("A", "A (висока)"), ("B", "B (середня)"), ("C", "C (низька)")], 3):
    put(m, r, 1, lab, b=True)
    for c, x in enumerate("XYZ", 2): put(m, r, c, names(a, x))
put(m, 7, 1, "Зведення (кількість товарів)", b=True, border=False)
for c, v in enumerate(["ABC / XYZ", "X", "Y", "Z", "Усього", "Дохід, тис. грн", "Частка доходу"], 1): put(m, 8, c, v, b=True)
for r, a in enumerate("ABC", 9):
    put(m, r, 1, a, b=True)
    for c, x in enumerate("XYZ", 2):
        put(m, r, c, f"=COUNTIFS('Розрахунки'!$Q$3:$Q$22,\"{a}\",'Розрахунки'!$S$3:$S$22,\"{x}\")")
    put(m, r, 5, f"=SUM(B{r}:D{r})")
    put(m, r, 6, f"=SUMIF('Розрахунки'!$Q$3:$Q$22,\"{a}\",'Розрахунки'!$N$3:$N$22)", "#,##0")
    put(m, r, 7, f"=F{r}/'Розрахунки'!$N$23", "0.00%")
put(m, 12, 1, "Усього", b=True)
for c, L in enumerate("BCDEFG", 2): put(m, 12, c, f"=SUM({L}9:{L}11)", "0.00%" if L == "G" else "#,##0", True)
m.column_dimensions["A"].width = 26
for L in "BCD": m.column_dimensions[L].width = 34
for L in "EFG": m.column_dimensions[L].width = 16

v = wb.create_sheet("Висновки"); v.column_dimensions["A"].width = 22; v.column_dimensions["B"].width = 58; v.column_dimensions["C"].width = 70
v.page_setup.paperSize = 9; v.page_setup.orientation = "landscape"
v.sheet_properties.pageSetUpPr.fitToPage = True; v.page_setup.fitToHeight = 0
r = 1
def line(text, b=False, h=None):
    global r
    v.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
    put(v, r, 1, text, b=b, border=False)
    v.row_dimensions[r].height = h or 15 * (len(text) // 135 + 1); r += 1
line("Висновки", True)
line("Таким чином, результати проведення ABC та XYZ аналізу показали, що 4 товари групи A (13, 14, 1, 7) дають 43,43% доходу, 5 товарів групи B (20, 5, 9, 18, 8) – 32,40%, 11 товарів групи C – 24,17% із 1 499 520 тис. грн. Стабільний попит (X) мають 6 товарів, мінливий (Y) – 11, випадковий (Z) – 3 (товари 9, 11, 10).")
line("Групи A та B визначено формулою з методичних вказівок (кумулятивна вага < 50% та < 80%). Товар 20 переходить межу 50% (52,39%) і тому віднесений до B, хоча за доходом він п’ятий і потребує такої ж уваги, як група A.")
r += 1
line("Таблиця 5.4 – Асортиментні рішення за групами", True)
for row in [("Група", "Товари", "Рішення на наступний рік"),
            ("AX", names("A", "X"), "Ядро асортименту: постійна наявність, регулярні поставки, страховий запас."),
            ("AY", names("A", "Y"), "Залишити; щомісячний прогноз і більший страховий запас."),
            ("BX, BY", names("B", "X") + ", " + names("B", "Y"), "Підтримувати й розвивати; товар 20 контролювати як кандидата в групу A."),
            ("BZ", names("B", "Z"), "Залишити; замовляти малими партіями під прогноз піків."),
            ("CX, CY", names("C", "X") + ", " + names("C", "Y"), "Автоматичне поповнення, мінімальний запас; найслабші позиції (6, 15, 4) переглянути щодо маржі."),
            ("CZ", names("C", "Z"), "Кандидати на виведення: продавати під замовлення, через квартал вирішити долю.")]:
    for c, val in enumerate(row, 1): put(v, r, c, val, b=val == row[0])
    v.row_dimensions[r].height = 15 * (max(len(row[1]) // 55, len(row[2]) // 68) + 1); r += 1
r += 1
line("Управлінське рішення", True)
for t in ["1. Зберегти й гарантовано забезпечувати товари 13, 14, 1, 7 і 20 (52,39% доходу).",
          "2. Для товарів із коливаннями (9, 11, 10) перейти на замовлення під попит; товари 11 і 10 вивести, якщо за квартал вони не покривають витрат на зберігання.",
          "3. Щоквартально повторювати ABC та XYZ аналіз і переносити товари між групами.",
          "4. Для FloraLab Coffee (практичні 1 і 4) застосувати ту саму логіку після відкриття: кава – очікуване ядро типу AX (смак кави оцінено на 4,57 з 5), квіти й подарункові набори – кандидати в Y/Z через святкові піки. Це гіпотеза, яку треба перевірити даними перших трьох місяців."]:
    line(t)
r += 1
line("* Під час виконання я використала ШІ Claude: він виконав розрахунки в Excel і підготував текст висновків та відповідей.")
r += 1
line("Відповіді на контрольні питання", True)
for t in ["1. Що таке товар у комплексі маркетингу? – Усе, що пропонується ринку для задоволення потреби: виріб, послуга або їх поєднання, як-от кава з букетом.",
          "2. Які ринкові атрибути товару ви знаєте? – Якість, властивості, дизайн, марка, упаковка, маркування, ціна та сервіс.",
          "3. Які маркетингові складові товару вам відомі? – Задум (основна вигода), товар у реальному виконанні та товар із підкріпленням (доставка, гарантія, підтримка).",
          "4. Що таке асортимент товару? – Сукупність товарних позицій, які підприємство пропонує; має ширину, глибину, насиченість і гармонійність.",
          "5. Для чого проводять АВС-аналіз? – Щоб визначити внесок кожного товару в дохід і розставити пріоритети управління.",
          "6. З якою метою проводять XYZ-аналіз? – Щоб оцінити стабільність продажів за коефіцієнтом варіації та спланувати запаси."]:
    line(t)
ws.merge_cells("A1:T1")
wb.save(out)
for n, s, a, x, cv in res: print(n, s, a + x, round(cv, 3))
