"""Diagrams for L13-L16: the cell cycle and CDK4/6 drugs."""
import math
from dlib import D
from diagrams_a import reg, FIGS


def chain(d, x0, y, labels, w=112, h=44, gap=34, cls="fT", links=None, size=13):
    xs = []
    for i, lab in enumerate(labels):
        x = x0 + i * (w + gap)
        c = cls[i] if isinstance(cls, (list, tuple)) else cls
        d.box(x, y, w, h, lab, c, size=size)
        xs.append(x)
    for i in range(len(labels) - 1):
        kind = links[i] if links else 'a'
        x1, x2 = xs[i] + w + 3, xs[i + 1] - 3
        if kind == 'a':
            d.arrow(x1, y + h / 2, x2, y + h / 2)
        elif kind == 'b':
            d.block(x1, y + h / 2, x2, y + h / 2)
    return xs


def arc(d, cx, cy, r, a0, a1, cls):
    def pt(a, rr):
        t = math.radians(a - 90)
        return cx + rr * math.cos(t), cy + rr * math.sin(t)
    ro, ri = r, r - 34
    x1, y1 = pt(a0, ro); x2, y2 = pt(a1, ro); x3, y3 = pt(a1, ri); x4, y4 = pt(a0, ri)
    big = 1 if a1 - a0 > 180 else 0
    d.raw(f'<path d="M{x1:.1f} {y1:.1f} A{ro} {ro} 0 {big} 1 {x2:.1f} {y2:.1f} L{x3:.1f} {y3:.1f} A{ri} {ri} 0 {big} 0 {x4:.1f} {y4:.1f} Z" class="{cls} sk"/>')
    return pt


def wraptext(d, x, y_top, width_chars, body, cls="t", size=12.5, lh=17):
    words = body.split(); lines = []; cur = ""
    for w in words:
        if len(cur) + len(w) + 1 <= width_chars:
            cur = (cur + " " + w).strip()
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    for i, ln in enumerate(lines):
        d.text(x, y_top + i * lh, ln, cls, anchor="start", size=size)
    return len(lines)


@reg("cc_wheel", "The cell cycle wheel",
     "Interphase (G1, S, G2) is most of the cycle; M is short. Cells can step out of G1 into G0 and rest. The checkpoints sit at the end of G1, the end of G2, and the middle of M.")
def _():
    d = D("wheel", 720, 340)
    cx, cy, r = 250, 172, 140
    segs = [(0, 150, "fT", "G1", "grow, check\nthe outside"), (150, 255, "fA", "S", "copy DNA"),
            (255, 325, "fG", "G2", "grow, check\nthe copying"), (325, 360, "fO", "M", "divide")]
    for a0, a1, cls, lab, _ in segs:
        pt = arc(d, cx, cy, r, a0, a1, cls)
        x, y = pt((a0 + a1) / 2, r - 17)
        d.text(x, y, lab, "t", size=15, weight=800)
    for a0, a1, cls, lab, job in segs:
        t = math.radians((a0 + a1) / 2 - 90)
        x, y = cx + 72 * math.cos(t), cy + 72 * math.sin(t)
        d.text(x, y, job, "tm", size=11)
    d.text(cx, cy, "interphase\n= G1 + S + G2", "t", size=12, weight=700)
    d.arrow(cx + 118, cy - 64, 470, 92, "arT", head="t")
    d.box(474, 64, 90, 52, "G0\nresting", "fG", size=13)
    d.arrow(474, 104, cx + 128, cy - 40, "arT", head="t", dash=True)
    d.text(616, 90, "no mitogens:\nstep out and rest", "tm", size=11)
    for ang, lab, y in [(150, "G1/S checkpoint", 190), (325, "G2/M checkpoint", 228), (342, "spindle checkpoint", 276)]:
        t = math.radians(ang - 90)
        x0, y0 = cx + (r + 6) * math.cos(t), cy + (r + 6) * math.sin(t)
        d.circle(x0, y0, 9, "", "fOs")
        d.line(x0, y0, 470, y, "ln", dash=True)
        d.text(476, y, lab, "t", anchor="start", size=12)
    d.text(476, 156, "checkpoints:", "tO", anchor="start", size=12, weight=700)
    return d


