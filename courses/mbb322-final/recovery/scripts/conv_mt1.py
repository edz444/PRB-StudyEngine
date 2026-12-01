"""Convert the Midterm 1 HTML study guide into guide markdown (L1-L4) plus a figure module."""
import re, sys, json, html as H
from bs4 import BeautifulSoup, NavigableString

src = open(sys.argv[1], encoding='utf-8').read()
s = BeautifulSoup(src, 'html.parser')
wrap = s.find('div', class_='wrap')

def clean(t):
    t = t.replace('—', ', ').replace(' ,', ',').replace(',,', ',')
    t = t.replace('“', '"').replace('”', '"').replace('‘', "'").replace('’', "'")
    t = re.sub(r',\s*,', ',', t)
    return t

def inline(el):
    out = []
    for c in el.children:
        if isinstance(c, NavigableString):
            out.append(re.sub(r'\s+', ' ', str(c)))
        elif c.name in ('b', 'strong'):
            t = inline(c).strip()
            out.append(f'**{t}**' if t else '')
        elif c.name in ('i', 'em'):
            t = inline(c).strip(); out.append(f'*{t}*' if t else '')
        elif c.name == 'span' and 'lab' in (c.get('class') or []):
            continue
        elif c.name == 'br':
            out.append(' ')
        elif c.name in ('sub', 'sup'):
            out.append(inline(c))
        else:
            out.append(inline(c))
    return clean(''.join(out))

FIGS = []
def table_md(tb):
    rows = tb.find_all('tr')
    cells = [[inline(c).strip().replace('|', '/') for c in r.find_all(['th', 'td'])] for r in rows]
    n = max(len(r) for r in cells)
    cells = [r + [''] * (n - len(r)) for r in cells]
    out = ['| ' + ' | '.join(cells[0]) + ' |', '|' + '---|' * n]
    out += ['| ' + ' | '.join(r) + ' |' for r in cells[1:]]
    return '\n'.join(out)

BOX = {'hook': 'hook', 'connect': 'conn', 'trap': 'trap', 'prof': 'she'}
def block(el, lec):
    cls = el.get('class') or []
    if el.name == 'p':
        if 'eyebrow' in cls: return ''
        return inline(el).strip()
    if el.name in ('ul', 'ol'):
        mark = '-' if el.name == 'ul' else '1.'
        return '\n'.join(f'{mark} {inline(li).strip()}' for li in el.find_all('li', recursive=False))
    if el.name == 'h4':
        return '#### ' + inline(el).strip()
    if el.name == 'div' and any(k in cls for k in BOX):
        k = BOX[next(k for k in BOX if k in cls)]
        inner = []
        kids = [c for c in el.children if not (isinstance(c, NavigableString) and not c.strip())]
        if any(getattr(c, 'name', None) in ('p', 'ul', 'ol', 'table', 'div') for c in kids):
            for c in kids:
                if isinstance(c, NavigableString): inner.append(clean(str(c)).strip())
                elif c.name == 'span' and 'lab' in (c.get('class') or []): continue
                else: inner.append(block(c, lec) if c.name in ('p', 'ul', 'ol', 'div') else inline(c))
            body = '\n\n'.join(x for x in inner if x)
        else:
            body = inline(el).strip()
        return f':::{k}\n{body}\n:::'
    if el.name == 'div' and 'tablewrap' in cls:
        return table_md(el.find('table'))
    if el.name == 'table':
        return table_md(el)
    if el.name == 'figure':
        svg = el.find('svg'); cap = inline(el.find('figcaption')).strip() if el.find('figcaption') else ''
        name = f'mt1_{lec}_{len(FIGS)+1}'
        FIGS.append((name, str(svg), cap))
        return '{{fig:' + name + '}}'
    if el.name == 'div' and ('big-picture' in cls or 'cheat' in cls):
        return '\n\n'.join(b for b in (block(c, lec) for c in el.children if getattr(c, 'name', None)) if b)
    if el.name == 'div' and 'chain' in cls:
        return ' → '.join(inline(x).strip() for x in el.find_all('span', class_='step'))
    if el.name == 'h3':
        return '### ' + inline(el).strip()
    if el.name == 'div':
        return '\n\n'.join(b for b in (block(c, lec) for c in el.children if getattr(c, 'name', None)) if b)
    return inline(el).strip()

TITLES = {'l1': ('Lecture 1: membranes', '01_membranes.md'), 'l2': ('Lecture 2: the extracellular matrix and integrins', '02_ecm.md'),
          'l3': ('Lecture 3: cell junctions and adhesion', '03_junctions.md'), 'l4': ('Lecture 4: cell signaling basics', '04_signaling.md')}
outdir = sys.argv[2]
for lid, (title, fn) in TITLES.items():
    sec = wrap.find('section', id=lid)
    parts = [f'## {title} {{#{lid}}}']
    for el in sec.children:
        if not getattr(el, 'name', None) or el.name == 'h2': continue
        b = block(el, lid)
        if b: parts.append(b)
    md = '\n\n'.join(parts) + '\n'
    open(f'{outdir}/{fn}', 'w', encoding='utf-8').write(md)
    print(fn, len(md.split()), 'words')
# figures module
py = ['from diagrams_a import FIGS', 'MT1 = {}']
for n, svg, cap in FIGS:
    py.append(f'FIGS[{n!r}] = ({("<div class=\"m1\">" + svg + "</div>")!r}, {clean(cap)!r})')
open(f'{outdir}/diagrams_mt1.py', 'w', encoding='utf-8').write('\n'.join(py) + '\n')
print(len(FIGS), 'figures')
