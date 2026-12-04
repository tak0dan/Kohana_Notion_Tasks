from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile
import xml.etree.ElementTree as ET


P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REL = "http://schemas.openxmlformats.org/package/2006/relationships"
CT = "http://schemas.openxmlformats.org/package/2006/content-types"
EMU = 914400
W, H = 13.333333 * EMU, 7.5 * EMU
ET.register_namespace("a", A)
ET.register_namespace("p", P)
ET.register_namespace("r", R)
ET.register_namespace("", CT)

BASE = "191724"
TEXT = "E0DEF4"
MUTED = "908CAA"
RULE = "403D52"
GOLD = "F6C177"
PINK = "EB6F92"
SURFACE = "26233A"
FONT = "Aptos"

slides = [
    {
        "section": "МІЖНАРОДНА ЕКОНОМІКА · ДОСЛІДЖЕННЯ",
        "title": "Шерінгова економіка\nяк глобальний феномен",
        "subtitle": "Коли цифрова платформа перетворює доступ до ресурсів на міжнародний ринок",
        "kind": "cover",
        "sources": "Джерела: Frenken & Schor (2017); OECD (2026), цифрові платформи та міжнародні ринки.",
    },
    {
        "section": "01 · ПОНЯТТЯ Й МЕЖІ",
        "title": "Спільний доступ, платформний бізнес і гіг-праця — різні явища",
        "kind": "taxonomy",
        "items": [
            ("P2P-ДОСТУП", "Людина тимчасово здає вільне житло, авто чи річ іншій людині."),
            ("СПІЛЬНЕ КОРИСТУВАННЯ", "Кілька людей користуються активом оператора замість окремої купівлі."),
            ("ПЛАТФОРМНА ПРАЦЯ", "Застосунок організує роботу виконавця; спільний актив може бути відсутнім."),
        ],
        "takeaway": "Вузьке визначення: тимчасовий доступ до недовантаженого фізичного активу.",
        "detail": "Тому оренда вільної кімнати й поїздка на замовлення мають різну економічну логіку, навіть якщо обидві проходять через застосунок.",
        "sources": "Джерела: Frenken & Schor (2017); Schor & Cansoy (2019).",
    },
    {
        "section": "02 · МЕХАНІЗМ ПЛАТФОРМИ",
        "title": "Платформа зменшує витрати пошуку, але встановлює правила доступу",
        "kind": "flow",
        "steps": ["ПОСТАЧАЛЬНИК\nактив / послуга", "ПЛАТФОРМА\nпошук · перевірка · оплата", "КОРИСТУВАЧ\nдоступ / бронювання"],
        "bottom": [
            ("ЯК ВИНИКАЄ ЦІННІСТЬ", "Пошук, узгодження, оплата й відгуки дешевші, ніж на розрізненому ринку."),
            ("ДЕ ВИНИКАЄ ВЛАДА", "Комісії, ранжування та блокування акаунтів контролює посередник."),
        ],
        "detail": "Платформа отримує комісію; власник активу чи виконавець отримує суму після комісій і витрат.",
        "sources": "Джерела: Schor & Attwood-Charles (2017); OECD (2026), digital intermediation platforms.",
    },
    {
        "section": "03 · МАСШТАБ І ВИМІРЮВАННЯ",
        "title": "Доступні показники описують сегменти, а не весь світовий шеринг",
        "kind": "metrics",
        "metrics": [
            ("854,1 млн", "гостьових ночей у ЄС у 2024 році через чотири онлайн-платформи бронювання"),
            ("491,5 млн", "ночей і досвідів заброньовано на Airbnb у 2024 році"),
            ("$81,8 млрд", "Airbnb GBV у 2024 році; виручка компанії становила $11,1 млрд"),
        ],
        "note": "Eurostat рахує гостьові ночі; Airbnb — бронювання й вартість операцій. Це різні одиниці.",
        "detail": "Без спільного визначення ці числа не можна скласти в одну «вартість шерингової економіки».",
        "sources": "Джерела: Eurostat, tour_ce_omn12 (2024); Airbnb, Form 10-K і FY2024 Shareholder Letter.",
    },
    {
        "section": "04 · РОЗПОДІЛ ЕФЕКТІВ",
        "title": "Нижча ціна для клієнта може поєднуватися з новими суспільними витратами",
        "kind": "balance",
        "left": ("МОЖЛИВОСТІ", ["дешевший пошук і ширший вибір для клієнта", "дохід господаря від вільної місткості", "доступ до ресурсів без повної купівлі"]),
        "right": ("РИЗИКИ", ["нестабільний дохід і залежність від правил платформи", "тиск короткострокової оренди на місцеве житло", "поїздки та знос можуть знівелювати екологічну користь"]),
        "bottom": "Результат залежить від того, що платформа замінила: купівлю активу, готель, транспорт чи іншу роботу.",
        "detail": "Порівнюємо повну вартість: комісії, страхування, обслуговування, час працівника й зовнішні ефекти.",
        "sources": "Джерела: Schor & Attwood-Charles (2017); OECD, VAT/GST policy and administration (2021).",
    },
    {
        "section": "05 · ПРАВИЛА ЄС",
        "title": "Суд ЄС визначає роль платформи за фактичною функцією, не назвою",
        "kind": "cases",
        "cases": [
            ("UBER · C-434/15 · 2017", "Посередництво в цій моделі було невіддільно пов’язане з транспортом."),
            ("AIRBNB · C-390/18 · 2019", "Посередництво між господарями й гостями — послуга інформаційного суспільства."),
        ],
        "directive": "Директива ЄС 2024/2831 встановлює правила визначення статусу зайнятості й прозорості алгоритмічного управління. Крайній строк транспозиції — 2 грудня 2026 року.",
        "detail": "Аналізуємо контроль платформи над ціною, умовами, доступом до клієнта й виконанням послуги.",
        "sources": "Джерела: Суд ЄС, C-434/15 та C-390/18; Директива (ЄС) 2024/2831, EUR-Lex.",
    },
    {
        "section": "06 · УКРАЇНА",
        "title": "В Україні видно окремі сегменти, але національного виміру ринку бракує",
        "kind": "ukraine",
        "segments": ["каршеринг і мобільність", "короткострокове житло", "коворкінги та спільні простори"],
        "evidence": "Стаття 2024 року аналізує можливості моделей шерингу в Україні. Опитування 2025 року охопило 292 представників покоління Z — це не репрезентативна вибірка всього населення.",
        "policy": "Війна, міграція й регіональна безпека змінюють попит; зіставних даних про їхній вплив на шеринг бракує.",
        "detail": "Сегменти можна назвати, але обсяг і загальнонаціональну динаміку ще треба вимірювати.",
        "sources": "Джерела: Business Inform (2024), №12, с. 62–75; Sustainability (2025), 17(10), 4456; Дослідницька служба ВРУ (2024).",
    },
    {
        "section": "07 · ПРИКЛАДИ БІЗНЕС-МОДЕЛЕЙ",
        "title": "Airbnb і Uber показують, чому платформу треба оцінювати за її роллю",
        "kind": "compare",
        "cases": [
            ("AIRBNB · ДОСТУП ДО ЖИТЛА", "Господар пропонує наявний простір; платформа зводить його з гостем і проводить бронювання."),
            ("UBER · ОРГАНІЗАЦІЯ ПОЇЗДКИ", "Водій виконує поїздку на замовлення; платформа координує попит, маршрут і оплату."),
        ],
        "detail": "Перша модель використовує місткість житла; друга передусім організує транспортну послугу й працю водія.",
        "sources": "Джерела: Суд ЄС, C-434/15 (2017) і C-390/18 (2019); Airbnb Form 10-K (2024).",
    },
    {
        "section": "08 · ЩО ПОТРІБНО ДЛЯ РОЗВИТКУ",
        "title": "Політика має розділити завдання держави, міста й платформи",
        "kind": "policy",
        "points": [
            ("НАЦІОНАЛЬНІ ПРАВИЛА", "Податки, трудовий статус, захист споживачів і персональних даних."),
            ("МІСЦЕВІ РІШЕННЯ", "Туристичне навантаження, житло, паркування й міська мобільність."),
            ("ВІДПОВІДАЛЬНІСТЬ ПЛАТФОРМ", "Пояснювані правила, оскарження блокування, коректні агреговані дані."),
            ("ВИМІРЮВАННЯ", "Порівнювати доходи, витрати й зовнішні ефекти за сегментами."),
        ],
        "detail": "Вимоги до даних мають бути пропорційними й захищати приватність користувачів.",
        "sources": "Джерела: OECD (2021; 2026); Дослідницька служба ВРУ (2024); Директива (ЄС) 2024/2831.",
    },
    {
        "section": "09 · ВИСНОВОК",
        "title": "Шеринг корисний, коли підвищує використання активів і не приховує витрат",
        "kind": "close",
        "points": [
            "Розрізняти спільний доступ до активу й організацію праці через платформу.",
            "Не змішувати оборот бронювань, дохід платформи й дохід постачальника.",
            "Перевіряти, який традиційний варіант споживання замінила платформа.",
            "В Україні потрібні прозорі правила й зіставні дані за сегментами.",
        ],
        "sources": "Повна бібліографія та межі даних: ІНДЗ «Шерінгова економіка як глобальний феномен», папка цього завдання.",
    },
]


