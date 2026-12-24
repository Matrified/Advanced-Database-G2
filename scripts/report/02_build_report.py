"""Build the final CIT6234 Assignment 1 report (group G2 TT1L).

- Keeps the cover page of the working copy and replaces everything from the
  'Start here' marker with the full report content.
- Backs up the working docx to report/working/backup/ before each rebuild.
- Inserts screenshots from evidence/selected/ when present, else a placeholder.
- Produces report/final/G2_TT1L_Assignment 1_final.docx
Run:  python scripts/report/02_build_report.py
"""
import shutil
import sys
from datetime import datetime
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
ROOT = HERE.parents[1]

from docbuild import ReportBuilder  # noqa: E402
import content_1  # noqa: E402
import content_2  # noqa: E402

WORK = ROOT / "report" / "working" / "G2_TT1L_Assignment 1_working.docx"
BACKUP_DIR = ROOT / "report" / "working" / "backup"
FINAL = ROOT / "report" / "final" / "G2_TT1L_Assignment 1_final.docx"

MEMBERS = [
    ("HADI ABDULLA", "242UC243PP"),
    ("LEE XIN WEI", "251UC2517T"),
    ("TEOH XING RU", "263UC243Z9"),
    ("TOH SHI JUN", "252UC254RW"),
]


def truncate_after_cover(doc):
    body = doc.element.body
    start = None
    for i, child in enumerate(body.iterchildren()):
        if child.tag == qn("w:p"):
            text = "".join(t.text or "" for t in child.iter(qn("w:t")))
            if "Start here" in text:
                start = i
                break
    if start is None:
        raise SystemExit("Marker 'Start here' not found. The working copy may already be rebuilt. "
                         "Restore the skeleton from backup first.")
    for child in list(body)[start:]:
        if child.tag == qn("w:sectPr"):
            continue
        body.remove(child)
    # Remove the hidden Table of Contents content control (w:sdt) that the template
    # carries on the cover page. Word fills it too, which would give two TOCs.
    for sdt in list(body.iterchildren(qn("w:sdt"))):
        text = "".join(t.text or "" for t in sdt.iter(qn("w:t"))).lower()
        if "table of contents" in text:
            body.remove(sdt)
    # Trim empty spacing paragraphs left at the end of the cover so that the cover
    # stays on page 1 (the Table of Contents has page-break-before).
    while True:
        kids = [c for c in body.iterchildren() if c.tag != qn("w:sectPr")]
        if not kids:
            break
        last = kids[-1]
        if last.tag != qn("w:p"):
            break
        text = "".join(t.text or "" for t in last.iter(qn("w:t"))).strip()
        has_obj = (last.find(".//" + qn("w:drawing")) is not None
                   or last.find(".//" + qn("w:pict")) is not None
                   or last.find(".//" + qn("w:br")) is not None)
        if text or has_obj:
            break
        body.remove(last)


def fill_member_table(doc):
    if not doc.tables:
        return
    t = doc.tables[0]
    for i, (name, sid) in enumerate(MEMBERS, start=1):
        if i < len(t.rows):
            t.rows[i].cells[0].text = name
            t.rows[i].cells[1].text = sid
    # monochrome cover table: white cells, black text, thin black borders
    for row_idx, row in enumerate(t.rows):
        for cell in row.cells:
            tcPr = cell._tc.get_or_add_tcPr()
            shd = OxmlElement("w:shd")
            shd.set(qn("w:val"), "clear")
            shd.set(qn("w:color"), "auto")
            shd.set(qn("w:fill"), "FFFFFF")
            tcPr.insert_element_before(shd, "w:noWrap", "w:tcMar", "w:textDirection",
                                       "w:tcFitText", "w:vAlign", "w:hideMark")
            for para in cell.paragraphs:
                for r in para.runs:
                    r.font.color.rgb = RGBColor(0, 0, 0)
                    r.font.name = "Times New Roman"
                    r.bold = row_idx == 0
    tblPr = t._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "4")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), "000000")
        borders.append(el)
    tblPr.insert_element_before(borders, "w:shd", "w:tblLayout", "w:tblCellMar",
                                "w:tblLook", "w:tblCaption", "w:tblDescription")


def fill_cover_title(doc):
    """Add the report title after the 'Title:' line of the cover page."""
    for para in doc.paragraphs[:60]:
        if para.text.strip() == "Title:":
            r = para.add_run(" JD.com E-Commerce Sales Data Warehouse on openGauss")
            r.bold = True
            break


def _black_style(doc, name, size, bold=None, font="Times New Roman"):
    """Force a style to black text (remove theme colour) and set its font."""
    st = doc.styles[name]
    st.font.name = font
    st.font.size = Pt(size)
    st.font.color.rgb = RGBColor(0, 0, 0)
    if bold is not None:
        st.font.bold = bold
    rPr = st.element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rFonts.set(qn(attr), font)
    for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        if rFonts.get(qn(attr)) is not None:
            del rFonts.attrib[qn(attr)]
    color = rPr.find(qn("w:color"))
    if color is not None:
        for attr in ("w:themeColor", "w:themeShade", "w:themeTint"):
            if color.get(qn(attr)) is not None:
                del color.attrib[qn(attr)]
    return st


