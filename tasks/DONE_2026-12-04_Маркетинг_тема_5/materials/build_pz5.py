from pathlib import Path
from statistics import mean, stdev
from zipfile import ZipFile
import xml.etree.ElementTree as ET
import xlsxwriter

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "2026-12-04_Практичне_завдання_5_АВС_XYZ_аналіз.docx"
OUTPUT = HERE.parent / "2026-12-04_ПЗ5_ABC_XYZ_аналіз_варіант_8.xlsx"
WNS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS = {"w": WNS}
MONTH_VARIANTS = list(range(8, 20))


def load_variant_data():
    with ZipFile(SOURCE) as archive:
        root = ET.fromstring(archive.read("word/document.xml"))
    products = {}
    for table in root.findall(".//w:tbl", NS):
        rows = []
        for tr in table.findall("./w:tr", NS):
            cells = ["".join(t.text or "" for t in tc.findall(".//w:t", NS)).strip()
                     for tc in tr.findall("./w:tc", NS)]
            rows.append(cells)
        if not rows or rows[0][0] != "Товар":
            continue
        variants = [int(cell.split()[-1]) for cell in rows[1][1:]]
        for row in rows[2:]:
            if row[0].startswith("Товар "):
                products.setdefault(row[0], {}).update(
                    {variant: int(value) for variant, value in zip(variants, row[1:])})
    result = []
    for product, values in products.items():
        monthly = [values[v] for v in MONTH_VARIANTS]
        annual = sum(monthly)
        cv = stdev(monthly) / mean(monthly)
        result.append({"product": product, "monthly": monthly, "annual": annual, "cv": cv})
    result.sort(key=lambda item: item["annual"], reverse=True)
    total = sum(item["annual"] for item in result)
    cumulative = 0
    for item in result:
        item["share"] = item["annual"] / total
        cumulative += item["share"]
        item["cumulative"] = cumulative
        # The task's automatic Excel formula is applied as written.
        item["abc"] = "A" if cumulative < 0.5 else ("B" if cumulative < 0.8 else "C")
        item["xyz"] = "X" if item["cv"] < 0.1 else ("Y" if item["cv"] < 0.25 else "Z")
        item["group"] = item["abc"] + item["xyz"]
    return result, total