@reg("cc_dna_content", "Reading DNA content to find the phase",
     "Stain DNA and count cells by how much they hold: one peak at 2N (G1), a bigger-DNA peak at 4N (G2 and M), and cells in S spread between them.")
def _():
    d = D("dnac", 720, 290)
    d.line(70, 230, 650, 230, "thick"); d.line(70, 230, 70, 30, "thick")
    d.text(360, 268, "DNA per cell", "t", size=13)
    d.text(34, 130, "number\nof cells", "tm", size=12)
    d.raw('<path d="M80 228 C150 228 160 60 200 60 C240 60 250 200 290 206 C350 212 400 200 450 190 C480 186 500 120 530 120 C560 120 570 228 640 228" class="arT" fill="none"/>')
    d.text(200, 46, "G1 (2N)", "tT", size=13, weight=700)
    d.text(370, 180, "S (between)", "t", size=13, weight=700)
    d.text(530, 104, "G2 + M (4N)", "tT", size=13, weight=700)
    d.line(200, 230, 200, 238, "thick"); d.text(200, 248, "2N", "tm", size=12)
    d.line(530, 230, 530, 238, "thick"); d.text(530, 248, "4N", "tm", size=12)
    d.text(660, 60, "G2 and M look the\nsame here: use a\nmicroscope to tell\nthem apart", "tm", anchor="end", size=11)
    return d


@reg("cc_cdk_cyclin", "Cdks, cyclins and the waves of cyclin",
     "The Cdk is the engine and is always there; the cyclin is the key and comes and goes. Each cyclin class rises to start its own stage, then is removed so the next can take over.")
def _():
    d = D("cdkc", 720, 340)
    d.box(20, 24, 96, 56, "Cdk\nalone", "fG", size=13); d.text(68, 96, "off", "tm", size=12)
    d.arrow(124, 52, 160, 52)
    d.box(168, 24, 96, 56, "Cdk", "fG", size=13); d.circle(268, 52, 26, "cyclin", "fA", size=11)
    d.text(232, 96, "partly on", "tm", size=12)
    d.arrow(300, 52, 336, 52); d.text(318, 36, "CAK", "tm", size=11)
    d.box(344, 24, 96, 56, "Cdk", "fT", size=13); d.circle(444, 52, 26, "cyclin", "fA", size=11); d.P(392, 20)
    d.text(408, 96, "fully on", "tT", size=12, weight=700)
    d.text(566, 52, "Cdk = engine (always there)\ncyclin = key (comes and goes)", "t", size=12)
    y0 = 300
    d.line(40, y0, 690, y0, "thick")
    for x in [40, 210, 400, 560, 690]:
        d.line(x, y0, x, y0 + 6, "thick")
    for x, lab in [(125, "G1"), (305, "S"), (480, "G2"), (625, "M")]:
        d.text(x, y0 + 20, lab, "tm", size=12)
    d.raw(f'<path d="M60 {y0} C120 {y0} 150 160 200 160 C230 160 240 {y0} 270 {y0}" class="arT" fill="none"/>')
    d.raw(f'<path d="M170 {y0} C230 {y0} 260 150 330 150 C420 150 520 170 570 {y0}" class="arO" fill="none"/>')
    d.raw(f'<path d="M300 {y0} C400 {y0} 470 130 560 130 C600 130 610 {y0} 640 {y0}" class="arB" fill="none"/>')
    d.text(196, 146, "G1/S cyclin (E)", "tT", size=12)
    d.text(350, 136, "S cyclin (A)", "tO", size=12)
    d.text(575, 116, "M cyclin (B)", "t", size=12)
    d.text(380, 206, "cyclin level over time", "tm", size=11)
    return d


@reg("mcdk_switch", "Switching M-Cdk on: Wee1, CAK and Cdc25",
     "M-Cdk is built in G2 but held off by Wee1's inhibitory phosphate. Cdc25 removes it, and active M-Cdk then turns Cdc25 up and Wee1 down, so the switch flips all at once.")
