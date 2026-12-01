"""Check the public discovery surfaces after the editorial migration."""
import json
from pathlib import Path
from xml.etree import ElementTree as ET
ROOT = Path(__file__).resolve().parents[1]
entries = json.loads((ROOT / 'content/articles.json').read_text())
notes = [e for e in entries if e['type'] == 'Design note']
assert len(notes) >= 16
assert not any(e['type'] == 'Journal' for e in entries)
home = (ROOT / 'index.html').read_text()
assert 'Design Notes</h2>' in home
assert 'Development Journal</h2>' not in home
search = json.loads((ROOT / 'search-index.json').read_text())
locs = {x.text for x in ET.parse(ROOT / 'sitemap.xml').iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')}
for e in entries:
    slug = e['slug']
    assert (ROOT / 'stories' / slug / 'index.html').exists()
    assert any(x['url'] == 'stories/' + slug + '/' for x in search)
    assert 'https://peterdsouza247.github.io/4thframe/stories/' + slug + '/' in locs
    assert all(r in {x['slug'] for x in entries} for r in e['related'])
for e in notes:
    assert 'stories/' + e['slug'] + '/' in home
    assert (ROOT / 'content/drafts' / (e['slug'] + '.md')).exists()
print('Design Notes: discovery surfaces verified')
