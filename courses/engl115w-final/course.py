"""Settings for ENGL 115W (Pop Culture in Poetry, Dr. Cornel Bogle, Fall 2026), final exam.
Weeks 1 and 3 to 12. Week 12 (the exam format and his model answers) comes first. Week 2 gets added when its slides arrive."""

SLUG = 'engl115w'                       # short id for file names, media names and saved progress
INSTRUCTOR = 'Dr. Bogle'
PRONOUN = 'he'                          # the app and guide say "his slide", "he asks"
LABELS = {'nancy': "Bogle's wording, decoded", 'exam': 'Likely on the final', 'she': 'He asked on the slide'}

# ---------- guide ----------
TITLE = 'ENGL 115W Final Guide'
EYEBROW = 'ENGL 115W · Pop Culture in Poetry · Dr. Bogle'
GUIDE_MD = 'ENGL115W_Final_Study_Guide.md'
NAV = [('story', 'Story'), ('l12', 'Exam'), ('toolkit', 'Toolkit'), ('l1', 'W1'), ('l3', 'W3'), ('l4', 'W4'), ('l5', 'W5'), ('l6', 'W6'),
       ('l7', 'W7'), ('l8', 'W8'), ('l9', 'W9'), ('l10', 'W10'), ('l11', 'W11'), ('glossary', 'Glossary'), ('practice', 'Practice')]
LAB_URL = ''
GUIDE_URL = 'https://claude.ai/artifact/B5zzdMjGyxWa2NUKP73RLr'                          # fill in after the guide is published
GUIDE_SUB = 'Every week as one story'     # subtitle on the app's Full guide button
M3D_NAMES = {}
DEEPTUTOR_SKIP = []

# ---------- lesson app ----------
APP_TITLE = 'ENGL 115W Lesson Path'
APP_EYEBROW = 'ENGL 115W · Final exam · Start with Week 12'
EXAM = None                             # final exam date is TBA; None hides the countdown
PLAN = []
LECS = [('l12', 'W12', 'The exam playbook', 'Format, model answers, Victor'),
        ('l1', 'W1', 'Close reading', 'Summary, observation, interpretation'),
        ('l3', 'W3', 'Apostrophe', 'Talking to Oprah and Uhura'),
        ('l4', 'W4', 'Voice and rhythm', 'Elvis and Ali, out loud'),
        ('l5', 'W5', 'Line and sentence', 'Barbie Chang and the line break'),
        ('l6', 'W6', 'Ode and desire', 'Praise, hunger and the turn'),
        ('l7', 'W7', 'Spectatorship', 'Laughing at Hollywood, greasy fingers'),
        ('l8', 'W8', 'Scripts and refusal', 'Dinosaurs and Spike Lee'),
        ('l9', 'W9', 'Address and memory', 'You, the screen self, the family'),
        ('l10', 'W10', 'Long sentences, praise', 'Jordan and an ordinary day'),
        ('l11', 'W11', 'Digital voice', 'Alexa and the worm')]
BADGE = {'l12': 'Exam Ready', 'l7': 'Wrong-Place Laugher', 'l8': 'Script Flipper', 'l9': 'Second Person', 'l10': 'Long Breath', 'l11': 'Five Hearts', 'l1': 'Close Reader', 'l3': 'Voice Thrower', 'l4': 'Rhythm Keeper', 'l5': 'Line Breaker', 'l6': 'Ode Maker'}
TRAP_SECTION = 'trap cards'

# ---------- Anki ----------
DECK_ROOT = 'ENGL 115W::Final'
DECK_NAMES = {1: 'W01 Close reading', 3: 'W03 Apostrophe, identification, representation', 4: 'W04 Voice, repetition, rhythm',
              5: 'W05 Line, sentence, syntax', 6: 'W06 Ode, praise, desire', 7: 'W07 Spectatorship, irony, visual detail',
              8: 'W08 Cultural scripts, refusal, audience', 9: 'W09 Address, memory, mediated identity', 10: 'W10 Extended syntax, metaphor, praise',
              11: 'W11 Digital language, voice, form, surveillance', 12: 'W12 Exam format and Victor', 0: 'W00 Essay and exam skills'}
APKG = 'ENGL115W_Final_Anki.apkg'
TAGS = ['ENGL115W', 'final']
# Fixed once imported, so re-imports update cards in place.
MODEL_ID, IO_MODEL_ID = 1832128210, 1691461085
DECK_ID_BASE, IO_DECK_ID_BASE = 2004825015, 2003667262
GUID_TAG, IO_GUID_TAG = 'engl115w-final', 'engl115w-io'
WORDING_FILES = ['wording_l1', 'wording_l3', 'wording_l4', 'wording_l5', 'wording_l6', 'wording_extra', 'wording_late']
TRAP_CARDS = (0, -1)
REVIEW_CARDS = (0, -1)

# ---------- NotebookLM ----------
NOTEBOOKLM = [('l12', 'W12_Exam_format_and_Victor', 'Week 12: The final exam and M Is for Michael Jackson'),
              ('l1', 'W01_Close_reading', 'Week 1: Close reading'),
              ('l3', 'W03_Apostrophe_identification_representation', 'Week 3: Apostrophe, identification, representation'),
              ('l4', 'W04_Voice_repetition_rhythm', 'Week 4: Voice, repetition, rhythm, performance'),
              ('l5', 'W05_Line_sentence_syntax', 'Week 5: Line, sentence, syntax, punctuation'),
              ('l6', 'W06_Ode_praise_desire', 'Week 6: Ode, praise, desire, tonal change'),
              ('l7', 'W07_Spectatorship', 'Week 7: Spectatorship, irony, visual detail'),
              ('l8', 'W08_Scripts_refusal', 'Week 8: Cultural scripts, refusal, race, audience'),
              ('l9', 'W09_Address_memory', 'Week 9: Address, memory, family, mediated identity'),
              ('l10', 'W10_Syntax_praise_grief', 'Week 10: Extended syntax, metaphor, praise, grief'),
              ('l11', 'W11_Digital_voice', 'Week 11: Digital language, voice, form, surveillance')]
