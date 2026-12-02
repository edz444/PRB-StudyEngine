"""Settings for MBB 322 (Cell Biology) final exam: the whole course, Lectures 1 to 18 so far. Grew out of courses/mbb322-mt2."""

SLUG = 'mbb322'                       # short id used in file names, media names and storage keys
INSTRUCTOR = 'Nancy'

# ---------- guide ----------
TITLE = 'MBB 322 Final Guide'
EYEBROW = 'MBB 322 · Final exam · Nancy'
GUIDE_MD = 'MBB322_Final_Study_Guide.md'          # Markdown export (DeepTutor, NotebookLM text)
NAV = [('story', 'Story'), ('threads', 'Threads'), ('toolkit', 'Ch 0 Toolkit'), ('mt1', 'MT1 lessons'), ('mt2', 'MT2 lessons'),
       ('l1', 'L1 Membranes'), ('l2', 'L2 ECM'), ('l3', 'L3 Junctions'), ('l4', 'L4 Signaling'),
       ('l5', 'L5 GPCRs'), ('l6', 'L6 Synapses'), ('l7', 'L7 Optogenetics'), ('l8', 'L8 RTKs'),
       ('l9', 'L9 Cancer I'), ('l10', 'L10 Cancer II'), ('l11', 'L11 Cancer III'),
       ('l12', 'L12 Apoptosis'), ('l13', 'L13 Cell cycle'), ('l14', 'L14 Cell cycle II'), ('l15', 'L15 Cell cycle III'),
       ('l16', 'L16 CDK4/6 drugs'), ('l17', 'L17 Stem cells I'), ('l18', 'L18 Stem cells II'),
       ('glossary', 'Glossary'), ('practice', 'Practice'), ('cheat', 'Cheat sheet')]
LAB_URL = 'https://claude.ai/artifact/3bbKhgTJsos4CqwyVsvP52'   # standalone Pathway Lab, optional
GUIDE_URL = 'https://claude.ai/artifact/384TtCv1LYaSUgLPE1eHD5' # published guide, linked from the app
M3D_NAMES = {'na': 'Na+ channel: three states', 'axon': 'Action potential and myelin', 'syn': 'Synapse: calcium is the send button',
             'sarc': 'Sarcomere: Ca2+, troponin, tropomyosin', 'gp': 'G protein switch', 'opto': 'ChR2 vs halorhodopsin',
             'met': 'Benign vs malignant: the basal lamina'}
DEEPTUTOR_SKIP = ['## What midterm 1', '## What midterm 2', '## Practice in her style']   # sections left out of the DeepTutor copy

# ---------- lesson app ----------
APP_TITLE = 'MBB 322 Lesson Path'
APP_EYEBROW = 'MBB 322 · Final exam · Lectures 1 to 18'
EXAM = None          # final exam date not set yet, e.g. '2026-12-10T08:30'; None hides the countdown
PLAN = []            # optional day plan, same shape as courses/mbb322-mt2
LECS = [('l1', 'L1', 'Membranes', 'The wall around the cell'), ('l2', 'L2', 'ECM', 'The stuff outside cells'),
        ('l3', 'L3', 'Junctions', 'How cells hold on'), ('l4', 'L4', 'Signaling', 'How cells talk'),
        ('l5', 'L5', 'GPCRs', 'The doorbell and the switch'), ('l6', 'L6', 'Synapses', 'Wires, sparks and muscle'),
        ('l7', 'L7', 'Optogenetics', 'A light switch for neurons'), ('l8', 'L8', 'RTKs', 'Grow signals and the Ras relay'),
        ('l9', 'L9', 'Cancer I', 'What a cancer cell is'), ('l10', 'L10', 'Cancer II', 'Causes and gas pedals'),
        ('l11', 'L11', 'Cancer III', 'Brakes, Wnt and TGFβ'), ('l12', 'L12', 'Apoptosis', 'The tidy self-destruct'),
        ('l13', 'L13', 'Cell cycle', 'The engine and its keys'), ('l14', 'L14', 'Cell cycle II', 'Switching on mitosis'),
        ('l15', 'L15', 'Cell cycle III', 'G1, S phase and checkpoints'),
        ('l16', 'L16', 'CDK4/6 drugs', 'Turning the cell cycle into a cancer drug'),
        ('l17', 'L17', 'Stem cells I', 'Adult stem cells and their niches'),
        ('l18', 'L18', 'Stem cells II', 'ES cells, iPS cells and organoids')]
BADGE = {'l1': 'Membrane Mapper', 'l2': 'Matrix Builder', 'l3': 'Junction Joiner', 'l4': 'Signal Starter',
         'l5': 'Signal Switcher', 'l6': 'Spark Runner', 'l7': 'Light Wizard', 'l8': 'Relay Racer',
         'l9': 'Tumor Tracker', 'l10': 'Pedal Detective', 'l11': 'Brake Master', 'l12': 'Demolition Expert',
         'l13': 'Cycle Keeper', 'l14': 'Mitosis Master', 'l15': 'Checkpoint Guard',
         'l16': 'Drug Designer', 'l17': 'Stem Seeker', 'l18': 'Cell Reprogrammer'}
