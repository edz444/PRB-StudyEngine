"""SVG diagrams for {{fig:name}} markers. Colors come from CSS classes (fT teal, fO orange, fA amber, fG grey), so they work in light and dark."""
from dlib import D

FIGS = {}

def reg(name, title, caption):
    def deco(fn):
        FIGS[name] = (fn().svg(title), caption)
        return fn
    return deco

def ladder(d, rungs, x=40, w=520, top=26, h=62, gap=22):
    """Rungs listed bottom to top: (label, sub, cls)."""
    n = len(rungs)
    for i, (lab, sub, cls) in enumerate(rungs):
        y = top + (n - 1 - i) * (h + gap)
        d.box(x, y, w, h, "", cls)
        d.text(x + 18, y + 22, lab, "t", anchor="start", size=17, weight=700)
        d.text(x + 18, y + 44, sub, "t", anchor="start", size=13)
        if i < n - 1:
            d.arrow(x + w / 2, y - 2, x + w / 2, y - gap + 4)

@reg("ladder", "Summary, observation, interpretation as a ladder",
     "Climb all three rungs in every answer. Summary gets you started; interpretation is where the marks are.")
def _():
    d = D("ladder", 600, 290)
    ladder(d, [("1  Summary: what happens?", "Tourist: \"she lies about herself online\"", "fG"),
               ("2  Observation: what exact detail?", "Witness: avatars that look like \"anything but myself\"", "fA"),
               ("3  Interpretation: why does it matter?", "Detective: safety turns into erasing herself", "fT")])
    return d

@reg("thesis", "From topic to observation to argument",
     "His thesis ladder. A topic is a tag, an observation is a clue, an argument is a verdict someone could disagree with.")
def _():
    d = D("thesis", 600, 290)
    ladder(d, [("Topic: Identity", "Too broad. Nothing to point to yet.", "fG"),
               ("Observation", "The poem keeps changing how the speaker describes their identity.", "fA"),
               ("Argument", "Those shifting descriptions make identity seem unstable, not fixed.", "fT")])
    return d

@reg("yee", "Internet Safety in three steps",
     "The poem walks from a safety rule to a vanished self. The joke in the last line lands as a small death.")
def _():
    d = D("yee", 600, 170)
    xs = [20, 215, 410]
    labs = [("Safe", "Dad's rule: no real\nname, age, photos", "fG"),
            ("Erased", "avatars look like\n\"anything but myself\"", "fA"),
            ("\"Dead\"", "by her fake birthday:\n\"I'm dead, anyway\"", "fO")]
    for x, (a, b, c) in zip(xs, labs):
        d.box(x, 30, 170, 110, "", c)
        d.text(x + 85, 58, a, "t", size=20, weight=700)
        d.text(x + 85, 102, b, "t", size=13)
    d.arrow(192, 85, 213, 85); d.arrow(387, 85, 408, 85)
    return d

@reg("linebreak", "Reading a line break twice",
     "Read the line alone, then the whole sentence. If they say different things, that gap is the meaning.")
def _():
    d = D("linebreak", 600, 230)
    d.box(20, 20, 560, 56, "", "fA")
    d.text(40, 48, "Line alone:  \"...she belonged somewhere\"", "t", anchor="start", size=15)
    d.arrow(300, 80, 300, 100)
    d.box(20, 104, 560, 56, "", "fT")
    d.text(40, 132, "Read on:  \"...somewhere / else\"", "t", anchor="start", size=15)
    d.text(300, 196, "She belongs, then doesn't, on one line.", "t", size=15, weight=700)
    return d

@reg("devour", "Devour to eat: the same hunger turned around",
     "Doshi's first verb and last word are both about hunger. The direction flips from taking to being given to.")
def _():
    d = D("devour", 600, 200)
    d.box(20, 30, 230, 120, "", "fO")
    d.text(135, 60, "\"devour\"", "t", size=22, weight=700)
    d.text(135, 108, "opening, age 14\nshe takes: a crush\nas appetite", "t", size=13)
    d.box(350, 30, 230, 120, "", "fT")
    d.text(465, 60, "\"eat\"", "t", size=22, weight=700)
    d.text(465, 108, "ending, after the bird\nshe receives: to be\nfed and cared for", "t", size=13)
    d.arrow(255, 90, 345, 90)
    d.text(300, 76, "the turn", "t", size=12)
    d.text(300, 180, "\"I wanted\" (many wants)  becomes  \"what I'd wanted most\" (one want)", "t", size=13)
    return d

@reg("shortanswer", "The short-answer recipe: (a) 4 marks, (b) 6 marks",
     "His model answers follow this shape every time. (a) names and quotes; (b) splits the words apart, then stitches them together.")
def _():
    d = D("shortanswer", 600, 300)
    d.box(20, 20, 260, 260, "", "fA")
    d.text(150, 50, "(a)  4 marks", "t", size=19, weight=700)
    d.text(150, 92, "Name and Quote", "t", size=15, weight=700)
    d.text(150, 150, "1  device or detail\n+ exact quote\n\n2  second device\n+ its own quote", "t", size=14)
    d.box(320, 20, 260, 260, "", "fT")
    d.text(450, 50, "(b)  6 marks", "t", size=19, weight=700)
    d.text(450, 92, "Split and Stitch", "t", size=15, weight=700)
    d.text(450, 160, "word 1 suggests...\nword 2 suggests...\n\n\"Together, these...\"\n+ the question's big idea", "t", size=14)
    return d

@reg("compthesis", "A comparative thesis in three hinges",
     "Both (what they share), but where (how they split), which shows (why it matters). The last hinge is the reason a comparison needs.")
def _():
    d = D("compthesis", 600, 200)
    xs = [20, 215, 410]
    labs = [("Both...", "the shared move\nor subject", "fG"), ("but where...", "how each poem\ndoes it differently", "fA"), ("which shows...", "why the difference\nmatters", "fT")]
    for x, (a, b, c) in zip(xs, labs):
        d.box(x, 30, 170, 120, "", c)
        d.text(x + 85, 62, a, "t", size=19, weight=700)
        d.text(x + 85, 108, b, "t", size=13)
    d.arrow(192, 90, 213, 90); d.arrow(387, 90, 408, 90)
    d.text(300, 182, "One similarity, one difference, one quote from each poem.", "t", size=13)
    return d
