#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
import os, json

doc = Document()
for s in doc.sections:
    s.top_margin = Cm(2.5)
    s.bottom_margin = Cm(2.5)
    s.left_margin = Cm(2.5)
    s.right_margin = Cm(2.5)

def mkp(text, font, size, bold=False, center=False, indent=False):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.LEFT
    run = p.add_run(text)
    run.font.name = font
    from lxml import etree
    rpr = run._element.find(qn('w:rPr'))
    if rpr is None:
        rpr = etree.SubElement(run._element, qn('w:rPr'))
    rf = rpr.find(qn('w:rFonts'))
    if rf is None:
        rf = etree.SubElement(rpr, qn('w:rFonts'))
    rf.set(qn('w:eastAsia'), font)
    run.font.size = Pt(size)
    run.bold = bold
    p.paragraph_format.line_spacing = Pt(25)
    if indent:
        p.paragraph_format.first_line_indent = Pt(size * 2)
    return p

T = lambda t: mkp(t, '宋体', 16, True, True)
H1 = lambda t: mkp(t, '宋体', 16, True, True)
H2 = lambda t: mkp(t, '宋体', 14, True)
B = lambda t: mkp(t, '宋体', 14, False, False, True)
A = lambda t: mkp(t, '楷体', 12, False, False, True)
K = lambda t: mkp(t, '黑体', 12, True)
I = lambda t: mkp(t, '宋体', 14, False, True)

script_dir = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(script_dir, 'report_content.json'), 'r', encoding='utf-8') as f:
    data = json.load(f)

for _ in range(3):
    doc.add_paragraph()
T(data['title'])
doc.add_paragraph()
for line in data['info']:
    I(line)
doc.add_paragraph()

H1('摘  要')
A(data['abstract'])
K(data['keywords'])
doc.add_paragraph()

for ch in data['chapters']:
    H1(ch['title'])
    for para in ch.get('paragraphs', []):
        B(para)
    for sub in ch.get('subsections', []):
        H2(sub['title'])
        for para in sub['paragraphs']:
            B(para)

H1('附  录')
for app in data['appendix']:
    H2(app['title'])
    for item in app['items']:
        B(item)

output_dir = r'C:\Users\86155\Documents\Codex\2026-08-05\1-2025-0-5\outputs'
os.makedirs(output_dir, exist_ok=True)
path = os.path.join(output_dir, '2025054208+李晓庆.docx')
doc.save(path)
print(f'OK: {path}')
