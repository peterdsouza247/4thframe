#!/usr/bin/env python3
"""Generate review proofs: 6x9 no-bleed print PDF and reflowable EPUB3."""
import argparse
from pathlib import Path
import re
import subprocess
import tempfile
import zipfile
import xml.etree.ElementTree as ET
from weasyprint import HTML
import fitz

TITLE = 'Engineering the Impossible'
SUBTITLE = 'What Grand Theft Auto VI Teaches Us About Building Virtual Worlds'
AUTHOR = 'Peter D’Souza'
PRINT_CSS = r'''
@page { size: 6in 9in; margin: .72in .64in .72in .64in;
  @bottom-center { content: counter(page); font: 9pt "Liberation Serif"; } }
@page :left { margin-left: .63in; margin-right: .85in; }
@page :right { margin-left: .85in; margin-right: .63in; }
@page title { @bottom-center { content: none; } }
html { font-family: "Liberation Serif", serif; font-size: 11pt; line-height: 1.42; color: #161616; }
body { margin: 0; }
header#title-block-header { page: title; break-after: page; text-align: center; padding-top: 1.45in; }
h1.title { font-size: 30pt; line-height: 1.1; margin: 0 0 .3in; }
p.subtitle { font-size: 16pt; line-height: 1.3; margin: 0 0 .65in; text-indent: 0; }
p.author { font-size: 14pt; text-indent: 0; }
p.proof { font-size: 9pt; line-height: 1.4; text-indent: 0; margin-top: 1in; }
header#title-block-header p { text-align: center; }
nav#TOC { break-after: page; font-size: 10pt; line-height: 1.25; }
nav#TOC::before { content: "Contents"; display: block; font: bold 22pt "Liberation Serif"; margin-bottom: .2in; }
nav#TOC ul { list-style: none; margin: 0; padding-left: 0; }
nav#TOC ul ul { padding-left: .15in; }
nav#TOC li { margin: .05in 0; break-inside: avoid; }
nav#TOC > ul > li { margin-top: .13in; }
nav#TOC a::after { content: leader('.') target-counter(attr(href), page); }
section.level1, section.level2 { break-before: page; }
section.level1 > h1 { font-size: 24pt; line-height: 1.15; margin: .22in 0 .32in; }
section.level1.part > h1 { padding-top: 1.55in; font-size: 29pt; }
section.level2 > h2 { font-size: 21pt; line-height: 1.16; margin: .2in 0 .28in; }
h3 { font-size: 13pt; line-height: 1.22; margin: .2in 0 .08in; break-after: avoid; }
h1,h2,h3 { font-weight: bold; break-after: avoid; }
p { margin: 0 0 .095in; orphans: 3; widows: 3; text-align: left; }
blockquote { margin: .15in .22in; }
a { color: inherit; text-decoration: none; }
sup { font-size: 7.5pt; line-height: 0; }
section.footnotes { break-before: page; font-size: 9pt; line-height: 1.32; overflow-wrap: anywhere; }
section.footnotes h1 { font-size: 22pt; }
section.footnotes ol { padding-left: .2in; }
section.footnotes li { margin-bottom: .09in; }
section.footnotes li a[href^="http"]::after { content: " (" attr(href) ")"; font-size: 8pt; overflow-wrap: anywhere; }
a.footnote-back { display: none; }
hr { display: none; }
'''
EPUB_CSS = r'''
body { line-height: 1.5; margin: 0 4%; }
h1,h2,h3 { line-height: 1.2; margin: 1em 0 .5em; }
h1 { font-size: 1.65em; }
h2 { font-size: 1.45em; }
h3 { font-size: 1.15em; }
p { margin: 0 0 .8em; }
blockquote { margin: 1em 1.25em; }
img { max-width: 100%; }
section.footnotes { font-size: .92em; overflow-wrap: break-word; }
a { overflow-wrap: break-word; }
'''