def _():
    d = D("mcdk", 720, 330)
    d.box(40, 120, 110, 60, "Cdk1", "fG", size=14); d.circle(160, 150, 28, "cyclin B", "fA", size=10)
    d.circle(70, 108, 11, "P", "fT", size=11); d.text(70, 84, "CAK: activating", "tT", size=11)
    d.circle(118, 108, 11, "P", "fO", size=11); d.text(130, 62, "Wee1: inhibitory", "tO", size=11)
    d.text(110, 206, "stockpiled in G2\nbut OFF", "tm", size=12)
    d.arrow(200, 150, 300, 150)
    d.box(214, 108, 72, 30, "Cdc25", "fT", size=12); d.text(250, 176, "removes the\ninhibitory P", "tm", size=11)
    d.box(320, 120, 110, 60, "Cdk1", "fT", size=14); d.circle(440, 150, 28, "cyclin B", "fA", size=10)
    d.circle(350, 108, 11, "P", "fT", size=11)
    d.text(390, 206, "ON: mitosis\nstarts", "tT", size=13, weight=700)
    d.box(560, 40, 110, 40, "Cdc25", "fT", size=13); d.box(560, 220, 110, 40, "Wee1", "fO", size=13)
    d.path("M470 136 C510 110 520 70 556 62", "arT", head="t")
    d.text(500, 70, "turns on", "tT", size=11)
    d.raw('<path d="M470 164 C510 190 520 230 556 238" class="arO" fill="none" marker-end="url(#mcdk-bar)"/>')
    d.text(500, 236, "turns down", "tO", size=11)
    d.text(615, 150, "positive\nfeedback:\nall-or-none", "t", size=12, weight=700)
    return d


@reg("cohesin_condensin", "Cohesin glues, condensin packs",
     "Cohesin rings hold the two sister copies together from S phase until anaphase. Condensin coils each copy up tight for mitosis.")
def _():
    d = D("coh", 720, 260)
    d.box(10, 10, 345, 240, "", "panel", rx=12); d.box(365, 10, 345, 240, "", "panel", rx=12)
    d.text(182, 32, "Cohesin: glues the sisters", "tT", size=14, weight=700)
    d.text(537, 32, "Condensin: packs each one", "tO", size=14, weight=700)
    d.box(120, 60, 22, 160, "", "fG", rx=10); d.box(222, 60, 22, 160, "", "fG", rx=10)
    for y in (84, 130, 176):
        d.ellipse(182, y, 66, 11, "fTsolid")
    d.text(182, 236, "rings around both sisters", "tm", size=12)
    d.raw('<path d="M420 80 q20 -20 40 0 q20 20 40 0 q20 -20 40 0 q20 20 40 0" class="ln" fill="none"/>')
    d.text(500, 108, "long, loose DNA", "tm", size=11)
    d.arrow(500, 120, 500, 148)
    d.box(468, 152, 64, 66, "", "fO", rx=18)
    for y in (166, 184, 202):
        d.ellipse(500, y, 30, 7, "fOsolid")
    d.text(600, 186, "short, tight\nchromosome", "t", size=12)
    return d


@reg("kinetochore_tension", "Tension tells the cell an attachment is right",
     "When the two sisters are pulled toward opposite poles, the pull stretches the kinetochores and the grip holds. With no tension, Aurora-B loosens the grip so the cell can try again.")
