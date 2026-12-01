

# -*- coding: utf-8 -*-
import math
from pptb import *
from pptb import _frame, _font
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE

PAD = 0.22


def s01_cover(prs):
    s = new(prs)
    box(s, 0.0, 0.0, 13.333, 0.10, fill=BLUE)
    T(s, 0.45, 1.00, 8.6, 0.26, "\u63a8 \u8350 \u8bc4 \u4f18 \u6848 \u4f8b    \u00b7    2 0 2 5",
      size=10.5, bold=True, color=BLUE, anchor="m", spc=1.6)
    T(s, 0.45, 1.32, 12.43, 0.74, "\u6b27\u4e9a\u5730\u533a TV \u4ea7\u54c1\u73b0\u72b6\u5206\u6790\u4e0e\u672a\u6765\u53d1\u5c55\u8d8b\u52bf",
      size=33, bold=True, color=DARK, anchor="m", spc=0.4)
    T(s, 0.45, 2.10, 9.2, 0.34, "\u7528\u300c\u5e73\u53f0\u751f\u6001\u300d\u89c6\u89d2\u770b TV \u7ade\u4e89\u683c\u5c40\u4e0e\u533a\u57df\u7834\u5c40\u8def\u5f84",
      size=15.5, bold=True, color=BLUE, anchor="m")
    hline(s, 0.45, 2.58, 4.30, BLUE, 2.4)

    R(s, 0.45, 2.76, 6.02, 0.86, [
        [("\u5f53\u786c\u4ef6\u53c2\u6570\u8d8b\u540c\u3001\u9762\u677f\u4ef7\u683c\u6ce2\u52a8\uff0cTV \u7684\u7ade\u4e89\u5df2\u7ecf\u4ece\u300c\u8c01\u7684\u5c4f\u5e55\u66f4\u597d\u300d", {"size": 10.6, "color": TEXT})],
        [("\u8f6c\u5411\u300c\u8c01\u638c\u63e1\u4e86\u7528\u6237\u5165\u53e3\u300d\u3002\u672c\u62a5\u544a\u4ee5\u64cd\u4f5c\u7cfb\u7edf\u4e3a\u5207\u53e3\uff0c\u62c6\u89e3\u6b27\u4e9a\u56db\u5927", {"size": 10.6, "color": TEXT})],
        [("\u533a\u57df\u7684\u683c\u5c40\u5dee\u5f02\u4e0e\u7834\u5c40\u8def\u5f84\u3002", {"size": 10.6, "color": TEXT})],
    ], line=1.60)

    T(s, 0.45, 3.78, 1.02, 0.30, "\u8986\u76d6\u533a\u57df", size=8.4, bold=True, color=GRAY2,
      anchor="m", spc=1.0)
    regions = ["\u6b27\u6d32", "\u4e1c\u5357\u4e9a", "\u4e2d\u4e1c\u975e", "\u4e2d\u5357\u7f8e"]
    for i, r in enumerate(regions):
        chip(s, 1.52 + i * 1.36, 3.78, 1.28, r, h=0.32, size=8.8)
    T(s, 0.45, 4.20, 7.2, 0.24, "\u7edf\u8ba1\u53e3\u5f84\uff1a\u4e0d\u542b\u4e2d\u56fd\u5927\u9646", size=7.6,
      color=GRAY2, anchor="m")

    box(s, 0.45, 4.66, 0.05, 0.66, fill=BLUE, line=None)
    T(s, 0.66, 4.66, 5.90, 0.66,
      "\u6838\u5fc3\u5224\u65ad\uff1aTV \u7684\u7ade\u4e89\u5df2\u4ece\u300c\u786c\u4ef6\u53c2\u6570\u300d\u8f6c\u5411\u300cOS \u751f\u6001\u300d\u2014\u2014\n\u8c01\u638c\u63e1\u5165\u53e3\uff0c\u8c01\u5b9a\u4e49\u4e0b\u4e00\u4e2a\u4e94\u5e74\u3002",
      size=9.4, bold=True, color=NAVY, line=1.42, anchor="m")

    px, py, pw = 7.05, 2.76, 5.83
    panel(s, px, py, pw, 1.62, fill=WHITE, line=LINE_L)
    bar(s, px, py, pw, "\u672c\u62a5\u544a\u7684\u56db\u4e2a\u5c42\u6b21", h=0.32, size=9.8)
    steps = ["\u533a\u57df OS \u683c\u5c40", "\u7ec8\u7aef\u9700\u6c42\u6f14\u53d8",
             "\u6280\u672f\u6f14\u8fdb\u8def\u7ebf", "\u533a\u57df\u7b56\u7565\u5efa\u8bae"]
    bw = (pw - 0.40) / 4
    for i, t in enumerate(steps):
        x = px + 0.20 + i * bw
        T(s, x, py + 0.52, bw - 0.10, 0.24, "0%d" % (i + 1), size=10.5, bold=True,
          color=BLUE_L, font="Times New Roman", anchor="m")
        T(s, x, py + 0.80, bw - 0.10, 0.62, t, size=8.4, bold=True, color=DARK, line=1.26)
        if i:
            vline(s, x - 0.12, py + 0.52, 0.94, LINE_L)

    ky = 5.52
    box(s, 0.45, ky, 12.43, 0.94, fill=LIGHT, line=None)
    kpis = [("2.05 \u4ebf\u53f0", "2025 \u5168\u7403 TV \u51fa\u8d27", "\u540c\u6bd4 -0.1%"),
            ("941 \u4ebf\u7f8e\u5143", "\u5168\u7403\u51fa\u8d27\u989d", "\u540c\u6bd4 -5.8%"),
            ("42%", "\u5b89\u5353\u5e73\u53f0\u5168\u7403\u4efd\u989d", "2025 \u5e74\uff0c\u4ecd\u5c45\u7b2c\u4e00"),
            ("1139 \u4e07\u53f0", "Mini LED \u51fa\u8d27", "2025 \u5e74\u9884\u8ba1")]
    w = 12.43 / 4
    for i, (num, k, note) in enumerate(kpis):
        cxx = 0.45 + i * w
        T(s, cxx + 0.26, ky + 0.12, 2.55, 0.38, num, size=19, bold=True, color=BLUE, anchor="m")
        T(s, cxx + 0.26, ky + 0.52, 2.55, 0.22, k, size=8.8, bold=True, color=DARK, anchor="m")
        T(s, cxx + 0.26, ky + 0.73, 2.55, 0.20, note, size=7.2, color=GRAY, anchor="m")
        if i:
            vline(s, cxx, ky + 0.12, 0.70, "DCDCDC")

    T(s, 0.45, 6.66, 6.0, 0.28, "\u6c47\u62a5\u4eba\uff1a\u5218\u5f3a    \uff5c    2025 \u5e74", size=9.6, bold=True,
      color=TEXT, anchor="m")
    return s


