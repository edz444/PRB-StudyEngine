"""Render every slide image a course refers to, from source/L<n>.pdf, into slides/ (gitignored).

Slide images are instructor material, so they are never committed. After a fresh clone, put the PDFs in
courses/<name>/source/ as L1.pdf, L2.pdf ... and run:

    COURSE=courses/<name> python engine/tools/render_needed_slides.py

It collects {{slide:Lx-p|...}} from guide/*.md, imgmap.py (cards.txt deck) and the img=(L, p) fields of
the K-format card modules listed in course.py KDECKS, then renders the missing ones (about 130 dpi,
trimmed, at most 1124 px wide).
"""
import os, re, sys, glob, subprocess, tempfile, importlib
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common import COURSE, SLIDES, CFG
from PIL import Image, ImageChops

need = set()
for f in glob.glob(str(COURSE / 'guide' / '*.md')):
    need |= {(int(a), int(b)) for a, b in re.findall(r'\{\{slide:L(\d+)-(\d+)\|', open(f, encoding='utf-8').read())}
try:
    need |= {v for v in importlib.import_module('imgmap').M.values() if v}
except ModuleNotFoundError:
    pass
for d in getattr(CFG, 'KDECKS', []):
    for mn in d['modules'] + ([d['polish']] if d.get('polish') else []):
        need |= {tuple(k['img']) for k in importlib.import_module(mn).CARDS if k.get('img')}
SLIDES.mkdir(exist_ok=True)
todo = sorted(x for x in need if not (SLIDES / f'L{x[0]}-{x[1]}.jpg').exists())
missing_pdf = set()
for L, p in todo:
    pdf = COURSE / 'source' / f'L{L}.pdf'
    if not pdf.exists():
        missing_pdf.add(L); continue
    d = tempfile.mkdtemp()
    subprocess.run(['pdftoppm', '-r', '130', '-f', str(p), '-l', str(p), '-jpeg', str(pdf), f'{d}/s'], check=True)
    im = Image.open(glob.glob(f'{d}/s*.jpg')[0]).convert('RGB')
    bb = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).convert('L').point(lambda v: 255 if v > 25 else 0).getbbox()
    if bb: im = im.crop((max(0, bb[0] - 12), max(0, bb[1] - 12), min(im.width, bb[2] + 12), min(im.height, bb[3] + 12)))
    if im.width > 1124: im = im.resize((1124, int(im.height * 1124 / im.width)))
    im.save(SLIDES / f'L{L}-{p}.jpg', quality=72)
print(f'{len(need)} slides referenced, {len(todo) - sum(1 for x in todo if x[0] in missing_pdf)} rendered now',
      ('; no PDF for lectures ' + ', '.join(map(str, sorted(missing_pdf)))) if missing_pdf else '')
