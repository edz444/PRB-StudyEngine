"""Diagrams for L17-L18: stem cells."""
import math
from dlib import D
from diagrams_a import reg, FIGS
from diagrams_d import chain


@reg("potency_ladder", "The potency ladder",
     "Higher on the ladder means more cell types a cell can make. Totipotent makes the whole body plus the placenta; pluripotent makes the whole body; multipotent makes one family; unipotent makes one type but still renews itself.")
def _():
    d = D("pot", 720, 320)
    rungs = [("Totipotent", "every cell + placenta", "fO", "fertilized egg", 40),
             ("Pluripotent", "all body cells, 3 germ layers", "fT", "ES / iPS cells", 100),
             ("Multipotent", "several types, one family", "fA", "blood stem cell", 160),
             ("Unipotent", "one type, still self-renews", "fG", "some adult stem cells", 220)]
    for i, (name, what, cls, eg, y) in enumerate(rungs):
        w = 300 - i * 46
        d.box(40, y, w, 46, "", cls, rx=8)
        d.text(52, y + 23, name, "t", anchor="start", size=15, weight=700)
        d.text(360, y + 16, what, "t", anchor="start", size=12)
        d.text(360, y + 34, "e.g. " + eg, "tm", anchor="start", size=11)
    d.arrow(24, 266, 24, 56, "arT", head="t")
    d.raw('<text x="14" y="160" transform="rotate(-90 14 160)" class="tm" text-anchor="middle" style="font-size:11px">more cell types, higher up</text>')
    return d


@reg("crypt_villus", "The gut: a crypt that feeds a villus",
     "Stem cells sit at the base of the crypt. Their fast-dividing daughters climb, stop dividing, do their job on the villus, and are shed from the tip a few days later. Paneth cells stay at the base.")
def _():
    d = D("crypt", 720, 360)
    # villus (finger up) and crypt (pit down)
    d.raw('<path d="M250 20 Q210 150 230 250 L410 250 Q430 150 390 20 Q320 2 250 20 Z" class="fTsolid"/>')
    d.text(320, 90, "villus", "t", size=14, weight=700)
    d.text(320, 120, "finished cells,\nno dividing", "tm", size=11)
    d.raw('<path d="M230 250 Q225 330 300 338 Q375 330 410 250 Z" class="fOsolid"/>')
    d.text(320, 300, "crypt", "t", size=13, weight=700)
    for x in (288, 312):
        d.circle(x, 322, 9, "", "fO")
    d.text(320, 346, "stem cells (~24 h)", "tO", size=11)
    for x in (262, 352):
        d.circle(x, 288, 8, "", "fA")
    d.text(130, 270, "fast dividers\n(~12 h)", "tm", anchor="middle", size=11)
    d.circle(246, 318, 8, "", "fG"); d.circle(368, 318, 8, "", "fG")
    d.text(140, 330, "Paneth cells\n(stay at base)", "tm", anchor="middle", size=11)
    d.arrow(470, 150, 470, 60, "arT", head="t")
    d.text(486, 100, "cells climb up,\nthen shed from\nthe tip (3-5 days)", "t", anchor="start", size=12)
    d.text(560, 250, "renews faster\nthan any tissue", "t", anchor="middle", size=12, weight=700)
    return d


@reg("lineage_tracing", "Lineage tracing: a permanent label that proves self-renewal",
     "Tamoxifen switches on Cre only in Lgr5+ cells, which removes a STOP so the blue marker turns on for good in that cell and every descendant. A blue ribbon still there at day 60, holding every cell type, means the Lgr5+ cell renews itself and is multipotent.")