def s02_overview(prs):
    s = new(prs)
    title(s, "01", "\u6848\u4f8b\u6982\u89c8\uff1a\u4e00\u9875\u770b\u61c2")
    cards = [
        ("01", "\u80cc\u666f", "2023\u20142025 \u5e74\u5168\u7403 TV \u4ea7\u4e1a\u6df1\u5ea6\u91cd\u6784",
         "\u7ade\u4e89\u7ef4\u5ea6\u4ece\u300c\u786c\u4ef6\u53c2\u6570\u300d\u8f6c\u5411\u300c\u64cd\u4f5c\u7cfb\u7edf\u751f\u6001\u300d\uff1a\u9762\u677f\u3001\u80cc\u5149\u3001\u5237\u65b0\u7387\u7684\u5dee\u8ddd\u88ab\u8fc5\u901f\u62b9\u5e73\uff0c\n\u800c OS \u51b3\u5b9a\u4e86\u5185\u5bb9\u5165\u53e3\u3001\u5e7f\u544a\u5206\u6210\u4e0e\u7528\u6237\u6570\u636e\u3002",
         "\u951a\u70b9\uff1a\u5168\u7403\u51fa\u8d27 2.05 \u4ebf\u53f0\uff0c\u540c\u6bd4 -0.1%"),
        ("02", "\u8303\u56f4", "\u6b27\u4e9a\u5730\u533a\uff08\u4e0d\u542b\u4e2d\u56fd\u5927\u9646\uff09",
         "\u8986\u76d6\u6b27\u6d32\u3001\u4e1c\u5357\u4e9a\u3001\u4e2d\u4e1c\u975e\u3001\u4e2d\u5357\u7f8e\u56db\u5927\u533a\u57df\uff1b\u8fd9\u56db\u4e2a\u533a\u57df\u5408\u8ba1\u8d21\u732e\u4e86\u5168\u7403 TV \u51fa\u8d27\u7684\u4e3b\u8981\u589e\u91cf\uff0c\n\u4e14 OS \u683c\u5c40\u5dee\u5f02\u6781\u5927\u3002",
         "\u951a\u70b9\uff1a\u56db\u5927\u533a\u57df\uff0c\u56db\u79cd\u622a\u7136\u4e0d\u540c\u7684\u7ade\u4e89\u6001\u52bf"),
        ("03", "\u65b9\u6cd5", "\u56db\u6761\u4e3b\u7ebf\u4ea4\u53c9\u9a8c\u8bc1",
         "\u533a\u57df OS \u683c\u5c40 \u2192 \u7ec8\u7aef\u9700\u6c42\u6f14\u53d8 \u2192 \u6280\u672f\u6f14\u8fdb\u8def\u7ebf \u2192 \u533a\u57df\u7b56\u7565\u5efa\u8bae\uff1b\n\u6bcf\u4e2a\u5224\u65ad\u90fd\u5bf9\u5e94\u53ef\u6838\u67e5\u7684\u4efd\u989d\u3001\u51fa\u8d27\u4e0e\u8425\u6536\u6570\u636e\u3002",
         "\u951a\u70b9\uff1a\u4efd\u989d \u00b7 \u7ed3\u6784 \u00b7 \u6280\u672f \u00b7 \u7b56\u7565\uff0c\u9010\u5c42\u6536\u655b"),
        ("04", "\u7ed3\u8bba", "TV \u4ece\u300c\u89c6\u542c\u7ec8\u7aef\u300d\u53d8\u4e3a\u300c\u5e73\u53f0\u578b\u5165\u53e3\u300d",
         "\u4ef7\u503c\u91cd\u5fc3\u7531\u786c\u4ef6\u7aef\u5411\u8f6f\u4ef6\u4e0e\u5185\u5bb9\u751f\u6001\u8f6c\u79fb\uff1a\u540c\u6837\u4e00\u5757\u5c4f\uff0c\u88c5\u8c01\u7684 OS\uff0c\n\u51b3\u5b9a\u4e86\u8fd9\u53f0\u7535\u89c6\u672a\u6765\u4e94\u5e74\u5f52\u8c01\u7ecf\u8425\u3002",
         "\u951a\u70b9\uff1a\u4ef7\u503c\u91cd\u5fc3\u7531\u786c\u4ef6\u7aef\u8f6c\u5411\u8f6f\u4ef6\u4e0e\u5185\u5bb9"),
    ]
    for i, (num, k, lead, body, anchor) in enumerate(cards):
        col, row = i % 2, i // 2
        x = 0.45 + col * 6.24
        y = 1.16 + row * 2.46
        w, h = 6.19, 2.30
        box(s, x, y, w, h, fill=WHITE, line=LINE_L)
        box(s, x, y, 0.055, h, fill=BLUE)

        # single middle-anchored block keeps the four cards visually balanced
        tb = s.shapes.add_textbox(Inches(x + PAD), Inches(y + 0.16), Inches(w - 2 * PAD), Inches(1.44))
        tf = _frame(tb, "m")
        p = tf.paragraphs[0]
        p.line_spacing = 1.0
        p.space_before = Pt(0); p.space_after = Pt(7)
        r1 = p.add_run(); r1.text = num + "    "
        _font(r1, "Times New Roman", 14.5, True, BLUE_L, spc=0.5)
        r2 = p.add_run(); r2.text = k
        _font(r2, FONT, 14, True, NAVY)

        p2 = tf.add_paragraph()
        p2.line_spacing = 1.0
        p2.space_before = Pt(0); p2.space_after = Pt(6)
        r3 = p2.add_run(); r3.text = lead
        _font(r3, FONT, 10.2, True, BLUE)

        p3 = tf.add_paragraph()
        p3.line_spacing = 1.44
        p3.space_before = Pt(0); p3.space_after = Pt(0)
        r4 = p3.add_run(); r4.text = body
        _font(r4, FONT, 8.9, False, TEXT)

        hline(s, x + PAD, y + 1.76, w - 2 * PAD, LINE_L, 0.6)
        T(s, x + PAD, y + 1.86, w - 2 * PAD, 0.30, anchor, size=7.9, bold=True, color=GRAY,
          anchor="m")

    box(s, 0.45, 6.24, 12.43, 0.60, fill=LIGHT, line=None)
    T(s, 0.65, 6.24, 0.92, 0.60, "\u4e00\u53e5\u8bdd", size=8.8, bold=True, color=NAVY, anchor="m")
    T(s, 1.60, 6.24, 11.05, 0.60,
      "\u8c01\u638c\u63e1 OS\uff0c\u8c01\u5c31\u638c\u63e1\u7528\u6237\u5165\u53e3\u3001\u6570\u636e\u8d44\u4ea7\u4e0e\u5e7f\u544a\u6536\u5165\u2014\u2014\u8fd9\u662f\u672c\u8f6e TV \u7ade\u4e89\u771f\u6b63\u7684\u80dc\u8d1f\u624b\u3002",
      size=9.6, bold=True, color=TEXT, anchor="m")
    return s


def s03_data(prs):
    s = new(prs)
    title(s, "02", "\u603b\u89c8\u6570\u636e\uff1a\u603b\u91cf\u5fae\u964d\u3001\u7ed3\u6784\u5347\u7ea7")
    cards = [
        ("2.05 \u4ebf\u53f0", "\u5168\u7403 TV \u51fa\u8d27\u91cf", "-0.1%", "\u540c\u6bd4", "\u603b\u91cf\u89c1\u9876\uff0c\u8fdb\u5165\u5b58\u91cf\u66ff\u6362\u5468\u671f"),
        ("1.99 \u4ebf\u53f0", "LCD \u51fa\u8d27\u91cf", "-0.35%", "\u540c\u6bd4", "OLED 650 \u4e07\u53f0\uff0c\u540c\u6bd4 +6.9%"),
        ("941 \u4ebf\u7f8e\u5143", "\u5168\u7403\u51fa\u8d27\u989d", "-5.8%", "\u540c\u6bd4", "\u5747\u4ef7\u4e0b\u884c\uff0c\u4ef7\u683c\u6218\u4ecd\u5728\u7ee7\u7eed"),
        ("1139 \u4e07\u53f0", "Mini LED \u51fa\u8d27", "2025E", "\u9884\u8ba1\u7a81\u7834", "\u9ad8\u753b\u8d28\u8def\u7ebf\u4e2d\u589e\u901f\u6700\u5feb\u7684\u5206\u652f"),
    ]
    w = 2.96
    for i, (num, k, delta, dlab, note) in enumerate(cards):
        x = 0.45 + i * (w + 0.20)
        y = 1.18
        box(s, x, y, w, 2.12, fill=WHITE, line=LINE_L)
        box(s, x, y, w, 0.055, fill=BLUE)
        T(s, x + PAD, y + 0.22, w - 2 * PAD, 0.52, num, size=23, bold=True, color=BLUE, anchor="m")
        T(s, x + PAD, y + 0.78, w - 2 * PAD, 0.26, k, size=9.4, bold=True, color=DARK, anchor="m")
        dcol = "C00000" if delta.startswith("-") else BLUE
        T(s, x + PAD, y + 1.10, 0.92, 0.30, delta, size=11.5, bold=True, color=dcol,
          align="l", anchor="m")
        T(s, x + PAD + 0.92, y + 1.10, 1.30, 0.30, dlab, size=7.9, color=GRAY2, anchor="m")
        hline(s, x + PAD, y + 1.50, w - 2 * PAD, LINE_L, 0.6)
        T(s, x + PAD, y + 1.60, w - 2 * PAD, 0.38, note, size=7.7, color=GRAY, line=1.30)

    y = 3.48
    panel(s, 0.45, y, 7.55, 2.62, fill=WHITE, line=LINE_L)
    bar(s, 0.45, y, 7.55, "\u7ed3\u6784\u53d8\u5316\uff1a\u91cf\u5728\u7f29\u3001\u5c4f\u5728\u53d8\u5927\u3001\u753b\u8d28\u5728\u4e0a\u79fb", h=0.34, size=10.2)
    rows = [("\u5927\u5c4f\u5316", "65 \u5bf8\u53ca\u4ee5\u4e0a\u5360\u6bd4\u6301\u7eed\u63d0\u5347\uff0c55 \u5bf8\u4ee5\u4e0b\u52a0\u901f\u840e\u7f29"),
            ("\u9ad8\u753b\u8d28", "Mini LED \u4e0e OLED \u53cc\u7ebf\u5e76\u8fdb\uff0c\u4e2d\u9ad8\u7aef\u914d\u7f6e\u4e0b\u653e\u5230\u4e3b\u6d41\u4ef7\u4f4d"),
            ("\u5f3a\u97f3\u6548", "\u58f0\u5b66\u7cfb\u7edf\u4ece\u300c\u80fd\u51fa\u58f0\u300d\u5347\u7ea7\u4e3a\u72ec\u7acb\u5356\u70b9\uff0c\u914d\u5957\u529f\u7387\u4e0e\u58f0\u9053\u6570\u4e0a\u884c"),
            ("AI \u667a\u80fd\u5316", "\u753b\u8d28\u589e\u5f3a\u3001\u8bed\u97f3\u4ea4\u4e92\u4e0e\u5185\u5bb9\u63a8\u8350\u6210\u4e3a\u65b0\u7684\u5dee\u5f02\u5316\u6218\u573a")]
    yy = y + 0.52
    for k, v in rows:
        box(s, 0.66, yy + 0.09, 0.10, 0.10, fill=BLUE, shape=MSO_SHAPE.OVAL)
        T(s, 0.90, yy, 1.06, 0.28, k, size=8.9, bold=True, color=DARK, anchor="m")
        T(s, 2.02, yy, 5.80, 0.28, v, size=8.4, color=GRAY, anchor="m")
        yy += 0.50

    px = 8.20
    panel(s, px, y, 4.68, 2.62, fill=LIGHT, line=None)
    T(s, px + PAD, y + 0.16, 4.20, 0.26, "\u4ef7\u683c\u4e0e\u4ef7\u503c\u7684\u526a\u5200\u5dee", size=9.4, bold=True,
      color=NAVY, anchor="m")
    T(s, px + PAD, y + 0.50, 4.24, 0.86,
      "\u51fa\u8d27\u91cf\u51e0\u4e4e\u6301\u5e73\u3001\u51fa\u8d27\u989d\u5374\u4e0b\u6ed1 5.8%\uff0c\u8bf4\u660e\u5355\u53f0\u5747\u4ef7\u5728\u5feb\u901f\u4e0b\u884c\u3002\u4f46\u4e0e\u6b64\u540c\u65f6\uff0c\n"
      "Mini LED \u9006\u52bf\u589e\u957f\u3001OLED \u7a33\u589e 6.9%\u2014\u2014\u300c\u4f4e\u7aef\u66f4\u5377\u3001\u9ad8\u7aef\u66f4\u8d5a\u300d\u7684\u5206\u5316\u5df2\u7ecf\u5f62\u6210\u3002",
      size=8.7, color=TEXT, line=1.42)

    for i, (lbl, val) in enumerate([("OLED \u51fa\u8d27", "650 \u4e07\u53f0  +6.9%"),
                                    ("Mini LED \u51fa\u8d27", "1139 \u4e07\u53f0  2025E")]):
        cxx = px + PAD + i * 2.12
        box(s, cxx, y + 1.42, 2.02, 0.64, fill=WHITE, line="E2E2E2")
        T(s, cxx + 0.12, y + 1.46, 1.78, 0.20, lbl, size=6.8, color=GRAY2, anchor="m")
        T(s, cxx + 0.12, y + 1.66, 1.78, 0.26, val, size=8.0, bold=True, color=NAVY, anchor="m")

    hline(s, px + PAD, y + 2.18, 4.24, "D8D8D8", 0.6)
    T(s, px + PAD, y + 2.24, 4.24, 0.28, "\u2192 \u589e\u91cf\u4e0d\u5728\u603b\u91cf\uff0c\u800c\u5728\u7ed3\u6784\u3002",
      size=9.2, bold=True, color=BLUE, anchor="m")

    box(s, 0.45, 6.24, 12.43, 0.60, fill=NAVY, line=None)
    T(s, 0.70, 6.24, 11.95, 0.60,
      "\u4e00\u53e5\u8bdd\u603b\u7ed3\uff1a\u9700\u6c42\u5411\u5927\u5c4f\u5316\u3001\u9ad8\u753b\u8d28\u3001\u5f3a\u97f3\u6548\u3001AI \u667a\u80fd\u5316\u96c6\u4e2d\uff0c\u538b\u529b\u5411\u4e0b\u3001\u4ef7\u503c\u5411\u4e0a\u3002",
      size=10.6, bold=True, color=WHITE, anchor="m")
    return s

