"""Generate editable draw.io diagrams for CIT6234 Assignment 1 (G2 TT1L).

Writes native .drawio (mxGraph XML) files into diagrams/source/:
  01_3nf_erd.drawio          3NF operational ERD (crow's foot, from sql/oltp/01_oltp_ddl.sql)
  02_star_schema.drawio      warehouse star schema (from sql/dimensions + sql/fact_tables)
  03_etl_workflow.drawio     ETL stages that exist in scripts/cleaning + sql/etl
  04_rag_architecture.drawio Task 6 retrieval / RAG pipeline

The PNG, SVG and PDF exports are made from the .drawio files with draw.io desktop:
  draw.io.exe --export --format png --scale 2 --output out.png in.drawio
(see scripts/report/03b_export_diagrams.sh).
Style: white background, black text, thin black borders, Arial, no colour fills.
"""
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "diagrams" / "source"
SRC.mkdir(parents=True, exist_ok=True)

FONT = "Arial"
MONO = "Courier New"
HEAD_H = 28
ROW_H = 25

BASE_ENTITY = ("shape=table;startSize=28;container=1;collapsible=0;fixedRows=1;rowLines=1;"
               "fontStyle=1;align=center;verticalAlign=middle;strokeColor=#000000;"
               "fillColor=#FFFFFF;fontColor=#000000;fontFamily=Arial;fontSize=13;"
               "strokeWidth=1.5;rounded=0;")
BASE_ROW = ("shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;"
            "strokeColor=#000000;top=0;left=0;bottom=0;right=0;dropTarget=0;collapsible=0;"
            "points=[[0,0.5],[1,0.5]];portConstraint=eastwest;")
BASE_ROW_TEXT = ("shape=partialRectangle;connectable=0;fillColor=#FFFFFF;top=0;left=0;"
                 "bottom=0;right=0;align=left;verticalAlign=middle;spacingLeft=6;"
                 "overflow=hidden;fontFamily=Courier New;fontSize=12;fontColor=#000000;"
                 "strokeColor=#000000;")
BASE_EDGE = ("edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=18;html=1;"
             "strokeColor=#000000;strokeWidth=1.2;fontFamily=Arial;fontSize=10;"
             "fontColor=#000000;labelBackgroundColor=#FFFFFF;")
BOX = ("rounded=0;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#000000;"
       "strokeWidth=1.2;fontColor=#000000;fontFamily=Arial;verticalAlign=middle;"
       "align=center;spacing=6;")