def q(tag, parent, attrs=None):
    return ET.SubElement(parent, tag, attrs or {})


def emu(value):
    return str(round(value * EMU))


class Slide:
    def __init__(self, number, section, title, source):
        self.root = ET.Element(f"{{{P}}}sld", {"showMasterSp": "0"})
        self.c_sld = q(f"{{{P}}}cSld", self.root)
        bg = q(f"{{{P}}}bg", self.c_sld)
        bgpr = q(f"{{{P}}}bgPr", bg)
        q(f"{{{A}}}solidFill", bgpr).append(ET.Element(f"{{{A}}}srgbClr", {"val": BASE}))
        tree = q(f"{{{P}}}spTree", self.c_sld)
        nv = q(f"{{{P}}}nvGrpSpPr", tree)
        q(f"{{{P}}}cNvPr", nv, {"id": "1", "name": ""})
        q(f"{{{P}}}cNvGrpSpPr", nv)
        q(f"{{{P}}}nvPr", nv)
        grp = q(f"{{{P}}}grpSpPr", tree)
        xfrm = q(f"{{{A}}}xfrm", grp)
        q(f"{{{A}}}off", xfrm, {"x": "0", "y": "0"})
        q(f"{{{A}}}ext", xfrm, {"cx": "0", "cy": "0"})
        q(f"{{{A}}}chOff", xfrm, {"x": "0", "y": "0"})
        q(f"{{{A}}}chExt", xfrm, {"cx": "0", "cy": "0"})
        self.tree = tree
        self.next_id = 2
        self.rect(0.65, 0.39, 0.12, 0.12, GOLD)
        self.text(0.9, 0.32, 8.5, 0.3, section, 11, GOLD, bold=True, tracking=90)
        if title:
            self.text(0.65, 0.75, 12.0, 0.82, title, 26, TEXT, bold=True, leading=1.0)
            self.line(0.65, 1.68, 12.0, RULE, 0.012)
        self.line(0.65, 7.02, 12.0, RULE, 0.012)
        self.text(0.65, 7.08, 11.55, 0.22, source, 8.8, MUTED)
        self.text(12.32, 7.06, 0.35, 0.25, f"{number:02d}", 10, GOLD, bold=True, align="r")

    def rect(self, x, y, w, h, color, line=None):
        shape = q(f"{{{P}}}sp", self.tree)
        nv = q(f"{{{P}}}nvSpPr", shape)
        q(f"{{{P}}}cNvPr", nv, {"id": str(self.next_id), "name": f"Rectangle {self.next_id}"})
        q(f"{{{P}}}cNvSpPr", nv)
        q(f"{{{P}}}nvPr", nv)
        sppr = q(f"{{{P}}}spPr", shape)
        xf = q(f"{{{A}}}xfrm", sppr)
        q(f"{{{A}}}off", xf, {"x": emu(x), "y": emu(y)})
        q(f"{{{A}}}ext", xf, {"cx": emu(w), "cy": emu(h)})
        geom = q(f"{{{A}}}prstGeom", sppr, {"prst": "rect"})
        q(f"{{{A}}}avLst", geom)
        q(f"{{{A}}}solidFill", sppr).append(ET.Element(f"{{{A}}}srgbClr", {"val": color}))
        ln = q(f"{{{A}}}ln", sppr, {"w": "6350"})
        if line:
            q(f"{{{A}}}solidFill", ln).append(ET.Element(f"{{{A}}}srgbClr", {"val": line}))
        else:
            q(f"{{{A}}}noFill", ln)
        self.next_id += 1
        return shape

    def line(self, x, y, w, color, height=0.02):
        return self.rect(x, y, w, height, color)

    def text(self, x, y, w, h, value, size=18, color=TEXT, bold=False, align="l", leading=1.12, tracking=0):
        shape = q(f"{{{P}}}sp", self.tree)
        nv = q(f"{{{P}}}nvSpPr", shape)
        q(f"{{{P}}}cNvPr", nv, {"id": str(self.next_id), "name": f"Text {self.next_id}"})
        q(f"{{{P}}}cNvSpPr", nv, {"txBox": "1"})
        q(f"{{{P}}}nvPr", nv)
        sppr = q(f"{{{P}}}spPr", shape)
        xf = q(f"{{{A}}}xfrm", sppr)
        q(f"{{{A}}}off", xf, {"x": emu(x), "y": emu(y)})
        q(f"{{{A}}}ext", xf, {"cx": emu(w), "cy": emu(h)})
        geom = q(f"{{{A}}}prstGeom", sppr, {"prst": "rect"})
        q(f"{{{A}}}avLst", geom)
        q(f"{{{A}}}noFill", sppr)
        q(f"{{{A}}}ln", sppr).append(ET.Element(f"{{{A}}}noFill"))
        tx = q(f"{{{P}}}txBody", shape)
        q(f"{{{A}}}bodyPr", tx, {"wrap": "square", "lIns": "0", "rIns": "0", "tIns": "0", "bIns": "0", "anchor": "ctr" if h < 0.4 else "t"})
        q(f"{{{A}}}lstStyle", tx)
        for line_text in str(value).split("\n"):
            para = q(f"{{{A}}}p", tx)
            ppr = q(f"{{{A}}}pPr", para, {"algn": {"l": "l", "c": "ctr", "r": "r"}[align], "lnSpcReduction": "0"})
            q(f"{{{A}}}lnSpc", ppr).append(ET.Element(f"{{{A}}}spcPct", {"val": str(int(leading * 100000))}))
            run = q(f"{{{A}}}r", para)
            rpr = q(f"{{{A}}}rPr", run, {"lang": "uk-UA", "sz": str(int(size * 100)), "b": "1" if bold else "0", "spc": str(tracking)})
            fill = q(f"{{{A}}}solidFill", rpr)
            q(f"{{{A}}}srgbClr", fill, {"val": color})
            q(f"{{{A}}}latin", rpr, {"typeface": FONT})
            q(f"{{{A}}}ea", rpr, {"typeface": FONT})
            q(f"{{{A}}}t", run).text = line_text
            end = q(f"{{{A}}}endParaRPr", para, {"lang": "uk-UA", "sz": str(int(size * 100))})
            q(f"{{{A}}}solidFill", end).append(ET.Element(f"{{{A}}}srgbClr", {"val": color}))
            q(f"{{{A}}}latin", end, {"typeface": FONT})
        self.next_id += 1
        return shape

    def xml(self):
        q(f"{{{P}}}clrMapOvr", self.root).append(ET.Element(f"{{{A}}}masterClrMapping"))
        return ET.tostring(self.root, encoding="utf-8", xml_declaration=True)


