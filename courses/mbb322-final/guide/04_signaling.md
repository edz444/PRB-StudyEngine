## Lecture 4: cell signaling basics {#l4}

:::story
Chapter 4. How cells talk. This is the toolkit for the rest of the course: GEFs and GAPs (Ras in L8), SH2 and PH domains (L8), Gα letters and cAMP (L5). If a later lecture feels hard, the basic idea is usually here.
:::

Final step outward. A signal is a molecule (the **ligand**) one cell releases; another catches it with a **receptor**; that fires a relay inside (the **signal transduction cascade**). Doorbell: finger (ligand), button (receptor), chime echoing through the house (cascade).

### What a pathway changes, and how far it reaches

:::key
- Three outcomes: enzyme activity (fast), gene expression (slow), cytoskeleton
- Ranges: contact, paracrine, synaptic, endocrine, autocrine
- The receiving cell decides what a signal means
:::

**Three outcomes:** flip a metabolic enzyme (fast), switch gene transcription on/off (slow, needs transcription/translation, 30 min–hours), or rearrange the cytoskeleton (e.g. so an immune cell crawls toward infection).

#### Signaling ranges

- **Contact-dependent**: membrane-bound ligand touches the next cell.
- **Paracrine**: a local squirt to neighbours (a few cell diameters).
- **Synaptic**: a neuron fires; fast (~ms), neurotransmitter released at **high** concentration right at the target.
- **Endocrine**: hormones into the blood, bodywide; slow, and very **dilute**.
- **Autocrine**: a cell signals itself (cancer uses this to drive its own growth).

:::hook
Touch → neighbours → nerve wire → bloodwide broadcast → talking to yourself. Far = slow + dilute; close = fast + strong.
:::

:::conn
The receiving cell decides what a signal means. **Acetylcholine** slows heart pacemaker cells but triggers secretion in salivary cells. **Adrenaline** (one hormone, fight-or-flight) raises heart rate, dumps glucose, raises blood pressure, each tissue plays its own part.
:::

### Binding: specificity, affinity and KD

:::key
- Lower KD = tighter binding
- Specific binding = total minus non-specific; it saturates
- Full response needs well under 100% of receptors bound (amplification)
:::

**Specificity** = does the key fit? **Affinity** = how tight is the grip, measured by **KD** (dissociation constant). Backwards rule: a **smaller KD = stronger binding** (you need very little ligand to half-fill the receptors). So 10⁻¹⁰ binds tighter than 10⁻⁸.

You measure it by adding labeled ligand and subtracting non-specific binding (binding to cells with no receptor, which rises linearly and never saturates) from total binding to get **specific binding**, which **saturates** (finite receptors). KD = the concentration where half the receptors are bound.

:::conn
Maximum response happens with **well under 100%** of receptors bound, because each cascade step multiplies the signal. Her example: the erythropoietin (Epo) receptor gives a 50% response with only ~18% of receptors bound (~180 of ~1000). The "many weak things = big effect" thread, now inside the cell.
:::

:::hook
KD = how LITTLE ligand you need. Low number, strong grip. A few lit receptors → full response.
:::

### The two main switch types

:::key
- Kinases add phosphates, phosphatases remove them; a phosphate can turn a protein on OR off
- G proteins: GTP on, GDP off; GEF turns on, GAP turns off, GDI holds off
- Small G proteins (Ras, Rho) are lipid-anchored
:::

#### Kinases and phosphatases

**Kinases** add a phosphate (to serine, threonine, or tyrosine); **phosphatases** remove it. The phosphate adds a **negative charge** that reshapes the protein and changes what it binds, which can turn it **ON or OFF** (not always on). The genome has ~1600 kinases / ~100+ phosphatases.

:::trap
Phosphate doesn't always mean "on." Her key example: PKA phosphorylates glycogen synthase and turns it **OFF**.
:::

#### G proteins (GTPases)

