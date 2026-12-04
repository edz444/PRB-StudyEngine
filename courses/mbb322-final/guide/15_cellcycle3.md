## Lecture 15: cell cycle III, G1, S phase and checkpoints {#l15}

:::story
Chapter 15. The cell cycle loop closes: from G1 back to S phase, how DNA is copied exactly once, and the checkpoints that stop the cycle when something is wrong. This is where everything connects: Ras and MAPK (L8), Rb and p53 (L11), ubiquitin destruction (L9, L14) and apoptosis (L12).
:::

### The big picture in one paragraph

After mitosis, G1 is quiet: Cdk activity is low. To start again, a cell needs a reason (nutrients in yeast, mitogens in animals). That reason builds G1-Cdk activity, which frees a transcription factor (SBF in yeast, E2F in animals) and leads to destruction of a Cdk inhibitor (Sic1, p27), so S-Cdks switch on all at once and fire the replication origins that were licensed while Cdk was low. Checkpoints watch for DNA damage and unattached chromosomes and can stop the loop, or trigger apoptosis.

:::hook
Reason to divide → G1-Cdk → free the transcription factor → destroy the inhibitor → S-Cdk fires.
:::

### G1: Cdk off, and the commit point

:::key
- After mitosis Cdh1-APC/C keeps mitotic cyclins low, so G1 is a state of Cdk inactivity
- G1/S-Cdks phosphorylate and inactivate Cdh1 so S and M cyclins can build up
- The commit point is START in budding yeast (set by nutrients) and the restriction point in mammals
:::

The short version: the shredder runs during G1 until G1/S-Cdk switches it off.

{{slide:L15-1|G1 is a state of Cdk inactivity.}}

### Yeast G1 cyclins, Whi5 and SBF

:::key
- G1 cyclins (CLN1, 2, 3) were found by a high copy suppressor screen of the temperature-sensitive cdc28 mutant
- Without all three, cells arrest in G1; any one is enough; too much pushes cells past START early
- Cln3 translation responds to nutrients and cell size and mainly sets G1 length
- Cln3-Cdk phosphorylates the repressor Whi5, which leaves the nucleus, so SBF transcribes Cln1/2, replication genes and S cyclins; Cln1/2 add positive feedback
:::

The short version: good food makes Cln3, Cln3 lifts the Whi5 lid off SBF, and SBF switches on everything for S phase.

A **high copy suppressor screen** puts extra copies of genes into a weak mutant and looks for ones that rescue it. Extra G1 cyclin genes rescued the temperature-sensitive cdc28 Cdk mutant.

**Cln3** mRNA is made at a steady level, but more protein is translated when nutrients are good. Cln3-Cdk phosphorylates **Whi5**, a repressor, which is exported from the nucleus. The transcription factor **SBF** is then free to make Cln1 and Cln2, the replication genes and the early S cyclins. Cln1/2-Cdk phosphorylates Whi5 even more, a positive feedback loop.

{{slide:L15-5|How the three G1 cyclins drive a yeast cell into S phase.}}

{{fig:g1_yeast_vs_mammal}}

### Sic1 and the sudden start of S phase

:::key
- Sic1 is a Cdk inhibitor (CKI) that blocks S and M cyclin-Cdks, not G1-Cdks
- Sic1 must be phosphorylated on at least 6 sites before the ubiquitin ligase SCF can tag it for destruction
- So Sic1 goes only when G1-Cdk peaks, and many S-Cdks switch on at once
- SCF and APC/C destruction control the three major transitions
:::

The short version: Sic1 holds the S-Cdks back until G1-Cdk has marked it six times, then SCF shreds it.

{{slide:L15-6|SCF destroys Sic1 to start S phase.}}

{{fig:sic1_switch}}

:::trap
SCF works at G1/S (Sic1). APC/C works in mitosis (securin and mitotic cyclins).
:::

### Copying DNA only once: licensing

:::key
- In late mitosis and G1, when Cdk is low and APC/C high, a pre-replication complex forms at each origin
- ORC stays on origins all cycle; Cdc6 and Cdt1 load inactive Mcm helicases: the origin is licensed
- Helicases can only be loaded when Cdk activity is low
- S-Cdk and DDK activate the helicase to start replication, and S-Cdk phosphorylates ORC and Cdc6 so no new helicases can load until late mitosis
:::

The short version: origins are loaded while Cdk is low and fired when Cdk is high, and high Cdk also stops reloading, so each origin fires once.

:::trap
Why only once? Licensing needs low Cdk. S-Cdk activity stays high until APC/C destroys S/M cyclins in late mitosis, so no origin can be reloaded in between.
:::

{{slide:L15-8|S-Cdk fires licensed origins and blocks re-licensing.}}

{{fig:licensing}}

### The mammalian G1/S transition: mitogens, Rb and E2F

:::key
- Human cyclins D (mid G1) and E (late G1) were found by rescuing yeast lacking all three G1 cyclins
- Animal cells need mitogens (PDGF, EGF, erythropoietin and 50+ others); without them they arrest in G0
- The restriction point is when cells no longer need mitogens to enter S phase
- Mitogens → Ras → MAPK → immediate early genes (Fos, Jun, Myc) → delayed response genes (E2F, Cdks, cyclin D)
- Rb holds E2F off; G1-Cdk phosphorylates Rb, releasing E2F to turn on S-phase genes
- p27KIP1, p57KIP2 and p21CIP are mammalian Sic1s
:::

