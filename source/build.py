import markdown, re, pathlib
src = pathlib.Path('guide.md').read_text(encoding='utf-8')
md = markdown.Markdown(extensions=['tables', 'toc', 'sane_lists'], extension_configs={'toc': {'toc_depth': '2-2', 'permalink': False}})
body = md.convert(src)
body = body.replace('<table>', '<div class="table-wrap"><table>').replace('</table>', '</table></div>')
toc = ''.join(f'<li><a href="#{t["id"]}">{t["name"]}</a></li>' for t in md.toc_tokens)

def box(x, w, name, role, main=False):
    cx = x + w / 2
    cls = 'box main' if main else 'box'
    return (f'<rect class="{cls}" x="{x}" y="88" width="{w}" height="56" rx="8"/>'
            f'<text class="name" x="{cx}" y="112" text-anchor="middle">{name}</text>'
            f'<text class="quiet" x="{cx}" y="128" text-anchor="middle">{role}</text>')

svg = f'''<figure class="diagram">
<svg viewBox="0 0 760 204" role="img" aria-label="Rekordbox reaches listeners through a virtual cable, an encoder and Icecast">
<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path class="head" d="M0 0L10 5L0 10z"/></marker></defs>
<text class="title" x="24" y="34">Rekordbox reaches listeners through a virtual cable, an encoder and Icecast</text>
<rect class="zone" x="24" y="56" width="570" height="124" rx="8"/>
<text class="quiet" x="40" y="77">On your PC</text>
<g class="lines"><path d="M158 116H180" marker-end="url(#arrow)"/><path d="M298 116H320" marker-end="url(#arrow)"/><path d="M438 116H460" marker-end="url(#arrow)"/><path d="M578 116H622" marker-end="url(#arrow)"/></g>
{box(40, 118, 'Rekordbox', 'DJ software')}
<text class="quiet" x="99" y="164" text-anchor="middle">out: CABLE Input</text>
{box(180, 118, 'VB-CABLE', 'virtual cable')}
{box(320, 118, 'BUTT', 'MP3 encoder')}
<text class="quiet" x="379" y="164" text-anchor="middle">in: CABLE Output</text>
{box(460, 118, 'Icecast', 'stream server', True)}
<text class="quiet" x="519" y="164" text-anchor="middle">port 8000, /listen.mp3</text>
{box(622, 114, 'Listeners', 'browser or VLC')}
</svg>
<figcaption>Signal chain: four programs on one PC, then listeners.</figcaption>
</figure>'''
assert '<!--DIAGRAM-->' in body
body = body.replace('<!--DIAGRAM-->', svg)

page = pathlib.Path('template.html').read_text(encoding='utf-8')
page = page.replace('{{TOC}}', toc).replace('{{BODY}}', body)
pathlib.Path('../index.html').write_text(page, encoding='utf-8')
print('ok', len(page))
