"""Build complete nonfiction KDP uploads from the current checkout.

python book-production/kdp/run.py --book Science
python book-production/kdp/run.py --book Engineering
"""
import argparse, hashlib, json, re, shutil, subprocess, sys, zipfile
from pathlib import Path
import urllib.request
import xml.etree.ElementTree as ET
from io import BytesIO
import fitz
from PIL import Image
from weasyprint import HTML
import interiors, cover_builder

ROOT=Path(__file__).resolve().parent;REPO=ROOT.parents[1];BASE=REPO/'build/kdp'
NS={'opf':'http://www.idpf.org/2007/opf','dc':'http://purl.org/dc/elements/1.1/','c':'urn:oasis:names:tc:opendocument:xmlns:container'}
ET.register_namespace('',NS['opf']);ET.register_namespace('dc',NS['dc'])
NAMES={'Science':'The-Science-of-Play-KDP-Production','Engineering':'Engineering-the-Impossible-KDP-Production'}

def epubcheck_jar():
    jar=BASE/'tools/epubcheck-5.4.0/epubcheck.jar'
    if jar.is_file():return jar
    jar.parent.parent.mkdir(parents=True,exist_ok=True)
    data=urllib.request.urlopen('https://github.com/w3c/epubcheck/releases/download/v5.4.0/epubcheck-5.4.0.zip',timeout=60).read()
    if hashlib.sha256(data).hexdigest()!='33350c61038e71dfb3d45a76aed04bf5481e6d5500cb780f6e98db8bbd15a28c':raise ValueError('Unexpected EPUBCheck checksum')
    from io import BytesIO
    with zipfile.ZipFile(BytesIO(data)) as z:
        for name in z.namelist():
            if not (jar.parent.parent/name).resolve().is_relative_to(jar.parent.parent.resolve()):raise ValueError('Unsafe tool archive path')
        z.extractall(jar.parent.parent)
    return jar

def add_epub_cover(out):
    path=out/'Kindle/book.epub'
    with zipfile.ZipFile(path) as z:entries={n:z.read(n) for n in z.namelist()}
    opf_path=ET.fromstring(entries['META-INF/container.xml']).find('.//c:rootfile',NS).get('full-path')
    prefix=opf_path.rsplit('/',1)[0]+'/' if '/' in opf_path else ''
    opf=ET.fromstring(entries[opf_path]);manifest=opf.find('opf:manifest',NS);spine=opf.find('opf:spine',NS);metadata=opf.find('opf:metadata',NS)
    ET.SubElement(manifest,'{'+NS['opf']+'}item',{'id':'cover-image','href':'media/cover.jpg','media-type':'image/jpeg','properties':'cover-image'})
    ET.SubElement(manifest,'{'+NS['opf']+'}item',{'id':'cover-page','href':'text/cover.xhtml','media-type':'application/xhtml+xml'})
    spine.insert(0,ET.Element('{'+NS['opf']+'}itemref',{'idref':'cover-page'}))
    ET.SubElement(metadata,'{'+NS['opf']+'}meta',{'name':'cover','content':'cover-image'})
    guide=opf.find('opf:guide',NS)
    if guide is None:guide=ET.SubElement(opf,'{'+NS['opf']+'}guide')
    ET.SubElement(guide,'{'+NS['opf']+'}reference',{'type':'cover','title':'Cover','href':'text/cover.xhtml'})
    title=metadata.find('dc:title',NS).text
    entries[opf_path]=ET.tostring(opf,encoding='utf-8',xml_declaration=True)
    entries[prefix+'media/cover.jpg']=(out/'Kindle/cover-colour.jpg').read_bytes()
    entries[prefix+'text/cover.xhtml']=('''<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html><html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en-GB" xml:lang="en-GB"><head><title>Cover</title><style>body {margin:0;padding:0;text-align:center;} img {max-width:100%;height:auto;}</style></head><body><section epub:type="cover"><img src="../media/cover.jpg" alt="'''+title+''' by Peter Brendan"/></section></body></html>''').encode()
    with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('mimetype',b'application/epub+zip',compress_type=zipfile.ZIP_STORED)
        for n,b in entries.items():
            if n!='mimetype':z.writestr(n,b)

