"""Key-takeaway boxes, story boxes and exam fixes for the L1-L4 guide files."""
import re, sys, glob, os
D = sys.argv[1]

HEAD_FIX = {
    'Sugars face out: and WHY (topology)': 'Sugars face out, and why (topology)',
    'What a pathway changes: and how far it reaches': 'What a pathway changes, and how far it reaches',
    'Binding: specificity: affinity, KD': 'Binding: specificity, affinity and KD',
    'Building blocks: docking: domains, feedback': 'Building blocks: docking, domains and feedback',
    'The fluid mosaic model + asymmetry': 'The fluid mosaic model and asymmetry',
    'Movement in the membrane + flip-flop': 'Movement in the membrane and flip-flop',
    'Proteoglycans & GAGs: the water cushion': 'Proteoglycans and GAGs: the water cushion',
    'Adherens junctions & cadherins': 'Adherens junctions and cadherins',
    'Desmosomes & hemidesmosomes (the tough holds)': 'Desmosomes and hemidesmosomes (the tough holds)',
}

KEYS = {
 # ---------- L1 ----------
 'What a membrane actually is': ['A bilayer about 5 nm thick; lipids are amphipathic, so heads face water and tails hide inside', 'It forms on its own (spontaneously)', 'Four jobs: compartments, scaffold, selective barrier, responding to signals', 'By area, the rough ER is the biggest membrane in the cell, not the plasma membrane'],
 'The fluid mosaic model and asymmetry': ['Fluid: lipids and proteins slide sideways; mosaic: a patchwork of proteins', 'The two leaflets differ (asymmetry): cytosolic faces in, exoplasmic faces out or into the lumen'],
 'The three families of membrane lipid': ['Phosphoglycerides: glycerol + 2 fatty acids + 1 phosphate head (PE, PS, PC; only PS is charged, negative)', 'PI is rare, on the inner face, and gets phosphorylated for signaling (never net positive)', 'Sphingolipids: sphingosine backbone; phosphocholine cap = sphingomyelin, sugar cap = glycolipid', 'One sugar = cerebroside; branched sugars with sialic acid (NANA) = ganglioside', 'Sphingomyelin is a phospholipid AND a sphingolipid', 'Sterols: cholesterol; statins block HMG-CoA reductase'],
 'Sugars face out, and why (topology)': ['Sugars are added in the Golgi lumen', 'The lumen is topologically the outside of the cell, so sugars end up facing out'],
 'Leaflet distribution (which lipid on which side)': ['Inner face: PS, PE, PI (charged and signaling lipids)', 'Outer face: glycolipids and sphingomyelin', 'PS flipped to the outside = "eat me" signal in apoptosis'],
 'Lipid composition: how to ID a membrane from its fingerprint': ['Reason it out, don\'t memorize numbers', 'Zero cholesterol and zero sphingomyelin = bacterium', 'Most glycolipids = myelin', 'No glycolipids, big "others" (cardiolipin), low cholesterol = mitochondria', 'Cholesterol-rich with sphingomyelin = plasma membrane'],
 'Fatty acids: saturated vs unsaturated': ['Saturated: straight, packs tight; unsaturated: double bond makes a kink', 'Usually an even number of carbons (16 or 18)', '18:1 means 18 carbons, 1 double bond; omega counts from the far methyl end'],
 'Membrane fluidity': ['Long, saturated, cold = stiff; short, unsaturated, warm = fluid', 'Cells moved to the cold add unsaturated, shorter tails; moved to the heat, more saturated, longer tails', 'Cholesterol buffers fluidity in both directions'],
 'Movement in the membrane and flip-flop': ['Lateral diffusion and rotation are fast; flip-flop is very slow without flippases', 'FRAP: full recovery = mobile; partial = some proteins anchored to the cytoskeleton'],
 'Lipid rafts': ['Patches rich in cholesterol and sphingolipids, thicker and more ordered', 'Collect GPI-anchored and signaling proteins'],
 'Proteins in the membrane': ['Integral, lipid-anchored, or peripheral', 'One α-helix of 20 to 30 hydrophobic residues crosses once; positive hydropathy = membrane-spanning', 'Orientation is set in the ER and never flips', 'Acyl and prenyl anchors face inside (Ras, Rho); GPI anchors face outside', 'Peripheral proteins come off with salt or pH; integral ones need detergent'],
 'Detergents (studying membrane proteins)': ['Non-ionic (Triton X-100) keeps proteins folded; ionic (SDS) denatures', 'Above the CMC, detergent forms micelles'],
 'Glycosylation (sugar-coating)': ['N-linked: asparagine, in the ER, 14-sugar block from dolichol', 'O-linked: serine/threonine, in the Golgi, one sugar at a time', 'ABO: O has no cap (universal donor), AB has both (universal recipient)'],
 # ---------- L2 ----------
 'Two classes of ECM': ['Basal lamina: thin sheet under every epithelium (filter, support, wound scaffold)', 'Connective tissue: bulky load-bearing matrix made by fibroblasts'],
 'The three building blocks of ECM': ['Structural proteins (collagen, elastin)', 'Proteoglycans (water-holding gel)', 'Adhesive glycoproteins (laminin, fibronectin)'],
 'Collagen: the body\'s rope': ['Triple helix with Gly-X-Y; glycine is the only residue small enough for the core', 'Type I bone/tendon, II cartilage, III skin/vessels, IV basal lamina sheets', 'Type IV makes sheets because its Gly-X-Y repeat is interrupted and it keeps its globular end domains', 'Procollagen caps are cut off outside the cell; hydroxylation needs vitamin C (scurvy)', 'Fibrils: 67 nm stagger, then cross-linked'],
 'Elastin: the elastic band': ['Gives stretch and recoil, especially in artery walls'],
 'Proteoglycans and GAGs: the water cushion': ['Core protein + GAG chains (bottle brush)', 'GAGs are negative, so they pull in water and resist compression', 'Hyaluronan breaks the rules: unsulfated, no core protein, made at the plasma membrane', 'Aggrecan clips onto hyaluronan in cartilage'],
 'Adhesive glycoproteins (cells ↔ matrix)': ['Laminin: cross-shaped αβγ heterotrimer of the basal lamina, with type IV collagen', 'Fibronectin: dimer in connective tissue, with type I collagen; binds integrins through RGD', 'Fibronectin forms fibrils only when cells pull on it through integrins', 'Stain the basal lamina for laminin, connective tissue for fibronectin'],
 'Integrins: the cell\'s ECM receptors': ['α + β heterodimers; α5 binds fibronectin, α6 binds laminin', 'Link to actin through adaptors (talin, kindlin, vinculin), never directly', 'Bent = off, extended = on; signals go outside-in and inside-out (talin)', 'Detached cells die by anoikis; cancer cells bypass it'],
 # ---------- L3 ----------
 'Cells have a top and a bottom (polarity)': ['Apical side faces the lumen; basolateral faces neighbours and the basal lamina', 'Tight junctions keep the two membranes separate'],
 'Three jobs a junction can do': ['Anchoring (adherens, desmosome, hemidesmosome), sealing (tight), communicating (gap)', 'Adhesion proteins reach the cytoskeleton only through adaptors'],
 'Adherens junctions and cadherins': ['Cadherins need Ca2+ and bind the same cadherin (homophilic) at the EC1 tip', 'No Ca2+ = floppy and non-sticky', 'Cadherin → catenins → actin; α-catenin senses tension, β-catenin also works in Wnt', 'Cadherins drive compaction and cell sorting; losing E-cadherin = EMT', 'Nectin arrives first (Ca2+-independent) and links to actin through afadin'],
 'Desmosomes and hemidesmosomes (the tough holds)': ['Desmosomes: desmoglein/desmocollin → plakoglobin/desmoplakin → intermediate filaments', 'Hemidesmosomes: integrin α6β4 binds laminin, links to intermediate filaments', 'Pemphigus = antibodies against desmoglein'],
 'Tight junctions (the seal)': ['Fence (keeps apical and basolateral apart) and barrier (blocks the paracellular path between cells)', 'Claudins form the seal; occludin helps; ZO proteins link to actin', 'Claudin type sets leakiness (claudin-16 kidney Mg2+, claudin-1 skin)'],
 'Gap junctions (the tunnels)': ['6 connexins = 1 connexon; two connexons = one channel', 'Pass molecules under about 1000 Da (ions, cAMP), not proteins', 'Couple heart and smooth muscle so they contract together'],
 'Loose adhesion molecules': ['Selectins bind sugars on rolling white blood cells (Ca2+-dependent)', 'IgSF CAMs are Ca2+-independent: NCAM (neural, homophilic), ICAM (binds integrins)'],
 'Tunneling nanotubes (the cool extra)': ['Long thin membrane bridges that carry cargo, even mitochondria, between distant cells', 'Used by cancer cells and viruses'],
 # ---------- L4 ----------
 'What a pathway changes, and how far it reaches': ['Three outcomes: enzyme activity (fast), gene expression (slow), cytoskeleton', 'Ranges: contact, paracrine, synaptic, endocrine, autocrine', 'The receiving cell decides what a signal means'],
 'Binding: specificity, affinity and KD': ['Lower KD = tighter binding', 'Specific binding = total minus non-specific; it saturates', 'Full response needs well under 100% of receptors bound (amplification)'],
 'The two main switch types': ['Kinases add phosphates, phosphatases remove them; a phosphate can turn a protein on OR off', 'G proteins: GTP on, GDP off; GEF turns on, GAP turns off, GDI holds off', 'Small G proteins (Ras, Rho) are lipid-anchored'],
 'Building blocks: docking, domains and feedback': ['PH binds phosphoinositides; SH2 and PTB bind phosphotyrosine; SH3 binds proline-rich sequences', 'Positive feedback sustains; delayed negative feedback makes oscillations', 'Receptors are turned off by endocytosis, then recycled or degraded'],
 'Second messengers': ['cAMP, cGMP, Ca2+, IP3, DAG', 'DAG is the only membrane-bound one; ATP is not a second messenger'],
 'Intracellular (nuclear hormone) receptors': ['Small hydrophobic signals (steroids, vitamin D) cross the membrane', 'Receptor has ligand-binding, DNA-binding and activation domains, and turns genes on directly'],
 'GPCRs: the main event': ['Seven transmembrane passes', 'Active Gα holds GTP; it splits from βγ and activates an effector', 'RGS speeds GTP hydrolysis to reset', 'Gαs stimulates and Gαi inhibits adenylyl cyclase; Gαq activates PLC; Gαt is transducin'],
 'The adenylyl cyclase → cAMP → PKA pathway': ['Adenylyl cyclase makes cAMP from ATP; phosphodiesterase destroys it (caffeine blocks PDE)', 'cAMP binds PKA regulatory subunits and releases the catalytic subunits', 'PKA turns glycogen synthase OFF and phosphorylase kinase ON', 'Each step amplifies the signal'],
 'Drugs on receptors': ['Agonist mimics the ligand and activates', 'Antagonist blocks without activating (beta blockers)'],
}