def make_slide(i, data):
    s = Slide(i, data["section"], "" if data["kind"] == "cover" else data.get("title", ""), data["sources"])
    kind = data["kind"]
    if kind == "cover":
        s.text(0.8, 1.85, 11.7, 1.8, data["title"], 38, TEXT, True, leading=0.98)
        s.line(0.82, 4.12, 1.1, GOLD, 0.04)
        s.text(0.82, 4.36, 10.4, 0.95, data["subtitle"], 22, MUTED, leading=1.08)
        s.text(0.82, 5.85, 7.4, 0.45, "Єлизавета Євтухова · Міжнародна економіка", 15, TEXT)
        s.text(0.82, 6.28, 4.5, 0.35, "2026", 12, GOLD, bold=True)
        s.rect(10.0, 2.15, 2.4, 2.4, SURFACE)
        s.rect(10.35, 2.5, 1.7, 1.7, GOLD)
        s.rect(10.65, 2.8, 1.1, 1.1, BASE)
    elif kind == "taxonomy":
        y = 2.05
        for idx, (head, body) in enumerate(data["items"]):
            x = 0.7 + idx * 4.18
            s.line(x, y, 3.55, GOLD, 0.035)
            s.text(x, y + 0.22, 3.55, 0.42, head, 14, GOLD, True)
            s.text(x, y + 0.82, 3.55, 1.55, body, 19, TEXT, leading=1.13)
        s.rect(0.7, 5.35, 11.95, 0.82, SURFACE)
        s.text(0.95, 5.55, 11.5, 0.45, data["takeaway"], 19, TEXT, True)
        if data.get("detail"):
            s.text(0.8, 6.27, 11.7, 0.52, data["detail"], 13, MUTED)
    elif kind == "flow":
        xs = [0.8, 4.9, 9.0]
        for j, (x, label) in enumerate(zip(xs, data["steps"])):
            s.rect(x, 2.25, 3.2, 1.18, SURFACE)
            s.line(x, 2.25, 3.2, GOLD, 0.035)
            s.text(x + 0.18, 2.45, 2.82, 0.77, label, 17, TEXT, True, "c")
            if j < 2:
                s.text(x + 3.25, 2.57, 0.7, 0.45, "→", 24, GOLD, True, "c")
        for j, (head, body) in enumerate(data["bottom"]):
            x = 0.82 + j * 6.15
            s.text(x, 4.2, 5.5, 0.38, head, 13, GOLD, True)
            s.text(x, 4.72, 5.45, 1.0, body, 18, TEXT)
        if data.get("detail"):
            s.text(0.82, 6.08, 11.5, 0.5, data["detail"], 13, MUTED)
    elif kind == "metrics":
        for j, (metric, label) in enumerate(data["metrics"]):
            x = 0.8 + j * 4.16
            s.text(x, 2.15, 3.6, 0.65, metric, 28, GOLD, True)
            s.line(x, 2.95, 3.65, RULE, 0.025)
            s.text(x, 3.2, 3.5, 1.32, label, 17, TEXT, leading=1.1)
        s.text(0.8, 5.3, 11.7, 0.75, data["note"], 15, MUTED)
        if data.get("detail"):
            s.text(0.8, 6.15, 11.7, 0.48, data["detail"], 13, TEXT)
    elif kind == "balance":
        for j, (head, points) in enumerate((data["left"], data["right"])):
            x = 0.82 + j * 6.1
            s.text(x, 2.0, 5.5, 0.42, head, 14, GOLD, True)
            s.line(x, 2.52, 5.45, RULE, 0.025)
            for k, point in enumerate(points):
                y = 2.82 + k * 0.76
                s.rect(x, y + 0.05, 0.12, 0.12, GOLD)
                s.text(x + 0.3, y, 5.15, 0.6, point, 16, TEXT)
        s.text(0.82, 5.65, 11.5, 0.58, data["bottom"], 14, MUTED, True)
        if data.get("detail"):
            s.text(0.82, 6.28, 11.5, 0.42, data["detail"], 12, TEXT)
    elif kind == "cases":
        for j, (head, body) in enumerate(data["cases"]):
            x = 0.8 + j * 6.14
            s.text(x, 2.05, 5.55, 0.45, head, 14, GOLD, True)
            s.line(x, 2.58, 5.5, RULE, 0.025)
            s.text(x, 2.9, 5.4, 1.12, body, 19, TEXT)
        s.rect(0.8, 4.78, 11.7, 1.2, SURFACE)
        s.text(1.05, 4.97, 11.2, 0.86, data["directive"], 14, TEXT, leading=1.1)
        if data.get("detail"):
            s.text(0.82, 6.15, 11.55, 0.48, data["detail"], 13, MUTED)
    elif kind == "ukraine":
        s.text(0.82, 2.0, 5.35, 0.34, "НАЙЧАСТІШІ СЕГМЕНТИ В ДОСЛІДЖЕННЯХ", 12.5, GOLD, True)
        for j, seg in enumerate(data["segments"]):
            y = 2.48 + j * 0.55
            s.line(0.82, y + 0.27, 0.18, GOLD, 0.18)
            s.text(1.15, y, 4.85, 0.45, seg, 17, TEXT)
        s.text(6.6, 2.0, 5.45, 0.34, "ЯКІСТЬ ДОСТУПНИХ ДАНИХ", 12.5, GOLD, True)
        s.text(6.6, 2.48, 5.35, 1.4, data["evidence"], 16, TEXT, leading=1.1)
        s.line(0.82, 4.5, 11.5, RULE, 0.025)
        s.text(0.82, 4.85, 11.45, 0.95, data["policy"], 16, MUTED, leading=1.1)
        if data.get("detail"):
            s.text(0.82, 6.05, 11.45, 0.45, data["detail"], 12, TEXT)
    elif kind == "compare":
        for j, (head, body) in enumerate(data["cases"]):
            x = 0.82 + j * 6.08
            s.text(x, 2.08, 5.5, 0.5, head, 14, GOLD, True)
            s.line(x, 2.65, 5.5, RULE, 0.025)
            s.text(x, 2.95, 5.4, 1.5, body, 18, TEXT, leading=1.1)
        s.rect(0.82, 4.9, 11.5, 0.92, SURFACE)
        s.text(1.08, 5.08, 11.0, 0.62, data["detail"], 16, TEXT, True)
    elif kind == "policy":
        for j, (head, body) in enumerate(data["points"]):
            col = j % 2
            row = j // 2
            x = 0.82 + col * 6.05
            y = 2.12 + row * 1.55
            s.text(x, y, 5.45, 0.38, head, 12.5, GOLD, True)
            s.line(x, y + 0.48, 5.35, RULE, 0.025)
            s.text(x, y + 0.68, 5.25, 0.72, body, 16, TEXT, leading=1.08)
        s.text(0.82, 5.88, 11.5, 0.6, data["detail"], 14, MUTED)
    elif kind == "close":
        for j, point in enumerate(data["points"]):
            y = 2.0 + j * 0.82
            s.text(0.82, y, 0.5, 0.45, f"0{j+1}", 14, GOLD, True)
            s.text(1.48, y, 10.5, 0.58, point, 18, TEXT)
        s.line(0.82, 5.8, 1.0, GOLD, 0.035)
        s.text(2.0, 5.63, 9.9, 0.5, "Дякую за увагу", 19, MUTED)
    return s.xml()


