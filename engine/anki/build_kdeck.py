"""Build the K-format Anki decks listed in course.py KDECKS (cloze + slide image + image occlusion).

    COURSE=courses/<name> python engine/anki/build_kdeck.py          # every deck in KDECKS
    COURSE=courses/<name> python engine/anki/build_kdeck.py 1        # just KDECKS[1]

A K-format module (anki/<module>.py) has CARDS, a list of dicts made with K(lec, c, e, hook, nw, hu, trap, img):
    c     cloze text; the note ID comes from it, so never change a cloze once the deck is imported
    e     plain-English back            hook  memory hook          nw  how the instructor words it (her slides)
    hu    heads-up when her wording is harder than the idea, or ''
    trap  exam trap, or ''              img   (lecture, slide) for the slide image, or None
Run engine/anki/io_slides.py <io module> first when the deck has image occlusion. Same note types and
styling as the cards.txt deck (engine/anki/build_apkg.py), so both look identical in Anki.
"""
import re, os, sys, json, importlib
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common import COURSE, OUT, BUILD, SLIDES, CFG
import genanki

TEAL, ORANGE, AMBER = '#0e7490', '#c2410c', '#b45309'
NAME = getattr(CFG, 'INSTRUCTOR', 'the instructor')
model = genanki.Model(CFG.MODEL_ID, 'MBB322 Cloze v2 (slides, no scroll)', model_type=genanki.Model.CLOZE,
  fields=[{'name': 'Text'}, {'name': 'Back Extra'}],
  templates=[{'name': 'Cloze', 'qfmt': '{{cloze:Text}}', 'afmt': '{{cloze:Text}}<hr>{{Back Extra}}'}],
  css='.card{font-family:Arial,sans-serif;font-size:20px;text-align:left;color:black;background:white} .cloze{font-weight:bold;color:#0e7490} .nightMode .cloze{color:#38b2cc} img{max-width:100%;height:auto;border:1px solid #ccc;border-radius:6px}')
io_model = genanki.Model(CFG.IO_MODEL_ID, 'MBB322 Image Occlusion (baked masks)',
  fields=[{'name': 'Header'}, {'name': 'Front'}, {'name': 'Back'}, {'name': 'Answer'}, {'name': 'Extra'}],
  templates=[{'name': 'Occlusion', 'qfmt': "<div class='ioh'>{{Header}}</div><div class='ioq'>Name the part under the red box</div>{{Front}}",
              'afmt': "<div class='ioh'>{{Header}}</div><div class='ioa'>{{Answer}}</div>{{Back}}<div class='iox'>{{Extra}}</div>"}],
  css=".card{font-family:Arial,sans-serif;font-size:19px;text-align:left;color:black;background:white} .ioh{font-weight:bold;color:#0e7490;margin-bottom:4px} .ioq{color:#c2410c;font-size:15px;margin-bottom:8px} .ioa{background:#fde7df;border-left:4px solid #e4572e;padding:6px 10px;border-radius:4px;font-weight:bold;margin-bottom:8px} .iox{color:#666;font-size:13px;margin-top:6px} img{max-width:100%;height:auto;border:1px solid #ccc;border-radius:6px}")

