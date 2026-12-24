"""Printable worksheets for the manual evidence (CIT6234 Assignment 1, G2 TT1L).

Creates (A4, ready to print):
  docs/worksheets/S03_brainstorm_sketch_plan.pdf      A4 landscape layout guide for the hand-drawn ERD
  docs/worksheets/S04_grain_worksheet_blank.pdf       A4 portrait worksheet to fill in by hand
  docs/worksheets/S04_grain_worksheet_answers.pdf     typed reference answers (not to be submitted)
Run: python scripts/docs/make_worksheets.py
"""
from pathlib import Path

import fitz

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "docs" / "worksheets"
OUT.mkdir(parents=True, exist_ok=True)

INK = (0, 0, 0)
GREY = (0.45, 0.45, 0.45)


def text(page, rect, s, size=10, bold=False, color=INK, align=0):
    page.insert_textbox(fitz.Rect(*rect), s, fontsize=size,
                        fontname="hebo" if bold else "helv", color=color, align=align)


def box(page, x, y, w, h, title, lines, dashed=True):
    r = fitz.Rect(x, y, x + w, y + h)
    page.draw_rect(r, color=INK, width=1.1, dashes="[4 3] 0" if dashed else None)
    page.draw_line((x, y + 22), (x + w, y + 22), color=INK, width=0.8)
    text(page, (x + 4, y + 3, x + w - 4, y + 20), title, size=10, bold=True)
    if lines:
        text(page, (x + 5, y + 26, x + w - 5, y + h - 4), lines, size=8.5)


def arrow(page, p1, p2, label):
    page.draw_line(p1, p2, color=INK, width=1.2)
    mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
    text(page, (mx - 45, my - 16, mx + 45, my - 1), label, size=8, align=1)


def make_brainstorm_plan():
    doc = fitz.open()
    page = doc.new_page(width=842, height=595)  # A4 landscape
    text(page, (30, 20, 812, 44),
         "S03 - Initial brainstorming ERD: drawing plan (A4 landscape)", size=15, bold=True)
    text(page, (30, 46, 812, 70),
         "Re-draw this layout by hand on a blank A4 sheet (landscape) with your group, then photograph it. "
         "Write the real date of the session on the paper. Do not backdate.", size=9.5, color=GREY)

    box(page, 40, 90, 200, 120, "USER", "PK user_id\n gender\n age_range\n(from user_info file)", dashed=False)
    box(page, 320, 90, 210, 120, "BASKET  (initial name: ORDER)",
        "PK user_id  (FK)\nPK basket_datetime\none user + one timestamp\n(source has no order_id)", dashed=False)
    box(page, 610, 90, 195, 120, "CATEGORY",
        "PK cid3\n cid3_name\n cid2 / cid2_name\n cid1 / cid1_name", dashed=False)
    box(page, 320, 300, 210, 140, "BASKET_LINE  (associative entity)",
        "PK,FK user_id\nPK,FK basket_datetime\nPK,FK item_id\n quantity\nresolves BASKET - ITEM M:N", dashed=False)
    box(page, 610, 300, 195, 140, "ITEM",
        "PK item_id\n FK cid3\n brand_code\n price (listed)\n item_name\n seg_name", dashed=False)
    box(page, 40, 300, 200, 140, "USER_BEHAVIOUR  (click log)",
        "user_id, item_id,\nclick_datetime\nNOTE: 52.9 million rows\ndefer to a second fact\n(browsing)", dashed=False)

    arrow(page, (240, 145), (320, 145), "1 : N  places")
    arrow(page, (425, 210), (425, 300), "1 : N  contains")
    arrow(page, (610, 370), (530, 370), "1 : N  is ordered in")
    arrow(page, (610, 150), (707, 300), "1 : N  classifies")

    text(page, (40, 462, 802, 520),
         "How to draw it:\n"
         "1. Draw the five solid boxes first: USER (top left), BASKET (top middle), CATEGORY (top right), "
         "BASKET_LINE (middle), ITEM (right).\n"
         "2. Add the dashed USER_BEHAVIOUR box as a 'maybe later' idea (the click file is not in warehouse).\n"
         "3. Join with straight lines: USER - BASKET, BASKET - BASKET_LINE, ITEM - BASKET_LINE, CATEGORY - ITEM. "
         "Write 1 and N at the ends. Underline or mark the PK in each box.\n"
         "4. Add a short note near BASKET: 'no order id in data -> basket = user + timestamp'. "
         "Near ITEM: 'brand is an attribute, not a table'. Near USER_BEHAVIOUR: 'too big, defer'.",
         size=9.5)
    text(page, (40, 530, 802, 580),
         "Resulting file: evidence/raw/S03_task1_initial_brainstorm.png (copy to evidence/selected/ after checking). "
         "The photograph must be genuine: your paper, your handwriting, real date.", size=8.5, color=GREY)
    doc.save(str(OUT / "S03_brainstorm_sketch_plan.pdf"))
    print("wrote", OUT / "S03_brainstorm_sketch_plan.pdf")