def _():
    d = D("kt", 720, 280)
    d.box(10, 10, 345, 260, "", "panel", rx=12); d.box(365, 10, 345, 260, "", "panel", rx=12)
    d.text(182, 32, "Right: opposite poles", "tT", size=14, weight=700)
    d.text(537, 32, "Wrong: same pole", "tO", size=14, weight=700)
    for bx, ok in [(0, True), (355, False)]:
        d.circle(bx + 40, 140, 14, "", "fG"); d.circle(bx + 324, 140, 14, "", "fG")
        d.box(bx + 160, 100, 20, 80, "", "fG", rx=8); d.box(bx + 184, 100, 20, 80, "", "fG", rx=8)
        if ok:
            d.line(bx + 54, 140, bx + 158, 140, "arT"); d.line(bx + 206, 140, bx + 310, 140, "arT")
            d.text(bx + 182, 214, "pulled both ways = tension\ngrip stays (stable)", "tT", size=12)
        else:
            d.line(bx + 54, 134, bx + 158, 126, "arO")
            d.path(f"M{bx+54} 150 C{bx+120} 210 {bx+200} 210 {bx+204} 158", "arO", head=None)
            d.text(bx + 182, 230, "no tension: Aurora-B\nloosens grip, try again", "tO", size=12)
        d.text(bx + 40, 168, "pole", "tm", size=11); d.text(bx + 324, 168, "pole", "tm", size=11)
    return d


@reg("anaphase_trigger", "The anaphase trigger: APC/C, securin and separase",
     "APC/C with Cdc20 tags securin for removal. That frees separase, which opens the cohesin rings, and the sisters move apart. Removing cyclin B as well lets the cell leave mitosis.")
def _():
    d = D("ana", 720, 300)
    d.box(20, 40, 130, 50, "APC/C +\nCdc20", "fT", size=13)
    d.arrow(154, 65, 200, 65); d.text(176, 48, "tags", "tm", size=11)
    d.box(204, 40, 120, 50, "securin", "fA", size=13)
    d.arrow(328, 65, 374, 65); d.text(350, 48, "removed", "tm", size=11)
    d.box(378, 40, 130, 50, "separase\nfreed", "fT", size=13)
    d.arrow(512, 65, 558, 65); d.text(535, 48, "opens", "tm", size=11)
    d.box(562, 40, 136, 50, "cohesin\nrings", "fG", size=13)
    d.text(264, 108, "securin was holding separase back", "tm", size=11)
    d.box(80, 160, 18, 90, "", "fG", rx=8); d.box(102, 160, 18, 90, "", "fG", rx=8)
    for y in (184, 226):
        d.ellipse(100, y, 30, 8, "fTsolid")
    d.text(100, 268, "before", "tm", size=12)
    d.arrow(150, 205, 220, 205)
    d.box(260, 160, 18, 90, "", "fG", rx=8); d.box(330, 160, 18, 90, "", "fG", rx=8)
    d.arrow(258, 150, 236, 150, "arT", head="t"); d.arrow(350, 150, 372, 150, "arT", head="t")
    d.text(304, 268, "sisters move apart", "tT", size=12)
    d.box(450, 170, 240, 70, "APC/C also removes cyclin B\n= M-Cdk falls = leave mitosis", "fO", size=12)
    return d


@reg("g1_yeast_vs_mammal", "The G1 switch in yeast and in us",
     "Same logic, different names: a G1 Cdk adds phosphates to a brake protein, the brake lets go of a transcription factor, and that factor turns on the genes for S phase.")
def _():
    d = D("g1sw", 720, 250)
    d.text(14, 52, "yeast", "tm", anchor="start", size=13)
    d.text(14, 164, "mammal", "tm", anchor="start", size=13)
    chain(d, 84, 30, ["Cln3-Cdk1", "Whi5", "SBF", "G1/S genes"], w=122, gap=36, cls=["fT", "fO", "fA", "fG"], links=['b', 'b', 'a'])
    chain(d, 84, 142, ["cyclin D-\nCDK4/6", "Rb", "E2F", "S-phase genes"], w=122, gap=36, cls=["fT", "fO", "fA", "fG"], links=['b', 'b', 'a'], size=12)
    for x, lab in [(145, "the G1 Cdk"), (303, "the brake"), (461, "the switch-on\nfactor"), (619, "the output")]:
        d.text(x, 222, lab, "tm", size=12)
    return d


@reg("sic1_switch", "Sic1: why S phase starts suddenly",
     "S-Cdk is made early but held by Sic1. G1/S-Cdk must add six or more phosphates before SCF tags Sic1 for removal, so S-Cdk switches on all at once rather than slowly.")