STORY = {
 'l1': "Chapter 1 of the whole course. Everything a cell does happens at or through a membrane, so this is the foundation. The course moves outward from here: the wall of the cell (L1), the stuff just outside it (L2), how cells hold onto each other (L3), and how they talk (L4). After that the signaling gets deep (L5 to L8) and then we watch it break in cancer (L9 to L11).",
 'l2': "Chapter 2. We step outside the cell to the material cells sit in. Integrins at the end of this lecture are the bridge back inside, and anoikis is your first preview of how cancer cells escape the rules.",
 'l3': "Chapter 3. How cells hook onto each other and onto the matrix. Watch for β-catenin: it glues cadherins to actin here and comes back as the Wnt signal in Lecture 11.",
 'l4': "Chapter 4. How cells talk. This is the toolkit for the rest of the course: GEFs and GAPs (Ras in L8), SH2 and PH domains (L8), Gα letters and cAMP (L5). If a later lecture feels hard, the basic idea is usually here.",
}

# Fixes from the Midterm 1 exam: what cost marks goes into the text where it's taught
FIX = {
 '01_membranes.md': [('#### Phospholipids, defined', ':::trap\nSialic acid (NANA) on the sugar tree means **ganglioside**, not cerebroside. One telltale word points to one name. (Midterm 1 MC 9.)\n:::\n\n#### Phospholipids, defined'),
                     ('#### Phospholipids, defined\n\n', '#### Phospholipids, defined\n\n'),
                     ('{{fig:mt1_l1_3}}', ':::trap\nDirection questions flip easily. Moved to the **cold**, cells make **more unsaturated and shorter** tails to stay fluid. Moved to the **heat**, they make **fewer unsaturated (more saturated) and longer** tails. Think butter: saturated fat is solid in the fridge. (Midterm 1 MC 10.)\n:::\n\n{{fig:mt1_l1_3}}')],
 '02_ecm.md': [('{{fig:mt1_l2_7}}', ':::trap\nWhy does type IV collagen make a sheet instead of a fibril? Its Gly-X-Y repeat is **interrupted** (so it bends), and it **keeps its globular end domains**, which link molecules head to head into a net. "Lacks fibril-associated collagens" sounds right but isn\'t the reason. (Midterm 1 MC 6.)\n:::\n\n{{fig:mt1_l2_7}}'),
               ('### Integrins: the cell\'s ECM receptors', ':::trap\nTwo blanks in order: to stain the **basal lamina** use **laminin**; to stain **connective tissue** use **fibronectin**. Write each answer next to its blank before reading the options. (Midterm 1 MC 14.)\n:::\n\n### Integrins: the cell\'s ECM receptors')],
 '03_junctions.md': [('### Gap junctions (the tunnels)', ':::trap\nThe barrier **between** cells (paracellular) is the **tight junction**, not the gap junction. Gap junctions are tunnels that let things through. (Midterm 1 FIB 16D.)\n:::\n\n### Gap junctions (the tunnels)')],
}

for f in sorted(glob.glob(f'{D}/0[1-4]_*.md')):
    t = open(f, encoding='utf-8').read()
    for a, b in HEAD_FIX.items(): t = t.replace('### ' + a, '### ' + b)
    lid = re.search(r'\{#(l\d)\}', t).group(1)
    t = re.sub(r'(\{#' + lid + r'\}\n)', r'\1\n:::story\n' + STORY[lid] + '\n:::\n', t, count=1)
    for a, b in FIX.get(os.path.basename(f), []):
        assert a in t, (f, a); t = t.replace(a, b, 1)
    def addkey(m):
        h = m.group(1).strip()
        if h not in KEYS: raise SystemExit('no key for: ' + h)
        return f'### {h}\n\n:::key\n' + '\n'.join('- ' + k for k in KEYS[h]) + '\n:::\n'
    t = re.sub(r'^### (.+)\n', addkey, t, flags=re.M)
    open(f, 'w', encoding='utf-8').write(t)
    print(os.path.basename(f), 'ok')
