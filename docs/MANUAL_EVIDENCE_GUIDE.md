# Manual Evidence Guide - CIT6234 Assignment 1 (G2 TT1L)

This guide covers the evidence that **must be made by hand by the group**: the hand-drawn
brainstorming ERD (S02), the handwritten grain worksheet (S05) and the signed contribution
statement (S31). The project cannot fabricate these. Do them with your group and record the
real date of the session.

Files referred to here:

| File | Purpose |
|---|---|
| `docs/worksheets/S03_brainstorm_sketch_plan.pdf` | A4 landscape layout guide for the hand-drawn ERD (print it) |
| `docs/worksheets/S04_grain_worksheet_blank.pdf` | A4 portrait worksheet to fill in by hand (print it) |
| `docs/worksheets/S04_grain_worksheet_answers.pdf` | Typed reference answers (read, do not submit) |
| `docs/worksheets/` | All printable sheets; regenerate with `python scripts/docs/make_worksheets.py` |

---

## 1. S02 - Hand-drawn initial brainstorming ERD (Task 1.3)

**What the assignment wants:** a photo of the group's early hand-drawn ERD or whiteboard sketch,
made before the final diagram. The final diagram in the report is clean and computer-made; this
photo shows the group's thinking stage.

**Honesty rule:** draw this with your group now and write the real date on the paper. Do not
backdate it. If it summarises notes from an earlier discussion, write "redrawn from notes of
<date>" and the real redraw date.

**What you need:** the printed sketch plan, one blank A4 sheet (landscape), a pen, and the group.

### What to draw (in this order)

1. **USER** - top left. Write `PK user_id`, `gender`, `age_range`. Note: comes from `user_info`.
2. **BASKET** (write "BASKET (was: ORDER)") - top middle. Write `PK user_id (FK)`,
   `PK basket_datetime`. Note under the box: "source has no order_id -> basket = user + timestamp".
3. **CATEGORY** - top right. Write `PK cid3`, `cid3_name`, `cid2 / cid2_name`, `cid1 / cid1_name`.
4. **BASKET_LINE** - centre, between BASKET and ITEM. Write `PK,FK user_id`, `PK,FK basket_datetime`,
   `PK,FK item_id`, `quantity`. Label it "associative entity: resolves BASKET - ITEM M:N".
5. **ITEM** - right, next to BASKET_LINE. Write `PK item_id`, `FK cid3`, `brand_code`,
   `price (listed)`, `item_name`, `seg_name`. Note: "brand is an attribute, not a table".
6. **USER_BEHAVIOUR** (click log) - bottom left, drawn with a dashed box. Write `user_id`,
   `item_id`, `click_datetime`, and the note "52.9 million rows, too big for now, defer to a second fact".

### Lines and cardinality

Draw straight lines between the boxes and write the cardinality at each end:

| From | To | Label | End symbols to draw |
|---|---|---|---|
| USER | BASKET | places | `1` at USER, `N` at BASKET |
| BASKET | BASKET_LINE | contains | `1` at BASKET, `N` at BASKET_LINE |
| ITEM | BASKET_LINE | is ordered in | `1` at ITEM, `N` at BASKET_LINE |
| CATEGORY | ITEM | classifies | `1` at CATEGORY, `N` at ITEM |

Mark primary keys with a star or underline, and foreign keys with `(FK)`.

### Labels to write on the paper

- Title: "Initial ERD brainstorm - G2 TT1L - <real date>"
- "M:N basket-item -> associative entity"
- "No order id in data -> basket = user + timestamp"
- "Brand stays as an attribute of ITEM"
- "Click log USER_BEHAVIOUR: too big, defer"

### Photograph and save

- Photograph the sheet from directly above in good light; the whole sheet must be inside the frame.
- Check the photo on the PC: every box and note readable, real date visible.
- Save the **original photo** in `evidence/raw/` and a copy as
  `evidence/selected/S02_task1_initial_brainstorm.png` (PNG; convert JPG to PNG in Paint if needed).
- Rebuild the report to replace the placeholder.

---

## 2. S05 - Handwritten grain worksheet (Task 2.2)

**What the assignment wants:** a handwritten worksheet that states the fact grain and answers the
official rubric questions.

1. Print `docs/worksheets/S04_grain_worksheet_blank.pdf` (A4 portrait, one copy per group).
2. Read `docs/worksheets/S04_grain_worksheet_answers.pdf` for the correct content.
3. Write these answers **in your own words by hand** on the printed worksheet:

| Field | What to write (suggested) |
|---|---|
| Fact table grain | One row of `fact_order_line` = one item bought by one user in one basket. A basket is one user at one timestamp, because the source data has no order ID. |
| What is lost at a higher level | At one row per basket or per day you lose the item and category detail: which item was bought, its quantity, unit price and price band. Category revenue rankings and item-level sales cannot be answered. |
| Estimated row count | 1,458,161 rows (about 1.46 million) after cleaning; raw `user_order` 1,458,498, minus 337 duplicate rows. |
| Non-additive fact | `unit_price` (listed price in CNY). A price cannot be summed over rows; only an average or weighted average makes sense. `quantity` and `gross_amount` are additive. |

4. Fill in the group name `G2 TT1L`, your name and the **real date**.
5. Photograph the complete sheet from above. Save the original in `evidence/raw/` and a copy as
   `evidence/selected/S05_task2_grain_worksheet.png`.

---

## 3. S31 - Signed contribution statement (Appendix A)

1. Print the report page that contains **Appendix A: Signed Contribution Statement** (Table 21).
   It already lists the four names, IDs and main contributions.
2. Every member signs with their **own signature** and writes the **real date** by hand in the
   Signature and Date columns. Do not sign for someone else.
3. Photograph or scan the signed page (straight, all four rows readable).
4. Save the original in `evidence/raw/` and a copy as
   `evidence/selected/S31_appendix_a_signed_statement.jpg`.
5. Also write the same contributions into `CONTRIBUTIONS.md` and confirm them; if a contribution
   is different from the table, tell the report owner before signing so the table can be corrected.

---

## 4. Other group-owned evidence (not a single screenshot)

| Item | What is needed | Where it goes |
|---|---|---|
| Meeting evidence (Appendix B) | Real photos/screenshots of the group working or discussing (with permission). Add the real date. | `docs/MEETING_LOG.md` and the report Appendix B |
| Reflections (Section 7.2) | Each member reads their draft in `docs/REFLECTIONS_GUIDE.md`, corrects any fact, confirms it is their own experience. | Report Section 7.2 (edit `scripts/report/content_2.py` or the docx) |
| Git contributions | Each member commits their own work from their own GitHub account (see `docs/GIT_EVIDENCE_GUIDE.md`). | GitHub repository + Appendix C |
| Hand-drawn / handwritten files | Do not edit the content after writing; keep the paper until submission in case the lecturer asks. | Physical copy |

---

## 5. Printable files - one command

```bash
python scripts/docs/make_worksheets.py
```

This writes:

- `docs/worksheets/S03_brainstorm_sketch_plan.pdf`
- `docs/worksheets/S04_grain_worksheet_blank.pdf`
- `docs/worksheets/S04_grain_worksheet_answers.pdf`

---

## 6. After the photos are saved

```bash
python -W ignore scripts/report/02_build_report.py
# then export the PDF with the three commands in docs/FINAL_SUBMISSION_CHECKLIST.md step 5
```

Check in the PDF that the placeholder boxes for S02, S05 and S31 are replaced by your photos and
that each photo is readable.