def line(page, x1, y, x2):
    page.draw_line((x1, y), (x2, y), color=INK, width=0.7)


def make_grain_worksheet(answers=False):
    doc = fitz.open()
    page = doc.new_page(width=595, height=842)
    text(page, (50, 40, 545, 66),
         "Task 2.2 - Fact Table Grain Worksheet", size=16, bold=True)
    if answers:
        text(page, (50, 70, 545, 90),
             "TYPED REFERENCE ANSWERS (do not submit this sheet; copy the ideas in your own words)",
             size=9, color=GREY)
    text(page, (50, 92, 545, 110), "Group: G2 TT1L    Name: ______________________    Date: ____________",
         size=10)

    fields = [
        ("1. Fact table grain (complete this sentence in your own words):",
         "One row of fact_order_line = one item bought by one user in one basket.",
         "Suggested sentence: One row of fact_order_line = one item bought by one user in one basket "
         "(one cleaned row of the JD.com user_order file). A basket is one user at one timestamp because "
         "the source has no order ID."),
        ("2. What would be lost at a higher aggregation level (for example one row per basket or per day)?",
         "The single item, its category and its price; per-item quantity.",
         "At one row per basket or per day you lose the item and category detail (which item was bought, "
         "its quantity, unit price and price band). You could no longer rank categories or items per month. "
         "Counts such as distinct users and per-item sales would be wrong."),
        ("3. Estimated row count at the chosen grain:",
         "1,458,161 rows (1.46 million).",
         "1,458,161 rows after cleaning (raw user_order 1,458,498; 337 duplicate rows rejected). "
         "Source: logs/etl_verify.out."),
        ("4. Example of a non-additive fact in this fact table:",
         "unit_price (listed price in CNY) - do not sum prices.",
         "unit_price: a price cannot be added over rows (averaging or weighted average only). "
         "gross_amount = quantity x unit_price is additive; quantity is additive."),
    ]
    y = 135
    for title, short, full in fields:
        text(page, (50, y, 545, y + 34), title, size=10.5, bold=True)
        y += 34
        if answers:
            text(page, (55, y, 540, y + 78), full, size=10)
            y += 84
        else:
            for _ in range(5):
                line(page, 55, y + 12, 540)
                y += 26
            y += 12
    if not answers:
        text(page, (50, 790, 545, 815),
             "Write by hand on this printed sheet, then photograph it (all four answers readable).",
             size=8.5, color=GREY)
    name = "S04_grain_worksheet_answers.pdf" if answers else "S04_grain_worksheet_blank.pdf"
    doc.save(str(OUT / name))
    print("wrote", OUT / name)


if __name__ == "__main__":
    make_brainstorm_plan()
    make_grain_worksheet(False)
    make_grain_worksheet(True)