class Doc:
    def __init__(self, did, name, w, h):
        self.did, self.name, self.w, self.h = did, name, w, h
        self.cells = []
        self.n = 0

    def _id(self, prefix):
        self.n += 1
        return f"{prefix}{self.n}"

    def entity(self, eid, title, x, y, w, cols):
        """cols = list of (key_label, name, datatype). key_label in {'PK','FK','PK,FK',''}."""
        h = HEAD_H + ROW_H * len(cols)
        self.cells.append(
            f'<mxCell id="{eid}" value="{escape(title)}" style="{BASE_ENTITY}" vertex="1" parent="1">'
            f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
        for i, (key, name, dtype) in enumerate(cols):
            rid = f"{eid}_r{i}"
            text = f"{key:<5} {name}" if key else f"      {name}"
            if dtype:
                text = f"{text:<27} {dtype}"
            self.cells.append(
                f'<mxCell id="{rid}" value="" style="{BASE_ROW}" vertex="1" parent="{eid}">'
                f'<mxGeometry y="{HEAD_H + i * ROW_H}" width="{w}" height="{ROW_H}" as="geometry"/></mxCell>')
            self.cells.append(
                f'<mxCell id="{rid}_t" value="{escape(text)}" style="{BASE_ROW_TEXT}" vertex="1" parent="{rid}">'
                f'<mxGeometry x="0" y="0" width="{w}" height="{ROW_H}" as="geometry"/></mxCell>')
        return h

    def edge(self, eid, src, tgt, style_extra, label="", points=None):
        geom = '<mxGeometry relative="1" as="geometry">'
        if points:
            pts = "".join(f'<mxPoint x="{px}" y="{py}"/>' for px, py in points)
            geom += f'<Array as="points">{pts}</Array>'
        geom += '</mxGeometry>'
        self.cells.append(
            f'<mxCell id="{eid}" value="{escape(label)}" style="{BASE_EDGE}{style_extra}" edge="1" '
            f'parent="1" source="{src}" target="{tgt}">{geom}</mxCell>')

    def box(self, bid, x, y, w, h, html, bold_first=False, size=10, extra=""):
        style = BOX + f"fontSize={size};" + extra
        val = html
        self.cells.append(
            f'<mxCell id="{bid}" value="{escape(val)}" style="{style}" vertex="1" parent="1">'
            f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')

    def note(self, nid, x, y, w, h, text, size=10, italic=True):
        style = ("rounded=0;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=none;"
                 "align=left;verticalAlign=top;spacing=2;"
                 f"fontFamily=Arial;fontSize={size};fontColor=#000000;"
                 + ("fontStyle=2;" if italic else ""))
        value = escape(text.replace(chr(10), "<br>"))
        self.cells.append(
            f'<mxCell id="{nid}" value="{value}" style="{style}" vertex="1" parent="1">'
            f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')

    def aedge(self, eid, src, tgt, label="", extra="", points=None, dashed=False):
        style = ("edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=18;html=1;"
                 "strokeColor=#000000;strokeWidth=1.2;endArrow=block;endFill=1;endSize=5;"
                 "fontFamily=Arial;fontSize=10;fontColor=#000000;labelBackgroundColor=#FFFFFF;"
                 + ("dashed=1;" if dashed else "") + extra)
        geom = '<mxGeometry relative="1" as="geometry">'
        if points:
            pts = "".join(f'<mxPoint x="{px}" y="{py}"/>' for px, py in points)
            geom += f'<Array as="points">{pts}</Array>'
        geom += '</mxGeometry>'
        self.cells.append(
            f'<mxCell id="{eid}" value="{escape(label)}" style="{style}" edge="1" parent="1" '
            f'source="{src}" target="{tgt}">{geom}</mxCell>')

    def save(self, filename):
        xml = (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<mxfile host="app.diagrams.net" agent="drawio-desktop" version="24.0.0" type="device">\n'
            f'  <diagram id="{self.did}" name="{escape(self.name)}">\n'
            f'    <mxGraphModel dx="1200" dy="800" grid="1" gridSize="10" guides="1" tooltips="1" '
            f'connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="{self.w}" '
            f'pageHeight="{self.h}" background="#FFFFFF" math="0" shadow="0">\n'
            '      <root>\n        <mxCell id="0"/>\n        <mxCell id="1" parent="0"/>\n        '
            + "\n        ".join(self.cells) +
            '\n      </root>\n    </mxGraphModel>\n  </diagram>\n</mxfile>\n'
        )
        (SRC / filename).write_text(xml, encoding="utf-8")
        print("wrote", SRC / filename)


# ---------------------------------------------------------------- 3NF ERD
def erd_3nf():
    d = Doc("erd3nf", "3NF ERD", 1169, 826)
    cat = [("PK", "cid3", "INT"),
           ("", "cid3_name", "VARCHAR(100)"),
           ("", "cid2", "INT"),
           ("", "cid2_name", "VARCHAR(100)"),
           ("", "cid1", "INT"),
           ("", "cid1_name", "VARCHAR(100)")]
    item = [("PK", "item_id", "BIGINT"),
            ("FK", "cid3", "INT"),
            ("", "brand_code", "VARCHAR(20)"),
            ("", "price", "NUMERIC(10,2)"),
            ("", "item_name", "TEXT"),
            ("", "seg_name", "TEXT")]
    user = [("PK", "user_id", "INT"),
            ("", "gender", "SMALLINT"),
            ("", "age_range", "VARCHAR(10)")]
    basket = [("PK,FK", "user_id", "INT"),
              ("PK", "basket_datetime", "TIMESTAMP")]
    line = [("PK,FK", "user_id", "INT"),
            ("PK,FK", "basket_datetime", "TIMESTAMP"),
            ("PK,FK", "item_id", "BIGINT"),
            ("", "quantity", "INT  CHECK > 0")]

    d.entity("e_cat", "oltp_category", 30, 40, 275, cat)
    d.entity("e_item", "oltp_item", 420, 40, 275, item)
    d.entity("e_user", "oltp_user", 30, 430, 275, user)
    d.entity("e_basket", "oltp_basket", 420, 442, 275, basket)
    d.entity("e_line", "oltp_basket_line", 790, 292, 320, line)

    # category 1..N item
    d.edge("e_rel_cat_item", "e_cat", "e_item",
           "exitX=1;exitY=0.5;exitDx=0;exitDy=0;entryX=0;entryY=0.5;entryDx=0;entryDy=0;"
           "startArrow=ERmandOne;endArrow=ERzeroToMany;startFill=0;endFill=0;startSize=8;endSize=8;",
           "classifies")
    # user 1..N basket
    d.edge("e_rel_user_basket", "e_user", "e_basket",
           "exitX=1;exitY=0.5;exitDx=0;exitDy=0;entryX=0;entryY=0.5;entryDx=0;entryDy=0;"
           "startArrow=ERmandOne;endArrow=ERzeroToMany;startFill=0;endFill=0;startSize=8;endSize=8;",
           "places")
    # basket 1..N line
    d.edge("e_rel_basket_line", "e_basket", "e_line",
           "exitX=1;exitY=0.5;exitDx=0;exitDy=0;entryX=0;entryY=0.5;entryDx=0;entryDy=0;"
           "startArrow=ERmandOne;endArrow=ERoneToMany;startFill=0;endFill=0;startSize=8;endSize=8;",
           "contains")
    # item 1..N line
    d.edge("e_rel_item_line", "e_item", "e_line",
           "exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0.3;entryY=0;entryDx=0;entryDy=0;"
           "startArrow=ERmandOne;endArrow=ERzeroToMany;startFill=0;endFill=0;startSize=8;endSize=8;",
           "is ordered in")

    d.note("n_legend", 30, 636, 760, 120,
           "Crow's foot notation:  ||  exactly one (mandatory)   |<  one or many   o<  zero or many\n"
           "PK = primary key, FK = foreign key, PK,FK = column that is part of the primary key and a foreign key.\n"
           "M:N between oltp_basket and oltp_item is resolved by the associative entity oltp_basket_line:\n"
           "one basket has one or many basket lines; one item appears in zero or many basket lines.\n"
           "Source: sql/oltp/01_oltp_ddl.sql (row-store operational model).", size=10)
    d.save("01_3nf_erd.drawio")


# ---------------------------------------------------------------- star schema
def star_schema():
    d = Doc("star", "Star schema", 1169, 900)
    f_date = [("PK", "date_key", "INT"),
              ("", "full_date", "DATE"),
              ("", "day_of_week", "SMALLINT"),
              ("", "month_number", "SMALLINT"),
              ("", "quarter", "SMALLINT"),
              ("", "year", "SMALLINT"),
              ("", "is_weekend", "BOOLEAN"),
              ("", "is_holiday", "BOOLEAN"),
              ("", "holiday_name", "VARCHAR(60)")]
    f_time = [("PK", "time_key", "SMALLINT"),
              ("", "hour_24", "SMALLINT"),
              ("", "hour_label", "VARCHAR(5)"),
              ("", "period_of_day", "VARCHAR(12)"),
              ("", "is_evening_peak", "BOOLEAN")]
    f_user = [("PK", "user_key", "INT  (surrogate)"),
              ("", "user_id", "INT  (natural key)"),
              ("", "gender_desc", "VARCHAR(20)"),
              ("", "age_range", "VARCHAR(10)"),
              ("", "age_band", "VARCHAR(20)")]
    f_item = [("PK", "item_key", "INT  (surrogate)"),
              ("", "item_id", "BIGINT  (natural key)"),
              ("", "item_name", "TEXT"),
              ("", "brand_code", "VARCHAR(20)"),
              ("", "listed_price", "NUMERIC(10,2)"),
              ("", "price_band", "VARCHAR(10)"),
              ("FK", "category_key", "INT"),
              ("", "cid3", "INT")]
    f_cat = [("PK", "category_key", "INT  (surrogate)"),
             ("", "cid1, cid1_name", "INT, VARCHAR(100)"),
             ("", "cid2, cid2_name", "INT, VARCHAR(100)"),
             ("", "cid3, cid3_name", "INT, VARCHAR(100)")]
    fact = [("PK,FK", "date_key", "INT"),
            ("PK,FK", "time_key", "SMALLINT"),
            ("PK,FK", "user_key", "INT"),
            ("PK,FK", "item_key", "INT  (0 = Unknown)"),
            ("", "quantity", "INT"),
            ("", "unit_price", "NUMERIC(10,2)"),
            ("", "gross_amount", "NUMERIC(14,2)"),
            ("", "year_month", "INT  (partition key)")]

    d.entity("d_date", "dim_date", 40, 40, 270, f_date)
    d.entity("d_time", "dim_time", 840, 40, 290, f_time)
    d.entity("d_user", "dim_user", 40, 560, 270, f_user)
    d.entity("d_item", "dim_item", 810, 470, 320, f_item)
    d.entity("d_fact", "fact_order_line  (column-store)", 380, 280, 350, fact)
    d.entity("d_cat", "dim_category", 400, 560, 320, f_cat)

    def rel(eid, src, tgt, extra, label):
        d.edge(eid, src, tgt, extra +
               "startArrow=ERmandOne;endArrow=ERzeroToMany;startFill=0;endFill=0;startSize=8;endSize=8;",
               label)

    rel("r_date", "d_date", "d_fact",
        "exitX=1;exitY=0.72;exitDx=0;exitDy=0;entryX=0;entryY=0.18;entryDx=0;entryDy=0;", "date_key")
    rel("r_time", "d_time", "d_fact",
        "exitX=0;exitY=0.5;exitDx=0;exitDy=0;entryX=1;entryY=0.18;entryDx=0;entryDy=0;", "time_key")
    rel("r_user", "d_user", "d_fact",
        "exitX=1;exitY=0.35;exitDx=0;exitDy=0;entryX=0;entryY=0.82;entryDx=0;entryDy=0;", "user_key")
    rel("r_item", "d_item", "d_fact",
        "exitX=0;exitY=0.35;exitDx=0;exitDy=0;entryX=1;entryY=0.82;entryDx=0;entryDy=0;", "item_key")
    # snowflake dim_item -> dim_category (not a direct fact relationship)
    d.edge("r_cat", "d_cat", "d_item",
           "exitX=1;exitY=0.5;exitDx=0;exitDy=0;entryX=0.35;entryY=1;entryDx=0;entryDy=0;"
           "startArrow=ERmandOne;endArrow=ERzeroToMany;startFill=0;endFill=0;startSize=8;endSize=8;",
           "category_key")

    d.note("n_grain", 40, 300, 300, 150,
           "Grain of fact_order_line:\nOne row = one item bought by one user in one basket "
           "(one cleaned JD user_order row).\n\nMeasures: quantity (additive), gross_amount (additive, "
           "NULL if price unknown), unit_price (non-additive).", size=10, italic=False)
    d.note("n_note", 40, 640, 330, 185,
           "Surrogate keys (user_key, item_key, category_key) replace the large natural keys. "
           "dim_item.category_key links to dim_category (one snowflaked dimension).\n"
           "fact_order_line has no enforced PK in the DDL; the four FK columns "
           "(date_key, time_key, user_key, item_key) form the grain key.\n"
           "Source: sql/dimensions/01_dimensions_ddl.sql, sql/fact_tables/01_fact_ddl.sql.",
           size=9)
    d.save("02_star_schema.drawio")


# ---------------------------------------------------------------- ETL workflow
def etl_workflow():
    d = Doc("etl", "ETL workflow", 1169, 826)
    d.note("etl_title", 30, 14, 900, 24,
           "ETL workflow implemented in this project (raw JD.com files to the verified warehouse)",
           size=12, italic=False)
    boxes = {
        "s1": (30, 60, 240, 150,
               "<b>1. Source files</b><br>data/raw/JD_IJCAI 19/<br>user_order: 1,458,498 rows<br>"
               "user_info: 100,000 rows<br>item_info: 6,882,866 lines<br>(read-only originals)"),
        "s2": (310, 60, 240, 150,
               "<b>2. Extraction and cleaning</b><br>scripts/cleaning/01_clean_jd.py<br>"
               "parse rows, check fields<br>fix truncated timestamps (12,005)<br>reject bad rows (435)"),
        "s3": (590, 60, 240, 150,
               "<b>3. Staging tables</b><br>stg_user, stg_order, stg_item<br>"
               "sql/etl/00_load_staging.sql<br>row-store landing tables<br>etl_reject_log, etl_fix_log"),
        "s4": (870, 60, 240, 150,
               "<b>4. Transformation</b><br>natural keys and dates<br>derived columns: order_date, "
               "order_hour, year_month<br>price_band, age_band<br>Unknown item key 0"),
        "s5": (870, 330, 240, 150,
               "<b>5. Dimension loading</b><br>dim_date (366 rows, 31 holidays)<br>dim_time (24)<br>"
               "dim_user (100,000)<br>dim_category (3,299)<br>dim_item (537,599)"),
        "s6": (590, 330, 240, 150,
               "<b>6. Fact loading</b><br>sql/etl/02_load_dimensions_fact.sql<br>"
               "fact_order_line: 1,458,161 rows<br>column-store table<br>gross_amount = quantity x listed price"),
        "s7": (310, 330, 240, 150,
               "<b>7. Verification</b><br>sql/etl/03_verify.sql<br>row-count reconciliation<br>"
               "orphan checks = 0<br>date range 2018-02-18 to 2019-02-18<br>total 329,628,822.65 CNY"),
        "logs": (30, 330, 240, 150,
                 "<b>Logs and rejected data</b><br>data/rejected/reject_log.csv (435)<br>"
                 "data/rejected/fix_log.csv<br>data/metadata/clean_summary.json<br>"
                 "logs/etl_verify.out"),
    }
    for bid, (x, y, w, h, html) in boxes.items():
        d.box(bid, x, y, w, h, html, size=11)

    d.aedge("f12", "s1", "s2", "raw files", "exitX=1;exitY=0.5;exitDx=0;exitDy=0;entryX=0;entryY=0.5;entryDx=0;entryDy=0;")
    d.aedge("f23", "s2", "s3", "clean CSV", "exitX=1;exitY=0.5;exitDx=0;exitDy=0;entryX=0;entryY=0.5;entryDx=0;entryDy=0;")
    d.aedge("f34", "s3", "s4", "staged rows", "exitX=1;exitY=0.5;exitDx=0;exitDy=0;entryX=0;entryY=0.5;entryDx=0;entryDy=0;")
    d.aedge("f45", "s4", "s5", "", "exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0.5;entryY=0;entryDx=0;entryDy=0;")
    d.aedge("f56", "s5", "s6", "keys", "exitX=0;exitY=0.5;exitDx=0;exitDy=0;entryX=1;entryY=0.5;entryDx=0;entryDy=0;")
    d.aedge("f67", "s6", "s7", "loaded fact", "exitX=0;exitY=0.5;exitDx=0;exitDy=0;entryX=1;entryY=0.5;entryDx=0;entryDy=0;")
    d.aedge("flog", "s2", "logs", "rejected / fixed rows", "exitX=0.35;exitY=1;exitDx=0;exitDy=0;entryX=0.5;entryY=0;entryDx=0;entryDy=0;")
    d.aedge("flog2", "s7", "logs", "", "exitX=0;exitY=0.5;exitDx=0;exitDy=0;entryX=1;entryY=0.5;entryDx=0;entryDy=0;", dashed=True)

    d.note("etl_note", 310, 560, 800, 150,
           "Stages 1-2: Python cleaning scripts (scripts/cleaning/01_clean_jd.py, 02_build_dim_date.py).\n"
           "Stages 3-7: openGauss scripts run with scripts/etl/gsql_run.sh (sql/staging, sql/elt).\n"
           "The OLTP 3NF tables (oltp_user, oltp_category, oltp_item, oltp_basket, oltp_basket_line) are "
           "loaded from the same staging tables by sql/etl/01_load_oltp.sql; they are the operational "
           "source model and are kept separate from the warehouse tables shown here.\n"
           "No steps are shown that are not in the repository.", size=10.5)
    d.save("03_etl_workflow.drawio")


# ---------------------------------------------------------------- RAG architecture
def rag_architecture():
    d = Doc("rag", "RAG architecture", 1169, 826)
    d.note("rag_title", 20, 10, 1100, 22,
           "Task 6 RAG architecture: Natural Questions corpus, openGauss vector and BM25 search, Ollama LLM",
           size=12, italic=False)

    # corpus lane
    lane = [
        ("c1", 20, "Natural Questions corpus<br>645 Wikipedia articles<br>(nq_docs.jsonl)"),
        ("c2", 213, "Chunking<br>~1,000 chars, 150 overlap<br>17,628 chunks"),
        ("c3", 406, "Embedding<br>Ollama all-minilm<br>384 dimensions"),
        ("c4", 599, "rag_documents table<br>17,628 rows, VECTOR(384)<br>+ HNSW (L2) + BM25"),
    ]
    for bid, x, html in lane:
        d.box(bid, x, 44, 178, 96, html, size=10.5)
    d.aedge("cl1", "c1", "c2", "", "exitX=1;exitY=0.5;exitDx=0;exitDy=0;entryX=0;entryY=0.5;entryDx=0;entryDy=0;")
    d.aedge("cl2", "c2", "c3", "", "exitX=1;exitY=0.5;exitDx=0;exitDy=0;entryX=0;entryY=0.5;entryDx=0;entryDy=0;")
    d.aedge("cl3", "c3", "c4", "", "exitX=1;exitY=0.5;exitDx=0;exitDy=0;entryX=0;entryY=0.5;entryDx=0;entryDy=0;")
    d.note("corpus_note", 800, 52, 340, 90,
           "Corpus preparation: scripts/rag/01_fetch_nq_corpus.py (fetch), "
           "scripts/rag/02_build_vector_table.py (chunk, embed, load, index). "
           "SQL: sql/vector_rag/01_rag_ddl.sql, 02_rag_indexes.sql.", size=9)

    # query pipeline row (left to right)
    y = 300
    boxes = [
        ("q1", 20, 128, "User question"),
        ("q2", 166, 128, "Query embedding<br>all-minilm<br>(384-d)"),
        ("q3", 312, 150, "openGauss vector search<br>HNSW index, L2 distance<br>top-k = 5"),
        ("q4", 480, 150, "Retrieved passages<br>5 chunks with title<br>and content"),
        ("q5", 648, 150, "Prompt construction<br>instruction + context<br>+ question"),
        ("q6", 816, 150, "LLM<br>Ollama deepseek-r1:1.5b<br>(local)"),
        ("q7", 984, 150, "Generated answer"),
    ]
    for bid, x, w, html in boxes:
        d.box(bid, x, y, w, 96, html, size=10.5)
    for a, b in zip(["q1", "q2", "q3", "q4", "q5", "q6"], ["q2", "q3", "q4", "q5", "q6", "q7"]):
        d.aedge(f"qa_{a}_{b}", a, b, "",
                "exitX=1;exitY=0.5;exitDx=0;exitDy=0;entryX=0;entryY=0.5;entryDx=0;entryDy=0;")

    # table -> vector search (orthogonal route between the lanes)
    d.aedge("c4_q3", "c4", "q3", "HNSW index lookup",
            "exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0.5;entryY=0;entryDx=0;entryDy=0;",
            points=[(688, 232), (387, 232)])

    # BM25 comparison branch (Task 6.4 only)
    d.box("b1", 166, 480, 300, 86,
          "<b>BM25 retrieval path</b><br>idx_rag_bm25 on content<br>operator &lt;&amp;&gt; with indexscan hint",
          size=10)
    d.box("b2", 520, 480, 300, 86,
          "<b>Task 6.4 evaluation only</b><br>compare Recall@5, MRR, NDCG@10<br>vector vs BM25 (same 100 questions)",
          size=10)
    d.aedge("q1_b1", "q1", "b1", "question text",
            "exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0.25;entryY=0;entryDx=0;entryDy=0;")
    d.aedge("b1_b2", "b1", "b2", "top-10 chunks",
            "exitX=1;exitY=0.5;exitDx=0;exitDy=0;entryX=0;entryY=0.5;entryDx=0;entryDy=0;")

    # without-retrieval baseline
    d.box("w1", 876, 480, 270, 86,
          "<b>Without-retrieval baseline</b><br>same question, same LLM,<br>no context (Task 6.3 comparison)",
          size=10)
    d.aedge("q1_w1", "q1", "w1", "question only",
            "exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0.2;entryY=0;entryDx=0;entryDy=0;", dashed=True)

    d.note("rag_note", 20, 630, 1120, 120,
           "Only the vector path (HNSW, vector_l2_ops) feeds the RAG prompt in the 6.3 demo. "
           "The BM25 path is implemented for the 6.4 comparison and does not feed the prompt.\n"
           "L2 distance order equals cosine order here because all-minilm vectors have unit length; "
           "the openGauss 7.0.0-RC3 build crashes on vector_cosine_ops HNSW indexes, so vector_l2_ops is used.\n"
           "Scripts: scripts/rag/02_build_vector_table.py, 03_evaluate.py, 04_rag_demo.py. "
           "In the SQL demo the vector search orders by the <-> (L2) distance operator and returns top-3 chunks.",
           size=9)
    d.save("04_rag_architecture.drawio")


if __name__ == "__main__":
    erd_3nf()
    star_schema()
    etl_workflow()
    rag_architecture()
