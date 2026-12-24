"""Helper class for building the CIT6234 report with python-docx.

Monochrome academic style: Times New Roman body text (12 pt, 1.5 line spacing,
justified), black headings, white tables with bold black headers and thin black
borders, white code blocks with a thin black frame, black captions.
"""
import re
from pathlib import Path

from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[2]
FIGS = ROOT / "report" / "figures"
SEL = ROOT / "evidence" / "selected"

BLACK = RGBColor(0x00, 0x00, 0x00)
BODY_FONT = "Times New Roman"
MONO_FONT = "Consolas"
MARK_RE = re.compile(r"\s*\[\d+(?:\.\d+)?\s*marks?\]", re.IGNORECASE)


def strip_marks(text):
    """Remove the rubric mark labels such as [16 marks] from a heading."""
    return MARK_RE.sub("", str(text)).strip()


def _shade(pr, fill, before_tags):
    """Insert w:shd in the correct schema position inside a pPr, tcPr or tblPr."""
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    pr.insert_element_before(shd, *before_tags)


def _para_border(para, val="single"):
    pPr = para._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    for edge in ("top", "left", "bottom", "right"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), val)
        el.set(qn("w:sz"), "4")
        el.set(qn("w:space"), "4")
        el.set(qn("w:color"), "000000")
        bdr.append(el)
    pPr.insert_element_before(bdr, "w:shd", "w:tabs", "w:suppressAutoHyphens", "w:spacing",
                              "w:ind", "w:contextualSpacing", "w:jc", "w:rPr", "w:sectPr")


