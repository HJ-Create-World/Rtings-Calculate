# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pptx import Presentation
from pptx.util import Inches
import pptb
from pptb import *
import pages_b1
from notes import NOTES

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

order = [pages_b1.s01_cover, pages_b1.s02_overview, pages_b1.s03_data,
         pages_b1.s04_os, pages_b1.s05_regions, pages_b1.s06_demand,
         pages_b1.s07_tech, pages_b1.s08_ai, pages_b1.s09_apply,
         pages_b1.s10_value, pages_b1.s11_roadmap, pages_b1.s12_conclusion,
         pages_b1.s13_notes]

for idx, fn in enumerate(order):
    s = fn(prs)
    chrome(s, wordmark=(fn is not pages_b1.s01_cover))
    if idx < len(NOTES):
        s.notes_slide.notes_text_frame.text = NOTES[idx]

cp = prs.core_properties
cp.title = "\u6b27\u4e9a\u5730\u533a TV \u4ea7\u54c1\u73b0\u72b6\u5206\u6790\u4e0e\u672a\u6765\u53d1\u5c55\u8d8b\u52bf"
cp.subject = "\u63a8\u8350\u8bc4\u4f18\u6848\u4f8b \u00b7 2025"
cp.author = "\u5218\u5f3a"

prs.save(OUT)
print("SAVED", os.path.getsize(OUT))