def s04_os(prs):
    s = new(prs)
    title(s, "03", "\u5168\u7403\u64cd\u4f5c\u7cfb\u7edf\u7ade\u4e89\u683c\u5c40")
    px, py, pw, ph = 0.45, 1.14, 7.55, 4.86
    panel(s, px, py, pw, ph, fill=WHITE, line=LINE_L)
    bar(s, px, py, pw, "\u5168\u7403 TV \u64cd\u4f5c\u7cfb\u7edf\u4efd\u989d\uff1a2025 \u5e74 \u2192 2029 \u5e74\u9884\u6d4b",
        h=0.34, size=10.2)

    colL, colA, colMid, colB, colD = 0.24, 1.58, 3.30, 4.06, 6.06
    T(s, px + colL, py + 0.50, 1.30, 0.24, "\u5e73\u53f0", size=8.0, bold=True, color=GRAY2, anchor="m")
    T(s, px + colA, py + 0.50, 1.60, 0.24, "2025 \u5e74", size=8.0, bold=True, color=GRAY2, anchor="m")
    T(s, px + colB, py + 0.50, 1.90, 0.24, "2029 \u5e74\uff08\u9884\u8ba1\uff09", size=8.0, bold=True,
      color=GRAY2, anchor="m")
    T(s, px + colD, py + 0.50, 1.10, 0.24, "\u53d8\u5316", size=8.0, bold=True, color=GRAY2, anchor="m")
    hline(s, px + colL, py + 0.78, pw - 0.48, LINE_L, 0.6)

    rows = [("\u5b89\u5353\u5e73\u53f0", "Android TV / Google TV", 42, 39, BLUE, BLUE_L),
            ("\u4e09\u661f Tizen", "Samsung \u81ea\u7814", 17, 16, BLUE_M, "A8C4E4")]
    yy = py + 0.96
    for name, sub, v25, v29, c25, c29 in rows:
        T(s, px + colL, yy, 1.30, 0.26, name, size=10.2, bold=True, color=DARK, anchor="m")
        T(s, px + colL, yy + 0.26, 1.34, 0.22, sub, size=7.0, color=GRAY2, anchor="m")
        w25 = 1.45 * v25 / 45.0
        w29 = 1.45 * v29 / 45.0
        box(s, px + colA, yy + 0.06, w25, 0.36, fill=c25, line=None)
        T(s, px + colA + w25 + 0.08, yy + 0.06, 0.60, 0.36, "%d%%" % v25, size=10.4,
          bold=True, color=c25, anchor="m")
        T(s, px + colMid, yy + 0.06, 0.30, 0.36, "\u2192", size=12, bold=True, color=BLUE_L,
          align="c", anchor="m")
        box(s, px + colB, yy + 0.06, w29, 0.36, fill=c29, line=None)
        T(s, px + colB + w29 + 0.08, yy + 0.06, 0.60, 0.36, "%d%%" % v29, size=10.4,
          bold=True, color=GRAY, anchor="m")
        T(s, px + colD, yy + 0.06, 0.90, 0.36, "%d pt" % (v29 - v25), size=8.6, bold=True,
          color="C00000", align="r", anchor="m")
        yy += 1.08

    box(s, px + colL, yy - 0.06, pw - 0.48, 1.34, fill=PALE, line="CFE0F5", lw=0.6)
    T(s, px + 0.42, yy + 0.04, 1.40, 0.26, "Roku", size=10.2, bold=True, color=NAVY, anchor="m")
    T(s, px + 0.42, yy + 0.30, 1.40, 0.22, "\u533a\u57df\u53e3\u5f84", size=7.0, color=GRAY, anchor="m")
    T(s, px + 0.40, yy + 0.56, 1.55, 0.60, "28%", size=23, bold=True, color=BLUE, anchor="m")
    T(s, px + 2.06, yy + 0.10, 4.90, 0.98,
      "2025 \u5e74 Q1 \u4ee5 28% \u9886\u5148\uff08\u533a\u57df\u53e3\u5f84\uff0c\u975e\u5168\u7403\u4efd\u989d\uff09\u3002\u5728 DDR \u6da8\u4ef7\u63a8\u9ad8\u6574\u673a\u6210\u672c\u7684\u73af\u5883\u4e0b\uff0c\n"
      "\u4e0d\u9020\u5c4f\u3001\u53ea\u505a\u7cfb\u7edf\u4e0e\u5e7f\u544a\u7684\u8f7b\u8d44\u4ea7\u6a21\u5f0f\uff0c\u4f18\u52bf\u6709\u671b\u8fdb\u4e00\u6b65\u6269\u5927\u3002",
      size=8.2, color=TEXT, line=1.40)

    T(s, px + colL, py + ph - 0.36, pw - 0.48, 0.24,
      "\u6ce8\uff1a\u5b89\u5353\u4e0e Tizen \u4e3a\u5168\u7403\u51fa\u8d27\u4efd\u989d\uff1bRoku \u7684 28% \u4e3a\u533a\u57df\u5e02\u573a\u53e3\u5f84\uff0c\u4e24\u8005\u4e0d\u53ef\u76f4\u63a5\u76f8\u52a0\u6bd4\u8f83\u3002",
      size=7.2, color=GRAY2, anchor="m")

    rx, rw = 8.20, 4.68
    T(s, rx, 1.14, rw, 0.26, "\u4e09\u4e2a\u4e0d\u80fd\u5ffd\u7565\u7684\u4fe1\u53f7", size=10.4, bold=True, color=NAVY,
      anchor="m")
    obs = [("\u5b89\u5353\u4ecd\u662f\u6700\u5927\u516c\u7ea6\u6570",
            "\u4efd\u989d\u867d\u4ece 42% \u5fae\u964d\u81f3 39%\uff0c\u4f46\u8986\u76d6\u9762\u6700\u5e7f\u3001\u751f\u6001\u6700\u5b8c\u6574\uff0c\n\u4ecd\u662f\u591a\u6570\u54c1\u724c\u51fa\u6d77\u7684\u9ed8\u8ba4\u9009\u9879\u3002"),
           ("Tizen \u5b88\u6210\uff0c\u4e0d\u518d\u6269\u5f20",
            "17% \u2192 16%\uff0c\u57fa\u672c\u76d8\u7a33\u56fa\u4f46\u589e\u957f\u505c\u6ede\uff0c\u8bf4\u660e\u81ea\u7814 OS \u7684\u5929\u82b1\u677f\n\u53d6\u51b3\u4e8e\u81ea\u6709\u7ec8\u7aef\u7684\u51fa\u8d27\u89c4\u6a21\u3002"),
           ("Roku \u7528\u6388\u6743\u6362\u89c4\u6a21",
            "\u4e0d\u9020\u5c4f\u3001\u53ea\u505a\u7cfb\u7edf\u4e0e\u5e7f\u544a\uff0c\u9760\u8f7b\u8d44\u4ea7\u6a21\u5f0f\u5728\u5317\u7f8e\u4e0e\u62c9\u7f8e\n\u5efa\u7acb\u4f18\u52bf\uff0c\u662f\u300c\u5e73\u53f0\u578b\u300d\u8def\u5f84\u7684\u5178\u578b\u6837\u672c\u3002")]
    yy = 1.50
    for k, v in obs:
        box(s, rx, yy, rw, 1.34, fill=WHITE, line=LINE_L)
        box(s, rx, yy, 0.045, 1.34, fill=BLUE)
        T(s, rx + PAD, yy + 0.14, rw - 2 * PAD, 0.24, k, size=9.6, bold=True, color=DARK, anchor="m")
        T(s, rx + PAD, yy + 0.46, rw - 2 * PAD, 0.76, v, size=8.1, color=GRAY, line=1.38)
        yy += 1.46

    box(s, 0.45, 6.24, 12.43, 0.60, fill=NAVY, line=None)
    T(s, 0.70, 6.24, 11.95, 0.60,
      "\u5173\u952e\u5224\u65ad\uff1aOS \u5df2\u6210 TV \u4ea7\u4e1a\u7684\u300c\u7b2c\u4e8c\u6218\u573a\u300d\uff0c\u5b9e\u8d28\u662f\u7528\u6237\u5165\u53e3\u3001\u6570\u636e\u8d44\u4ea7\u4e0e\u5e7f\u544a\u6536\u5165\u7684\u4e89\u593a\u3002",
      size=10.8, bold=True, color=WHITE, anchor="m")
    return s


