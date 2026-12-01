
# -*- coding: utf-8 -*-
import os, math
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from lxml import etree

BASE = r"D:\01_HJ_Work\00_Person\04_Project\08_Rtings-Calculate\docs\PPT"
OUT = os.path.join(BASE, "欧亚TV产品现状与趋势-2025.pptx")

BLUE   = "005BBB"
BLUE_M = "3D7FD1"
BLUE_L = "8FB8E0"
PALE   = "EAF2FB"
NAVY   = "0B2E59"
DARK   = "1F1F1F"
TEXT   = "404040"
GRAY   = "7F7F7F"
GRAY2  = "A6A6A6"
BORDER = "BFBFBF"
LINE_L = "D9D9D9"
LIGHT  = "F2F2F2"
WHITE  = "FFFFFF"

FONT = "Microsoft YaHei"

AMAP = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}
VANCH = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}


def _font(run, name=FONT, size=None, bold=None, color=None, italic=None, spc=None):
    f = run.font
    if size is not None:
        f.size = Pt(size)
    if bold is not None:
        f.bold = bold
    if italic is not None:
        f.italic = italic
    if color is not None:
        f.color.rgb = RGBColor.from_string(color)
    f.name = name
    rPr = run._r.get_or_add_rPr()
    for tag in ("a:ea", "a:cs"):
        el = rPr.find(qn(tag))
        if el is None:
            el = etree.SubElement(rPr, qn(tag))
        el.set("typeface", name)
    if spc is not None:
        rPr.set("spc", str(int(spc * 100)))


def _frame(shape, anchor="t", pad=(0, 0, 0, 0), wrap=True):
    tf = shape.text_frame
    tf.word_wrap = wrap
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.margin_left = Inches(pad[0]); tf.margin_top = Inches(pad[1])
    tf.margin_right = Inches(pad[2]); tf.margin_bottom = Inches(pad[3])
    tf.vertical_anchor = VANCH[anchor]
    return tf


def box(slide, x, y, w, h, fill=None, line=None, lw=0.75, shape=MSO_SHAPE.RECTANGLE, dash=None):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    s.shadow.inherit = False
    if fill:
        s.fill.solid(); s.fill.fore_color.rgb = RGBColor.from_string(fill)
    else:
        s.fill.background()
    if line:
        s.line.color.rgb = RGBColor.from_string(line); s.line.width = Pt(lw)
        if dash:
            s.line.dash_style = dash
    else:
        s.line.fill.background()
    _frame(s, "m")
    return s


def T(slide, x, y, w, h, text, size=11, bold=False, color=TEXT, align="l",
      anchor="t", line=1.12, font=FONT, italic=False, spc=None, pad=(0, 0, 0, 0)):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = _frame(tb, anchor, pad)
    p = tf.paragraphs[0]
    p.alignment = AMAP[align]
    p.line_spacing = line
    p.space_before = Pt(0); p.space_after = Pt(0)
    r = p.add_run(); r.text = text
    _font(r, font, size, bold, color, italic, spc)
    return tb


def R(slide, x, y, w, h, paras, size=11, color=TEXT, align="l", anchor="t",
      line=1.25, gap=0, font=FONT):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = _frame(tb, anchor)
    first = True
    for para in paras:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = AMAP[align]
        p.line_spacing = line
        p.space_before = Pt(0); p.space_after = Pt(gap)
        for txt, opt in para:
            r = p.add_run(); r.text = txt
            _font(r, opt.get("font", font), opt.get("size", size), opt.get("bold", False),
                  opt.get("color", color), opt.get("italic", False), opt.get("spc"))
    return tb


def bar(slide, x, y, w, text, h=0.32, size=11.5, fill=BLUE, color=WHITE):
    s = box(slide, x, y, w, h, fill=fill)
    tf = _frame(s, "m", pad=(0.12, 0, 0.08, 0))
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.LEFT
    r = p.add_run(); r.text = text
    _font(r, FONT, size, True, color)
    return s


def panel(slide, x, y, w, h, fill=WHITE, line=LINE_L, lw=0.75):
    return box(slide, x, y, w, h, fill=fill, line=line, lw=lw)


def hline(slide, x, y, w, color=LINE_L, lw=0.75):
    s = slide.shapes.add_connector(1, Inches(x), Inches(y), Inches(x + w), Inches(y))
    s.line.color.rgb = RGBColor.from_string(color); s.line.width = Pt(lw)
    return s


def vline(slide, x, y, h, color=LINE_L):
    return box(slide, x, y, 0.012, h, fill=color)