def set_styles(doc):
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(12)
    normal.font.color.rgb = RGBColor(0, 0, 0)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    for name, size, before in (("Heading 1", 16, 18),
                               ("Heading 2", 14, 14),
                               ("Heading 3", 12, 10)):
        st = _black_style(doc, name, size, bold=True)
        st.paragraph_format.space_before = Pt(before)
        st.paragraph_format.space_after = Pt(6)
        st.paragraph_format.keep_with_next = True
        st.paragraph_format.line_spacing = 1.15
        st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
        if name == "Heading 1":
            # every Task, References and Appendices starts on a new page
            st.paragraph_format.page_break_before = True
    # Table of contents and hyperlink styles must stay black too
    for name in ("TOC Heading", "toc 1", "toc 2", "toc 3", "Hyperlink"):
        try:
            st = _black_style(doc, name, 16 if name == "TOC Heading" else 12,
                              bold=True if name == "TOC Heading" else None)
            if name == "TOC Heading":
                st.paragraph_format.space_after = Pt(10)
            if name.startswith("toc "):
                st.paragraph_format.line_spacing = 1.15
                st.font.bold = name == "toc 1"
            if name == "Hyperlink":
                st.font.underline = False
        except KeyError:
            pass


def add_field(paragraph, instr, placeholder="1"):
    run = paragraph.add_run()
    f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin")
    it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = instr
    f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "separate")
    t = OxmlElement("w:t"); t.text = placeholder
    f3 = OxmlElement("w:fldChar"); f3.set(qn("w:fldCharType"), "end")
    for el in (f1, it, f2, t, f3):
        run._r.append(el)


def setup_footer_and_fields(doc):
    sec = doc.sections[0]
    footer = sec.footer
    para = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
    for r in list(para.runs):
        r._element.getparent().remove(r._element)
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = para.add_run("CIT6234 Assignment 1  |  Group G2 TT1L  |  Page ")
    run.font.size = Pt(9)
    run.font.name = "Times New Roman"
    run.font.color.rgb = RGBColor(0, 0, 0)
    add_field(para, "PAGE")
    r2 = para.add_run(" of ")
    r2.font.size = Pt(9); r2.font.name = "Times New Roman"; r2.font.color.rgb = RGBColor(0, 0, 0)
    add_field(para, "NUMPAGES")
    # Do NOT set w:updateFields: Word 16 hangs on open when it is set in this template.
    # The TOC is refreshed by scripts/report/export_pdf.ps1 (Word COM: Fields.Update + TOC.Update).


def add_toc(doc):
    """Insert a real Word TOC field as separate field-char paragraphs (the form Word
    expects when the generated table of contents spans more than one paragraph)."""
    p1 = doc.add_paragraph(); r = p1.add_run()
    fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), "begin"); r._r.append(fc)
    p2 = doc.add_paragraph(); r = p2.add_run()
    it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve")
    it.text = r' TOC \o "1-3" \h \z \u '
    r._r.append(it)
    p3 = doc.add_paragraph(); r = p3.add_run()
    fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), "separate"); r._r.append(fc)
    doc.add_paragraph("Right-click here and choose 'Update Field' to build the table of contents.")
    p5 = doc.add_paragraph(); r = p5.add_run()
    fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), "end"); r._r.append(fc)


def main():
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    shutil.copy2(WORK, BACKUP_DIR / f"G2_TT1L_Assignment 1_working_{stamp}.docx")

    doc = Document(str(WORK))
    setup_footer_and_fields(doc)
    truncate_after_cover(doc)
    fill_member_table(doc)
    fill_cover_title(doc)
    set_styles(doc)

    # Table of contents on its own page; the title uses the TOC Heading style so that
    # it is not listed inside its own table of contents.
    try:
        toc_head = doc.add_paragraph("Table of Contents", style="TOC Heading")
    except KeyError:
        toc_head = doc.add_heading("Table of Contents", level=1)
    toc_head.paragraph_format.page_break_before = True
    toc_head.paragraph_format.line_spacing = 1.15
    for r in toc_head.runs:
        r.font.color.rgb = RGBColor(0, 0, 0)
        r.font.name = "Times New Roman"
    add_toc(doc)

    b = ReportBuilder(doc)
    content_1.task1(b)
    content_1.task2(b)
    content_1.task3(b)
    content_2.task4(b)
    content_2.task5(b)
    content_2.task6(b)
    content_2.task7(b)
    content_2.references(b)
    content_2.appendices(b)

    FINAL.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(FINAL))
    print("saved:", FINAL)
    print("figures:", b.fig_no, "tables:", b.tab_no)


if __name__ == "__main__":
    main()