def s05_regions(prs):
    s = new(prs)
    title(s, "04", "\u56db\u5927\u533a\u57df OS \u683c\u5c40\uff1a\u4e00\u4e2a\u533a\u57df\uff0c\u4e00\u5957\u6253\u6cd5")
    data = [
        ("\u6b27\u6d32", "\u9ad8\u7aef\u5e02\u573a \u00b7 \u7ade\u4e89\u6700\u6fc0\u70c8",
         [("VIDAA", 35), ("GTV", 30), ("whaletv", 20), ("\u5176\u4ed6", 15)],
         ["2025 \u5e74 VIDAA \u51fa\u8d27\u91cf\u8d85\u8d8a webOS",
          "2028 \u5e74 VIDAA\u3001Tizen\u3001TiVo \u5408\u8ba1\u51fa\u8d27\u9884\u8ba1 1240 \u4e07\u53f0",
          "\u5176\u4e2d 58% \u6765\u81ea VIDAA"],
         "\u9ad8\u7aef\u5e02\u573a\u9760\u7cfb\u7edf\u4f53\u9a8c\u4e0e\u54c1\u724c\u6ea2\u4ef7\u53d6\u80dc"),
        ("\u4e1c\u5357\u4e9a", "\u591a\u5143\u5e76\u5b58 \u00b7 \u8054\u7f51\u5316\u52a0\u901f",
         [("GTV", 40), ("webOS", 25), ("Roku", 20), ("\u5176\u4ed6", 15)],
         ["webOS \u5168\u7403\u8bbe\u5907\u8d85 2.6 \u4ebf\u53f0",
          "2024 \u5e74\u5e7f\u544a\u4e0e\u5185\u5bb9\u4e1a\u52a1\u8425\u6536\u7834 1 \u4e07\u4ebf\u97e9\u5143",
          "\u7ea6\u5408 6.8 \u4ebf\u7f8e\u5143"],
         "\u8054\u7f51\u5316\u7ea2\u5229\u4ecd\u5728\uff0c\u5148\u94fa\u91cf\u8005\u5148\u53d7\u76ca"),
        ("\u4e2d\u4e1c\u975e", "\u589e\u957f\u6700\u5feb \u00b7 \u589e\u91cf\u4e3b\u6218\u573a",
         [("ATV/DTV", 30), ("coolita", 25), ("whaletv", 20), ("\u5176\u4ed6", 25)],
         ["2025Q2 \u51fa\u8d27\u540c\u6bd4 +8.7%",
          "\u4e2d\u56fd\u6db2\u6676 TV \u51fa\u53e3\u9996\u8d85\u5317\u7f8e\u6210\u7b2c\u4e00\u5e02\u573a\uff0822.4%\u30012393 \u4e07\u53f0\u3001+8.6%\uff09",
          "whaletv \u6388\u6743 400+ \u54c1\u724c\uff0c\u6708\u6d3b 4400 \u4e07\u53f0"],
         "\u589e\u91cf\u6700\u5927\u4f46\u4ef7\u683c\u654f\u611f\uff0c\u6388\u6743\u6a21\u5f0f\u6700\u6709\u6548"),
        ("\u4e2d\u5357\u7f8e", "\u53cc\u5f3a\u5171\u5b58 \u00b7 \u683c\u5c40\u7a33\u5b9a",
         [("Roku", 45), ("GTV", 35), ("\u5176\u4ed6", 20)],
         ["Roku \u4e0e GTV \u53cc\u5f3a\u5e76\u5b58",
          "Roku \u5728\u62c9\u7f8e CTV \u4ee5 44% SOV \u9886\u5148",
          "Tizen 13%"],
         "\u53cc\u5f3a\u683c\u5c40\u4e0b\uff0c\u672c\u5730\u5316\u5185\u5bb9\u4e0e\u6e20\u9053\u662f\u5173\u952e"),
    ]
    cw, gap = 2.98, 0.16
    for i, (name, tag, oss, notes, takeaway) in enumerate(data):
        x = 0.45 + i * (cw + gap)
        y = 1.14
        box(s, x, y, cw, 5.30, fill=WHITE, line=LINE_L)
        bar(s, x, y, cw, name, h=0.38, size=12)
        T(s, x, y + 0.44, cw, 0.24, tag, size=7.8, bold=True, color=GRAY, align="c", anchor="m")
        hline(s, x + 0.14, y + 0.72, cw - 0.28, LINE_L, 0.6)

        yy = y + 0.86
        maxv = max(v for _, v in oss)
        for nm, v in oss:
            T(s, x + 0.16, yy, 1.46, 0.22, nm, size=8.2, bold=(nm != "\u5176\u4ed6"),
              color=DARK, anchor="m")
            T(s, x + cw - 0.66, yy, 0.50, 0.22, "%d%%" % v, size=8.4, bold=True, color=BLUE,
              align="r", anchor="m")
            bw = (cw - 0.32) * v / (maxv * 1.0)
            box(s, x + 0.16, yy + 0.25, cw - 0.32, 0.055, fill="EEEEEE", line=None)
            box(s, x + 0.16, yy + 0.25, bw, 0.055,
                fill=BLUE if nm != "\u5176\u4ed6" else "C9D9EE", line=None)
            yy += 0.46

        ny = y + 2.86
        hline(s, x + 0.14, ny - 0.10, cw - 0.28, LINE_L, 0.6)
        T(s, x + 0.16, ny, cw - 0.32, 0.22, "\u533a\u57df\u7279\u5f81", size=7.6, bold=True,
          color=NAVY, anchor="m")
        ny += 0.32
        for note in notes:
            n = est_lines(note, cw - 0.46, 7.3)
            box(s, x + 0.17, ny + 0.07, 0.075, 0.075, fill=BLUE, shape=MSO_SHAPE.OVAL)
            T(s, x + 0.32, ny - 0.02, cw - 0.46, 0.19 * n + 0.06, note, size=7.3,
              color=TEXT, line=1.26)
            ny += 0.19 * n + 0.14

        box(s, x + 0.12, y + 4.56, cw - 0.24, 0.62, fill=PALE, line=None)
        T(s, x + 0.22, y + 4.56, cw - 0.44, 0.62, "\u542f\u793a\uff1a" + takeaway, size=7.4,
          bold=True, color=NAVY, line=1.28, anchor="m")

    T(s, 0.45, 6.54, 12.43, 0.26,
      "\u6ce8\uff1a\u5360\u6bd4\u4e3a 2025 \u5e74\u8be5\u533a\u57df TV \u51fa\u8d27\u91cf\u53e3\u5f84\uff1b\u300c\u5176\u4ed6\u300d\u542b\u672c\u5730\u54c1\u724c\u81ea\u7814\u7cfb\u7edf\u4e0e\u767d\u724c\u65b9\u6848\u3002",
      size=7.4, color=GRAY2, anchor="m")
    return s

# ================= 06-13 =================

def s06_demand(prs):
    s = new(prs)
    title(s, "05", "\u9700\u6c42\u4fa7\u53d8\u5316\uff1a\u4f53\u9a8c\u8d85\u8d8a\u4ef7\u683c")

    # left: ranking bars
    panel(s, 0.45, 1.14, 5.30, 4.90, fill=WHITE, line=LINE_L)
    bar(s, 0.45, 1.14, 5.30, "\u8d2d\u4e70\u51b3\u7b56\u56e0\u7d20\u6392\u5e8f", h=0.34, size=10.2)
    T(s, 0.45 + PAD, 1.58, 4.86, 0.24, "\u5360\u6bd4\u8d8a\u9ad8\uff0c\u8bf4\u660e\u8d8a\u88ab\u6d88\u8d39\u8005\u770b\u91cd",
      size=7.6, color=GRAY2, anchor="m")

    items = [("\u753b\u8d28\u4e0e\u97f3\u6548", 57.3), ("\u5c3a\u5bf8\uff08\u5927\u5c4f\uff09", 53.4),
             ("\u7cfb\u7edf\u6d41\u7545\u5ea6", 49.0)]
    yy = 1.96
    for lbl, v in items:
        hbar(s, 0.45 + PAD, yy, 4.86, lbl, v, vmax=100.0, lbl_size=9.6, val_size=15.0,
             bar_h=0.12)
        yy += 0.78

    hline(s, 0.45 + PAD, 4.34, 4.86, LINE_L, 0.6)
    T(s, 0.45 + PAD, 4.44, 4.86, 0.24, "\u4f7f\u7528\u573a\u666f\u5206\u5e03", size=9.0, bold=True,
      color=NAVY, anchor="m")

    scenes = [("\u89c2\u5f71", 65.5), ("\u8d5b\u4e8b\u76f4\u64ad", 36.2), ("\u5c45\u5bb6\u5065\u8eab", 36.0),
              ("\u6e38\u620f\u6295\u5c4f", 25.3), ("\u5bb6\u5ead\u6559\u80b2", 24.3)]
    yy = 4.66
    for lbl, v in scenes:
        T(s, 0.45 + PAD, yy, 1.70, 0.24, lbl, size=8.2, bold=True, color=DARK, anchor="m")
        box(s, 2.06, yy + 0.085, 2.40, 0.075, fill="EEEEEE", line=None)
        box(s, 2.06, yy + 0.085, 2.40 * v / 70.0, 0.075, fill=BLUE_M, line=None)
        T(s, 4.52, yy, 0.80, 0.24, "%.1f%%" % v, size=8.6, bold=True, color=BLUE,
          align="r", anchor="m")
        yy += 0.27

    # right: takeaways
    rx, rw = 5.95, 6.93
    panel(s, rx, 1.14, rw, 1.86, fill=PALE, line="CFE0F5", lw=0.6)
    T(s, rx + PAD, 1.26, 5.0, 0.26, "\u5e73\u5747\u6bcf\u53f0\u627f\u8f7d 2.7 \u4e2a\u5bb6\u5ead\u573a\u666f",
      size=9.0, bold=True, color=NAVY, anchor="m")
    T(s, rx + PAD, 1.58, 1.60, 0.72, "2.7", size=40, bold=True, color=BLUE, anchor="m")
    T(s, rx + 1.70, 1.60, 4.90, 0.70,
      "\u7535\u89c6\u4e0d\u518d\u53ea\u662f\u300c\u770b\u8282\u76ee\u300d\u7684\u5c4f\u5e55\uff0c\u800c\u662f\u540c\u65f6\u627f\u62c5\u89c2\u5f71\u3001\u8d5b\u4e8b\u3001\n"
      "\u5065\u8eab\u3001\u6e38\u620f\u3001\u6559\u80b2\u7684\u5bb6\u5ead\u4e2d\u67a2\u3002", size=8.8, color=TEXT, line=1.42, anchor="m")

    T(s, rx, 3.16, rw, 0.26, "\u4e24\u4e2a\u7ed3\u8bba", size=10.0, bold=True, color=NAVY, anchor="m")
    cons = [("\u6d88\u8d39\u903b\u8f91\uff1a\u4ece\u300c\u6027\u4ef7\u6bd4\u4f18\u5148\u300d\u8f6c\u5411\u300c\u54c1\u8d28\u4f18\u5148\u300d",
             "\u753b\u8d28\u4e0e\u97f3\u6548\u3001\u5c3a\u5bf8\u3001\u7cfb\u7edf\u6d41\u7545\u5ea6\u4e09\u9879\u5747\u8d85 49%\uff0c\u8bf4\u660e\u7528\u6237\u613f\u610f\u4e3a\u300c\u770b\u5f97\u66f4\u597d\u3001\u7528\u5f97\u66f4\u987a\u300d\n\u4ed8\u8d39\uff1b\u4ef7\u683c\u4e0d\u518d\u662f\u552f\u4e00\u51b3\u5b9a\u56e0\u7d20\u3002"),
            ("\u82af\u7247\u7ea7\u53c2\u6570\u4e0d\u518d\u662f\u552f\u4e00\u6bd4\u8f83\u7ef4\u5ea6",
             "\u53c2\u6570\u5806\u53e0\u7684\u8fb9\u9645\u6548\u5e94\u9012\u51cf\uff0c\u7cfb\u7edf\u4f53\u9a8c\u3001\u753b\u8d28\u8c03\u6821\u4e0e\u5185\u5bb9\u751f\u6001\u6210\u4e3a\u66f4\u53ef\u611f\u77e5\u7684\u5dee\u5f02\u3002")]
    yy = 3.50
    for k, v in cons:
        box(s, rx, yy, rw, 1.22, fill=WHITE, line=LINE_L)
        box(s, rx, yy, 0.045, 1.22, fill=BLUE)
        T(s, rx + PAD, yy + 0.16, rw - 2 * PAD, 0.24, k, size=9.4, bold=True, color=DARK, anchor="m")
        T(s, rx + PAD, yy + 0.48, rw - 2 * PAD, 0.62, v, size=8.3, color=GRAY, line=1.40)
        yy += 1.32

    box(s, 0.45, 6.24, 12.43, 0.60, fill=NAVY, line=None)
    T(s, 0.70, 6.24, 11.95, 0.60,
      "\u5f53\u4ef7\u683c\u4e0d\u518d\u662f\u552f\u4e00\u5c3a\u5ea6\uff0c\u4f53\u9a8c\u5c31\u6210\u4e86\u65b0\u7684\u7ade\u4e89\u524d\u63d0\u2014\u2014\u8fd9\u662f\u4ea7\u54c1\u5206\u5c42\u7684\u8d77\u70b9\u3002",
      size=10.8, bold=True, color=WHITE, anchor="m")
    return s