def _():
    d = D("sic1", 720, 240)
    d.box(30, 70, 110, 50, "S-Cdk", "fG", size=14); d.box(30, 124, 110, 34, "Sic1", "fO", size=13)
    d.text(85, 184, "held OFF", "tm", size=12)
    d.arrow(150, 120, 230, 120); d.text(192, 96, "G1/S-Cdk", "tT", size=12)
    d.box(240, 104, 90, 34, "Sic1", "fO", size=13)
    for k in range(6):
        d.circle(250 + k * 14, 92 - (k % 2) * 10, 7, "P", "fTs", size=9)
    d.text(285, 160, "6+ phosphates", "tm", size=12)
    d.arrow(340, 120, 420, 120); d.text(382, 96, "SCF tags it", "t", size=12)
    d.cross(452, 121, 13); d.text(452, 160, "removed", "tO", size=12)
    d.arrow(478, 120, 540, 120)
    d.box(548, 95, 132, 50, "S-Cdk ON", "fT", size=14)
    d.text(614, 170, "DNA copying starts", "tT", size=12, weight=700)
    return d


@reg("licensing", "Copy DNA only once: licensing",
     "In G1, when Cdk is low, helicases are loaded at each origin. In S, S-Cdk fires them and also stops any reloading, so no origin can fire twice in one cycle.")
def _():
    d = D("lic", 720, 270)
    d.box(10, 10, 345, 250, "", "panel", rx=12); d.box(365, 10, 345, 250, "", "panel", rx=12)
    d.text(182, 32, "G1: Cdk low, load", "tT", size=14, weight=700)
    d.text(537, 32, "S: Cdk high, fire once", "tO", size=14, weight=700)
    d.line(30, 140, 335, 140, "thick")
    d.box(140, 116, 50, 22, "ORC", "fG", size=11)
    d.box(196, 112, 34, 26, "Mcm", "fT", size=10); d.box(196, 142, 34, 26, "Mcm", "fT", size=10)
    d.text(182, 204, "Cdc6 + Cdt1 load the Mcm\nhelicase = licensed", "t", size=12)
    d.line(385, 140, 520, 140, "thick")
    d.raw('<path d="M520 140 Q545 120 570 140 Q545 160 520 140" class="ln" fill="none"/>')
    d.line(570, 140, 690, 140, "thick")
    d.box(500, 66, 80, 32, "S-Cdk", "fO", size=12)
    d.text(537, 204, "origin fires; S-Cdk also stops\nCdc6 and Cdt1 reloading it", "t", size=12)
    return d


@reg("rb_e2f_loop", "From mitogen to S phase: Rb and E2F",
     "A mitogen turns on cyclin D. Cyclin D-CDK4/6 starts adding phosphates to Rb, E2F is partly freed, and E2F makes cyclin E. Cyclin E-Cdk2 adds more phosphates to Rb: a loop that makes the decision hard to reverse.")
def _():
    d = D("rbe2f", 720, 320)
    chain(d, 20, 30, ["mitogen", "Ras-MAPK", "Myc", "cyclin D"], w=120, gap=40, cls="fG")
    d.arrow(80 + 3 * 160, 76, 80 + 3 * 160, 112)
    d.box(500, 116, 160, 44, "cyclin D-CDK4/6", "fT", size=13)
    d.arrow(496, 138, 384, 172)
    d.box(250, 160, 130, 50, "Rb", "fO", size=14); d.box(250, 214, 130, 40, "E2F (held)", "fA", size=12)
    for k in range(3):
        d.circle(272 + k * 22, 152, 7, "P", "fTs", size=9)
    d.arrow(246, 234, 170, 234)
    d.box(40, 212, 126, 44, "E2F free", "fA", size=13)
    d.arrow(102, 210, 102, 150)
    d.box(30, 100, 150, 46, "cyclin E-Cdk2\n+ S-phase genes", "fT", size=12)
    d.path("M184 112 C230 92 272 112 300 152", "arT", head="t")
    d.text(232, 82, "more P on Rb:\npositive feedback", "tT", size=11)
    d.text(566, 250, "past this point the\ncell no longer needs\nthe mitogen\n(restriction point)", "t", size=12)
    return d