Molecular switches: **GTP = ON, GDP = OFF**. Two classes: **monomeric (small)**, Ras, Rho, Rap (~20–25 kDa, single proteins); **trimeric**, three subunits, used by GPCRs.

For small G proteins: **GEF** (guanine-nucleotide exchange factor) turns them ON (swaps GDP for GTP); **GAP** (GTPase-activating protein) turns them OFF (speeds GTP → GDP); **GDI** holds them inactive. They're **lipid-anchored** (acylation/prenylation) to the membrane (e.g. Ras, Rho).

:::hook
GTP = Go, GDP = Done. GEF = Gets 'Em Firing (ON); GAP = Gets 'em to stoP (OFF). Grease tags pin them to the membrane.
:::

### Building blocks: docking, domains and feedback

:::key
- PH binds phosphoinositides; SH2 and PTB bind phosphotyrosine; SH3 binds proline-rich sequences
- Positive feedback sustains; delayed negative feedback makes oscillations
- Receptors are turned off by endocytosis, then recycled or degraded
:::

Activated receptors (and phosphorylated membrane lipids) become **docking sites** that assemble signaling complexes so the cascade fires fast. Proteins snap together with plug-in **domains**:

| Domain | Plugs into |
|---|---|
| **PH** (pleckstrin homology) | Phosphoinositides (tagged membrane lipids) |
| **SH2** and **PTB** | Phosphorylated tyrosine |
| **SH3** | Proline-rich sequences |