def s07_tech(prs):
    s = new(prs)
    title(s, "06", "\u6280\u672f\u8d8b\u52bf\uff1a\u753b\u8d28\u4e0e\u97f3\u6548\u7684\u53cc\u5411\u7a81\u7834")

    px, py, pw, ph = 0.45, 1.16, 6.55, 4.80
    panel(s, px, py, pw, ph, fill=WHITE, line=LINE_L)
    bar(s, px, py, pw, "\u6280\u672f\u5206\u5c42\uff1a\u4ece\u4e3b\u6d41\u5230\u8fdc\u671f\u5f62\u6001", h=0.34, size=10.2)

    tiers = [("\u8fdc\u671f\u5f62\u6001", "Micro LED", "E9F1FC", NAVY),
             ("\u9ad8\u7aef\u65b9\u5411", "RGB-Mini LED   /   BGB-Mini LED", "D3E3F7", NAVY),
             ("\u4e3b\u4f53\u4e3b\u6d41", "Mini LED\uff08\u4e3b\u6d41\u9009\u62e9\uff09", BLUE, WHITE),
             ("\u4f53\u9a8c\u5bf9\u6807", "\u97f3\u6548\u4f53\u9a8c\u5bf9\u6807\uff08AQ / ONKYO\uff09", NAVY, WHITE)]
    # staircase pyramid: same lane, equal band height, width grows downward
    cx = px + pw / 2.0 + 0.52
    hh = 0.80
    y0 = py + 0.62
    lane_w = pw - 0.60
    for i, (tier, label, col, tcol) in enumerate(tiers):
        half = lane_w / 2.0 * (0.30 + 0.185 * i)
        y = y0 + i * (hh + 0.10)
        box(s, cx - half, y, half * 2, hh, fill=col,
            line=None if col in (BLUE, NAVY) else "CFE0F5")
        T(s, cx - half + 0.10, y, half * 2 - 0.20, hh, label, size=9.6, bold=True,
          color=tcol, align="c", anchor="m")
        T(s, px + 0.14, y, 1.02, hh, tier, size=7.6, bold=True,
          color=GRAY if col in (BLUE, NAVY) else GRAY2, anchor="m")

    box(s, px + PAD, py + ph - 0.62, pw - 2 * PAD, 0.44, fill=LIGHT, line=None)
    T(s, px + PAD + 0.14, py + ph - 0.62, pw - 2 * PAD - 0.28, 0.44,
      "\u4e0b\u63a2\u8282\u594f\uff1a\u9ad8\u7aef\u6280\u672f\u968f\u91cf\u4ea7\u964d\u672c\uff0c65 \u5bf8\u53ca\u4ee5\u4e0a\u52a0\u901f\u666e\u53ca",
      size=7.8, color=GRAY, anchor="m")

    rx, rw = 7.20, 5.68
    cards = [
        ("\u9ad8\u7aef\u65b9\u5411\uff1aRGB / BGB-Mini LED",
         "\u7ea2\u7eff\u84dd\u4e09\u8272 LED \u76f4\u63a5\u53d1\u5149\u3002\u6d77\u4fe1\u5ba3\u79f0\u53ef\u8fbe 100% BT.2020\uff0c\n\u8f83 QD-OLED \u63d0\u5347 6%+\u3001\u8f83 QD-Mini LED \u63d0\u5347 16%+\u3002",
         "\u8272\u57df\u4e0a\u9650"),
        ("\u4e3b\u4f53\u4e3b\u6d41\uff1aMini LED",
         "2025 \u5e74\u4e2d\u56fd\u96f6\u552e\u91cf\u5360\u6bd4 31.8%\uff0c\u540c\u6bd4 +54.5%\uff0c\n\u5df2\u4ece\u300c\u9ad8\u7aef\u5c1d\u9c9c\u300d\u8f6c\u4e3a\u4e3b\u6d41\u9009\u62e9\u3002",
         "\u89c4\u6a21\u653e\u91cf"),
        ("\u4f53\u9a8c\u5bf9\u6807\uff1a\u97f3\u6548\u4e0e\u56fd\u9645\u54c1\u724c\u770b\u9f50",
         "\u8d8a\u5357 V \u5ba2\u6237 AQ \u97f3\u6548\u8c03\u6821\uff0c\u5bf9\u6807\u65e5\u672c\u5b89\u6865 ONKYO\u3002",
         "\u542c\u611f\u4f53\u9a8c"),
    ]
    yy = 1.16
    for k, v, tag in cards:
        box(s, rx, yy, rw, 1.46, fill=WHITE, line=LINE_L)
        box(s, rx, yy, 0.045, 1.46, fill=BLUE)
        T(s, rx + PAD, yy + 0.16, rw - 2 * PAD - 1.10, 0.26, k, size=9.6, bold=True, color=DARK, anchor="m")
        T(s, rx + rw - PAD - 0.96, yy + 0.16, 0.96, 0.26, tag, size=7.6, bold=True, color=BLUE,
          align="r", anchor="m")
        T(s, rx + PAD, yy + 0.58, rw - 2 * PAD, 0.72, v, size=8.6, color=GRAY, line=1.46)
        yy += 1.60

    box(s, 0.45, 6.14, 12.43, 0.66, fill=NAVY, line=None)
    T(s, 0.70, 6.14, 11.95, 0.66,
      "\u8d8b\u52bf\u5224\u65ad\uff1a\u9ad8\u7aef\u6280\u672f\u5c06\u968f\u91cf\u4ea7\u964d\u672c\u9010\u6b65\u4e0b\u63a2\u81f3\u66f4\u5bbd\u4ea7\u54c1\u533a\u95f4\uff0c65 \u5bf8\u53ca\u4ee5\u4e0a\u52a0\u901f\u666e\u53ca\u3002",
      size=10.4, bold=True, color=WHITE, anchor="m")
    return s