@reg("p53_arrest", "DNA damage: a fast stop and a long stop",
     "Damage is sensed by ATM and ATR. The fast stop: Chk kinases block Cdc25 right away. The long stop: p53 is freed from Mdm2, builds up, and makes p21, which holds the Cdks off until repair is done.")
def _():
    d = D("p53", 720, 320)
    d.box(20, 130, 120, 50, "DNA damage", "fO", size=13)
    d.arrow(144, 155, 184, 155)
    d.box(188, 130, 120, 50, "ATM / ATR", "fT", size=13)
    d.arrow(312, 145, 352, 80); d.arrow(312, 165, 352, 230)
    d.box(356, 56, 110, 44, "Chk1 / Chk2", "fT", size=12)
    d.block(470, 78, 530, 78)
    d.box(534, 56, 90, 44, "Cdc25", "fG", size=12)
    d.text(580, 30, "FAST stop (minutes)", "tT", size=12, weight=700)
    d.box(356, 208, 110, 44, "p53 freed\nfrom Mdm2", "fA", size=12)
    d.arrow(470, 230, 520, 230)
    d.box(524, 208, 70, 44, "p21", "fA", size=13)
    d.block(598, 230, 640, 230)
    d.box(644, 208, 66, 44, "Cdks", "fG", size=12)
    d.text(560, 286, "LONG stop (hours, needs new protein)", "tO", size=12, weight=700)
    d.text(412, 160, "P on p53", "tm", size=11)
    return d


@reg("sac_mad2", "The spindle checkpoint: wait for every chromosome",
     "Any kinetochore still unattached makes active Mad2, which holds Cdc20, so APC/C stays off. Only when the last chromosome attaches is Cdc20 freed to start anaphase.")
def _():
    d = D("sac", 720, 270)
    d.box(10, 10, 345, 250, "", "panel", rx=12); d.box(365, 10, 345, 250, "", "panel", rx=12)
    d.text(182, 32, "One kinetochore unattached", "tO", size=13, weight=700)
    d.text(537, 32, "All attached", "tT", size=14, weight=700)
    d.circle(58, 100, 18, "", "fO"); d.text(58, 134, "unattached", "tm", size=11)
    d.arrow(80, 100, 126, 100)
    d.box(130, 82, 80, 36, "Mad2", "fO", size=13)
    d.arrow(214, 100, 250, 100); d.text(232, 84, "holds", "tm", size=11)
    d.box(254, 82, 80, 36, "Cdc20", "fA", size=13)
    d.box(120, 170, 130, 40, "APC/C off", "fG", size=13)
    d.text(182, 230, "securin stays: no anaphase", "tO", size=12)
    d.box(420, 82, 90, 36, "Cdc20", "fA", size=13); d.arrow(514, 100, 560, 100)
    d.box(564, 82, 110, 36, "APC/C on", "fT", size=13)
    d.arrow(619, 122, 619, 166)
    d.box(540, 170, 150, 40, "anaphase starts", "fT", size=13)
    d.text(470, 150, "no Mad2 signal", "tm", size=12)
    return d


@reg("cdk46_cancer_hits", "Where cancers break the CDK4/6-Rb module",
     "Every change ends the same way, with E2F free. Amplified genes (CCND1, CDK4) are gas pedals; lost genes (p16, Rb) are cut brakes; HPV's E7 protein takes Rb off E2F.")