The short version: a growth signal through Ras ends with G1-Cdk phosphorylating Rb, which lets E2F loose.

Step by step:

1. A mitogen binds its receptor and switches on Ras and MAPK (Lecture 8).
2. MAPK turns on immediate early genes, mostly transcription factors like Fos, Jun and Myc.
3. Those turn on delayed response genes: E2F, Cdks and cyclin D.
4. Cyclin D-Cdk phosphorylates **Rb**, which releases **E2F**.
5. E2F turns on DNA synthesis genes and late G1 and S cyclins (positive feedback through cyclin E-Cdk, which phosphorylates more Rb).
6. Cdk inhibitors like p27 are destroyed by SCF, and S-Cdk fires.

E2F does the job SBF does in yeast; Rb does the job Whi5 does.

| Yeast | Mammal |
|---|---|
| START | Restriction point |
| Nutrients | Mitogens |
| Cln3 | Cyclin D |
| Whi5 | Rb |
| SBF | E2F |
| Sic1 | p27, p57, p21 |

:::trap
Phosphorylated Rb is inactive. That is why losing Rb (L11) leaves E2F always free.
:::

{{slide:L15-13|Rb releases E2F at the restriction point.}}

{{fig:rb_e2f_loop}}

### Checkpoints and the DNA damage response

:::key
- Checkpoints monitor conditions and halt the cycle until a defect is fixed; if it can't be, they trigger apoptosis
- ATM senses double-strand breaks; ATR senses damage with single-stranded DNA; both recruit Chk1 and Chk2
- Chk1/Chk2 phosphorylate and inhibit Cdc25: a fast stop within minutes (Cdc25A in G1, Cdc25C in S/G2)
- Active replication forks keep ATR/Chk1 inhibiting Cdc25C until replication is done
:::

The short version: damage kinases hide the Cdc25 key, so Cdks stay off.

{{slide:L15-18|ATM, ATR, Chk1 and Chk2 in the DNA damage response.}}

{{fig:p53_arrest}}

### p53: the long stop

:::key
- Mdm2 (a ubiquitin ligase) keeps p53 unstable; damage kinases phosphorylate p53, freeing it from Mdm2
- Active p53 turns on the Cdk inhibitor p21 for long-term arrest, or triggers apoptosis if damage is severe
- ATM and Chk2 are tumor suppressors; p53 is mutated in about 50% of cancers
- ARF, induced by abnormal Myc or Ras signals, binds Mdm2 in the nucleolus and stabilizes p53
- Three main pathways in tumors: Rb (cycle entry), Ras (growth signals), p53 (stress and damage)
:::

The short version: Chk kinases give the quick stop, p53 gives the long one, and losing p53 lets damaged cells keep dividing.

Losing p53 lets damaged cells keep dividing, causes genetic instability, lets cells escape apoptosis, and makes them resistant to chemotherapy and radiation.

:::nancy
Her slide says "Phosphorylation by p53 disrupts association with Mdm2." Plain version: phosphorylation of p53 by the damage kinases frees it from Mdm2.
:::

:::hook
Brake (Rb), gas (Ras), alarm (p53).
:::

{{slide:L15-23|Three major pathways in tumorigenesis.}}

### The human perspective: ATM and ATR

:::key
- ATM mutations cause ataxia-telangiectasia: cerebellar degeneration, weak immunity, high cancer risk (leukemias, lymphomas), dilated eye vessels; cells can't stop to repair double-strand breaks
- ATR mutations cause Seckel syndrome: growth delay, small head
:::

The short version: break the damage sensors and you see what they protect. People with ataxia-telangiectasia can't pause the cycle to fix double-strand breaks, so they get neurodegeneration and many more cancers. ATR-deficient mice age faster, which fits the DNA damage theory of aging.

{{slide:L15-24|The human perspective: ataxia-telangiectasia and Seckel syndrome.}}

### The spindle assembly checkpoint and Mad2

:::key
- Unattached kinetochores send a "wait" signal (Mad proteins) that inhibits Cdc20, so APC/C can't destroy securin
- One unattached chromosome with Mad2 is enough to block anaphase
- Kinetochores build the mitotic checkpoint complex (MCC: C-Mad2, Cdc20, BubR1, Bub3)
- Recruitment order: KNL1 and Ndc80 scaffold, Mps1 recruits Bub1-Bub3, Bub1 recruits BubR1, Mad1-Mad2 binds
- Mad1-Mad2 converts inactive open O-Mad2 into active closed C-Mad2, which inhibits Cdc20
:::

The short version: an unattached kinetochore is a factory that turns Mad2 into a Cdc20 clamp.

The two forms of Mad2 are the same protein folded differently: 60 of its 205 amino acids completely rearrange.

:::trap
Open Mad2 is inactive; closed Mad2 is active.
:::

{{slide:L15-27|Hierarchical recruitment of checkpoint proteins to the kinetochore.}}

{{fig:sac_mad2}}

### The spindle position checkpoint (yeast)

:::key
- Checks that one set of chromosomes has reached the bud at the end of mitosis
- Tem1-GTP at the spindle pole in the bud starts a kinase cascade that releases Cdc14 from the nucleolus
- Cdc14 dephosphorylates Cdh1 so APC/C can destroy mitotic cyclins and the cell exits mitosis
:::

{{slide:L15-30|The spindle position checkpoint releases Cdc14.}}
