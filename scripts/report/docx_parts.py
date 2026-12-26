"""Building blocks for the Word report: headings, captions, tables, code and pictures."""
import re
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
FONT = "Times New Roman"
numbers = {}      # label -> "Figure 3", filled by the first pass
missing = []      # pictures and values that are not there yet


def element(tag, **attributes):
    e = OxmlElement(tag)
    for name, value in attributes.items():
        e.set(qn("w:" + name), str(value))
    return e


def shade(cell, colour):
    cell._tc.get_or_add_tcPr().append(element("w:shd", val="clear", color="auto", fill=colour))


class Report:
    def __init__(self):
        self.doc = Document()
        self.count = {"Figure": 0, "Table": 0}
        section = self.doc.sections[0]
        section.page_width, section.page_height = Cm(21), Cm(29.7)
        for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
            setattr(section, side, Cm(2.5))
        self.style("Normal", 11.5, after=7, line=1.15)
        self.style("Heading 1", 16, bold=True, before=0, after=10)
        self.style("Heading 2", 13, bold=True, before=16, after=6)
        self.style("Heading 3", 11.5, bold=True, before=10, after=4)
        self.style("Caption", 10, before=4, after=10)
        self.style("List Bullet", 11.5, after=3, line=1.15)
        self.style("List Number", 11.5, after=3, line=1.15)
        for level, indent in ((1, 0), (2, 0.6)):
            self.doc.styles.add_style(f"toc {level}", 1, True)
            self.style(f"toc {level}", 11, before=4 if level == 1 else 0, after=1)
            f = self.doc.styles[f"toc {level}"].paragraph_format
            f.left_indent = Cm(indent)
            f.tab_stops.add_tab_stop(Cm(16), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
        self.doc.styles["Caption"].font.italic = False
        self.doc.styles["Caption"].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER

    def style(self, name, size, bold=False, before=0, after=0, line=1.0):
        s = self.doc.styles[name]
        s.font.name, s.font.size, s.font.bold = FONT, Pt(size), bold
        s.font.color.rgb = RGBColor(0, 0, 0)
        fonts = s.element.get_or_add_rPr().get_or_add_rFonts()
        for theme in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
            fonts.attrib.pop(qn("w:" + theme), None)
        for kind in ("ascii", "hAnsi", "cs"):
            fonts.set(qn("w:" + kind), FONT)
        f = s.paragraph_format
        f.space_before, f.space_after = Pt(before), Pt(after)
        f.line_spacing_rule, f.line_spacing = WD_LINE_SPACING.MULTIPLE, line

    # ---- text -------------------------------------------------------------
    def write(self, p, text, size=None):
        """**bold**, `code`, {label} = number of a figure or table, [[x]] = still missing."""
        text = re.sub(r"\{([a-z0-9_]+)\}", lambda m: numbers.get(m[1], "Figure 0"), text)
        for part in re.split(r"(\*\*.+?\*\*|`.+?`|\[\[.+?\]\])", text):
            if not part:
                continue
            if part.startswith("**"):
                run = p.add_run(part[2:-2]); run.bold = True
            elif part.startswith("`"):
                run = p.add_run(part[1:-1]); self.mono(run, (size or 11.5) - 1.5)
                continue
            elif part.startswith("[["):
                run = p.add_run("[" + part[2:-2] + "]")
                run._r.get_or_add_rPr().append(element("w:highlight", val="yellow"))
                missing.append(part[2:-2])
            else:
                run = p.add_run(part)
            if size:
                run.font.size = Pt(size)
        return p

    def mono(self, run, size):
        run.font.name, run.font.size = "Consolas", Pt(size)
        run._r.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), "SimSun")

    def p(self, text, keep=False):
        p = self.write(self.doc.add_paragraph(), text)
        p.paragraph_format.keep_with_next = keep
        return p

    def bullets(self, items):
        for item in items:
            self.write(self.doc.add_paragraph(style="List Bullet"), item)

    def h1(self, text):
        self.doc.add_heading(text, 1).paragraph_format.page_break_before = True

    def h2(self, text):
        self.doc.add_heading(text, 2)

    def h3(self, text):
        self.doc.add_heading(text, 3)

    # ---- captions ---------------------------------------------------------
    def caption(self, kind, label, text, above=False):
        self.count[kind] += 1
        numbers[label] = f"{kind} {self.count[kind]}"
        p = self.doc.add_paragraph(style="Caption")
        p.add_run(kind + " ").bold = True
        run = p.add_run(); run.bold = True
        for piece in (element("w:fldChar", fldCharType="begin"), None, element("w:fldChar", fldCharType="separate"),
                      "n", element("w:fldChar", fldCharType="end")):
            if piece is None:
                piece = OxmlElement("w:instrText"); piece.text = f" SEQ {kind} \\* ARABIC "
            elif piece == "n":
                piece = OxmlElement("w:t"); piece.text = str(self.count[kind])
            run._r.append(piece)
        p.add_run(". ").bold = True
        self.write(p, text, 10)
        p.paragraph_format.keep_with_next = above

    # ---- tables -----------------------------------------------------------
    def table(self, label, caption, head, rows, widths, right=(), size=10):
        self.caption("Table", label, caption, above=True)
        t = self.grid([head] + rows, widths, right, size)
        for cell in t.rows[0].cells:
            shade(cell, "E7E7E7")
            for run in cell.paragraphs[0].runs:
                run.bold = True
        t.rows[0]._tr.get_or_add_trPr().append(element("w:tblHeader", val="true"))
        self.gap()

    def grid(self, rows, widths, right=(), size=10):
        t = self.doc.add_table(rows=len(rows), cols=len(widths), style="Table Grid")
        t.alignment, t.autofit = WD_TABLE_ALIGNMENT.CENTER, False
        for column, width in zip(t.columns, widths):
            column.width = Cm(width)
        margins = element("w:tblCellMar")
        for side, space in (("top", 40), ("left", 90), ("bottom", 40), ("right", 90)):
            margins.append(element("w:" + side, w=space, type="dxa"))
        t._tbl.tblPr.append(margins)
        for r, row in enumerate(rows):
            t.rows[r]._tr.get_or_add_trPr().append(element("w:cantSplit", val="true"))
            for c, text in enumerate(row):
                cell = t.cell(r, c); cell.width = Cm(widths[c])
                p = cell.paragraphs[0]
                p.paragraph_format.space_after, p.paragraph_format.line_spacing = Pt(0), 1.0
                p.paragraph_format.keep_with_next = r < len(rows) - 1 and len(rows) < 14
                if c in right:
                    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                self.write(p, str(text), size)
        return t

    def gap(self):
        p = self.doc.add_paragraph()
        p.paragraph_format.space_after, p.paragraph_format.line_spacing = Pt(0), 0.7

    # ---- code -------------------------------------------------------------
    def code(self, text, size=8.5, width=442, keep=False):
        """Code as real text in a light box, so it can be copied and may run over a page."""
        lines = text.strip("\n").split("\n")
        size = min(size, int(2 * width / (0.55 * max(len(x) for x in lines))) / 2)   # no line may wrap
        for n, line in enumerate(lines):
            p = self.doc.add_paragraph()
            f = p.paragraph_format
            f.space_after, f.line_spacing = Pt(8 if n == len(lines) - 1 else 0), 1.0
            f.left_indent, f.right_indent = Cm(0.2), Cm(0.2)
            f.keep_with_next = len(lines) <= 45 and (keep or n < len(lines) - 1)
            borders = element("w:pBdr")
            for side in ("top", "left", "bottom", "right"):
                borders.append(element("w:" + side, val="single", sz=4, space=4, color="BFBFBF"))
            f._element.get_or_add_pPr().append(borders)
            p._p.get_or_add_pPr().append(element("w:shd", val="clear", color="auto", fill="F7F7F7"))
            self.order(p._p.pPr)
            self.mono(p.add_run(line or " "), size)

    @staticmethod
    def order(ppr):
        """Word wants the paragraph settings in a fixed order."""
        rank = ["pStyle", "keepNext", "keepLines", "pageBreakBefore", "widowControl", "numPr", "pBdr", "shd",
                "tabs", "spacing", "ind", "jc", "outlineLvl", "rPr"]
        for child in sorted(ppr, key=lambda e: rank.index(e.tag.split("}")[1])):
            ppr.append(child)

    def sql(self, path, start=None, end=None, size=8.5):
        """Code from a tested script: all of it, or from the line with `start` up to the line with `end`."""
        lines = (ROOT / path).read_text(encoding="utf-8").rstrip().split("\n")
        if start:
            lines = lines[next(i for i, x in enumerate(lines) if start in x):]
        if end:
            lines = lines[:next(i for i, x in enumerate(lines) if end in x)]
        self.code("\n".join(lines), size)

    # ---- pictures ---------------------------------------------------------
    def picture(self, path, label, caption, width=16.0, height=20.5):
        file = ROOT / path
        if file.exists():
            w, h = Image.open(file).size
            width = min(width, height * w / h)
            p = self.doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next, p.paragraph_format.space_after = True, Pt(2)
            p.add_run().add_picture(str(file), width=Cm(width))
            p._p.xpath(".//wp:docPr")[0].set("descr", re.sub(r"[*`]", "", caption))
        else:
            missing.append(path)
            t = self.doc.add_table(rows=1, cols=1, style="Table Grid")
            t.alignment = WD_TABLE_ALIGNMENT.CENTER
            cell = t.cell(0, 0); shade(cell, "FFF2A8")
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = p.paragraph_format.space_after = Pt(22)
            p.paragraph_format.keep_with_next = True
            p.add_run(f"TO ADD: {path}").bold = True
        self.caption("Figure", label, caption)

    def output(self, picture, log, label, caption, code_width=442, **size):
        """The screenshot if it exists, otherwise the saved text output of the same query."""
        if (ROOT / picture).exists():
            return self.picture(picture, label, caption, **size)
        missing.append(picture + " (text output used instead)")
        lines = (ROOT / log).read_text(encoding="utf-8").rstrip().split("\n")
        self.code("\n".join(x.rstrip() for x in lines if not x.startswith("-- ")), width=code_width, keep=True)
        self.caption("Figure", label, caption + " (text output of gsql)")

    def turn(self, landscape):
        s = self.doc.add_section(WD_SECTION.NEW_PAGE)
        s.orientation = WD_ORIENT.LANDSCAPE if landscape else WD_ORIENT.PORTRAIT
        s.page_width, s.page_height = (Cm(29.7), Cm(21)) if landscape else (Cm(21), Cm(29.7))
        side = Cm(1.8 if landscape else 2.5)
        s.left_margin = s.right_margin = s.bottom_margin = side
        s.top_margin = Cm(2.1 if landscape else 2.5)

    # ---- fields -----------------------------------------------------------
    @staticmethod
    def field(p, code, shown=""):
        for piece in ("begin", code, "separate", None, "end"):
            run = p.add_run()
            if piece == code:
                e = OxmlElement("w:instrText"); e.text = f" {code} "; e.set(qn("xml:space"), "preserve")
                run._r.append(e)
            elif piece is None:
                run.text = shown
            else:
                run._r.append(element("w:fldChar", fldCharType=piece))