def xml_bytes(root):
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def rels(items):
    root = ET.Element(f"{{{REL}}}Relationships")
    for rid, target, typ in items:
        ET.SubElement(root, f"{{{REL}}}Relationship", {"Id": rid, "Target": target, "Type": typ})
    return xml_bytes(root)


def load_script_notes():
    script_path = Path(__file__).resolve().parents[1] / "2026-12-04_Текст_виступу_до_презентації.md"
    notes = {}
    current = None
    body = []
    for line in script_path.read_text(encoding="utf-8").splitlines():
        match = re.match(r"^## Слайд (\d+) — ", line)
        if match:
            if current is not None:
                notes[current] = "\n".join(body).strip()
            current = int(match.group(1))
            body = []
        elif line.startswith("## "):
            if current is not None:
                notes[current] = "\n".join(body).strip()
            current = None
            body = []
        elif current is not None and not line.startswith("## "):
            if line.strip():
                body.append(line.strip())
    if current is not None:
        notes[current] = "\n".join(body).strip()
    if set(notes) != set(range(1, len(slides) + 1)):
        raise ValueError(f"Expected speaker script for {len(slides)} slides, got {sorted(notes)}")
    return notes


def update_notes_xml(xml, text, page_number):
    root = ET.fromstring(xml)
    for shape in root.iter(f"{{{P}}}sp"):
        ph = shape.find(f"{{{P}}}nvSpPr/{{{P}}}nvPr/{{{P}}}ph")
        if ph is None:
            continue
        tx = shape.find(f"{{{P}}}txBody")
        if tx is None:
            continue
        if ph.get("type") == "body":
            for child in list(tx):
                if child.tag == f"{{{A}}}p":
                    tx.remove(child)
            para = q(f"{{{A}}}p", tx)
            run = q(f"{{{A}}}r", para)
            q(f"{{{A}}}rPr", run, {"lang": "uk-UA", "sz": "1400"})
            q(f"{{{A}}}t", run).text = text
            q(f"{{{A}}}endParaRPr", para, {"lang": "uk-UA"})
        elif ph.get("type") == "sldNum":
            for t in shape.iter(f"{{{A}}}t"):
                t.text = str(page_number)
    return xml_bytes(root)