def back(k, media):
    for f in ('c', 'e', 'hook', 'nw', 'hu', 'trap'):
        assert not re.search(r'[<>&\t]', k[f] or ''), (f, k[f])
    b = (f"<div style='color:{TEAL}'>{k['e']}</div><br>"
         f"<div><span style='color:{ORANGE};font-weight:bold'>Memory hook:</span> {k['hook']}</div>"
         f"<br><div style='background:#eef2ff;color:#1e1b4b;border-left:4px solid #4338ca;padding:6px 10px;border-radius:4px'>"
         f"<span style='color:#4338ca;font-weight:bold'>How {NAME} words it:</span> {k['nw']}")
    if k['hu']:
        b += f"<div style='margin-top:6px'><span style='color:#be123c;font-weight:bold'>Heads-up, her wording is harder than it needs to be:</span> {k['hu']}</div>"
    b += '</div>'
    if k['trap']:
        b += f"<br><div style='background:#f8ead2;color:#5a3405;border-left:4px solid {AMBER};padding:6px 10px;border-radius:4px'><span style='color:{AMBER};font-weight:bold'>Exam trap:</span> {k['trap']}</div>"
    if k['img']:
        L, p = k['img']; fn = f'{CFG.SLUG}_L{L}-{p}.jpg'; src = SLIDES / f'L{L}-{p}.jpg'
        assert src.exists(), f'{src} missing: run engine/tools/render_needed_slides.py'
        media[fn] = src
        b += f"<div style='margin-top:10px;font-size:13px;color:#666'>Lecture {L}, slide {p}</div><img src='{fn}'>"
    return b

def build(d):
    root = CFG.KDECK_ROOT; media = {}
    D = {k: genanki.Deck(d['deck_id_base'] + k, f'{root}::{v}') for k, v in d['names'].items()}
    IOD = {k: genanki.Deck(d['io_deck_id_base'] + k, f'{root}::{v}::Image occlusion') for k, v in d['names'].items()}
    seen = set(); n = 0
    cards = sum((importlib.import_module(m).CARDS for m in d['modules']), [])
    for k in cards:
        assert k['c'] not in seen, ('duplicate cloze', k['c']); seen.add(k['c']); n += 1
        tags = list(d['tags']) + [d['lec_tags'][k['lec']]] + (['has_trap'] if k['trap'] else []) + (['nancy_wording_harder'] if k['hu'] else []) + (['MT1_mistake'] if 'Midterm 1' in (k['trap'] or '') else [])
        D[k['lec']].add_note(genanki.Note(model=model, fields=[k['c'], back(k, media)], tags=tags, guid=genanki.guid_for(CFG.KDECK_GUID_TAG, k['c'])))
    decks = list(D.values())
    if d.get('polish'):
        pn, pid = d['polish_deck']; P = genanki.Deck(pid, f'{root}::{pn}'); decks.append(P)
        for k in importlib.import_module(d['polish']).CARDS:
            assert k['c'] not in seen, ('duplicate cloze', k['c']); seen.add(k['c']); n += 1
            tags = list(d['tags']) + ['mt2_polish', f"L{k['lec']}" if k['lec'] else 'exam_strategy'] + (['has_trap'] if k['trap'] else [])
            P.add_note(genanki.Note(model=model, fields=[k['c'], back(k, media)], tags=tags, guid=genanki.guid_for(CFG.KDECK_GUID_TAG, k['c'])))
    nio = 0
    if d.get('io'):
        cj = BUILD / f"io_{d['io']}" / 'cards.json'
        assert cj.exists(), f'{cj} missing: run engine/anki/io_slides.py {d["io"]}'
        for c in json.load(open(cj)):
            for f in (c['front'], c['back']): media[f] = cj.parent / f
            IOD[c['lec']].add_note(genanki.Note(model=io_model,
                fields=[f"{c['title']} ({c['n']} of {c['of']})", f"<img src='{c['front']}'>", f"<img src='{c['back']}'>", c['answer'],
                        "Amber boxes hide the other labels; the red box is this card's answer."],
                tags=list(d['tags'][:2]) + ['image_occlusion', d['lec_tags'][c['lec']]], guid=genanki.guid_for(d['io_guid_tag'], c['fig'], c['n'])))
            nio += 1
        decks += [x for x in IOD.values() if x.notes]
    pkg = genanki.Package(decks); pkg.media_files = [str(v) for v in media.values()]
    out = OUT / d['apkg']; pkg.write_to_file(str(out))
    print(f"{d['apkg']}: {n} cloze notes, {nio} occlusion notes, {len(media)} media, {out.stat().st_size // 1024} KB")

sel = [int(a) for a in sys.argv[1:]] or range(len(CFG.KDECKS))
for i in sel: build(CFG.KDECKS[i])