def build():
    products, total = load_variant_data()
    book = xlsxwriter.Workbook(OUTPUT)
    book.set_properties({
        "title": "ABC та XYZ аналіз товарного асортименту — варіант 8",
        "subject": "Практичне завдання з маркетингу",
        "author": "",
    })
    book.set_calc_mode("auto")
    base = "191724"
    text = "E0DEF4"
    muted = "908CAA"
    gold = "F6C177"
    rose = "EB6F92"
    teal = "9CCFD8"
    surface = "26233A"
    rule = "403D52"
    header = book.add_format({"bold": True, "font_color": base, "bg_color": gold,
                              "border": 1, "border_color": rule, "text_wrap": True,
                              "valign": "vcenter"})
    title = book.add_format({"bold": True, "font_size": 16, "font_color": gold,
                             "bg_color": base})
    note = book.add_format({"font_color": muted, "bg_color": base, "text_wrap": True,
                            "valign": "top"})
    body = book.add_format({"font_color": text, "bg_color": base, "border": 1,
                            "border_color": rule})
    number = book.add_format({"font_color": text, "bg_color": base, "border": 1,
                              "border_color": rule, "num_format": "#,##0"})
    percent = book.add_format({"font_color": text, "bg_color": base, "border": 1,
                               "border_color": rule, "num_format": "0.00%"})
    cvfmt = book.add_format({"font_color": text, "bg_color": base, "border": 1,
                             "border_color": rule, "num_format": "0.00%"})
    total_fmt = book.add_format({"bold": True, "font_color": gold, "bg_color": surface,
                                 "border": 1, "border_color": rule, "num_format": "#,##0"})
    group_fmt = book.add_format({"bold": True, "font_color": gold, "bg_color": surface,
                                 "border": 1, "border_color": rule})
    wrap = book.add_format({"font_color": text, "bg_color": base, "border": 1,
                            "border_color": rule, "text_wrap": True, "valign": "top"})
    formula_fmt = book.add_format({"font_color": teal, "bg_color": base, "border": 1,
                                   "border_color": rule})
    warning = book.add_format({"font_color": rose, "bg_color": base, "text_wrap": True,
                               "valign": "top"})

    ws = book.add_worksheet("ABC XYZ")
    ws.hide_gridlines(2)
    ws.freeze_panes(1, 1)
    ws.set_landscape()
    ws.fit_to_pages(1, 1)
    ws.set_column("A:A", 15)
    ws.set_column("B:M", 12)
    ws.set_column("N:N", 17)
    ws.set_column("O:P", 14)
    ws.set_column("Q:Q", 10)
    ws.set_column("R:R", 16)
    ws.set_column("S:T", 11)
    headers = ["Товар"] + [f"Місяць {i+1}\nваріант {v}" for i, v in enumerate(MONTH_VARIANTS)] + [
        "Дохід за рік, тис. грн", "Питома вага", "Кумулятивна вага", "ABC", "Коефіцієнт варіації", "XYZ", "Група"]
    ws.set_row(0, 38)
    for c, value in enumerate(headers):
        ws.write(0, c, value, header)
    for r, item in enumerate(products, start=1):
        ws.write(r, 0, item["product"], body)
        for c, value in enumerate(item["monthly"], start=1):
            ws.write_number(r, c, value, number)
        er = r + 1
        ws.write_formula(r, 13, f"=SUM(B{er}:M{er})", number, item["annual"])
        ws.write_formula(r, 14, f"=N{er}/$N$22", percent, item["share"])
        ws.write_formula(r, 15, f"=SUM($O$2:O{er})", percent, item["cumulative"])
        ws.write_formula(r, 16, f'=IF(P{er}<0.5,"A",IF(P{er}<0.8,"B","C"))', body, item["abc"])
        ws.write_formula(r, 17, f"=STDEV.S(B{er}:M{er})/AVERAGE(B{er}:M{er})", cvfmt, item["cv"])
        ws.write_formula(r, 18, f'=IF(R{er}<0.1,"X",IF(R{er}<0.25,"Y","Z"))', body, item["xyz"])
        ws.write_formula(r, 19, f'=Q{er}&S{er}', group_fmt, item["group"])
    ws.write(21, 0, "Усього", total_fmt)
    for c in range(1, 13):
        ws.write_blank(21, c, None, total_fmt)
    ws.write_formula(21, 13, "=SUM(N2:N21)", total_fmt, total)
    ws.write_formula(21, 14, "=SUM(O2:O21)", percent, 1.0)
    for c in range(15, 20):
        ws.write_blank(21, c, None, total_fmt)
    ws.autofilter(0, 0, 20, 19)
    ws.conditional_format("Q2:Q21", {"type": "text", "criteria": "containing", "value": "A",
                                      "format": book.add_format({"bold": True, "font_color": gold, "bg_color": base})})
    ws.conditional_format("S2:S21", {"type": "text", "criteria": "containing", "value": "Z",
                                      "format": book.add_format({"bold": True, "font_color": rose, "bg_color": base})})

    matrix = book.add_worksheet("Матриця")
    matrix.hide_gridlines(2)
    matrix.freeze_panes(3, 1)
    matrix.set_column("A:A", 18)
    matrix.set_column("B:D", 42)
    matrix.set_column("E:E", 15)
    matrix.set_column("F:F", 58)
    matrix.merge_range("A1:F1", "МАТРИЦЯ ABC × XYZ ТА РІШЕННЯ ДЛЯ АСОРТИМЕНТУ", title)
    matrix.write("A3", "ABC / XYZ", header)
    for c, xyz in enumerate("XYZ", 1):
        n = sum(p["abc"] in "ABC" and p["xyz"] == xyz for p in products)
        matrix.write(2, c, f"{xyz} · {n} товарів", header)
    matrix.write(2, 4, "Разом", header)
    matrix.write(2, 5, "Рішення щодо запасів і асортименту", header)
    recommendations = {
        "AX": "Ключові товари зі стабільним попитом: підтримувати наявність і регулярне поповнення.",
        "AY": "Важливі товари з мінливим попитом: прогнозувати сезонність і тримати помірний страховий запас.",
        "AZ": "Важливі товари з нестабільним попитом: частіше переглядати прогноз, закуповувати малими партіями.",
        "BX": "Стабільний середній внесок: автоматизоване поповнення з контролем оборотності.",
        "BY": "Середній внесок і варіативність: сезонний план запасу та регулярний перегляд.",
        "BZ": "Середній внесок, випадковий попит: уникати надлишкових запасів, перевіряти маржу й причини піків.",
        "CX": "Низький внесок, але стабільний попит: мінімальний сервісний запас, спрощене замовлення.",
        "CY": "Низький внесок і мінливий попит: переглянути асортимент, частоту замовлення та роль товару.",
        "CZ": "Низький внесок і випадковий попит: кандидат на скорочення або продаж під замовлення.",
    }
    for ri, abc in enumerate("ABC", 3):
        matrix.write(ri, 0, abc, group_fmt)
        for ci, xyz in enumerate("XYZ", 1):
            key = abc + xyz
            names = [p["product"] for p in products if p["group"] == key]
            matrix.write(ri, ci, ", ".join(names) if names else "—", wrap)
        names = [p["product"] for p in products if p["abc"] == abc]
        matrix.write_formula(ri, 4, f'=COUNTIF(\'ABC XYZ\'!$Q$2:$Q$21,A{ri+1})', number, len(names))
        matrix.write(ri, 5, "За відповідними XYZ-групами", wrap)
        matrix.set_row(ri, 50)
    matrix.write("A7", "Підсумок", group_fmt)
    matrix.merge_range("B7:F7", "Сегмент X має CV < 10%; Y — від 10% до <25%; Z — від 25%.", note)
    matrix.merge_range("A9:F9", "ABC-формула застосована точно за методичкою. Через те що формула класифікує SKU за кумулятивною вагою до перетину порогу, категорія A може не досягти 50%, а B — 80%. У цій вибірці A охоплює 43,43%, а A+B — 75,83%. Якщо викладач трактує 50%/80% як мінімальне покриття, товари, що перетинають межу, треба віднести до попередньої групи.", warning)
    matrix.set_row(8, 64)

    method = book.add_worksheet("Методика")
    method.hide_gridlines(2)
    method.set_column("A:A", 25)
    method.set_column("B:B", 100)
    method.merge_range("A1:B1", "ДАНІ, ПОРОГИ ТА ТЛУМАЧЕННЯ", title)
    method.write_row("A3", ["Параметр", "Застосовано"], header)
    notes = [
        ("Варіант", "8; дані за місяцями взято за послідовними варіантами 8–19 відповідно до умови."),
        ("Джерело", "Таблиця 5.1 у переданій умові практичного завдання 5."),
        ("ABC", "Товари відсортовано за річним доходом за спаданням. Використано формулу з умови: кумулятивна вага <50% — A; <80% — B; інакше C."),
        ("XYZ", "Коефіцієнт варіації = вибіркове стандартне відхилення за 12 місяцями / середнє за 12 місяцями. X <10%; Y <25%; Z ≥25%."),
        ("Обмеження ABC", "У тексті методики словесні пороги описані як мінімальне покриття 50% і 80%, але наведена Excel-формула відносить перетин порогу до наступної групи. Залишено формулу, щоб розрахунок відповідав прикладу в умові; альтернативне прочитання пояснено на аркуші «Матриця»."),
        ("Висновок", "Найвищий річний дохід мають товари 13, 14, 1 і 7; вони входять до групи A за наданою формулою. Товар 9 має високий внесок у межах B, але нестабільний попит (Z), тому потребує ретельного прогнозу та малих партій. Для групи CZ варто перевірити доцільність зберігання в асортименті."),
    ]
    for r, (key, value) in enumerate(notes, 3):
        method.write(r, 0, key, group_fmt)
        method.write(r, 1, value, wrap)
        method.set_row(r, 54)
    method.merge_range("A11:B11", "Сума доходів за 12 місяців: {:,} тис. грн.".format(total).replace(",", " "), note)
    book.close()
    print(OUTPUT)


if __name__ == "__main__":
    build()