def s08_ai(prs):
    s = new(prs)
    title(s, "07", "\u6280\u672f\u8d8b\u52bf\uff1aAI \u5316\u4e0e\u5e73\u53f0\u8d44\u4ea7\u5316")

    lx, lw = 0.45, 6.05
    bar(s, lx, 1.16, lw, "\u5de6\uff5cAI \u5168\u9762\u5d4c\u5165", h=0.36, size=11.0)
    left = [("\u753b\u8d28\u5f15\u64ce", "\u964d\u566a\u3001\u8d85\u5206\uff082K\u21924K\uff09\u3001\u52a8\u6001\u8865\u507f\u3001\u573a\u666f\u8bc6\u522b"),
            ("\u4ea4\u4e92\u65b9\u5f0f", "\u8fdc\u573a\u8bed\u97f3\u3001\u9694\u7a7a\u89e6\u63a7\u3001\u89c6\u89c9\u4f53\u611f\u3001\u624b\u52bf\u4e0e\u773c\u795e\u591a\u6a21\u6001"),
            ("\u751f\u6001\u534f\u540c", "Tizen AI \u753b\u8d28\u3001\u97f3\u6548\u5411\u4e2d\u7aef\u4e0b\u63a2\uff1bGTV 6.0 \u96c6\u6210 Gemini\uff0c\u5df2\u5728\u8ba4\u8bc1\u9a8c\u8bc1\u4e2d")]
    yy = 1.60
    for k, v in left:
        box(s, lx, yy, lw, 1.02, fill=WHITE, line=LINE_L)
        box(s, lx, yy, 0.045, 1.02, fill=BLUE)
        T(s, lx + PAD, yy + 0.12, lw - 2 * PAD, 0.24, k, size=9.2, bold=True, color=NAVY, anchor="m")
        T(s, lx + PAD, yy + 0.40, lw - 2 * PAD, 0.54, v, size=8.4, color=TEXT,
          line=1.40, anchor="m")
        yy += 1.14

    box(s, lx, 5.02, lw, 0.86, fill=PALE, line="CFE0F5", lw=0.6)
    T(s, lx + PAD, 5.02, lw - 2 * PAD, 0.86,
      "\u4ece\u300c\u80fd\u770b\u300d\u5230\u300c\u770b\u5f97\u66f4\u597d\u3001\u7528\u5f97\u66f4\u987a\u300d\uff1aAI \u628a\u53c2\u6570\u4f18\u52bf\u8f6c\u4e3a\u53ef\u611f\u77e5\u4f53\u9a8c\u3002",
      size=8.0, bold=True, color=NAVY, line=1.36, anchor="m")

    rx, rw = 6.86, 6.02
    bar(s, rx, 1.16, rw, "\u53f3\uff5cOS \u4ece\u5de5\u5177\u5347\u7ea7\u4e3a\u8d44\u4ea7", h=0.36, size=11.0)
    right = [("\u540e\u9500\u552e\u6536\u5165", "\u5e7f\u544a \u00b7 \u5185\u5bb9 \u00b7 \u6570\u636e \u00b7 \u7535\u5546", "01"),
             ("\u5e02\u573a\u5206\u5316", "\u4e2d\u56fd\u5b89\u5353\u751f\u6001\u9501\u5b9a\u7ea6 96%\uff1b\u5317\u7f8e\u96f6\u552e\u5546\u5e73\u53f0\uff08CastOS\u3001Fire TV\uff09\u5feb\u901f\u6e17\u900f\uff1b\u5176\u4ed6\u5730\u533a GTV \u4e0e VIDAA\u3001Tizen\u3001TiVo \u5168\u9762\u7ade\u4e89", "02"),
             ("\u6210\u672c\u53d8\u91cf", "\u5185\u5b58\u6da8\u4ef7\u63a8\u52a8 OS \u8f7b\u91cf\u5316\uff1a\u8f7b\u91cf OS \u9002\u914d\u66f4\u7ecf\u6d4e\u82af\u7247\uff0c\u540c\u65f6\u4fdd\u6301\u6d41\u7545\u7684 4K \u4f53\u9a8c", "03")]
    yy = 1.60
    for k, v, num in right:
        box(s, rx, yy, rw, 1.02, fill=WHITE, line=LINE_L)
        box(s, rx, yy, 0.045, 1.02, fill=BLUE)
        T(s, rx + PAD, yy + 0.12, rw - 2 * PAD - 0.44, 0.24, k, size=9.2, bold=True, color=NAVY, anchor="m")
        T(s, rx + rw - PAD - 0.40, yy + 0.12, 0.40, 0.24, num, size=8.0, bold=True, color=BLUE_L,
          font="Times New Roman", align="r", anchor="m")
        T(s, rx + PAD, yy + 0.40, rw - 2 * PAD, 0.54, v, size=8.4, color=TEXT,
          line=1.40, anchor="m")
        yy += 1.14

    box(s, rx, 5.02, rw, 0.86, fill=PALE, line="CFE0F5", lw=0.6)
    T(s, rx + PAD, 5.02, rw - 2 * PAD, 0.86,
      "\u4ece\u4e00\u6b21\u6027\u786c\u4ef6\u5229\u6da6\uff0c\u8f6c\u5411\u53ef\u6301\u7eed\u7ecf\u8425\u7684\u7528\u6237\u8d44\u4ea7\u4e0e\u5e7f\u544a\u5206\u6210\u3002",
      size=8.0, bold=True, color=NAVY, line=1.36, anchor="m")

    box(s, 0.45, 6.14, 12.43, 0.66, fill=NAVY, line=None)
    T(s, 0.70, 6.14, 11.95, 0.66,
      "AI \u8ba9\u753b\u8d28\u4e0e\u4ea4\u4e92\u53ef\u88ab\u611f\u77e5\uff0cOS \u8ba9\u5e73\u53f0\u8d44\u4ea7\u53ef\u88ab\u7ecf\u8425\u2014\u2014\u4e24\u6761\u7ebf\u540c\u65f6\u62c9\u9ad8\u4ea7\u54c1\u4ef7\u503c\u3002",
      size=10.4, bold=True, color=WHITE, anchor="m")
    return s


def s09_apply(prs):
    s = new(prs)
    title(s, "08", "\u8bc4\u4f18\u7ef4\u5ea6\u4e00\uff1a\u5b9e\u9645\u5e94\u7528\u573a\u666f")

    # left: scenario flow (no photos available -> structured flow blocks)
    lx, lw = 0.45, 5.55
    panel(s, lx, 1.14, lw, 4.90, fill=WHITE, line=LINE_L)
    bar(s, lx, 1.14, lw, "\u4e09\u6bb5\u5f0f\u53ef\u590d\u7528\u5206\u6790\u6846\u67b6", h=0.34, size=10.2)

    steps = [("01", "\u533a\u57df OS \u683c\u5c40", "\u56db\u5927\u533a\u57df\u4efd\u989d\u4e0e\u6f14\u8fdb"),
             ("02", "\u7ec8\u7aef\u9700\u6c42\u6f14\u53d8", "\u753b\u8d28\u3001\u5c3a\u5bf8\u3001\u573a\u666f\u4e0e\u4ef7\u683c\u6743\u91cd"),
             ("03", "\u6280\u672f\u6f14\u8fdb\u8def\u7ebf", "Mini LED / RGB-Mini LED / AI")]
    yy = 1.66
    for num, k, v in steps:
        box(s, lx + PAD, yy, lw - 2 * PAD, 0.92, fill=PALE, line=None)
        T(s, lx + PAD + 0.18, yy, 0.60, 0.92, num, size=14, bold=True, color=BLUE_L,
          font="Times New Roman", anchor="m")
        T(s, lx + PAD + 0.82, yy + 0.18, 3.9, 0.26, k, size=10.2, bold=True, color=NAVY, anchor="m")
        T(s, lx + PAD + 0.82, yy + 0.48, 4.0, 0.26, v, size=7.8, color=GRAY, anchor="m")
        yy += 1.00

    hline(s, lx + PAD, 4.86, lw - 2 * PAD, LINE_L, 0.6)
    T(s, lx + PAD, 4.94, lw - 2 * PAD, 0.24, "\u8986\u76d6\u533a\u57df", size=8.0, bold=True,
      color=GRAY2, anchor="m")
    chips_row(s, lx + PAD, 5.22, lw - 2 * PAD, ["\u6b27\u6d32", "\u4e1c\u5357\u4e9a", "\u4e2d\u4e1c\u975e", "\u4e2d\u5357\u7f8e"],
              h=0.34, gap=0.10, size=8.4)
    T(s, lx + PAD, 5.68, lw - 2 * PAD, 0.22,
      "\u8986\u76d6\u533a\u57df\u4ea7\u54c1\u89c4\u5212\u3001\u5ba2\u6237\u6280\u672f\u4ea4\u6d41\u3001\u4ea7\u54c1\u5b9a\u4e49\u8bc4\u5ba1\u4e09\u4e2a\u73af\u8282",
      size=7.4, color=GRAY2, anchor="m")

    # right: what it supports
    rx, rw = 6.20, 6.68
    T(s, rx, 1.14, rw, 0.26, "\u76f4\u63a5\u652f\u6491\u7684\u4e94\u7c7b\u5224\u65ad", size=10.4, bold=True,
      color=NAVY, anchor="m")
    items = [("\u533a\u57df OS \u9009\u578b\u51b3\u7b56", "\u56db\u5927\u533a\u57df\u4efd\u989d\u4e0e\u6f14\u8fdb\u8def\u5f84\uff0c\u76f4\u63a5\u5bf9\u5e94\u5ba2\u6237\u65b9\u6848\u9009\u578b\u3002"),
             ("\u753b\u8d28\u4e0e\u97f3\u6548\u5bf9\u6807", "\u8d8a\u5357 V \u5ba2\u6237 AQ \u97f3\u6548\u8c03\u6821\uff0c\u5bf9\u6807\u65e5\u672c\u5b89\u6865 ONKYO\u3002"),
             ("Mini LED \u6280\u672f\u5bfc\u5165\u8bc4\u4f30", "\u4e3b\u4f53\u4e3b\u6d41\u8def\u5f84\u7684\u6210\u672c\u4e0e\u914d\u7f6e\u4e0b\u653e\u8282\u594f\u3002"),
             ("RGB / BGB-Mini LED \u9ad8\u7aef\u5361\u4f4d", "\u4e09\u8272 LED \u76f4\u53d1\u5149\u8def\u7ebf\u7684\u8272\u57df\u4e0e\u6210\u672c\u53d6\u820d\u3002"),
             ("AI \u753b\u8d28\u4e0e GTV 6.0 \u8ba4\u8bc1", "\u591a\u6a21\u6001\u4ea4\u4e92\u4e0e Gemini \u96c6\u6210\u7684\u8ba4\u8bc1\u9a8c\u8bc1\u8282\u70b9\u5224\u65ad\u3002")]
    yy = 1.50
    for k, v in items:
        box(s, rx, yy, rw, 0.84, fill=WHITE, line=LINE_L)
        box(s, rx, yy, 0.045, 0.84, fill=BLUE)
        T(s, rx + PAD, yy + 0.12, rw - 2 * PAD, 0.24, k, size=9.2, bold=True, color=DARK, anchor="m")
        T(s, rx + PAD, yy + 0.40, rw - 2 * PAD, 0.34, v, size=8.0, color=GRAY, line=1.34, anchor="m")
        yy += 0.92

    box(s, 0.45, 6.24, 12.43, 0.60, fill=NAVY, line=None)
    T(s, 0.70, 6.24, 11.95, 0.60,
      "\u4e00\u5957\u6846\u67b6\uff0c\u56db\u4e2a\u533a\u57df\uff0c\u4e94\u7c7b\u5224\u65ad\u2014\u2014\u4ece\u300c\u770b\u6570\u636e\u300d\u5230\u300c\u80fd\u51b3\u7b56\u300d\u3002",
      size=10.6, bold=True, color=WHITE, anchor="m")
    return s