def _():
    d = D("c46", 720, 250)
    chain(d, 30, 90, ["INK4 (p16)", "cyclin D-\nCDK4/6", "Rb", "E2F", "S phase"], w=112, gap=28,
          cls=["fT", "fA", "fT", "fA", "fG"], links=['b', 'a', 'b', 'a'], size=12)
    labels = [(86, "p16 lost\n(brake cut)", "tO"), (198, "CCND1 or CDK4\namplified (pedal)", "tO"),
              (338, "Rb lost, or HPV E7\ntakes Rb off", "tO"), (450, "E2F free\nwhen it should not be", "tT")]
    for x, lab, c in labels:
        d.text(x + 14, 170, lab, c, size=11)
    d.text(360, 220, "amplified = gas pedal (oncogene)   |   lost = cut brake (tumor suppressor)", "tm", size=12)
    return d


@reg("cdk_drug_compare", "Why palbociclib beat the first CDK drugs",
     "The early drugs blocked almost every Cdk, including the ones needed to make any mRNA, so they harmed healthy cells. Palbociclib blocks only CDK4/6, giving a clean G1 stop, but only if Rb is still there.")
def _():
    d = D("drug", 720, 280)
    d.box(10, 10, 345, 260, "", "panel", rx=12); d.box(365, 10, 345, 260, "", "panel", rx=12)
    d.text(182, 32, "Pan-CDK (flavopiridol)", "tO", size=14, weight=700)
    d.text(537, 32, "CDK4/6 only (palbociclib)", "tT", size=14, weight=700)
    d.box(70, 60, 210, 34, "blocks CDK1,2,4,6,7,8,9", "fO", size=12)
    d.text(182, 118, "CDK7, 8, 9 also run\nbasal transcription", "t", size=12)
    d.text(182, 170, "so healthy cells are\nharmed too (toxic)", "tO", size=12)
    d.text(182, 230, "low activity in\nsolid tumors", "tm", size=12)
    d.box(430, 60, 210, 34, "blocks only CDK4/6", "fT", size=12)
    d.text(537, 118, "transcription Cdks\nare left alone", "t", size=12)
    d.text(537, 162, "clean G0/G1 stop", "tT", size=12, weight=700)
    d.box(452, 196, 170, 50, "needs a working Rb:\nno Rb, no effect", "fA", size=12)
    return d


@reg("mitosis_roadmap", "The whole of mitosis on one map (L14)",
     "Read it top to bottom: build M-Cdk and hold it off, flip it on with a switch, let it pack and build, check every chromosome is pulled both ways, then shred securin to split the sisters and shred cyclin to leave. The five words down the side are the whole lecture.")
def _():
    d = D("roadmap", 720, 720)
    stages = [
        ("1", "LOAD", "fG", "Build and glue", "Cohesin rings glue the sisters in S phase. M-cyclin builds up all through interphase, so a stockpile of M-Cdk is ready by the end of G2."),
        ("2", "LOCK", "fO", "Held off", "Each M-Cdk carries a good phosphate from CAK but also a bad one from Wee1. The bad phosphate keeps it OFF, so nothing fires yet."),
        ("3", "RELEASE", "fT", "Flip the switch", "Cdc25 takes the bad phosphate off. Active M-Cdk then boosts Cdc25 and blocks Wee1, so the whole stockpile turns on at once (positive feedback)."),
        ("4", "RUN", "fA", "Pack, open, build, attach", "M-Cdk phosphorylates the mitosis machines: condensin packs the chromosomes, lamins break the nuclear envelope, kinesin-5 builds the spindle. Then every chromosome must be pulled from BOTH poles (tension)."),
        ("5", "SHRED", "fO", "Split, then leave", "APC/C destroys securin, so separase cuts cohesin and the sisters snap apart (anaphase). APC/C then destroys cyclin B, M-Cdk falls, phosphatases undo everything, and the cell exits to G1."),
    ]
    y = 20
    for num, word, cls, sub, body in stages:
        h = 120 if num in ("4", "5") else 98
        d.circle(52, y + 34, 26, num, cls, size=22)
        d.box(92, y, 606, h, "", "panel", rx=12)
        d.text(108, y + 26, word, "t", anchor="start", size=19, weight=800)
        d.text(108, y + 48, sub, "tO" if cls == "fO" else "tT", anchor="start", size=13, weight=700)
        wraptext(d, 108, y + 74, 88, body, "t", size=12.5, lh=17)
        if num != "5":
            d.arrow(52, y + 62, 52, y + h + 18)
        y += h + 24
    return d


