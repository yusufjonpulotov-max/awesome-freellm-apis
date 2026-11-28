#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Сохтани кори курсӣ дар шакли .docx аз файли манбаи оддӣ.

Формати манбаъ (хар сатр = як элемент):
    META|key|value            -- маълумот барои вараки унвон
    H1|матн                   -- сарлавҳаи банд (ғафс, марказ)
    H2|матн                   -- сарлавҳаи зербанд (ғафс, аз чап)
    P|матн                    -- параграфи оддӣ (justify, саршавии 1,25)
    LI|матн                   -- банди рӯйхат
    CAP|матн                  -- унвони ҷадвал (боло, аз чап)
    TB|ҳуҷҷа1||ҳуҷҷа2||...     -- сатри ҷадвал (сатри аввал = сарлавҳа)
    TR|...                    -- сатри оддии ҷадвал
    F|матн                    -- матни диаграмма (монанд ба ҷадвал, 1 сутун)
    FIGCAP|матн               -- унвони шакл (поён, марказ)
    PB|                       -- саҳифаи нав
"""

import math
import sys
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

CHARS_PER_PAGE = 1900.0
FONT = "Times New Roman"


# ---------------------------------------------------------------- ёридиҳандаҳо
def set_run(run, size=14, bold=False, italic=False):
    run.font.name = FONT
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(attr), FONT)


def add_par(doc, text="", size=14, bold=False, align="just", indent=1.25,
            space_before=0, space_after=0, line=1.5, italic=False, keep=False):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.line_spacing = line
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.first_line_indent = Cm(indent)
    pf.widow_control = True
    if keep:
        pf.keep_with_next = True
    pf.alignment = {
        "just": WD_ALIGN_PARAGRAPH.JUSTIFY,
        "left": WD_ALIGN_PARAGRAPH.LEFT,
        "center": WD_ALIGN_PARAGRAPH.CENTER,
        "right": WD_ALIGN_PARAGRAPH.RIGHT,
    }[align]
    if text:
        run = p.add_run(text)
        set_run(run, size=size, bold=bold, italic=italic)
    return p


def page_field(par):
    """Рақами саҳифа (PAGE) дар марказ."""
    run = par.add_run()
    set_run(run, size=12)
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = "PAGE"
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    txt = OxmlElement("w:t")
    txt.text = "3"
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    run._element.append(fld_begin)
    run._element.append(instr)
    run._element.append(fld_sep)
    run._element.append(txt)
    run._element.append(fld_end)


def setup_document():
    doc = Document()
    st = doc.styles["Normal"]
    st.font.name = FONT
    st.font.size = Pt(14)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    sec = doc.sections[0]
    sec.page_width = Cm(21)
    sec.page_height = Cm(29.7)
    sec.left_margin = Cm(3)
    sec.right_margin = Cm(1.5)
    sec.top_margin = Cm(2)
    sec.bottom_margin = Cm(2)
    sec.footer_distance = Cm(1)
    # вараки унвон бе рақам
    sec.different_first_page_header_footer = True
    footer_par = sec.footer.paragraphs[0]
    footer_par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer_par.paragraph_format.first_line_indent = Cm(0)
    page_field(footer_par)
    # футери саҳифаи аввал — холӣ
    sec.first_page_footer.paragraphs[0].text = ""
    return doc


def add_table(doc, rows, widths=None, size=12):
    ncols = len(rows[0])
    table = doc.add_table(rows=0, cols=ncols)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True
    for i, cells in enumerate(rows):
        row = table.add_row()
        for j, val in enumerate(cells):
            cell = row.cells[j]
            par = cell.paragraphs[0]
            for r in list(par.runs):
                r._element.getparent().remove(r._element)
            pf = par.paragraph_format
            pf.first_line_indent = Cm(0)
            pf.line_spacing = 1.0
            pf.space_before = Pt(1)
            pf.space_after = Pt(1)
            pf.alignment = (WD_ALIGN_PARAGRAPH.CENTER if i == 0 or j > 0
                            else WD_ALIGN_PARAGRAPH.LEFT)
            run = par.add_run(val)
            set_run(run, size=size, bold=(i == 0))
    if widths:
        total = sum(widths)
        avail = 16.5
        for row in table.rows:
            for j, w in enumerate(widths):
                row.cells[j].width = Cm(avail * w / total)
    return table


# ------------------------------------------------------------------ хондан
def parse(path):
    items, meta = [], {}
    for raw in Path(path).read_text(encoding="utf-8").splitlines():
        line = raw.rstrip()
        if not line.strip():
            continue
        tag, _, body = line.partition("|")
        tag = tag.strip().upper()
        if tag == "META":
            k, _, v = body.partition("|")
            meta[k.strip()] = v.strip()
            continue
        if tag in ("TB", "TR"):
            items.append((tag, [c.strip() for c in body.split("||")]))
        else:
            items.append((tag, body.strip()))
    return meta, items


LINES_PER_PAGE = 35.0
CHARS_PER_LINE = 76.0


def _wrap_lines(text, cpl):
    words = text.split()
    lines, cur = 1, 0
    for w in words:
        need = len(w) + (1 if cur else 0)
        if cur + need > cpl:
            lines += 1
            cur = len(w)
        else:
            cur += need
    return lines


def estimate_pages(items):
    """Модели саҳифабандӣ: 30 сатр дар саҳифа; ҳар H1 аз саҳифаи нав."""
    lines = 0.0
    pages = {}
    total_chars = 0
    for idx, (tag, body) in enumerate(items):
        if tag == "H1":
            # ҳар банд аз саҳифаи нав сар мешавад (ғайри аввалин)
            if lines > 0:
                lines = (math.floor(lines / LINES_PER_PAGE) + 1) * LINES_PER_PAGE
            pages[body] = int(lines / LINES_PER_PAGE) + 3
        elif tag == "H2":
            pages[body] = int(lines / LINES_PER_PAGE) + 3
        if tag == "H1":
            lines += 2.0
        elif tag == "H2":
            lines += 1.6
        elif tag == "P":
            lines += _wrap_lines(body, CHARS_PER_LINE)
            total_chars += len(body)
        elif tag == "LI":
            lines += _wrap_lines(body, CHARS_PER_LINE - 3)
        elif tag == "CAP":
            lines += 1.0
        elif tag in ("TB", "TR"):
            ncols = len(body)
            colw = 16.5 / ncols
            cpl = max(8, int(colw * 28.35 / 5.1))
            lines += max(1, _wrap_lines(cell_ := max(body, key=len), cpl)) * 0.82
        elif tag == "FIGCAP":
            lines += 0.8
        elif tag == "PB":
            lines = (math.floor(lines / LINES_PER_PAGE) + 1) * LINES_PER_PAGE
    return pages, total_chars, lines / LINES_PER_PAGE


# ------------------------------------------------------------------ қисмҳо
def build_cover(doc, meta):
    def line(text, size=14, bold=False, space_after=0, space_before=0):
        add_par(doc, text, size=size, bold=bold, align="center", indent=0,
                space_after=space_after, space_before=space_before, line=1.0)

    line("ВАЗОРАТИ МАОРИФ ВА ИЛМИ ҶУМҲУРИИ ТОҶИКИСТОН", 13, True)
    line("")
    for part in meta.get("muassisa", "").split(" / "):
        line(part, 13, True)
    line("")
    line(meta.get("fakultet", ""), 13, False)
    line(meta.get("kafedra", ""), 13, False)
    for _ in range(3):
        line("")
    line("КОРИ КУРСӢ", 16, True, space_before=12, space_after=6)
    line("аз фанни «" + meta.get("fan", "Ултрасадои ташхисӣ") + "»", 14)
    line("")
    line("Мавзӯъ:", 14)
    line(meta.get("mavzu", ""), 15, True, space_before=6, space_after=6)
    for _ in range(4):
        line("")
    for row in ("Иҷрокунанда:  " + meta.get("ijroku­nanda", "________"),
                meta.get("kurs", ""),
                "Устод:  " + meta.get("ustod", "________")):
        p = add_par(doc, row, size=14, align="right", indent=0, line=1.5)
        p.paragraph_format.right_indent = Cm(1.0)
    for _ in range(5):
        line("")
    line(meta.get("shahr", "Хуҷанд") + " — " + meta.get("sol", "2026"), 14, True)
    doc.add_page_break()


def build_toc(doc, items, pages):
    add_par(doc, "МУНДАРИҶА", size=14, bold=True, align="center",
            indent=0, space_after=12)
    entries = [("H1", "МУҚАДДИМА")]
    first = True
    for tag, body in items:
        if tag == "H1" and first:
            first = False
            continue
        if tag in ("H1", "H2"):
            entries.append((tag, body))
    for tag, title in entries:
        p = doc.add_paragraph()
        pf = p.paragraph_format
        pf.first_line_indent = Cm(0)
        pf.left_indent = Cm(0 if tag == "H1" else 0.75)
        pf.line_spacing = 1.5
        pf.space_after = Pt(0)
        tab_stops = pf.tab_stops
        tab_stops.add_tab_stop(Cm(16.4), WD_TAB_ALIGNMENT.RIGHT,
                               WD_TAB_LEADER.DOTS)
        run = p.add_run(title if tag == "H2" else title)
        set_run(run, size=14, bold=(tag == "H1"))
        num = pages.get(title, "")
        if title == "МУҚАДДИМА":
            num = pages.get("МУҚАДДИМА", 3)
        run2 = p.add_run("\t" + str(num))
        set_run(run2, size=14, bold=(tag == "H1"))
    doc.add_page_break()


def build(path_src, path_out):
    meta, items = parse(path_src)
    pages, chars, est = estimate_pages(items)
    doc = setup_document()
    build_cover(doc, meta)
    build_toc(doc, items, pages)

    # сатрҳои пайдарпаии ҷадвалро дар як ҷадвал ҷамъ мекунем
    merged = []
    for tag, body in items:
        if tag in ("TB", "TR") and merged and merged[-1][0] == "TBL":
            merged[-1][1].append(body)
        elif tag in ("TB", "TR"):
            merged.append(["TBL", [body]])
        else:
            merged.append([tag, body])
    items = merged

    first_h1 = True
    for tag, body in items:
        if tag == "H1":
            if not first_h1:
                doc.add_page_break()
            first_h1 = False
            add_par(doc, body.upper(), bold=True, align="center", indent=0,
                    space_before=0, space_after=12, keep=True)
        elif tag == "H2":
            add_par(doc, body, bold=True, align="left", indent=0,
                    space_before=12, space_after=6, keep=True)
        elif tag == "H3":
            add_par(doc, body, bold=True, italic=True, align="left", indent=1.25,
                    space_before=6, space_after=3, keep=True)
        elif tag == "P":
            add_par(doc, body, align="just")
        elif tag == "LI":
            p = add_par(doc, "– " + body, align="just", indent=1.25)
        elif tag == "CAP":
            add_par(doc, body, size=12, align="left", indent=0, line=1.0,
                    space_before=6, space_after=3, keep=True)
        elif tag == "TBL":
            add_table(doc, body)
            # фосилаи баъди ҷадвал
            add_par(doc, "", indent=0, line=1.0, space_after=0)
        elif tag == "FIGCAP":
            add_par(doc, body, size=12, align="center", indent=0, line=1.0,
                    space_before=3, space_after=9)
        elif tag == "PB":
            doc.add_page_break()
        elif tag == "REFS":
            pass

    doc.save(path_out)
    return chars, est, pages


if __name__ == "__main__":
    src, out = sys.argv[1], sys.argv[2]
    chars, est, pages = build(src, out)
    print(f"{out}: {chars} аломат, ҳаҷми матн ≈ {est:.1f} саҳифа")
    for k, v in pages.items():
        print("   ", v, k)