def s10_value(prs):
    s = new(prs)
    title(s, "09", "\u8bc4\u4f18\u7ef4\u5ea6\u4e8c\uff1a\u4e1a\u52a1\u4ef7\u503c")
    quads = [
        ("\u51b3\u7b56\u652f\u6491", "01",
         "\u91cf\u5316\u5e73\u53f0\u7ade\u4e89\u53d8\u91cf\uff1aOS \u4efd\u989d\u6f14\u8fdb\u4e0e 2028 \u5e74\u533a\u57df\u8f6c\u6298\u70b9\u9884\u6d4b\uff0c\n\u4e3a\u9009\u578b\u4e0e\u8d44\u6e90\u914d\u7f6e\u63d0\u4f9b\u4f9d\u636e\u3002",
         "2028 \u5e74\u8f6c\u6298\u70b9"),
        ("\u7ecf\u8425\u4ef7\u503c", "02",
         "DDR \u4e0e\u5185\u5b58\u6da8\u4ef7\u5468\u671f\u4e0b\uff0c\u8f7b\u91cf OS \u5339\u914d\u7ecf\u6d4e\u82af\u7247\u65b9\u6848\uff0c\n\u76f4\u63a5\u652f\u6491\u6210\u672c\u4f18\u5316\u3002",
         "\u8f7b\u91cf OS \u964d\u672c"),
        ("\u6280\u672f\u4e0e\u4ea7\u54c1\u4ef7\u503c", "03",
         "\u660e\u786e Mini LED \u4e3a\u4e3b\u4f53\u3001RGB / BGB-Mini \u4e3a\u9ad8\u7aef\u7684\u5dee\u5f02\u5316\u5206\u5c42\u8def\u7ebf\uff0c\n\u6307\u5bfc\u9ad8\u7aef\u5361\u4f4d\u3002",
         "\u4e3b\u4f53 + \u9ad8\u7aef\u5206\u5c42"),
        ("\u6218\u7565\u4ef7\u503c", "04",
         "\u4f9d\u6258\u5168\u7403\u9762\u677f\u9f99\u5934\u4e0e ODM \u7b2c\u4e8c\u53cc\u91cd\u5730\u4f4d\uff0c\u4ee5\u4ea7\u54c1\u5206\u5c42\u3001\u6280\u672f\u5361\u4f4d\u3001\n\u533a\u57df\u5b9a\u5236\u3001\u670d\u52a1\u5347\u7ea7\u56db\u8def\u5f84\uff0c\u652f\u6491 2027 \u5e74\u8fdb\u5165\u5168\u7403 TV \u4ee3\u5de5\u5934\u90e8\u3002",
         "2027 \u5e74\u5934\u90e8\u76ee\u6807"),
    ]
    evid = ["四大区域 OS 份额与演进路径已形成可追溯底稿",
            "轻量 OS 在经济芯片上保持流畅 4K 体验",
            "Mini LED 与 RGB / BGB-Mini 已形成清晰的代际分层",
            "面板龙头 + ODM 第二，两条曲线同向发力"]
    for i, (k, num, v, tag) in enumerate(quads):
        col, row = i % 2, i // 2
        x = 0.45 + col * 6.24
        y = 1.14 + row * 2.56
        w, h = 6.19, 2.42
        box(s, x, y, w, h, fill=WHITE, line=LINE_L)
        box(s, x, y, w, 0.045, fill=BLUE)
        T(s, x + PAD, y + 0.20, 0.62, 0.34, num, size=15, bold=True, color=BLUE_L,
          font="Times New Roman", anchor="m")
        T(s, x + PAD + 0.66, y + 0.20, w - 2 * PAD - 0.66, 0.34, k, size=11.4, bold=True,
          color=NAVY, anchor="m")
        T(s, x + PAD, y + 0.58, w - 2 * PAD, 0.80, v, size=8.6, color=TEXT, line=1.52, anchor="m")
        box(s, x + PAD, y + 1.44, 0.055, 0.22, fill=BLUE_L)
        T(s, x + PAD + 0.14, y + 1.44, 0.52, 0.22, "证据", size=7.4, bold=True, color=GRAY2, anchor="m")
        T(s, x + PAD + 0.66, y + 1.44, w - 2 * PAD - 0.66, 0.22, evid[i], size=7.8, color=GRAY, anchor="m")
        hline(s, x + PAD, y + 1.80, w - 2 * PAD, LINE_L, 0.6)
        T(s, x + PAD, y + 1.92, w - 2 * PAD, 0.30, tag, size=8.2, bold=True, color=BLUE, anchor="m")

    box(s, 0.45, 6.44, 12.43, 0.40, fill=LIGHT, line=None)
    T(s, 0.65, 6.44, 12.0, 0.40,
      "\u56db\u7c7b\u4ef7\u503c\u540c\u65f6\u6210\u7acb\uff1a\u77ed\u671f\u770b\u9009\u578b\u4e0e\u6210\u672c\uff0c\u4e2d\u671f\u770b\u4ea7\u54c1\u5206\u5c42\uff0c\u957f\u671f\u770b\u5168\u7403\u4ee3\u5de5\u5730\u4f4d\u3002",
      size=8.6, bold=True, color=NAVY, anchor="m")
    return s


def s11_roadmap(prs):
    s = new(prs)
    title(s, "10", "\u8bc4\u4f18\u7ef4\u5ea6\u4e09\uff1a\u63a8\u5e7f\u60c5\u51b5\u4e0e\u843d\u5730\u8def\u5f84")

    T(s, 0.45, 1.10, 12.43, 0.26,
      "\u63a8\u5e7f\u8f7d\u4f53\uff1a\u300c\u533a\u57df\u683c\u5c40 \u2192 \u9700\u6c42\u6f14\u53d8 \u2192 \u6280\u672f\u8def\u7ebf \u2192 \u7b56\u7565\u5efa\u8bae\u300d\u56db\u6bb5\u5f0f\u6a21\u677f\uff0c\u53ef\u590d\u7528\u4e8e\u65b0\u5ba2\u6237\u3001\u65b0\u533a\u57df\u65b9\u6848\u8f93\u51fa\u3002",
      size=8.6, color=TEXT, anchor="m")

    data = [
        ("\u6b27\u6d32", "GTV + VIDAA \u53cc\u7cfb\u7edf",
         ["\u591a\u8bed\u8a00\uff1a\u82f1\u3001\u5fb7\u3001\u6cd5\u3001\u897f", "Netflix\u3001Prime\u3001Disney+ \u672c\u5730\u9002\u914d",
          "\u65e0\u5e7f\u544a\u7eaf\u51c0\u6a21\u5f0f"]),
        ("\u4e1c\u5357\u4e9a", "GTV + webOS \u517c\u5bb9\uff0c\u540c\u6b65 VIDAA",
         ["\u6cf0\u8bed\u3001\u8d8a\u5357\u8bed\u3001\u5370\u5c3c\u8bed\u9002\u914d", "\u4f4e\u4ef7\u5e94\u7528\u751f\u6001",
          "webOS \u8bbe\u5907\u57fa\u6570\u4f18\u52bf"]),
        ("\u4e2d\u4e1c\u975e", "coolita + whaletv\uff0c\u90e8\u5206 GTV",
         ["\u963f\u8bed\u3001\u82f1\u8bed\u53cc\u8bed", "\u4f4e\u5e26\u5bbd\u6d41\u5a92\u4f53\u4f18\u5316",
          "whaletv \u6388\u6743 400+ \u54c1\u724c"]),
        ("\u4e2d\u5357\u7f8e", "Roku \u5b9a\u5236\u7248",
         ["\u897f\u8bed\u3001\u8461\u8bed", "\u672c\u5730\u5185\u5bb9\u6df1\u5ea6\u878d\u5408",
          "\u4e0e GTV \u53cc\u5f3a\u683c\u5c40\u4e0b\u5dee\u5f02\u5316"]),
    ]
    insights = ["\u5f00\u653e\u751f\u6001 + \u9ad8\u7aef\u5b9a\u4f4d\uff0c\u4ee5\u5e73\u53f0\u5185\u5bb9\u5b8c\u6210\u4ef7\u503c\u5151\u73b0",
                "\u7f51\u7edc\u5e7f\u5ea6\u4e0e\u4e2d\u4f4e\u7aef\u6210\u672c\u4f18\u52bf\uff0c\u91cf\u4f18\u4e8e\u8d28",
                "\u5e26\u5bbd\u4e0e\u4ef7\u683c\u654f\u611f\uff0c\u6388\u6743\u6a21\u5f0f\u6700\u6613\u5feb\u901f\u94fa\u5f00",
                "\u53cc\u5f3a\u683c\u5c40\u4e0b\uff0c\u672c\u5730\u5185\u5bb9\u4e0e\u6e20\u9053\u662f\u7834\u5c40\u70b9"]
    cw, gap = 2.98, 0.16
    for i, (name, line1, bul) in enumerate(data):
        x = 0.45 + i * (cw + gap)
        y = 1.50
        box(s, x, y, cw, 3.30, fill=WHITE, line=LINE_L)
        bar(s, x, y, cw, name, h=0.38, size=12)
        T(s, x + PAD, y + 0.50, cw - 2 * PAD, 0.52, line1, size=8.2, bold=True, color=NAVY,
          line=1.34)
        hline(s, x + 0.14, y + 1.06, cw - 0.28, LINE_L, 0.6)
        yy = y + 1.18
        for b in bul:
            n = est_lines(b, cw - 0.50, 7.8)
            box(s, x + 0.18, yy + 0.08, 0.07, 0.07, fill=BLUE, shape=MSO_SHAPE.OVAL)
            T(s, x + 0.32, yy - 0.02, cw - 0.48, 0.20 * n + 0.08, b, size=7.8, color=TEXT, line=1.30)
            yy += 0.20 * n + 0.16
        box(s, x + 0.14, y + 2.46, cw - 0.28, 0.66, fill=PALE, line=None)
        T(s, x + 0.26, y + 2.46, cw - 0.52, 0.66, insights[i], size=7.4, color=NAVY, line=1.34,
          anchor="m")

    # progress nodes
    py = 5.02
    box(s, 0.45, py, 12.43, 0.98, fill=PALE, line="CFE0F5", lw=0.6)
    T(s, 0.65, py + 0.12, 1.4, 0.24, "\u5df2\u63a8\u8fdb\u8282\u70b9", size=8.6, bold=True, color=NAVY,
      anchor="m")
    T(s, 0.65, py + 0.38, 1.5, 0.44, "2025", size=17, bold=True, color=BLUE, anchor="m")
    nodes = [("\u8d8a\u5357 V \u5ba2\u6237", "AQ \u97f3\u6548\u8c03\u6821\uff0c\u5bf9\u6807 ONKYO"),
             ("GTV 6.0", "Gemini \u8ba4\u8bc1\u9a8c\u8bc1\u4e2d\uff0c\u6709\u671b\u5e26\u52a8\u5e02\u573a\u589e\u91cf"),
             ("\u56db\u6bb5\u5f0f\u6a21\u677f", "\u5df2\u5f62\u6210\uff0c\u53ef\u590d\u7528\u4e8e\u65b0\u5ba2\u6237\u65b0\u533a\u57df")]
    nx = 2.28
    nw = (12.43 - 1.98 - 0.30) / 3
    for i, (k, v) in enumerate(nodes):
        T(s, nx, py + 0.14, nw, 0.26, k, size=8.8, bold=True, color=DARK, anchor="m")
        T(s, nx, py + 0.44, nw, 0.42, v, size=7.6, color=GRAY, line=1.30)
        nx += nw + 0.20

    T(s, 0.45, 6.16, 12.43, 0.24,
      "\u53ef\u9644\u6750\u6599\uff1a\u533a\u57df OS \u5360\u6bd4\u56fe\u8868 \u00b7 \u5168\u7403 OS \u4efd\u989d\u6f14\u8fdb \u00b7 \u6280\u672f\u8def\u7ebf\u56fe \u00b7 \u9700\u6c42\u8c03\u7814\u6570\u636e\u9875",
      size=7.4, color=GRAY2, anchor="m")
    return s