def science_greyscale(out,pages):
    work=interiors.WORK/'Science';assets=work/'assets-greyscale';assets.mkdir(exist_ok=True)
    for p in (REPO/'content/book/art/figures/masters/greyscale').glob('*.svg'):shutil.copyfile(p,assets/p.name)
    markup=(work/'interior.html').read_text(encoding='utf-8').replace(str(work/'assets-print'),str(assets))
    gray=out/'Print/interior-greyscale.pdf';HTML(string=markup,base_url=str(work)).write_pdf(gray)
    d=fitz.open(gray)
    if len(d)%2:
        d.new_page(width=432,height=648);temp=work/'gray-even.pdf';d.save(temp,garbage=4,deflate=True);d.close();shutil.copyfile(temp,gray)
    assert len(fitz.open(gray))==pages
    assert all(a.get_text()==b.get_text() for a,b in zip(fitz.open(gray),fitz.open(out/'Print/interior.pdf')))

def validate(out,stats):
    checks={};d=fitz.open(out/'Print/interior.pdf');assert len(d)==stats['pages']
    for pg in d:
        text=pg.get_text();assert '\x00' not in text and '\ufffd' not in text and '\u2014' not in text
        assert pg.rect==fitz.Rect(0,0,432,648)
        for b in pg.get_text('blocks'):assert b[0]>=18 and b[1]>=18 and b[2]<=414 and b[3]<=630
        for f in pg.get_fonts():assert d.extract_font(f[0])[3],f
    assert 'Peter Brendan' in d[0].get_text()
    manifest=json.loads((out/'Production/cover-manifest.json').read_text(encoding='utf-8'))
    for e in manifest['editions']:
        p=out/e['cover'];pdf=fitz.open(p);assert len(pdf)==1
        assert abs(pdf[0].rect.width-e['media'][0])<.02 and abs(pdf[0].rect.height-e['media'][1])<.02
        assert 'BRENDAN' in pdf[0].get_text().upper()
        for f in pdf[0].get_fonts():assert pdf.extract_font(f[0])[3]
        for im in pdf[0].get_image_info():
            assert min(im['width']/(im['bbox'][2]-im['bbox'][0])*72,im['height']/(im['bbox'][3]-im['bbox'][1])*72)>=299.9
            assert im['colorspace']==4
    with zipfile.ZipFile(out/'Kindle/book.epub') as z:
        assert z.testzip() is None
        assert z.infolist()[0].filename=='mimetype' and z.infolist()[0].compress_type==0
        covers=[n for n in z.namelist() if n.endswith('cover.jpg')]
        assert len(covers)==1 and z.read(covers[0])==(out/'Kindle/cover-colour.jpg').read_bytes()
        for n in z.namelist():
            if n.endswith(('.xhtml','.opf','.xml','.ncx')):ET.fromstring(z.read(n))
        if stats['title']=='The Science of Play':
            for n in z.namelist():
                if n.endswith('.png'):assert Image.open(BytesIO(z.read(n))).mode=='L'
    checks.update(pages=stats['pages'],source_counts=stats,cover_geometry_and_resolution=True,embedded_fonts=True,xml_and_internal_cover=True)
    (out/'Production/validation-report.json').write_text(json.dumps(checks,indent=2),encoding='utf-8')