class ReportBuilder:
    def __init__(self, doc):
        self.doc = doc
        self.fig_no = 0
        self.tab_no = 0

    # ---------- headings ----------
    def h1(self, text):
        return self.doc.add_heading(strip_marks(text), level=1)

    def h2(self, text):
        return self.doc.add_heading(strip_marks(text), level=2)

    def h3(self, text):
        return self.doc.add_heading(strip_marks(text), level=3)

    # ---------- text ----------
    def p(self, text="", bold=False, italic=False, size=None, align=None, color=None):
        para = self.doc.add_paragraph()
        if align == "center":
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif align == "left":
            para.alignment = WD_ALIGN_PARAGRAPH.LEFT
        if text:
            r = para.add_run(text)
            r.bold = bold
            r.italic = italic
            if size:
                r.font.size = Pt(size)
            r.font.color.rgb = BLACK
        return para

    def rich(self, parts, align=None):
        """parts = list of (text, dict(bold=..,italic=..)) tuples."""
        para = self.doc.add_paragraph()
        if align == "center":
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for text, fmt in parts:
            r = para.add_run(text)
            r.bold = fmt.get("bold", False)
            r.italic = fmt.get("italic", False)
            r.font.color.rgb = BLACK
            if fmt.get("mono"):
                r.font.name = MONO_FONT
                r._element.rPr.rFonts.set(qn("w:eastAsia"), MONO_FONT)
        return para

    def bullets(self, items):
        for it in items:
            try:
                para = self.doc.add_paragraph(style="List Bullet")
            except KeyError:
                para = self.doc.add_paragraph()
                para.add_run("\u2022 ")
            if isinstance(it, tuple):
                r = para.add_run(it[0])
                r.bold = True
                r.font.color.rgb = BLACK
                r2 = para.add_run(it[1])
                r2.font.color.rgb = BLACK
            else:
                r = para.add_run(it)
                r.font.color.rgb = BLACK
            para.paragraph_format.space_after = Pt(3)

    def page_break(self):
        self.doc.add_page_break()

    # ---------- code ----------
    def code(self, text, size=8.0):
        text = text.strip("\n")
        para = self.doc.add_paragraph()
        pf = para.paragraph_format
        pf.space_after = Pt(8)
        pf.space_before = Pt(4)
        pf.line_spacing = 1.0
        pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf.keep_together = True
        _para_border(para, "single")
        lines = text.split("\n")
        for i, line in enumerate(lines):
            r = para.add_run(line)
            r.font.name = MONO_FONT
            r.font.size = Pt(size)
            r.font.color.rgb = BLACK
            r._element.rPr.rFonts.set(qn("w:eastAsia"), MONO_FONT)
            if i < len(lines) - 1:
                r.add_break()
        return para

    # ---------- tables ----------
    def table(self, headers, rows, widths=None, font=8.5, caption=None):
        t = self.doc.add_table(rows=1, cols=len(headers))
        try:
            t.style = "Table Grid"
        except KeyError:
            pass
        # explicit thin black borders on the table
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
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        hdr = t.rows[0].cells
        for i, h in enumerate(headers):
            hdr[i].text = ""
            tcPr = hdr[i]._tc.get_or_add_tcPr()
            _shade(tcPr, "FFFFFF", ("w:noWrap", "w:tcMar", "w:textDirection",
                                    "w:tcFitText", "w:vAlign", "w:hideMark"))
            para = hdr[i].paragraphs[0]
            para.paragraph_format.space_after = Pt(1)
            para.paragraph_format.space_before = Pt(1)
            para.paragraph_format.line_spacing = 1.0
            para.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = para.add_run(str(h))
            r.bold = True
            r.font.size = Pt(font)
            r.font.name = BODY_FONT
            r.font.color.rgb = BLACK
        # repeat header row on a new page
        trPr = t.rows[0]._tr.get_or_add_trPr()
        th = OxmlElement("w:tblHeader")
        trPr.append(th)
        for row in rows:
            cells = t.add_row().cells
            for i, val in enumerate(row):
                cells[i].text = ""
                tcPr = cells[i]._tc.get_or_add_tcPr()
                _shade(tcPr, "FFFFFF", ("w:noWrap", "w:tcMar", "w:textDirection",
                                        "w:tcFitText", "w:vAlign", "w:hideMark"))
                para = cells[i].paragraphs[0]
                para.paragraph_format.space_after = Pt(1)
                para.paragraph_format.space_before = Pt(1)
                para.paragraph_format.line_spacing = 1.0
                r = para.add_run("" if val is None else str(val))
                r.font.size = Pt(font)
                r.font.name = BODY_FONT
                r.font.color.rgb = BLACK
        if widths:
            for row in t.rows:
                for i, w in enumerate(widths):
                    row.cells[i].width = Inches(w)
        if caption:
            self.tab_no += 1
            cp = self.doc.add_paragraph()
            cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
            cp.paragraph_format.space_before = Pt(3)
            cp.paragraph_format.line_spacing = 1.0
            r = cp.add_run(f"Table {self.tab_no}: {caption}")
            r.italic = True
            r.font.size = Pt(9)
            r.font.color.rgb = BLACK
        else:
            self.p("", size=4)
        return t

    # ---------- figures and screenshots ----------
    def fig(self, path, caption, width=6.3):
        path = Path(path)
        self.fig_no += 1
        if path.exists():
            para = self.doc.add_paragraph()
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            para.paragraph_format.keep_with_next = True
            para.paragraph_format.line_spacing = 1.0
            para.paragraph_format.space_before = Pt(6)
            para.add_run().add_picture(str(path), width=Inches(width))
        else:
            self.placeholder(path.name)
        return self.caption(f"Figure {self.fig_no}: {caption}")

    def fig_landscape(self, path, caption, width=None, max_w=9.4, max_h=6.0):
        """Put a wide technical diagram on its own landscape page (readable in print)."""
        from PIL import Image
        path = Path(path)
        self.fig_no += 1
        if not path.exists():
            self.placeholder(path.name)
            return self.caption(f"Figure {self.fig_no}: {caption}")
        iw, ih = Image.open(path).size
        fit_w = min(max_w, max_h * iw / ih)
        # landscape section
        sec = self.doc.add_section(WD_SECTION.NEW_PAGE)
        sec.orientation = WD_ORIENT.LANDSCAPE
        sec.page_width, sec.page_height = Inches(11.69), Inches(8.27)
        sec.left_margin = sec.right_margin = Inches(0.8)
        sec.top_margin = sec.bottom_margin = Inches(0.8)
        para = self.doc.add_paragraph()
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        para.paragraph_format.line_spacing = 1.0
        para.paragraph_format.space_before = Pt(0)
        para.paragraph_format.space_after = Pt(4)
        para.add_run().add_picture(str(path), width=Inches(fit_w))
        self.caption(f"Figure {self.fig_no}: {caption}")
        # back to portrait for the following content
        sec2 = self.doc.add_section(WD_SECTION.NEW_PAGE)
        sec2.orientation = WD_ORIENT.PORTRAIT
        sec2.page_width, sec2.page_height = Inches(8.27), Inches(11.69)
        sec2.left_margin = sec2.right_margin = Inches(1.0)
        sec2.top_margin = sec2.bottom_margin = Inches(1.0)
        return None

    def caption(self, text):
        cp = self.doc.add_paragraph()
        cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cp.paragraph_format.line_spacing = 1.0
        cp.paragraph_format.space_after = Pt(10)
        r = cp.add_run(text)
        r.italic = True
        r.font.size = Pt(9)
        r.font.color.rgb = BLACK
        return cp

    def placeholder(self, fname):
        """Visible box for a screenshot that is still missing (black dashed frame)."""
        para = self.doc.add_paragraph()
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        para.paragraph_format.space_before = Pt(10)
        para.paragraph_format.space_after = Pt(4)
        _para_border(para, "dashed")
        pPr = para._p.get_or_add_pPr()
        _shade(pPr, "F2F2F2", ("w:tabs", "w:suppressAutoHyphens", "w:spacing", "w:ind",
                               "w:contextualSpacing", "w:jc", "w:rPr", "w:sectPr"))
        r = para.add_run(f"SCREENSHOT STILL NEEDED: {fname}")
        r.bold = True
        r.font.size = Pt(9.5)
        r.font.color.rgb = BLACK
        r2 = para.add_run("  (capture guide: docs/SCREENSHOT_CAPTURE_GUIDE.md)")
        r2.font.size = Pt(8.5)
        r2.font.color.rgb = BLACK

    def shot(self, fname, caption, width=6.2):
        """Insert a screenshot from evidence/selected/ or a clear pending box."""
        return self.fig(SEL / fname, caption, width=width)