def _():
    d = D("lin", 720, 330)
    # construct
    d.text(40, 30, "Lgr5+ cell gets tamoxifen:", "t", anchor="start", size=13, weight=700)
    d.box(40, 44, 90, 30, "STOP", "fO", size=12)
    d.box(134, 44, 90, 30, "blue gene", "fG", size=12)
    d.text(85, 92, "loxP", "tm", size=10); d.text(130, 92, "loxP", "tm", size=10)
    d.arrow(240, 59, 300, 59); d.text(270, 42, "Cre cuts", "tm", size=11)
    d.box(310, 44, 90, 30, "blue gene", "fT", size=12)
    d.text(355, 92, "ON for good", "tT", size=11)
    # timeline
    base = 180
    for (x, lab, h) in [(90, "Day 1", 30), (260, "Day 5", 90), (470, "Day 60", 150)]:
        d.raw(f'<path d="M{x-16} {base+40} Q{x-26} {base+40-h} {x} {base+40-h} Q{x+26} {base+40-h} {x+16} {base+40} Z" class="fTsolid"/>')
        d.text(x, base + 64, lab, "tm", size=12)
    d.circle(90, base + 30, 7, "", "fTs")
    for y in (base + 28, base + 8, base - 14):
        d.circle(260, y, 6, "", "fTs")
    for y in range(base + 30, base - 100, -16):
        d.circle(470, y, 6, "", "fTs")
    d.text(90, base + 86, "base only", "tm", size=11)
    d.text(260, base + 86, "ribbon rising", "tm", size=11)
    d.text(470, base + 86, "full ribbon,\nevery cell type", "tT", size=11)
    d.text(620, base - 10, "still blue =\nself-renewal\nall types =\nmultipotent", "t", anchor="middle", size=12, weight=700)
    return d


@reg("stem_niche", "The niche keeps a stem cell a stem cell",
     "In the crypt the Paneth cells are the niche: they sit against the Lgr5+ stem cells and give out Wnt. Fewer Paneth cells means fewer stem cells. Take a stem cell out of the niche and it differentiates.")
def _():
    d = D("niche", 720, 300)
    d.box(10, 10, 345, 280, "", "panel", rx=12); d.box(365, 10, 345, 280, "", "panel", rx=12)
    d.text(182, 34, "In the niche", "tT", size=14, weight=700)
    d.text(537, 34, "Out of the niche", "tO", size=14, weight=700)
    # in niche
    d.circle(140, 150, 26, "stem", "fO", size=12)
    d.circle(210, 120, 24, "Paneth", "fG", size=10); d.circle(210, 182, 24, "Paneth", "fG", size=10)
    d.arrow(196, 132, 164, 144, "arT", head="t"); d.arrow(196, 170, 164, 158, "arT", head="t")
    d.text(255, 230, "Wnt from Paneth cells\nkeeps it a stem cell", "t", anchor="middle", size=12)
    # out
    d.circle(470, 150, 26, "stem", "fO", size=12)
    d.arrow(502, 150, 560, 150)
    d.circle(600, 150, 24, "", "fA")
    d.text(600, 186, "differentiates", "tO", size=12)
    d.text(537, 244, "no Wnt signal nearby", "tm", size=12)
    return d


@reg("notch_cut", "Notch: the receptor carries its own message",
     "Delta on one cell pulls on Notch on its neighbour. The pull lets two proteases cut Notch; the freed tail (NICD) travels to the nucleus and, with CSL and Mastermind, switches target genes on. No second messenger, no kinase relay.")
def _():
    d = D("notch", 720, 300)
    d.membrane(130, x0=40, x1=680, label="")
    # sending cell ligand
    d.box(150, 92, 20, 40, "", "fA", rx=5); d.text(160, 72, "Delta", "tm", size=11)
    d.text(90, 60, "signalling cell", "tm", anchor="start", size=11)
    # notch on receiving cell
    d.box(260, 92, 20, 72, "", "fT", rx=5); d.text(300, 76, "Notch", "tm", size=11)
    d.text(430, 60, "receiving cell", "tm", anchor="start", size=11)
    d.arrow(176, 112, 254, 112); d.text(215, 98, "pull", "tm", size=10)
    d.text(270, 196, "ADAM + gamma-secretase\ncut Notch", "t", size=11)
    d.circle(300, 150, 11, "NICD", "fTs", size=9)
    d.arrow(312, 162, 420, 240, "arT", head="t")
    d.box(430, 230, 180, 44, "nucleus: NICD + CSL\n+ Mastermind -> genes on", "fG", size=11)
    return d


@reg("lateral_inhibition", "Lateral inhibition picks one cell from a group",
     "At first all cells are equal. One cell gets slightly ahead, makes more Delta, and pushes Notch up in the cells touching it, which holds them back. The winner takes the special fate; its neighbours stay as the other type.")
