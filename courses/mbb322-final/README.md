# MBB 322 final exam (Lectures 1 to 15 so far)

The live course. It grew out of `courses/mbb322-mt2`, which stays as the midterm 2 snapshot.

## What's published

| Thing | Where | Built by |
|---|---|---|
| Final guide | https://claude.ai/artifact/384TtCv1LYaSUgLPE1eHD5 | `make guide` → `out/index.html` (+ `out/slides/`) |
| Lesson Path | https://claude.ai/artifact/QJ5hgFJm96cb1Yp16pwi67 | `make lessons` → `out/lessons/mbb322-lesson-path.html` |
| MT2 deck (L5 to L11, cards.txt) | `MBB322_Midterm2_Anki.apkg` | `make anki` |
| L1 to L4 deck | `MBB322_L1-L4_Anki.apkg` | `make kdecks` (KDECKS[0]) |
| L12 to L15 + MT2 polish deck | `MBB322_Final_L12-L15_MT2polish.apkg` | `make kdecks` (KDECKS[1]) |
| Midterm 1 guide and review (old) | https://claude.ai/artifact/AyEaqVLCveWgQ9tFHTqQhE, https://claude.ai/artifact/FXDGzNcspS9fzF6NdRGCZv | copies in `recovery/` |
| MT2 morning 20-minute sheet | https://claude.ai/artifact/HAH5gVeT1tDh3zeGC9pmJe | copy in `snapshots/` |

Publish the guide and the app to the same artifact URLs so links and Lesson Path progress (stored under the `mbb322` slug) carry over. When republishing, upload only `index.html` plus any new `slides/*.jpg`; the artifact keeps the files you don't list.

## Rebuild from a fresh clone

```bash
pip install -r requirements.txt --break-system-packages
export COURSE=courses/mbb322-final
# put the slide PDFs in source/ as L1.pdf ... L15.pdf (gitignored, never commit them)
make slides            # renders every slide image the guide and decks use
make lessons check     # guide + Lesson Path
make kdecks            # L1-L4 and L12-L15 decks (needs tesseract for the image occlusion OCR)
make anki              # the MT2 cards.txt deck
```

The Dec 1 rebuild matched the published versions exactly: same lessons, cards and quick checks per lecture, and every Anki note has the same ID and the same fields, so re-importing updates cards in place.

## Where things live

- `guide/` One Markdown file per section. `00c_mt1.md` and `00d_mt2.md` are the "what each midterm taught us" sections (MT2: every written question with her marking points, the written-answer formula, and comparison tables across the course). `01` to `04` came from the midterm 1 guide, `12` to `15` were written from her slides.
- `anki/cards.txt` + `v3_*.py` The MT2 deck (unchanged from mbb322-mt2).
- `anki/mt1_l1_l2.py`, `mt1_l3_l4.py`, `final_l12_l13.py`, `final_l14.py`, `final_l15.py`, `final_polish.py` K-format cards (see `engine/anki/build_kdeck.py`). Only append; the cloze text is the note ID.
- `anki/checks_mt1.py` Quick checks for L1 to L4 in the Lesson Path. The L12 to L15 quick checks reuse the K-format cards (course.py `EXTRA_CHECKS`).
- `anki/io_slides_mt1.py`, `io_slides_final.py` Image occlusion targets on her slide figures (OCR) and on the guide's diagrams.
- `content/diagrams_mt1.py` The 13 midterm 1 SVG diagrams. `content/glossary.py` Every tap-to-define term, L1 to L15.
- `snapshots/` The published guide and Lesson Path HTML as of Nov 23 (a backup; the build regenerates them).
- `recovery/` The midterm 1 guide and review pages, and the scripts that converted the MT1 guide into `guide/01-04`.

## Open items

- Final exam date: set `EXAM` (and optionally `PLAN`) in course.py to show the countdown.
- L12 to L15 boss levels are empty until she posts practice questions for this unit. Add them to `guide/98_practice.md` as `(Her Qn, L12)` etc.
- Apoptosis transcript part 2: add anything she says that isn't on the slides.
- The real midterm 2 questions could not be added as a practice set (blocked during writing). Their marking points are in `guide/00d_mt2.md`.

## Decisions to keep

- Ethan learns new lectures first, so the Lesson Path's "Next lesson" stays in the current lecture and only wraps back to L1 at the very end.
- Written answers are marked in pieces: outcome, molecule and mechanism, and the link. Cards and practice should model that.
- Writing style: docs/STYLE.md (no em dashes, plain English first, every term defined inline).
- NotebookLM video prompt: docs/NOTEBOOKLM_PROMPT.md.