def build(out_path):
    files = {}
    types = ET.Element(f"{{{CT}}}Types")
    ET.SubElement(types, f"{{{CT}}}Default", {"Extension": "rels", "ContentType": "application/vnd.openxmlformats-package.relationships+xml"})
    ET.SubElement(types, f"{{{CT}}}Default", {"Extension": "xml", "ContentType": "application/xml"})
    overrides = {
        "/ppt/presentation.xml": "application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml",
        "/ppt/slideMasters/slideMaster1.xml": "application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml",
        "/ppt/slideLayouts/slideLayout1.xml": "application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml",
        "/ppt/theme/theme1.xml": "application/vnd.openxmlformats-officedocument.theme+xml",
        "/docProps/core.xml": "application/vnd.openxmlformats-package.core-properties+xml",
    }
    for i in range(1, len(slides) + 1):
        overrides[f"/ppt/slides/slide{i}.xml"] = "application/vnd.openxmlformats-officedocument.presentationml.slide+xml"
    for name, ctype in overrides.items():
        ET.SubElement(types, f"{{{CT}}}Override", {"PartName": name, "ContentType": ctype})
    files["[Content_Types].xml"] = xml_bytes(types)
    files["_rels/.rels"] = rels([("rId1", "ppt/presentation.xml", f"{R}/officeDocument"), ("rId2", "docProps/core.xml", "http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties")])

    pres = ET.Element(f"{{{P}}}presentation", {"{http://www.w3.org/XML/1998/namespace}lang": "uk-UA"})
    m = q(f"{{{P}}}sldMasterIdLst", pres)
    q(f"{{{P}}}sldMasterId", m, {f"{{{R}}}id": "rId1", "id": "2147483648"})
    lst = q(f"{{{P}}}sldIdLst", pres)
    for i in range(1, len(slides) + 1):
        q(f"{{{P}}}sldId", lst, {"id": str(255 + i), f"{{{R}}}id": f"rId{i+1}"})
    q(f"{{{P}}}sldSz", pres, {"cx": str(int(W)), "cy": str(int(H)), "type": "wide"})
    q(f"{{{P}}}notesSz", pres, {"cx": "6858000", "cy": "9144000"})
    default_text = q(f"{{{P}}}defaultTextStyle", pres)
    level = q(f"{{{A}}}lvl1pPr", default_text)
    q(f"{{{A}}}defRPr", level, {"sz": "1800"})
    files["ppt/presentation.xml"] = xml_bytes(pres)
    prels = [("rId1", "slideMasters/slideMaster1.xml", f"{R}/slideMaster")]
    prels += [(f"rId{i+1}", f"slides/slide{i}.xml", f"{R}/slide") for i in range(1, len(slides) + 1)]
    files["ppt/_rels/presentation.xml.rels"] = rels(prels)

    master = ET.Element(f"{{{P}}}sldMaster")
    cs = q(f"{{{P}}}cSld", master)
    tr = q(f"{{{P}}}spTree", cs)
    nv = q(f"{{{P}}}nvGrpSpPr", tr)
    q(f"{{{P}}}cNvPr", nv, {"id": "1", "name": ""}); q(f"{{{P}}}cNvGrpSpPr", nv); q(f"{{{P}}}nvPr", nv)
    gp = q(f"{{{P}}}grpSpPr", tr); xf = q(f"{{{A}}}xfrm", gp)
    q(f"{{{A}}}off", xf, {"x": "0", "y": "0"}); q(f"{{{A}}}ext", xf, {"cx": "0", "cy": "0"}); q(f"{{{A}}}chOff", xf, {"x": "0", "y": "0"}); q(f"{{{A}}}chExt", xf, {"cx": "0", "cy": "0"})
    clr = q(f"{{{P}}}clrMap", master, {"bg1": "lt1", "tx1": "dk1", "bg2": "lt2", "tx2": "dk2", "accent1": "accent1", "accent2": "accent2", "accent3": "accent3", "accent4": "accent4", "accent5": "accent5", "accent6": "accent6", "hlink": "hlink", "folHlink": "folHlink"})
    mlst = q(f"{{{P}}}sldLayoutIdLst", master)
    q(f"{{{P}}}sldLayoutId", mlst, {"id": "1", f"{{{R}}}id": "rId1"})
    txstyles = q(f"{{{P}}}txStyles", master)
    for nm in ("titleStyle", "bodyStyle", "otherStyle"):
        style = q(f"{{{P}}}{nm}", txstyles)
        lvl = q(f"{{{A}}}lvl1pPr", style)
        q(f"{{{A}}}defRPr", lvl, {"sz": "1800"})
    files["ppt/slideMasters/slideMaster1.xml"] = xml_bytes(master)
    files["ppt/slideMasters/_rels/slideMaster1.xml.rels"] = rels([("rId1", "../slideLayouts/slideLayout1.xml", f"{R}/slideLayout"), ("rId2", "../theme/theme1.xml", f"{R}/theme")])

    layout = ET.Element(f"{{{P}}}sldLayout", {"type": "blank", "preserve": "1"})
    lcs = q(f"{{{P}}}cSld", layout); ltree = q(f"{{{P}}}spTree", lcs)
    lnv = q(f"{{{P}}}nvGrpSpPr", ltree); q(f"{{{P}}}cNvPr", lnv, {"id": "1", "name": ""}); q(f"{{{P}}}cNvGrpSpPr", lnv); q(f"{{{P}}}nvPr", lnv)
    lgp = q(f"{{{P}}}grpSpPr", ltree); lxf = q(f"{{{A}}}xfrm", lgp)
    q(f"{{{A}}}off", lxf, {"x": "0", "y": "0"}); q(f"{{{A}}}ext", lxf, {"cx": "0", "cy": "0"}); q(f"{{{A}}}chOff", lxf, {"x": "0", "y": "0"}); q(f"{{{A}}}chExt", lxf, {"cx": "0", "cy": "0"})
    lco = q(f"{{{P}}}clrMapOvr", layout); q(f"{{{A}}}masterClrMapping", lco)
    files["ppt/slideLayouts/slideLayout1.xml"] = xml_bytes(layout)
    files["ppt/slideLayouts/_rels/slideLayout1.xml.rels"] = rels([("rId1", "../slideMasters/slideMaster1.xml", f"{R}/slideMaster")])

    theme = ET.Element(f"{{{A}}}theme", {"name": "Rose Pine Dark"})
    elems = q(f"{{{A}}}themeElements", theme)
    cs = q(f"{{{A}}}clrScheme", elems, {"name": "Rose Pine"})
    for n, val in (("dk1", BASE), ("lt1", TEXT), ("dk2", SURFACE), ("lt2", "F1F0F7"), ("accent1", GOLD), ("accent2", MUTED), ("accent3", RULE), ("accent4", PINK), ("accent5", "C4A7E7"), ("accent6", "9CCFD8"), ("hlink", "31748F"), ("folHlink", "907AA9")):
        x = q(f"{{{A}}}{n}", cs); q(f"{{{A}}}srgbClr", x, {"val": val})
    fs = q(f"{{{A}}}fontScheme", elems, {"name": "Rose Pine Fonts"})
    for nm in ("majorFont", "minorFont"):
        f = q(f"{{{A}}}{nm}", fs); q(f"{{{A}}}latin", f, {"typeface": FONT}); q(f"{{{A}}}ea", f, {"typeface": FONT}); q(f"{{{A}}}cs", f, {"typeface": FONT})
    fmt = q(f"{{{A}}}fmtScheme", elems, {"name": "Rose Pine"})
    fillstyles = q(f"{{{A}}}fillStyleLst", fmt)
    for _ in range(3):
        solid = q(f"{{{A}}}solidFill", fillstyles); q(f"{{{A}}}schemeClr", solid, {"val": "phClr"})
    lnstyles = q(f"{{{A}}}lnStyleLst", fmt)
    for width in (6350, 12700, 19050):
        ln = q(f"{{{A}}}ln", lnstyles, {"w": str(width), "cap": "flat", "cmpd": "sng", "algn": "ctr"})
        q(f"{{{A}}}solidFill", ln).append(ET.Element(f"{{{A}}}schemeClr", {"val": "phClr"}))
        q(f"{{{A}}}prstDash", ln, {"val": "solid"})
    effects = q(f"{{{A}}}effectStyleLst", fmt)
    for _ in range(3):
        effect = q(f"{{{A}}}effectStyle", effects); q(f"{{{A}}}effectLst", effect)
    bgstyles = q(f"{{{A}}}bgFillStyleLst", fmt)
    for _ in range(3):
        bgsolid = q(f"{{{A}}}solidFill", bgstyles); q(f"{{{A}}}schemeClr", bgsolid, {"val": "phClr"})
    files["ppt/theme/theme1.xml"] = xml_bytes(theme)

    for i, data in enumerate(slides, 1):
        files[f"ppt/slides/slide{i}.xml"] = make_slide(i, data)
        files[f"ppt/slides/_rels/slide{i}.xml.rels"] = rels([("rId1", "../slideLayouts/slideLayout1.xml", f"{R}/slideLayout")])
    core = ET.Element("{http://schemas.openxmlformats.org/package/2006/metadata/core-properties}coreProperties")
    ET.SubElement(core, "{http://purl.org/dc/elements/1.1/}title").text = "Шерінгова економіка як глобальний феномен"
    ET.SubElement(core, "{http://purl.org/dc/elements/1.1/}creator").text = "Єлизавета Євтухова"
    ET.SubElement(core, "{http://purl.org/dc/terms/}created", {"{http://www.w3.org/2001/XMLSchema-instance}type": "dcterms:W3CDTF"}).text = "2026-12-03T00:00:00Z"
    files["docProps/core.xml"] = xml_bytes(core)
    # Reuse a known-good editable package shell from the earlier local deck;
    # only replace slide XML and its layout links, keeping the complete OOXML
    # parts and relationships that office suites expect.
    template = Path(__file__).resolve().parents[2] / "DONE_2026-11-05_Міжнародна_економіка_завдання2" / "Завд2_Альтернативні_інвестиції.pptx"
    with ZipFile(template, "r") as source:
        parts = {name: source.read(name) for name in source.namelist() if not name.endswith("/")}
    notes = load_script_notes()
    content_types = ET.fromstring(parts["[Content_Types].xml"])
    for i in range(9, len(slides) + 1):
        ET.SubElement(content_types, f"{{{CT}}}Override", {"PartName": f"/ppt/slides/slide{i}.xml", "ContentType": "application/vnd.openxmlformats-officedocument.presentationml.slide+xml"})
        ET.SubElement(content_types, f"{{{CT}}}Override", {"PartName": f"/ppt/notesSlides/notesSlide{i}.xml", "ContentType": "application/vnd.openxmlformats-officedocument.presentationml.notesSlide+xml"})
    parts["[Content_Types].xml"] = xml_bytes(content_types)

    pres = ET.fromstring(parts["ppt/presentation.xml"])
    slide_list = pres.find(f"{{{P}}}sldIdLst")
    presentation_rels = ET.fromstring(parts["ppt/_rels/presentation.xml.rels"])
    existing_rel_ids = {rel.get("Id") for rel in presentation_rels}
    rel_index = max([int(re.search(r"\d+$", rid).group()) for rid in existing_rel_ids if re.search(r"\d+$", rid)] or [0]) + 1
    slide_id = max([int(node.get("id")) for node in slide_list] or [255]) + 1
    for i in range(1, len(slides) + 1):
        parts[f"ppt/slides/slide{i}.xml"] = files[f"ppt/slides/slide{i}.xml"]
        parts[f"ppt/slides/_rels/slide{i}.xml.rels"] = rels([
            ("rId1", "../slideLayouts/slideLayout1.xml", f"{R}/slideLayout"),
            ("rId2", f"../notesSlides/notesSlide{i}.xml", f"{R}/notesSlide"),
        ])
        note_template = parts.get(f"ppt/notesSlides/notesSlide{i}.xml", parts["ppt/notesSlides/notesSlide1.xml"])
        parts[f"ppt/notesSlides/notesSlide{i}.xml"] = update_notes_xml(note_template, notes[i], i)
        parts[f"ppt/notesSlides/_rels/notesSlide{i}.xml.rels"] = rels([
            ("rId1", "../notesMasters/notesMaster1.xml", f"{R}/notesMaster"),
            ("rId2", f"../slides/slide{i}.xml", f"{R}/slide"),
        ])
        if i > 8:
            rid = f"rId{rel_index}"
            rel_index += 1
            ET.SubElement(presentation_rels, f"{{{REL}}}Relationship", {"Id": rid, "Type": f"{R}/slide", "Target": f"slides/slide{i}.xml"})
            q(f"{{{P}}}sldId", slide_list, {"id": str(slide_id), f"{{{R}}}id": rid})
            slide_id += 1
    parts["ppt/_rels/presentation.xml.rels"] = xml_bytes(presentation_rels)
    size = pres.find(f"{{{P}}}sldSz")
    size.set("cx", str(int(W)))
    size.set("cy", str(int(H)))
    parts["ppt/presentation.xml"] = xml_bytes(pres)
    app = ET.fromstring(parts["docProps/app.xml"])
    for node in app.iter():
        if node.tag.endswith("}Slides"):
            node.text = str(len(slides))
    parts["docProps/app.xml"] = xml_bytes(app)
    core = ET.fromstring(parts["docProps/core.xml"])
    for node in core:
        if node.tag.endswith("}title"):
            node.text = "Шерінгова економіка як глобальний феномен"
        elif node.tag.endswith("}subject"):
            node.text = "Презентація до індивідуального дослідження з міжнародної економіки"
        elif node.tag.endswith("}creator"):
            node.text = "Єлизавета Євтухова"
    parts["docProps/core.xml"] = xml_bytes(core)
    with ZipFile(out_path, "w", ZIP_DEFLATED) as zf:
        for name, data in parts.items():
            zf.writestr(name, data)


if __name__ == "__main__":
    output = Path(__file__).resolve().parents[1] / "2026-12-03_Шерінгова_економіка_презентація.pptx"
    build(output)
    print(output)