@reg("pp2a_eraser", "M-Cdk writes phosphates, PP2A erases them",
     "A Cdk adds phosphates to its targets; the phosphatase PP2A takes them off. During mitosis M-Cdk also switches PP2A off, so the phosphates stay on while they are needed. When M-Cdk falls at the end, PP2A wins and wipes them.")
def _():
    d = D("pp2a", 720, 250)
    d.box(290, 36, 150, 46, "target protein", "fA", size=13); d.P(312, 32)
    d.box(40, 130, 130, 50, "M-Cdk", "fT", size=15)
    d.box(550, 130, 130, 50, "PP2A", "fG", size=14)
    d.arrow(120, 128, 300, 86, cls="arT", head="t"); d.text(150, 96, "adds P (writes)", "tT", anchor="start", size=12)
    d.arrow(600, 128, 430, 86, cls="arO", head="o"); d.text(576, 96, "removes P (erases)", "tO", anchor="end", size=12)
    d.block(172, 155, 548, 155, cls="arO")
    d.text(360, 176, "M-Cdk switches PP2A OFF during mitosis", "t", size=12, weight=700)
    d.text(360, 212, "writer vs eraser: in mitosis the writer wins, so the phosphates stay on", "tm", size=12)
    return d


@reg("early_mitosis_jobs", "One switch, four jobs: what M-Cdk does",
     "Once M-Cdk is on, it phosphorylates the machines of mitosis. One active kinase triggers four things at once: it packs the chromosomes, breaks open the nucleus, builds the spindle, and primes the kinetochores.")
def _():
    d = D("mjobs", 720, 300)
    d.box(290, 20, 140, 54, "M-Cdk ON", "fT", size=16)
    jobs = [("fA", "Condensin", "packs each\nchromosome", 18),
            ("fO", "Lamins", "nuclear envelope\nbreaks down", 186),
            ("fG", "Kinesin-5", "pushes poles\napart: spindle", 354),
            ("fA", "Kinetochores", "primed to catch\nmicrotubules", 522)]
    for cls, name, job, x in jobs:
        d.arrow(360, 76, x + 90, 162)
        d.box(x, 166, 180, 44, name, cls, size=13)
        d.text(x + 90, 236, job, "tm", size=11)
    d.text(360, 280, "one active kinase adds a phosphate to each machine, and mitosis starts", "t", size=12, weight=700)
    return d


@reg("mitosis_exit", "Leaving mitosis: destroy cyclin, undo the phosphates",
     "To exit, APC/C destroys cyclin B so M-Cdk switches off. With the kinase gone, Cdc14 and PP2A strip the phosphates back off, Cdh1 keeps APC/C running into G1, and everything M-Cdk did is reversed: spindle down, chromosomes unpack, nucleus reforms, cell pinches in two.")
def _():
    d = D("exit", 720, 300)
    d.box(30, 30, 150, 46, "APC/C destroys\ncyclin B", "fT", size=12)
    d.arrow(184, 53, 240, 53)
    d.box(244, 30, 130, 46, "M-Cdk OFF", "fG", size=14)
    d.arrow(309, 78, 309, 112)
    d.box(224, 114, 170, 44, "Cdc14 + PP2A\nremove the phosphates", "fO", size=12)
    d.box(430, 30, 120, 46, "Cdh1 keeps\nAPC/C on", "fA", size=12); d.arrow(430, 53, 376, 53)
    d.text(560, 53, "into G1", "tm", size=12)
    outs = ["spindle taken down", "chromosomes unpack", "nuclear envelope reforms", "cell pinches in two (cytokinesis)"]
    for i, o in enumerate(outs):
        y = 180 + i * 28
        d.box(224, y, 300, 24, o, "fG", size=11)
    d.arrow(309, 158, 309, 178)
    d.text(610, 210, "undo everything\nM-Cdk did,\nreset to G1", "t", size=12, weight=700)
    return d