# Extra quick-check sources for lectures that have no cards.txt section (modules in anki/).
# A module with C = [(lec_id, cloze, explanation, hook)] or CARDS = [dict(lec=N, c=..., e=..., hook=...)].
EXTRA_CHECKS = [('checks_mt1', 1001), (['final_l12_l13', 'final_l14', 'final_l15', 'final_l16_l18'], 2001)]
TRAP_SECTION = 'Nancy-style trap'      # cards.txt section whose cards can join any lecture's checks

# ---------- Anki ----------
DECK_ROOT = 'MBB 322::Midterm 2'
DECK_NAMES = {5: 'L05 GPCRs', 6: 'L06 Synaptic signaling', 7: 'L07 Optogenetics', 8: 'L08 RTKs', 9: 'L09 Cancer I',
              10: 'L10 Cancer II', 11: 'L11 Cancer III', 0: 'L00 Exam strategy and MT1 review'}
APKG = 'MBB322_Midterm2_Anki.apkg'
TAGS = ['MBB322', 'midterm2']
# Keep these IDs fixed once a deck has been imported, so re-imports update cards in place.
MODEL_ID, IO_MODEL_ID = 1607392320, 1607392330
DECK_ID_BASE, IO_DECK_ID_BASE = 2059400200, 2059400300
GUID_TAG, IO_GUID_TAG = 'mbb322-mt2-v2', 'mbb322-io'
WORDING_FILES = ['v3_l5', 'v3_l6', 'v3_l7', 'v3_l8', 'v3_l9', 'v3_l10', 'v3_l11', 'v3_prac']   # plain back + instructor wording per card
TRAP_CARDS = (126, 139)       # card numbers tagged nancy_trap
REVIEW_CARDS = (140, 145)     # card numbers tagged MT1_review (no lecture deck)

# ---------- NotebookLM PDFs ----------
NOTEBOOKLM = [('toolkit', 'L00_Background_toolkit', 'Background toolkit (read before any lecture)'),
              ('l5', 'L05_GPCRs', 'Lecture 5: G protein coupled receptors'), ('l6', 'L06_Synaptic_signaling', 'Lecture 6: Synaptic signaling and neurons'),
              ('l7', 'L07_Optogenetics', 'Lecture 7: Optogenetics'), ('l8', 'L08_RTKs', 'Lecture 8: Receptor tyrosine kinases'),
              ('l9', 'L09_Cancer_I', 'Lecture 9: Cancer I'), ('l10', 'L10_Cancer_II', 'Lecture 10: Cancer II'), ('l11', 'L11_Cancer_III', 'Lecture 11: Cancer III')]
LEC_TAGS = {5: 'L5_GPCRs', 6: 'L6_Synapses', 7: 'L7_Optogenetics', 8: 'L8_RTKs', 9: 'L9_Cancer_I', 10: 'L10_Cancer_II', 11: 'L11_Cancer_III'}

PRACTICE_TAG = 'her_practice_set'   # Anki tag for cards written from her practice set (wording entries with a 'lec' key)

# ---------- final-exam decks (K-format card files, built by engine/anki/build_kdeck.py) ----------
# The MT2 deck above (cards.txt) stays as it was. These decks sit under MBB 322::Final.
KDECKS = [
    dict(apkg='MBB322_L1-L4_Anki.apkg', modules=['mt1_l1_l2', 'mt1_l3_l4'], io='io_slides_mt1',
         names={1: 'L01 Membranes', 2: 'L02 ECM and integrins', 3: 'L03 Junctions and adhesion', 4: 'L04 Intro to signaling'},
         deck_id_base=2059400500, io_deck_id_base=2059400600, io_guid_tag='mbb322-io-mt1',
         tags=['MBB322', 'final', 'MT1_lectures'], lec_tags={1: 'L1_Membranes', 2: 'L2_ECM', 3: 'L3_Junctions', 4: 'L4_Signaling'}),
    dict(apkg='MBB322_Final_L12-L18.apkg', modules=['final_l12_l13', 'final_l14', 'final_l15', 'final_l16_l18'], polish='final_polish', io='io_slides_final',
         names={12: 'L12 Apoptosis', 13: 'L13 Cell cycle', 14: 'L14 Cell cycle II', 15: 'L15 Cell cycle III',
                16: 'L16 CDK4/6 and cancer', 17: 'L17 Stem cells I', 18: 'L18 Stem cells II'},
         deck_id_base=2059400400, io_deck_id_base=2059400600, io_guid_tag='mbb322-io-final', polish_deck=('MT2 polish', 2059400499),
         tags=['MBB322', 'final'], lec_tags={12: 'L12_Apoptosis', 13: 'L13_Cell_cycle', 14: 'L14_Cell_cycle_II', 15: 'L15_Cell_cycle_III',
                16: 'L16_CDK4_6', 17: 'L17_Stem_cells_I', 18: 'L18_Stem_cells_II'}),
]
KDECK_ROOT = 'MBB 322::Final'
KDECK_GUID_TAG = 'mbb322-final'      # genanki.guid_for(KDECK_GUID_TAG, cloze): never change, or re-imports duplicate