def build(source, output):
    text = source.read_text(encoding='utf-8')
    match = re.search(r'^# Introduction — ', text, re.M)
    if not match:
        raise ValueError('Introduction missing')
    text = text[match.start():]
    text = re.sub(r'^---\s*$', '', text, flags=re.M)
    chapters = [int(n) for n in re.findall(r'^## (\d+)\. ', text, re.M)]
    assert chapters == list(range(1, 43)), chapters
    assert len(re.findall(r'^# Part \d+ — ', text, re.M)) == 7
    assert len(re.findall(r'^# Interlude [IVX]+ — ', text, re.M)) == 6
    definitions = re.findall(r'^\[\^(c\d+-\d+)\]:', text, re.M)
    references = re.findall(r'\[\^(c\d+-\d+)\](?!:)', text)
    assert set(definitions) == set(references) and len(definitions) == len(set(definitions)) == 152
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as temp:
        tmp = Path(temp)
        md = tmp / 'manuscript.md'
        md.write_text(text, encoding='utf-8')
        css = tmp / 'kindle.css'
        css.write_text(EPUB_CSS, encoding='utf-8')
        common = ['pandoc', str(md), '--from=markdown', '--toc', '--toc-depth=2',
                  '--metadata', 'title='+TITLE, '--metadata', 'subtitle='+SUBTITLE,
                  '--metadata', 'author='+AUTHOR, '--metadata', 'lang=en-GB',
                  '--metadata', 'description=Independent editorial analysis; research cut-off 4 December 2026. Editorial proof.']
        epub = output / 'engineering-the-impossible-kindle.epub'
        subprocess.run(common + ['--to=epub3', '--split-level=2', '--css', str(css), '-o', str(epub)], check=True)
        markup = subprocess.check_output(common + ['--to=html5', '--standalone', '--section-divs'], text=True)
        markup = re.sub(r'<style>.*?</style>', '', markup, flags=re.S)
        markup = markup.replace('</head>', '<style>'+PRINT_CSS+'</style></head>', 1)
        markup = markup.replace('</header>', '<p class="proof">Fourth Frame · Independent editorial proof<br>Research cut-off: 4 December 2026<br>Not affiliated with Rockstar Games or Take-Two Interactive.</p></header>', 1)
        markup = re.sub(r'(<section\b[^>]*\bid="part-[^"]+"[^>]*\bclass=")level1("[^>]*>)', r'\1level1 part\2', markup)
        markup = re.sub(r'(<section[^>]*class="footnotes[^>]*>)', r'\1<h1>Source notes</h1>', markup, count=1)
        pdf = output / 'engineering-the-impossible-paperback.pdf'
        HTML(string=markup, base_url=str(tmp)).write_pdf(str(pdf))
    with zipfile.ZipFile(epub) as z:
        assert z.testzip() is None
        assert z.read('mimetype') == b'application/epub+zip'
        assert z.infolist()[0].filename == 'mimetype' and z.infolist()[0].compress_type == zipfile.ZIP_STORED
        assert any(n.endswith('/nav.xhtml') for n in z.namelist())
        for name in z.namelist():
            if name.endswith(('.xhtml','.opf','.xml','.ncx')):
                ET.fromstring(z.read(name))
    with fitz.open(pdf) as document:
        assert len(document) > 150
        for page in document:
            assert abs(page.rect.width-432) < .1 and abs(page.rect.height-648) < .1
            assert '\ufffd' not in page.get_text()
            for b in page.get_text('blocks'):
                assert b[0] >= 15 and b[1] >= 15 and b[2] <= page.rect.width-15 and b[3] <= page.rect.height-15, (page.number, b[:4])
        print(f'Paperback: {len(document)} pages, 6 x 9 inches, no bleed.')
    print(f'Built 42 chapters, 7 parts, 6 interludes, {len(definitions)} unique source notes.')
    print(pdf, pdf.stat().st_size, 'bytes')
    print(epub, epub.stat().st_size, 'bytes')

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, default=Path(__file__).with_name('manuscript.md'))
    parser.add_argument('--output', type=Path, default=Path(__file__).with_name('editions'))
    args = parser.parse_args()
    build(args.source, args.output)
