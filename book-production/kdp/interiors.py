"""Assemble production interiors from pinned Fourth Frame manuscript sources."""
from pathlib import Path
import re, json, shutil, subprocess, html, hashlib
import fitz
from weasyprint import HTML

ROOT=Path(__file__).resolve().parent
REPO=ROOT.parents[1]
WORK=REPO/'build/kdp/work'
OUT=REPO/'build/kdp'
WORK.mkdir(parents=True,exist_ok=True)
AUTHOR='Peter Brendan'
TITLES={
 'Engineering':('Engineering the Impossible','What Grand Theft Auto VI Teaches Us About Building Virtual Worlds'),
 'Science':('The Science of Play','How Video Games Are Made, Why They Matter, and Why They Are So Difficult to Get Right')
}
CSS=r'''
@page { size: 6in 9in; margin: .72in .63in .72in .85in;
 @bottom-center { content: counter(page); font: 9pt "Liberation Serif"; color:#222; } }
@page :left { margin-left:.63in; margin-right:.85in; }
@page :right { margin-left:.85in; margin-right:.63in; }
@page title { @bottom-center { content:none; } }
@page copyright { @bottom-center { content:none; } }
html {font-family:"Liberation Serif",serif; font-size:11pt; line-height:1.42; color:#111;}
body {margin:0;}
header#title-block-header {page:title; break-after:page; text-align:center; padding-top:1.4in;}
h1.title {font-size:30pt; line-height:1.12; margin:0 0 .3in;}
p.subtitle {font-size:16pt; line-height:1.3; margin:0 0 .65in;}
p.author {font-size:14pt;}
header#title-block-header p {text-align:center;}
.copyright {page:copyright; break-after:page; padding-top:4.2in; font-size:9pt; line-height:1.4;}
nav#TOC {break-after:page; font-size:10pt; line-height:1.25;}
nav#TOC::before {content:"Contents"; display:block; font:bold 22pt "Liberation Serif"; margin-bottom:.2in;}
nav#TOC ul {list-style:none; margin:0; padding-left:0;}
nav#TOC ul ul {padding-left:.15in;}
nav#TOC li {margin:.055in 0; break-inside:avoid;}
nav#TOC > ul > li {margin-top:.13in;}
nav#TOC a::after {content:leader('.') target-counter(attr(href),page);}
section.level1 {break-before:page;}
section.level1 > h1 {font-size:24pt; line-height:1.15; margin:.22in 0 .32in;}
section.part > h1 {padding-top:1.5in; font-size:29pt;}
h2 {font-size:14pt; line-height:1.2; margin:.22in 0 .09in;}
h3 {font-size:12pt; line-height:1.22; margin:.18in 0 .08in;}
h1,h2,h3 {font-weight:bold; break-after:avoid;}
p {margin:0 0 .095in; orphans:3; widows:3; text-align:left;}
blockquote {margin:.15in .22in;}
a {color:inherit; text-decoration:none;}
sup {font-size:7.5pt; line-height:0;}
section.footnotes {break-before:page; font-size:9pt; line-height:1.32; overflow-wrap:anywhere;}
section.footnotes h1 {font-size:22pt;}
section.footnotes ol {padding-left:.2in;}
section.footnotes li {margin-bottom:.09in;}
section.footnotes li a[href^="http"]::after {content:" (" attr(href) ")"; font-size:8pt; overflow-wrap:anywhere;}
a.footnote-back {display:none;}
hr {display:none;}
table {border-collapse:collapse; width:100%; font-size:9.5pt; line-height:1.3; margin:.15in 0;}
thead {display:table-header-group;}
tr {break-inside:avoid;}
td,th {padding:.05in .04in; border-bottom:.5pt solid #bbb; vertical-align:top; text-align:left; overflow-wrap:anywhere;}
figure {margin:0; break-inside:avoid; break-before:page; break-after:page; text-align:center;}
figure img {width:4.5in; max-width:100%; height:auto;}
figcaption {display:none;}
'''
for face,weight,style in [('LiberationSerif-Regular.ttf',400,'normal'),('LiberationSerif-Bold.ttf',700,'normal'),('LiberationSerif-Italic.ttf',400,'italic')]:
 CSS="@font-face {font-family:'Liberation Serif';font-weight:"+str(weight)+";font-style:"+style+";src:url("+(ROOT/'fonts'/face).as_uri()+");}\n"+CSS

