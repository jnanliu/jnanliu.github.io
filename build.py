#!/usr/bin/env python3
"""Fill the official Minimal Light HTML template using Python's standard library."""
import json
import struct
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
papers = json.loads((ROOT / 'data/publications.json').read_text())
items = []
venues = {
    'TMLR': 'Transactions on Machine Learning Research',
    'ICLR': 'International Conference on Learning Representations',
    'ACL': 'Annual Meeting of the Association for Computational Linguistics',
    'ICML': 'International Conference on Machine Learning',
}
for p in papers:
    if not p['selected']:
        continue
    authors = escape(p['authors']).replace('Junnan Liu', '<strong>Junnan Liu</strong>')
    venue = escape(p['venue'])
    title = escape(p['title'])
    link = escape(p['url'], quote=True)
    figure = escape(p['figure'], quote=True)
    figure_alt = escape(p['figure_alt'], quote=True)
    pdf = escape(p.get('pdf_url', p['figure_source']), quote=True)
    venue_name = p.get('venue_name', venues.get(p['venue']))
    year = p['year']
    if p.get('status') == 'accepted':
        conference = f'{escape(venue_name)} <strong>({venue} {year})</strong>' if venue_name else f'{venue} {year}'
        periodical = f'Accepted at the {conference}' if venue_name else f'Accepted at {conference}'
    else:
        periodical = f'{escape(venue_name)} <strong>({venue})</strong>, {year}' if venue_name else f'{venue}, {year}'
    bibtex_path = escape(p['bibtex'], quote=True)
    bibtex = escape((ROOT / p['bibtex']).read_text().strip())
    citation_id = 'bibtex-' + Path(p['bibtex']).stem
    code_link = ''
    if p.get('code_url'):
        code_url = escape(p['code_url'], quote=True)
        code_link = f'<a href="{code_url}" class="btn btn-sm z-depth-0" target="_blank" rel="noopener noreferrer">Code</a>'
    assert (ROOT / p['figure']).is_file(), p['figure']
    figure_width, figure_height = struct.unpack('>II', (ROOT / p['figure']).read_bytes()[16:24])
    items.append(f'''<li>
<div class="pub-row">
  <div class="col-sm-3 abbr">
    <abbr class="badge">{venue}</abbr>
    <a href="{figure}" target="_blank" rel="noopener" aria-label="View figure: {title}"><img src="{figure}" class="teaser img-fluid z-depth-1" alt="{figure_alt}" width="{figure_width}" height="{figure_height}" loading="lazy" /></a>
  </div>
  <div class="col-sm-9">
    <div class="title"><a href="{link}" target="_blank" rel="noopener noreferrer">{title}</a></div>
    <div class="author">{authors}</div>
    <div class="periodical"><em>{periodical}.</em></div>
    <div class="links">
      <a href="{pdf}" class="btn btn-sm z-depth-0" target="_blank" rel="noopener noreferrer">PDF</a>
      {code_link}
      <button type="button" class="btn btn-sm z-depth-0 bibtex-toggle" aria-expanded="false" aria-controls="{citation_id}">BibTeX</button>
    </div>
    <div id="{citation_id}" class="bibtex-panel" role="region" aria-label="BibTeX citation for {title}" hidden>
      <div class="bibtex-actions">
        <button type="button" class="bibtex-copy">Copy</button>
        <a href="{bibtex_path}" download>Download .bib</a>
        <span class="bibtex-status" role="status"></span>
      </div>
      <pre tabindex="0"><code>{bibtex}</code></pre>
    </div>
  </div>
</div>
</li>''')
template = (ROOT / 'template.html').read_text()
assert template.count('<!-- PUBLICATIONS -->') == 1
(ROOT / 'index.html').write_text(template.replace('<!-- PUBLICATIONS -->', '\n'.join(items)))
print(f'Built index.html with {len(items)} selected publications and original paper figures.')