def guide(out,stats):
    lines=[stats['title'],'Author: Peter Brendan','',f"{stats['pages']} pages. 6 x 9 inches. NO BLEED. White paper. Matte covers.",'',
           'KINDLE: Kindle/book.epub plus Kindle/cover-colour.jpg.','PAPERBACK: Print/interior.pdf plus Paperback/cover-wrap.pdf.',
           'HARDCOVER: Print/interior.pdf plus Hardcover/cover-case-laminate.pdf.']
    if stats['title']=='The Science of Play':
        lines+=['','The main print pair uses PREMIUM COLOUR. The greyscale alternative uses black-and-white ink:',
                'Print/interior-greyscale.pdf plus Paperback-greyscale/cover-wrap.pdf or Hardcover-greyscale/cover-case-laminate.pdf.',
                'Do not mix the colour and greyscale covers: their spine widths differ.',
                'The ebook has ten greyscale figures with live captions and alt text.']
    else:lines+=['','Both print formats use BLACK AND WHITE ink. The covers remain colour.']
    lines+=['','Use a free KDP ISBN for each print edition; let KDP supply the barcode in the reserved white area.',
            'No ISBN is required for the ebook. No ISBN, price or barcode is invented in these files.',
            'Cover spines are rebuilt from the actual even interior page count.',
            'Review in Kindle Previewer and KDP Print Previewer, then order physical proofs before publishing.',
            'Export PPI includes mechanical enlargement of generated artwork. Inspect native detail and print colours in a proof.',
            'The imagery includes AI-generated art; use the appropriate KDP disclosure. Text disclosure depends on its creation history.',
            'Production/ contains validation, source metadata and checksums. Do not upload those records as book content.']
    (out/'START-HERE.txt').write_text('\n'.join(lines)+'\n',encoding='utf-8')

def build(book,jar,snapshot):
    out=BASE/book
    archive=BASE/(NAMES[book]+'.zip')
    archive.unlink(missing_ok=True)
    for folder in ['fonts','art']:
        for name,expected in json.loads((ROOT/folder/'SHA256.json').read_text(encoding='utf-8')).items():
            if hashlib.sha256((ROOT/folder/name).read_bytes()).hexdigest()!=expected:raise ValueError('Changed production input: '+folder+'/'+name)
    if out.exists():shutil.rmtree(out)
    if book=='Science':subprocess.run([sys.executable,str(REPO/'scripts/build_book.py'),'--output',str(interiors.WORK/'science-assembled')],check=True)
    stats=interiors.build(book)
    cover_builder.build(ROOT/'configs'/f'{book}.json',out,interiors.WORK/book/'covers',stats['pages'])
    (out/'Production').mkdir(exist_ok=True)
    shutil.move(out/'interior-manifest.json',out/'Production/interior-manifest.json')
    add_epub_cover(out)
    if book=='Science':science_greyscale(out,stats['pages'])
    report=out/'Production/epubcheck-report.json'
    result=subprocess.run(['java','-jar',str(jar),str(out/'Kindle/book.epub'),'-j',str(report)],text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    (out/'Production/epubcheck-log.txt').write_text(result.stdout,encoding='utf-8');print(result.stdout,flush=True);result.check_returncode()
    assert not [m for m in json.loads(report.read_text(encoding='utf-8')).get('messages',[]) if m['severity'] in ['FATAL','ERROR','WARNING']]
    validate(out,stats);guide(out,stats)
    hashes=[hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(out).as_posix() for p in sorted(out.rglob('*')) if p.is_file()]
    (out/'Production/SHA256SUMS.txt').write_text('\n'.join(hashes)+'\n',encoding='utf-8')
    archive=BASE/(NAMES[book]+'.zip')
    with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in sorted(out.rglob('*')):
            if p.is_file():z.write(p,(Path(NAMES[book])/p.relative_to(out)).as_posix())
    with zipfile.ZipFile(archive) as z:assert z.testzip() is None
    if snapshot:
        slug='the-science-of-play' if book=='Science' else 'engineering-the-impossible'
        dest=REPO/'book-production'/slug/'editions/kdp'
        if dest.exists():shutil.rmtree(dest)
        shutil.copytree(out,dest)
    print('Validated production ZIP:',archive,flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--book',choices=['Science','Engineering','all'],default='all')
    parser.add_argument('--epubcheck-jar',type=Path)
    parser.add_argument('--snapshot',action='store_true',help='Refresh the tracked edition snapshot after a successful build')
    args=parser.parse_args();jar=args.epubcheck_jar.resolve() if args.epubcheck_jar else epubcheck_jar()
    for book in (['Science','Engineering'] if args.book=='all' else [args.book]):build(book,jar,args.snapshot)