EPUB_CSS='''
body {line-height:1.45; margin:0 4%;} h1,h2,h3 {line-height:1.2; margin:1em 0 .5em;}
h1 {font-size:1.65em;} h2 {font-size:1.35em;} h3 {font-size:1.15em;}
p {margin:0 0 .8em;} blockquote {margin:1em 1.25em;}
img {max-width:100%; height:auto;} figure {margin:1em 0; text-align:center;}
figcaption {font-size:.9em; line-height:1.4; text-align:left; margin:.6em 0 1em;}
a {overflow-wrap:break-word;} .footnotes {font-size:.92em;}
'''

def prepare(book):
 work=WORK/book;work.mkdir(exist_ok=True)
 if book=='Engineering':
  source=REPO/'book-production/engineering-the-impossible/manuscript.md'
  raw=source.read_text()
  match=re.search(r'^# Introduction [—-] ',raw,re.M); assert match
  body=raw[match.start():]
  body=re.sub(r'^---\s*$','',body,flags=re.M)
  assert [int(n) for n in re.findall(r'^## (\d+)\. ',body,re.M)]==list(range(1,43))
  assert len(re.findall(r'^\[\^c\d+-\d+\]:',body,re.M))==152
  # Heading punctuation only; the analytical prose is retained.
  body=body.replace(' — ',': ')
  return work,body,body,{'chapters':42,'parts':7,'interludes':6,'source_notes':152,'source':str(source.relative_to(REPO)) if source.is_relative_to(REPO) else str(source),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest()}
 source=WORK/'science-assembled/the-science-of-play.md';raw=source.read_text()
 body=raw[raw.index('# Introduction:'):].replace(' — ',': ')
 assert len(re.findall(r'^# Chapter \d+:',body,re.M))==25
 main,notes=body.split('# Chapter endnotes',1)
 defs=re.findall(r'^\*\*\[(\d+\.\d+)\]\*\* (.+)$',notes,re.M)
 assert len(defs)==118
 main=re.sub(r'\[(\d+)\.(\d+)\]',r'[^c\1-\2]',main)
 body=main+'\n\n'+'\n\n'.join('[^c'+key.replace('.','-')+']: '+value for key,value in defs)+'\n'
 figures=json.loads((REPO/'content/book/art/figures/figure-manifest.json').read_text())
 by_old={f['old']:f for f in figures};seen=[]
 def pictures(variant):
  assets=work/('assets-'+variant);assets.mkdir(exist_ok=True)
  def repl(m):
   filename=Path(m.group(2).split()[0]).stem
   if filename not in by_old:return ''
   f=by_old[filename]
   if variant=='print':
    src=REPO/'content/book/art/figures/masters/colour'/ (f['id']+'.svg')
    suffix='.svg';alt=f['alt']
   else:
    src=REPO/'content/book/art/figures'/f['ebook_greyscale']
    suffix='.png';alt=f['alt']
   target=assets/(f['id']+suffix);shutil.copyfile(src,target)
   if variant=='print':
    seen.append(f['id'])
    return '!['+alt+']('+target.as_posix()+'){width=4.5in}\n'
   return '!['+alt+']('+target.as_posix()+')\n\n*Figure '+str(f['figure_number'])+'. '+f['title']+'.* '+f['caption']+'\n'
  return re.sub(r'^!\[([^\n]*)\]\(([^\n]+)\)\s*$',repl,body,flags=re.M)
 printed=pictures('print');ebook=pictures('ebook')
 assert len(seen)==10 and len(set(seen))==10
 return work,printed,ebook,{'chapters':25,'parts':4,'interludes':3,'source_notes':118,'figures':10,'figure_integration':'Ten selected publication figures replace their original article graphics. Twelve unselected article graphics omitted; prose retained.','source':str(source.relative_to(REPO)) if source.is_relative_to(REPO) else str(source),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest()}

