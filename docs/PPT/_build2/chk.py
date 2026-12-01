
import sys
from pptx import Presentation
from pptx.util import Inches
p = Presentation(r"D:\01_HJ_Work\00_Person\04_Project\08_Rtings-Calculate\docs\PPT\欧亚TV产品现状与趋势-2025.pptx")
print("slides", len(p.slides))
for i, s in enumerate(p.slides, 1):
    n = s.notes_slide.notes_text_frame.text if s.has_notes_slide else ""
    print(i, len(n), n.split(chr(10))[0][:40])
