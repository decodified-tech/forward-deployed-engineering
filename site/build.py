"""Build one portable HTML file with Pandoc and Graphviz."""
import base64
import html
import json
import re
import subprocess
from pathlib import Path

repo = 'https://github.com/decodified-tech/forward-deployed-engineering/blob/main/'
pages = {}


def diagram(match):
    graph = ['digraph {graph [bgcolor="transparent"]; node [shape=box style="rounded,filled" fontname="Helvetica" color="#137660" fillcolor="#e5f7ec"]; edge [color="#295467" fontname="Helvetica" fontsize=11];']
    for line in html.unescape(match[1]).splitlines()[1:]:
        for key, label in re.findall(r'([A-Z])[\[{]([^\]}]+)', line):
            graph.append(f'{key} [label={json.dumps(label, ensure_ascii=False)}];')
        src, dst = line.strip().split(' -->')
        edge = re.match(r'(?:\|([^|]+)\|)?\s*([A-Z])', dst)
        graph.append(f'{src[0]} -> {edge[2]} [label="{edge[1] or ""}"];')
    svg = subprocess.check_output(['dot', '-Tsvg'], input=('\n'.join(graph)+'}').encode())
    return '<img alt="Flow diagram explained below" src="data:image/svg+xml;base64,' + base64.b64encode(svg).decode() + '">'


for path in sorted(Path('.').glob('*.md')):
    title = next(x[2:] for x in path.read_text().splitlines() if x.startswith('# '))
    body = subprocess.check_output(['pandoc', '-f', 'gfm', '-t', 'html5', '--wrap=none',
                                    '--no-highlight', str(path)], text=True)
    body = re.sub(r'<pre class="mermaid"><code>(.*?)</code></pre>', diagram, body, flags=re.S)
    body = re.sub(r'href="([^":]+)\.md"', r'href="#\1"', body)
    body = re.sub(r'href="(?!https?:|#)', 'href="' + repo, body)
    for img in ['banner.svg', 'parcels.svg']:
        if img in body:
            body = body.replace('src="'+img+'"','src="data:image/svg+xml;base64,' +
                                base64.b64encode(Path(img).read_bytes()).decode()+'"')
    if path.stem == 'README':
        body = body[body.index('<h1'):]
    pages[path.stem] = [title, body]

template = Path('site/template.html').read_text()
Path('docs/index.html').write_text(template.replace('COURSE_DATA', json.dumps(pages).replace('</', '<\\/')))