(**SH2** = Src Homology 2, named after the Src virus; conserved in hundreds of proteins. There's no logic to the name, just memorize that it grabs phosphotyrosine.)

#### Feedback

**Positive feedback** sustains/amplifies a signal (e.g. an active kinase phosphorylates itself), so the response outlasts the trigger. **Negative feedback** shuts it down (a downstream product inhibits an upstream part); with a **delay** it produces **oscillations**.

#### Turning receptors off

Beyond removing the ligand: receptors get **downregulated** or **endocytosed** (pulled inside), then either **recycled** to the surface or sent to the **lysosome** and degraded.

:::hook
PH → lipids. SH2/PTB → phospho-tyrosine. SH3 → proline. Positive feedback = mic feedback loop; negative feedback = thermostat (delayed = oscillations).
:::

### Second messengers

:::key
- cAMP, cGMP, Ca2+, IP3, DAG
- DAG is the only membrane-bound one; ATP is not a second messenger
:::

The ligand is the "first messenger" outside; second messengers are small molecules inside that spike/drop fast and amplify the signal. Key ones: **cAMP, cGMP, calcium, IP3, DAG**. Most diffuse through the cytosol, **DAG is the only membrane-bound one** (it's a lipid).

:::trap
**ATP is NOT a second messenger**, it's the energy currency and the raw material cAMP is made from.
:::

:::hook
Second messengers spread fast inside: cAMP, cGMP, Ca²⁺, IP3, DAG. DAG = the only membrane one. ATP = fuel, not a messenger.
:::

### Intracellular (nuclear hormone) receptors

:::key
- Small hydrophobic signals (steroids, vitamin D) cross the membrane
- Receptor has ligand-binding, DNA-binding and activation domains, and turns genes on directly
:::

Most ligands can't cross the membrane (too big/charged). But **small, hydrophobic** ones, steroid hormones (cortisol, estradiol, testosterone) and vitamin D, slip straight through and bind **nuclear hormone receptors** inside. These ARE gene switches, with three parts: a C-terminal **ligand-binding domain**, a **DNA-binding domain** (highly conserved), and a variable **transcription-activating domain**. Hormone binds → receptor goes to the nucleus → switches target genes on. They ride the blood on carrier proteins and work as dimers.

:::hook
Small + greasy = slips through to an INSIDE receptor that flips genes on. (Steroids and vitamin D.)
:::

### GPCRs: the main event

:::key
- Seven transmembrane passes
- Active Gα holds GTP; it splits from βγ and activates an effector
- RGS speeds GTP hydrolysis to reset
- Gαs stimulates and Gαi inhibits adenylyl cyclase; Gαq activates PLC; Gαt is transducin
:::

GPCRs = the biggest receptor family and biggest drug target. **Seven transmembrane passes** (remember from L1). Their ligands range from hormones and peptides to **light photons** (vision) and **odorants** (smell).

#### The trimeric G protein cycle

A trimeric G protein has **α, β, γ** subunits, lipid-anchored to the membrane; **α holds GDP/GTP**. Ligand binds the GPCR → it nudges the G protein → **Gα swaps GDP for GTP** → Gα **dissociates** from βγ → active Gα switches on a downstream effector. To reset, Gα hydrolyzes GTP → GDP (helped by its GAP, called **RGS**) → rejoins βγ.

:::trap
The **active** Gα is bound to **GTP**, not GDP. "Active + GDP" is the classic FALSE statement.
:::

#### The three effectors and the Gα classes

Gα activates one of: **adenylyl cyclase**, **phospholipase C**, or **ion channels**. The letter names the job:

| Gα | Effect |
|---|---|
| **Gαs** | **S**timulates adenylyl cyclase → cAMP up |
| **Gαi** | **I**nhibits adenylyl cyclase → cAMP down |
| **Gαq** | Activates phospholipase C |
| **Gαt** | Transducin, vision |

:::hook
Seven crossings = GPCR (even senses light + smell). Ligand → Receptor → G protein → effector. Gα: s = Stimulate, i = Inhibit, q = cue PLC, t = Transducin. RGS resets it.
:::

{{fig:mt1_l4_13}}

### The adenylyl cyclase → cAMP → PKA pathway

:::key
- Adenylyl cyclase makes cAMP from ATP; phosphodiesterase destroys it (caffeine blocks PDE)
- cAMP binds PKA regulatory subunits and releases the catalytic subunits
- PKA turns glycogen synthase OFF and phosphorylase kinase ON
- Each step amplifies the signal
:::

Adenylyl cyclase is a membrane enzyme that turns **ATP → cAMP**. **cAMP** is a fast second messenger, destroyed quickly by **phosphodiesterase** (so it's a sharp spike, not a plateau, fun fact: caffeine blocks phosphodiesterase). cAMP activates **PKA** (protein kinase A, a serine/threonine kinase): PKA normally has 2 regulatory + 2 catalytic subunits; cAMP binds the regulatory subunits (cooperatively) → releases the active catalytic subunits.

Adrenaline → GPCR → Gαs → adenylyl cyclase → cAMP → PKA → glycogen broken down

**The glycogen pathway (fight-or-flight needs instant fuel):** PKA does two things at once. It **inhibits** glycogen synthesis by phosphorylating and inactivating **glycogen synthase** (stop storing glucose). And it **stimulates** breakdown by phosphorylating **glycogen phosphorylase kinase** → which activates **glycogen phosphorylase** → which chops glycogen into glucose. Stop saving, start spending.

:::conn
One adrenaline molecule → one receptor → but each enzyme in the cascade processes thousands of substrates, so you can end up activating ~10⁸ molecules of glycogen phosphorylase. A whisper becomes a roar.
:::

:::hook
Relay runs top-down: Ligand → Receptor → G protein → Cyclase → cAMP → PKA → payoff. Adrenaline/PKA: stop storing (synthase OFF), start spending (break glycogen down).
:::

### Drugs on receptors

:::key
- Agonist mimics the ligand and activates
- Antagonist blocks without activating (beta blockers)
:::

An **agonist** mimics the ligand and activates the receptor (often even more strongly, lower KD); e.g. isoproterenol relaxes bronchial muscle to treat asthma. An **antagonist** blocks the binding site without activating it; **beta blockers** (e.g. propranolol) are antagonists that stop adrenaline from raising heart rate, used for arrhythmias and stage fright.

:::hook
Agonist = fake key that works (ON). Antagonist = key that jams the lock (ANTI = against). Beta blocker = antagonist.
:::
