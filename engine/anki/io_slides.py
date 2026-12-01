"""Image occlusion from the instructor's real slide figures (OCR) and the guide's own SVG diagrams.

    COURSE=courses/<name> python engine/anki/io_slides.py io_slides_mt1

Reads anki/<module>.py: SLIDES (OCR label boxes) and SVG (io/lines.json label boxes). Writes the masked
front/back images and build/io_<module>/cards.json, which engine/anki/build_kdeck.py packs.
Needs source/L<n>.pdf for each slide figure and tesseract on the PATH. Covered labels: amber boxes;
the asked label: a red box with "?" on the front and an outline on the back.
"""
import csv, json, os, re, sys, glob, subprocess, tempfile, importlib
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common import COURSE, BUILD
from PIL import Image, ImageDraw, ImageFont

mod = importlib.import_module(sys.argv[1])
OUT = BUILD / f'io_{sys.argv[1]}'; OUT.mkdir(parents=True, exist_ok=True)
OCR = BUILD / 'ocr'; OCR.mkdir(exist_ok=True)
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
font = ImageFont.truetype(FONT, 30) if os.path.exists(FONT) else ImageFont.load_default()
AMBER, RED = (244, 196, 120), (228, 87, 46)
def norm(w): return re.sub(r'[^a-z0-9α-ω\-]', '', w.lower())
cards, problems = [], []

def mask(base, boxes, hide, k, pad):
    fr, bk = base.copy(), base.copy(); df, db = ImageDraw.Draw(fr), ImageDraw.Draw(bk)
    for j, (_, rr) in enumerate(boxes):
        for r in rr:
            r = pad(r)
            if j == k: df.rounded_rectangle(r, 6, fill=RED); db.rounded_rectangle(r, 6, outline=RED, width=5)
            else: df.rounded_rectangle(r, 6, fill=AMBER); db.rounded_rectangle(r, 6, fill=AMBER)
    for r in hide:
        df.rounded_rectangle(pad(r), 6, fill=AMBER); db.rounded_rectangle(pad(r), 6, fill=AMBER)
    rects = boxes[k][1]
    x0 = min(r[0] for r in rects); y0 = min(r[1] for r in rects); x1 = max(r[2] for r in rects); y1 = max(r[3] for r in rects)
    df.text(((x0 + x1) / 2, (y0 + y1) / 2), '?', fill='white', font=font, anchor='mm')
    return fr, bk

# ---------- slide figures ----------
for sid, sp in getattr(mod, 'SLIDES', {}).items():
    L, p = sid[1:].split('-')
    png = OCR / f'{sid}.png'
    if not png.exists():
        d = tempfile.mkdtemp()
        subprocess.run(['pdftoppm', '-r', '220', '-f', p, '-l', p, '-png', str(COURSE / 'source' / f'L{L}.pdf'), f'{d}/s'], check=True)
        os.replace(glob.glob(f'{d}/s*.png')[0], png)
    if not (OCR / f'{sid}.tsv').exists():
        subprocess.run(['tesseract', str(png), str(OCR / sid), '--psm', '11', 'tsv'], check=True, capture_output=True)
    rows = [r for r in csv.DictReader(open(OCR / f'{sid}.tsv'), delimiter='\t', quoting=csv.QUOTE_NONE) if r['text'] and r['text'].strip()]
    W = [(norm(r['text']), int(r['left']), int(r['top']), int(r['width']), int(r['height'])) for r in rows]
    im0 = Image.open(png).convert('RGB'); Wd, Ht = im0.size
    cx0, cy0, cx1, cy1 = [int(v * s) for v, s in zip(sp['crop'], (Wd, Ht, Wd, Ht))]
    used = set()
    def find(phrase):
        toks = [norm(t) for t in phrase.split() if norm(t)]
        for i in range(len(W)):
            if any((i + q) in used for q in range(len(toks))): continue
            if all(i + q < len(W) and W[i + q][0] == toks[q] for q in range(len(toks))):
                ws = W[i:i + len(toks)]
                if not all(cx0 <= w[1] and w[1] + w[3] <= cx1 and cy0 <= w[2] and w[2] + w[4] <= cy1 for w in ws): continue
                for q in range(len(toks)): used.add(i + q)
                return [(w[1], w[2], w[1] + w[3], w[2] + w[4]) for w in ws]
        problems.append((sid, phrase)); return []
    T = [(ans, sum((find(ph) for ph in phs), [])) for ans, phs in sp['targets']]
    Hd = sum((find(ph) for ph in sp['hide']), [])
    T = [(a, b) for a, b in T if b]
    for k, (ans, _) in enumerate(T):
        fr, bk = mask(im0, T, Hd, k, lambda r: (r[0] - 6, r[1] - 5, r[2] + 6, r[3] + 5))
        names = []
        for im, tag in ((fr, 'q'), (bk, 'a')):
            im = im.crop((cx0, cy0, cx1, cy1))
            if im.width > 1100: im = im.resize((1100, int(im.height * 1100 / im.width)))
            fn = f'mbb322_io_{sid}_{k + 1}_{tag}.jpg'; im.save(OUT / fn, quality=80); names.append(fn)
        cards.append({'fig': sid, 'lec': sp['lec'], 'title': sp['title'], 'answer': ans, 'front': names[0], 'back': names[1], 'n': k + 1, 'of': len(T)})

# ---------- the guide's own diagrams ----------
if getattr(mod, 'SVG', None):
    LJ = json.load(open(COURSE / 'io' / 'lines.json'))
    for fig, (lec, title, targets) in mod.SVG.items():
        lines = LJ[fig]['lines']; used = set(); boxes = []
        for ans, want in targets:
            bb = []
            for w in want:
                idx = next((i for i, l in enumerate(lines) if i not in used and l[0] == w), None)
                if idx is None: problems.append((fig, w)); continue
                used.add(idx); _, x, y, ww, hh = lines[idx]; bb.append((int((x - 4) * 2), int((y - 3) * 2), int((x + ww + 4) * 2), int((y + hh + 3) * 2)))
            if bb: boxes.append((ans, bb))
        base = Image.open(BUILD / 'io_png' / f'{fig}.png').convert('RGB')
        for k, (ans, _) in enumerate(boxes):
            fr, bk = mask(base, boxes, [], k, lambda r: r)
            names = []
            for im, tag in ((fr, 'q'), (bk, 'a')):
                im = im.resize((im.width * 3 // 4, im.height * 3 // 4)); fn = f'mbb322_io_{fig}_{k + 1}_{tag}.jpg'; im.save(OUT / fn, quality=82); names.append(fn)
            cards.append({'fig': fig, 'lec': lec, 'title': title, 'answer': ans, 'front': names[0], 'back': names[1], 'n': k + 1, 'of': len(boxes)})
json.dump(cards, open(OUT / 'cards.json', 'w'))
print(len(cards), 'occlusion cards ->', OUT, '; unmatched labels:', problems)