def _():
    d = D("lat", 720, 270)
    d.box(10, 10, 345, 250, "", "panel", rx=12); d.box(365, 10, 345, 250, "", "panel", rx=12)
    d.text(182, 32, "Start: all equal", "tm", size=14, weight=700)
    d.text(537, 32, "End: one wins", "tT", size=14, weight=700)
    for i in range(5):
        d.circle(70 + i * 55, 140, 24, "", "fA")
    d.text(182, 210, "each could become\nthe special cell", "tm", size=12)
    for i in range(5):
        cls = "fO" if i == 2 else "fA"
        d.circle(425 + i * 55, 140, 24, "", cls)
    d.text(535, 100, "winner:\nmore Delta", "tO", size=11)
    d.arrow(535, 118, 500, 130, "arO", head="o"); d.arrow(535, 118, 570, 130, "arO", head="o")
    d.text(537, 210, "neighbours held back\n(stay the other type)", "t", size=12)
    return d


@reg("notch_gut_fate", "Notch sets absorptive vs secretory in the gut",
     "Notch On makes a repressor that silences the secretory master switch, so the cell becomes absorptive. Notch Off leaves the switch on, so the cell becomes secretory. Block Notch and every cell turns secretory; force it on and every cell turns absorptive.")
def _():
    d = D("ngut", 720, 250)
    d.box(10, 10, 345, 230, "", "panel", rx=12); d.box(365, 10, 345, 230, "", "panel", rx=12)
    d.text(182, 32, "Notch ON", "tT", size=14, weight=700)
    d.text(537, 32, "Notch OFF", "tO", size=14, weight=700)
    d.box(70, 60, 200, 34, "makes a repressor", "fT", size=12)
    d.block(170, 98, 170, 120)
    d.box(70, 124, 200, 34, "secretory switch", "fA", size=12)
    d.text(170, 196, "becomes ABSORPTIVE\n(enterocyte)", "tT", size=12, weight=700)
    d.box(425, 124, 200, 34, "secretory switch ON", "fA", size=12)
    d.text(537, 90, "no repressor", "tm", size=12)
    d.text(537, 196, "becomes SECRETORY\n(goblet, etc.)", "tO", size=12, weight=700)
    return d


@reg("hsc_transplant", "Proving a blood stem cell by rebuilding the blood",
     "You cannot spot an HSC by eye, so sort marrow cells by surface markers with FACS, then inject them into a mouse whose own blood system is gone. A true HSC rebuilds every blood cell type; about 1 in 100,000 marrow cells can do it.")
def _():
    d = D("hsc", 720, 300)
    d.circle(70, 90, 30, "marrow", "fA", size=11)
    d.arrow(104, 90, 150, 90); d.text(127, 74, "FACS", "tm", size=11)
    d.text(127, 108, "sort by\nmarkers", "tm", size=10)
    d.circle(185, 90, 18, "HSC", "fO", size=10)
    d.arrow(206, 90, 252, 90); d.text(230, 74, "inject", "tm", size=11)
    d.circle(300, 90, 34, "mouse\n(no blood\nof its own)", "fG", size=9)
    d.arrow(338, 90, 388, 90); d.text(363, 74, "rebuilds", "tm", size=11)
    outs = ["red cells", "platelets", "T cells", "B cells", "macrophages", "neutrophils"]
    for i, o in enumerate(outs):
        y = 40 + i * 38
        d.box(420, y, 150, 30, o, "fT", size=12)
        d.arrow(392, 90, 416, y + 15, "arT", head="t")
    d.text(620, 120, "one HSC makes\nall blood types =\nself-renewal +\nmultipotency", "t", anchor="middle", size=12, weight=700)
    return d


@reg("cancer_stem_cell", "The cancer stem cell idea",
     "Only a few cells in a tumour can seed a new tumour; they self-renew and make the rest. A drug that kills the bulk dividing cells but spares these few lets the tumour grow back.")
def _():
    d = D("csc", 720, 290)
    # tumour mix
    d.circle(130, 120, 70, "", "panel")
    for (x, y) in [(110, 100), (150, 110), (120, 140), (160, 145), (95, 125), (145, 85)]:
        d.circle(x, y, 10, "", "fA")
    d.circle(130, 120, 12, "", "fO")
    d.text(130, 210, "tumour: mostly bulk cells\n(amber), a few stem cells (orange)", "tm", size=11)
    d.arrow(210, 120, 270, 120); d.text(240, 104, "drug", "tm", size=11)
    # after drug: bulk gone, stem remains
    d.circle(340, 120, 40, "", "panel")
    d.circle(340, 120, 12, "", "fO")
    d.text(340, 180, "bulk killed,\nstem cell spared", "tO", size=11)
    d.arrow(392, 120, 452, 120); d.text(422, 104, "regrows", "tm", size=11)
    d.circle(540, 120, 70, "", "panel")
    for (x, y) in [(520, 100), (560, 110), (530, 140), (570, 145), (505, 125), (555, 85)]:
        d.circle(x, y, 10, "", "fA")
    d.circle(540, 120, 12, "", "fO")
    d.text(540, 210, "tumour back", "tO", size=12, weight=700)
    return d