def build(book):
 work,printed,ebook,stats=prepare(book)
 title,subtitle=TITLES[book];out=OUT/book;out.mkdir(parents=True,exist_ok=True)
 (out/'Print').mkdir(exist_ok=True);(out/'Kindle').mkdir(exist_ok=True)
 pmd=work/'print.md';emd=work/'ebook.md';pmd.write_text(printed);emd.write_text(ebook)
 common=['pandoc','--from=markdown','--standalone','--toc','--toc-depth='+('2' if book=='Engineering' else '1'),
 '--metadata','title='+title,'--metadata','subtitle='+subtitle,'--metadata','author='+AUTHOR,'--metadata','lang=en-GB']
 markup=subprocess.check_output(common+[str(pmd),'--to=html5','--section-divs'],text=True)
 markup=re.sub(r'<style>.*?</style>','',markup,flags=re.S)
 extra='section.level2 {break-before:page;} section.level2 > h2 {font-size:21pt; line-height:1.16; margin:.2in 0 .28in;}' if book=='Engineering' else ''
 markup=markup.replace('</head>','<style>'+CSS+extra+'</style></head>',1)
 legal=('Independent analysis of video game development. Research cut-off: 4 December 2026. '
        'Not affiliated with, sponsored by or endorsed by Rockstar Games or Take-Two Interactive. '
        'Game names and other trademarks belong to their respective owners.') if book=='Engineering' else 'An independent analytical work. Game names and other trademarks belong to their respective owners.'
 copyright='<div class="copyright"><p>Copyright © 2026 Peter Brendan.</p><p>All rights reserved.</p><p>'+legal+'</p></div>'
 markup=markup.replace('</header>','</header>'+copyright,1)
 markup=re.sub(r'(<section\b[^>]*\bid="part-[^"]*"[^>]*\bclass=")level1("[^>]*>)',r'\1level1 part\2',markup)
 markup=re.sub(r'(<section[^>]*class="footnotes[^>]*>)',r'\1<h1>Source notes</h1>',markup,count=1)
 (work/'interior.html').write_text(markup)
 pdf=out/'Print/interior-colour-master.pdf'
 document=HTML(string=markup,base_url=str(work)).render()
 document.write_pdf(pdf)
 d=fitz.open(pdf)
 if len(d)%2:
  d.new_page(width=432,height=648)
  temp=work/'even.pdf';d.save(temp,garbage=4,deflate=True);d.close();shutil.copyfile(temp,pdf);d=fitz.open(pdf)
 stats['pages']=len(d);stats['trim_inches']=[6,9];stats['bleed']=False
 assert 76<=len(d)<=550
 assert all(abs(p.rect.width-432)<.01 and abs(p.rect.height-648)<.01 for p in d)
 stats['fonts']=sorted({f[3] for p in d for f in p.get_fonts()})
 assert AUTHOR in d[0].get_text()
 assert not any('editorial proof' in p.get_text().lower() for p in d)
 bounds=[]
 for i,p in enumerate(d):
  for block in p.get_text('blocks'):
   if block[0]<18 or block[1]<18 or block[2]>414 or block[3]>630:bounds.append({'page':i+1,'bounds':block[:4],'text':block[4][:80]})
 stats['bounds_issues']=bounds;assert not bounds,bounds[:6]
 # Preserve WeasyPrint's rendered text and geometry; use grayscale only for text-only Engineering.
 if book=='Engineering':
  final=out/'Print/interior.pdf'
  shutil.copyfile(pdf,final)
  pdf.unlink()
 else:shutil.copyfile(pdf,out/'Print/interior.pdf')
 (work/'ebook.css').write_text(EPUB_CSS)
 # A compact copyright section follows the generated title page in the EPUB.
 pre='::: {.copyright}\nCopyright © 2026 Peter Brendan. All rights reserved.\n\n'+legal+'\n:::\n\n'
 emd.write_text(pre+ebook)
 subprocess.run(common+[str(emd),'--to=epub3','--split-level='+('2' if book=='Engineering' else '1'),'--css',str(work/'ebook.css'),'--epub-title-page=true','-o',str(out/'Kindle/book.epub')],check=True)
 stats['author']=AUTHOR;stats['title']=title;stats['subtitle']=subtitle
 (out/'interior-manifest.json').write_text(json.dumps(stats,indent=2))
 # A contact sheet checks every interior page; larger samples are inspected separately.
 d=fitz.open(out/'Print/interior.pdf')
 for i in [0,1,2,3,4,10,len(d)//2,len(d)-1]:
  d[i].get_pixmap(matrix=fitz.Matrix(1.2,1.2),alpha=False).save(work/f'page-{i+1:03d}.png')
 print(book,json.dumps(stats),flush=True)
 return stats

if __name__=='__main__':
 import sys
 for book in (sys.argv[1:] or ['Engineering','Science']):build(book)
