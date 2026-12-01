"""Turn sections of the built guide back into guide markdown (the reverse of engine/guide/build.py)."""
import re, sys
from bs4 import BeautifulSoup, NavigableString

def inline(el):
    out = []
    for c in el.children:
        if isinstance(c, NavigableString): out.append(re.sub(r'\s+', ' ', str(c))); continue
        if c.name in ('strong', 'b'): t = inline(c).strip(); out.append(f'**{t}**' if t else '')
        elif c.name in ('em', 'i'): t = inline(c).strip(); out.append(f'*{t}*' if t else '')
        elif c.name == 'a': out.append(f'[{inline(c).strip()}]({c.get("href")})')
        elif c.name == 'code': out.append(f'`{c.get_text()}`')
        elif c.name == 'br': out.append(' ')
        else: out.append(inline(c))
    return ''.join(out)

def table(t):
    rows = [[inline(x).strip().replace('|', '\\|') for x in r.find_all(['th', 'td'])] for r in t.find_all('tr')]
    n = max(len(r) for r in rows); rows = [r + [''] * (n - len(r)) for r in rows]
    return '\n'.join(['| ' + ' | '.join(rows[0]) + ' |', '|' + '---|' * n] + ['| ' + ' | '.join(r) + ' |' for r in rows[1:]])

def lst(el, ordered):
    lines = []
    for k, li in enumerate(el.find_all('li', recursive=False)):
        lines.append(f'{k + 1}. ' if ordered else '- ')
        lines[-1] += inline(li).strip()
    return '\n'.join(lines)

def blocks(nodes):
    out = []
    for el in nodes:
        if not getattr(el, 'name', None): continue
        cls = el.get('class') or []
        if el.name == 'p': out.append(inline(el).strip())
        elif el.name in ('h3', 'h4'):
            i = el.get('id'); t = inline(el).strip()
            out.append(('### ' if el.name == 'h3' else '#### ') + t + (f' {{#{i}}}' if i else ''))
        elif el.name == 'ul': out.append(lst(el, False))
        elif el.name == 'ol': out.append(lst(el, True))
        elif el.name == 'div' and 'tbl' in cls: out.append(table(el.find('table')))
        elif el.name == 'aside':
            kind = next(k[3:] for k in cls if k.startswith('co-'))
            for lab in el.select('.co-lab'): lab.decompose()
            out.append(f':::{kind}\n' + '\n\n'.join(blocks(el.children)) + '\n:::')
        elif el.name == 'div' and 'pq' in cls:
            det = el.find('details'); summ = det.find('summary'); summ.decompose()
            ans = '\n\n'.join(blocks(det.children)); det.extract()
            q = '\n\n'.join(blocks(el.children))
            q = re.sub(r'^(\d+)\.', r'\1\\.', q)
            out.append(f':::q\n{q}\n???\n{ans}\n:::')
        elif el.name == 'figure' and 'slide' in cls:
            sid = re.search(r'slides/(L\d+-\d+)\.jpg', str(el)).group(1)
            cap = el.find('figcaption'); [t.decompose() for t in cap.select('.fig-tag')]
            out.append('{{slide:' + sid + '|' + cap.get_text().strip() + '}}')
        elif el.name == 'figure' and 'diagram' in cls:
            cap = el.find('figcaption'); [t.decompose() for t in cap.select('.fig-tag')]
            out.append('{{fig:UNKNOWN|' + cap.get_text().strip() + '}}')
        elif el.name == 'table': out.append(table(el))
        else: out.append(inline(el).strip())
    return [b for b in out if b]

def section(main, sid):
    h2 = main.find('h2', id=sid); nodes = []; n = h2.find_next_sibling()
    while n is not None and n.name != 'h2': nodes.append(n); n = n.find_next_sibling()
    return f'## {inline(h2).strip()} {{#{sid}}}\n\n' + '\n\n'.join(blocks(nodes)) + '\n'

if __name__ == '__main__':
    src, outdir = sys.argv[1], sys.argv[2]
    main = BeautifulSoup(open(src, encoding='utf-8').read(), 'html.parser').find('main')
    for pair in sys.argv[3:]:
        fn, ids = pair.split('=')
        md = '\n'.join(section(main, i) for i in ids.split(','))
        open(f'{outdir}/{fn}', 'w', encoding='utf-8').write(md); print(fn, len(md.split()), 'words')