def pic(slide, path, x, y, w=None, h=None):
    iw, ih = Image.open(path).size
    ar = ih / iw
    if w is not None and h is None: h = w * ar
    elif h is not None and w is None: w = h / ar
    return slide.shapes.add_picture(path, Inches(x), Inches(y), Inches(w), Inches(h))


PAGE = {"n": 0}


def chrome(slide, wordmark=True):
    if wordmark:
        T(slide, 10.60, 0.28, 2.30, 0.40, "BOE", size=22, bold=True,
          color=DARK, align="r", anchor="m", spc=1.5)
        PAGE["n"] += 1
        n = PAGE["n"]
        T(slide, 11.90, 7.10, 0.98, 0.24, "%02d" % n, size=7.5, color=GRAY2, align="r", anchor="m")
    T(slide, 0.45, 7.10, 7.0, 0.24, "内部资料 · 注意保密", size=7.5, color=GRAY2, anchor="m")


def title(slide, num, text):
    tb = slide.shapes.add_textbox(Inches(0.45), Inches(0.24), Inches(9.4), Inches(0.64))
    tf = _frame(tb, "m")
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.LEFT
    r1 = p.add_run(); r1.text = num + "  "
    _font(r1, "Times New Roman", 26, True, BLUE)
    r2 = p.add_run(); r2.text = text
    _font(r2, FONT, 24, True, DARK)
    hline(slide, 0.45, 0.97, 12.43, LINE_L, 0.9)


def new(prs):
    return prs.slides.add_slide(prs.slide_layouts[6])

# ---------- v2 helpers: alignment-safe primitives ----------

def est_lines(text, w_in, size):
    """Estimate wrapped line count for mixed CJK/Latin text."""
    avail = w_in * 72.0
    total = 0.0
    for ch in text:
        total += size * (1.0 if ord(ch) > 127 else 0.52)
    return max(1, int(math.ceil(total / avail)))


def chip(slide, x, y, w, text, h=0.30, size=7.8, fill=PALE, color=NAVY, bold=True, line=None):
    box(slide, x, y, w, h, fill=fill, line=line, lw=0.5)
    T(slide, x, y, w, h, text, size=size, bold=bold, color=color, align="c", anchor="m")


def chips_row(slide, x, y, w, items, h=0.30, gap=0.10, size=7.8, fill=PALE, color=NAVY):
    n = len(items)
    cw = (w - gap * (n - 1)) / n
    for i, t in enumerate(items):
        chip(slide, x + i * (cw + gap), y, cw, t, h=h, size=size, fill=fill, color=color)


def hbar(slide, x, y, w, label, value, vmax=100.0, lbl_size=9.4, val_size=13.0,
         bar_h=0.10, color=BLUE, track="ECECEC", lbl_w=None, val_txt=None):
    """Label on the left, value right-aligned to the bar's right edge, bar underneath."""
    lw = lbl_w if lbl_w is not None else w * 0.62
    T(slide, x, y, lw, 0.24, label, size=lbl_size, bold=True, color=DARK, anchor="m")
    T(slide, x + w - 1.20, y, 1.20, 0.24, val_txt or ("%.1f%%" % value), size=val_size,
      bold=True, color=color, align="r", anchor="m")
    box(slide, x, y + 0.27, w, bar_h, fill=track, line=None)
    box(slide, x, y + 0.27, max(0.03, w * value / vmax), bar_h, fill=color, line=None)


def trapezoid(slide, cx, y, h, w_top, w_bot, fill, line=None):
    ff = slide.shapes.build_freeform(cx - w_bot / 2.0, y + h, scale=Inches(1))
    ff.add_line_segments([(cx + w_bot / 2.0, y + h),
                          (cx + w_top / 2.0, y),
                          (cx - w_top / 2.0, y)], close=True)
    shp = ff.convert_to_shape()
    shp.shadow.inherit = False
    shp.fill.solid(); shp.fill.fore_color.rgb = RGBColor.from_string(fill)
    if line:
        shp.line.color.rgb = RGBColor.from_string(line); shp.line.width = Pt(0.75)
    else:
        shp.line.fill.background()
    return shp


def kv_row(slide, x, y, w, k, v, kw=1.30, k_size=8.6, v_size=8.6, color=TEXT, gap=0.0):
    T(slide, x, y, kw, 0.24, k, size=k_size, bold=True, color=NAVY, anchor="m")
    T(slide, x + kw + gap, y, w - kw - gap, 0.24, v, size=v_size, color=color, anchor="m")