def s12_conclusion(prs):
    s = new(prs)
    title(s, "11", "\u7ed3\u8bba\u4e0e\u5c55\u671b")
    rows = [
        ("\u5f62\u6001\u4e4b\u53d8", "TV \u7531\u300c\u89c6\u542c\u63a5\u6536\u5668\u300d\u8f6c\u578b\u4e3a\u300c\u5bb6\u5ead\u667a\u80fd\u4e2d\u67a2\u300d",
         "OS \u6210\u4e3a\u7ec8\u7aef\u6218\u7565\u589e\u503c\u5c42\uff0c\u51b3\u5b9a\u4e86\u5185\u5bb9\u5165\u53e3\u3001\u5e7f\u544a\u5206\u6210\u4e0e\u7528\u6237\u6570\u636e\u7684\u5f52\u5c5e\u3002"),
        ("\u7ade\u4e89\u4e4b\u53d8", "\u4ece\u300c\u54c1\u724c\u5bf9\u54c1\u724c\u300d\u5347\u7ea7\u4e3a\u300c\u54c1\u724c\u3001\u64cd\u4f5c\u7cfb\u7edf\u3001\u5185\u5bb9\u751f\u6001\u300d\u7684\u96c6\u7fa4\u8f83\u91cf",
         "\u5355\u4e00\u786c\u4ef6\u4f18\u52bf\u96be\u4ee5\u957f\u671f\u7ef4\u6301\uff0c\u7cfb\u7edf\u4e0e\u5185\u5bb9\u7684\u7ec4\u5408\u80fd\u529b\u6210\u4e3a\u5206\u6c34\u5cad\u3002"),
        ("\u6211\u4eec\u4e4b\u7b56", "\u300c\u5927\u800c\u5168\u3001\u7a81\u51fa\u91cd\u70b9\u9700\u6c42\u3001\u5206\u533a\u57df\u5b9a\u5236\u300d\u7684\u5dee\u5f02\u5316 OS \u751f\u6001\u7b56\u7565",
         "\u4f4e\u6d53\u5ea6 QD\u3001Mini LED \u6b65\u5165\u89c4\u6a21\u91cf\u4ea7\uff0c65 \u5bf8\u53ca\u4ee5\u4e0a\u8fc8\u5411\u666e\u53ca\u3002"),
    ]
    yy = 1.24
    for i, (k, lead, body) in enumerate(rows):
        box(s, 0.45, yy, 12.43, 1.44, fill=WHITE if i % 2 == 0 else LIGHT, line=LINE_L if i % 2 == 0 else None)
        box(s, 0.45, yy, 0.055, 1.44, fill=BLUE)
        T(s, 0.72, yy, 1.58, 1.44, k, size=12.2, bold=True, color=BLUE, anchor="m")
        T(s, 2.34, yy + 0.30, 10.26, 0.40, lead, size=11.4, bold=True, color=NAVY, anchor="m")
        T(s, 2.34, yy + 0.82, 10.26, 0.34, body, size=9.2, color=TEXT, anchor="m")
        yy += 1.58

    box(s, 0.45, 6.06, 12.43, 0.56, fill=NAVY, line=None)
    T(s, 0.70, 6.06, 11.95, 0.56,
      "\u4e0b\u4e00\u6b65\uff1a\u628a\u300c\u533a\u57df OS \u683c\u5c40 + \u9700\u6c42\u6f14\u53d8 + \u6280\u672f\u8def\u7ebf\u300d\u56fa\u5316\u4e3a\u5e74\u5ea6\u4ea7\u54c1\u89c4\u5212\u7684\u6807\u51c6\u8f93\u5165\u3002",
      size=10.0, bold=True, color=WHITE, anchor="m")
    return s


def s13_notes(prs):
    s = new(prs)
    title(s, "12", "说明与数据来源")
    panel(s, 0.45, 1.16, 6.05, 4.98, fill=LIGHT, line=None)
    T(s, 0.45 + PAD, 1.34, 5.55, 0.28, "本页可在评审现场补充", size=10.0, bold=True,
      color=NAVY, anchor="m")
    T(s, 0.45 + PAD, 1.74, 5.56, 0.86,
      "以下内容在原文中未展开，可作为评审现场的补充说明：各区域实际导入客户数量、"
      "出货规模、平台合作协议等量化推广结果。", size=8.8, color=TEXT, line=1.50)

    hline(s, 0.45 + PAD, 2.88, 5.55, "DCDCDC", 0.6)
    T(s, 0.45 + PAD, 3.06, 5.55, 0.26, "建议补充的四项口径", size=9.0, bold=True,
      color=NAVY, anchor="m")
    supp = [("各区域实际导入客户数量", "已合作客户数、在谈客户数"),
            ("分区域出货规模与增速", "2025 出货量与同比增速"),
            ("平台合作协议与授权条款", "合作平台、授权范围与分成比例"),
            ("客户验证与评审回执", "样机验证结论与客户评分")]
    yy = 3.46
    for k, v in supp:
        box(s, 0.45 + PAD + 0.02, yy + 0.10, 0.08, 0.08, fill=BLUE, shape=MSO_SHAPE.OVAL)
        T(s, 0.45 + PAD + 0.22, yy, 2.62, 0.26, k, size=8.4, color=TEXT, anchor="m")
        T(s, 0.45 + PAD + 2.92, yy, 2.60, 0.26, v, size=8.0, color=GRAY, anchor="m")
        yy += 0.66

    rx, rw = 6.86, 6.02
    panel(s, rx, 1.16, rw, 4.98, fill=WHITE, line=LINE_L)
    bar(s, rx, 1.16, rw, "数据来源", h=0.34, size=10.4)
    src = [("Omdia", "全球 TV 出货与操作系统份额"),
           ("Counterpoint", "区域市场份额与品牌格局"),
           ("Parks Associates", "家庭使用场景与消费行为"),
           ("Pixelate", "画质与技术路线参数"),
           ("2025 年消费者调研", "购买决策因素与使用场景占比")]
    yy = 1.72
    for k, v in src:
        T(s, rx + PAD, yy, 1.92, 0.30, k, size=9.0, bold=True, color=NAVY, anchor="m")
        T(s, rx + PAD + 2.02, yy, rw - 2 * PAD - 2.02, 0.30, v, size=8.4, color=GRAY, anchor="m")
        hline(s, rx + PAD, yy + 0.44, rw - 2 * PAD, "EDEDED", 0.5)
        yy += 0.62

    box(s, rx + PAD, 5.14, rw - 2 * PAD, 0.80, fill=PALE, line=None)
    T(s, rx + PAD + 0.16, 5.18, rw - 2 * PAD - 0.32, 0.72,
      "口径说明：部分数据为行业机构公开口径与公司内部调研整理，\n具体口径以各来源最新发布为准。",
      size=7.6, color=NAVY, line=1.40, anchor="m")

    T(s, 0.45, 6.40, 12.43, 0.24,
      "说明：本页为可选页，若现场时间不足可直接跳过；数据均取自公开发布与内部调研整理。",
      size=7.6, color=GRAY2, anchor="m")
    return s