@reg("blastocyst", "The blastocyst: two parts, two fates",
     "The hollow-ball embryo has an outer layer (trophectoderm) that makes the placenta, and an inner cell mass that makes the whole body. The inner cell mass is pluripotent, not totipotent. ES cells are the inner cell mass grown in a dish.")
def _():
    d = D("blast", 720, 290)
    d.circle(180, 150, 100, "", "panel")
    d.raw('<circle cx="180" cy="150" r="100" class="fT" fill-opacity="0.25"/>')
    d.circle(150, 110, 40, "inner cell\nmass", "fO", size=11)
    d.text(180, 262, "outer layer = trophectoderm", "tm", size=12)
    d.arrow(260, 110, 320, 90, "arO", head="o")
    d.box(326, 70, 150, 40, "makes the body\n(pluripotent)", "fO", size=12)
    d.arrow(250, 200, 320, 210, "arT", head="t")
    d.box(326, 190, 150, 40, "makes the placenta", "fT", size=12)
    d.arrow(230, 90, 560, 90, "arT", head="t", dash=True)
    d.box(520, 130, 170, 60, "grow inner cell mass\nin a dish = ES cells", "fA", size=12)
    d.arrow(476, 90, 520, 140, "arT", head="t", dash=True)
    return d


@reg("es_factors", "What keeps ES cells pluripotent",
     "Three transcription factors (Oct4, Sox2, Nanog) hold the pluripotent state. Outside signals back them up: LIF through STAT3, Wnt through beta-catenin, BMP4 through Smads. Lose Oct4 or Sox2 and the cells differentiate.")
def _():
    d = D("esf", 720, 290)
    d.circle(200, 140, 70, "", "panel")
    d.text(200, 110, "ES cell", "t", size=14, weight=700)
    d.box(130, 128, 140, 28, "Oct4 Sox2 Nanog", "fT", size=12)
    d.text(200, 180, "stays pluripotent", "tT", size=12)
    sigs = [("LIF", "STAT3"), ("Wnt", "beta-catenin"), ("BMP4", "Smads")]
    for i, (a, b) in enumerate(sigs):
        y = 60 + i * 70
        d.box(420, y, 90, 34, a, "fA", size=13)
        d.arrow(514, y + 17, 560, y + 17); d.text(537, y + 6, "via", "tm", size=10)
        d.box(566, y, 120, 34, b, "fG", size=12)
        d.arrow(416, y + 17, 274, 140, "arT", head="t", dash=True)
    d.text(200, 240, "lose Oct4 or Sox2:\ncell differentiates", "tO", size=12)
    return d


@reg("ips_making", "Making an iPS cell",
     "Take an ordinary adult cell, force in four factors (Oct4, Sox2, Klf4, Myc), and it rewinds to a pluripotent iPS cell, no embryo needed. It is slow and rare because the chromatin must be rewritten; proof is joining every tissue of a chimeric animal.")
def _():
    d = D("ips", 720, 250)
    d.circle(80, 120, 34, "adult cell\n(fibroblast)", "fG", size=9)
    d.arrow(118, 120, 210, 120)
    d.box(120, 36, 170, 44, "add Oct4, Sox2,\nKlf4, Myc (OSKM)", "fA", size=11)
    d.text(168, 100, "slow, rare:\nrewrite chromatin", "tm", size=11)
    d.circle(260, 120, 30, "iPS cell", "fO", size=10)
    d.arrow(292, 120, 384, 120); d.text(338, 104, "pluripotent", "tm", size=11)
    d.box(392, 70, 150, 44, "make any cell\ntype or organoid", "fT", size=12)
    d.box(392, 150, 150, 44, "joins all tissues\nof a chimera", "fT", size=12)
    d.arrow(292, 112, 388, 92, "arT", head="t"); d.arrow(292, 128, 388, 172, "arT", head="t")
    d.text(620, 120, "Yamanaka,\nNobel 2012", "tm", anchor="middle", size=12, weight=700)
    return d
