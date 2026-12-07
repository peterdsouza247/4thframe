from pathlib import Path
import re
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH
ROOT=Path(__file__).resolve().parents[1]
current_chapter='front'

def fontstyle(style,size,bold=False):
    style.font.name='Times New Roman';style.font.size=Pt(size);style.font.bold=bold
    style.font.color.rgb=RGBColor(0,0,0)
    rpr=style.element.get_or_add_rPr()
    rf=rpr.find(qn('w:rFonts'))
    if rf is None:rf=OxmlElement('w:rFonts');rpr.insert(0,rf)
    for attr in ['asciiTheme','hAnsiTheme','eastAsiaTheme','cstheme']:
        rf.attrib.pop(qn('w:'+attr),None)
    for attr in ['ascii','hAnsi','eastAsia','cs']:rf.set(qn('w:'+attr),'Times New Roman')

def hyperlink(p,label,url=None,anchor=None):
    h=OxmlElement('w:hyperlink')
    if url:
        rel=p.part.relate_to(url,'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink',is_external=True)
        h.set(qn('r:id'),rel)
    else:h.set(qn('w:anchor'),anchor)
    r=OxmlElement('w:r');pr=OxmlElement('w:rPr')
    fonts=OxmlElement('w:rFonts');fonts.set(qn('w:ascii'),'Times New Roman');fonts.set(qn('w:hAnsi'),'Times New Roman');pr.append(fonts)
    col=OxmlElement('w:color');col.set(qn('w:val'),'000000');pr.append(col)
    u=OxmlElement('w:u');u.set(qn('w:val'),'single');pr.append(u)
    if anchor:
        v=OxmlElement('w:vertAlign');v.set(qn('w:val'),'superscript');pr.append(v)
    r.append(pr);t=OxmlElement('w:t');t.text=label;r.append(t);h.append(r);p._p.append(h)

token=re.compile(r'(\[[^\]]+\]\([^)]+\)|\*\*[^*]+\*\*|\*[^*]+\*|\[\d+\])')
def runs(p,text):
    for part in token.split(text):
        if not part:continue
        m=re.fullmatch(r'\[([^\]]+)\]\(([^)]+)\)',part)
        if m:hyperlink(p,m[1],m[2]);continue
        m=re.fullmatch(r'\[(\d+)\]',part)
        if m:hyperlink(p,part,anchor='note_'+current_chapter+'_'+m[1]);continue
        r=p.add_run(part.strip('*') if part.startswith('*') else part)
        if part.startswith('**'):r.bold=True
        elif part.startswith('*'):r.italic=True

def bookmark(p,n):
    uid=int(current_chapter)*100+n if current_chapter.isdigit() else n
    start=OxmlElement('w:bookmarkStart');start.set(qn('w:id'),str(uid));start.set(qn('w:name'),'note_'+current_chapter+'_'+str(n))
    end=OxmlElement('w:bookmarkEnd');end.set(qn('w:id'),str(uid))
    p._p.insert(0,start);p._p.append(end)

def addtable(doc,rows):
    parsed=[[x.strip() for x in line.strip().strip('|').split('|')] for line in rows]
    parsed=[r for r in parsed if not all(re.fullmatch(r'[-: ]+',c) for c in r)]
    table=doc.add_table(rows=0,cols=len(parsed[0]));table.autofit=False
    cols=len(parsed[0]);widths={3:[1.7,2.4,2.4],4:[1.25,1.55,2.5,1.2]}.get(cols,[6.5/cols]*cols)
    for c,w in zip(table.columns,widths):c.width=Inches(w)
    for idx,row in enumerate(parsed):
        cells=table.add_row().cells
        trpr=table.rows[-1]._tr.get_or_add_trPr()
        no=OxmlElement('w:cantSplit');trpr.append(no)
        if idx==0:
            repeat=OxmlElement('w:tblHeader');trpr.append(repeat)
        for col,(c,value) in enumerate(zip(cells,row)):
            c.width=Inches(widths[col]);c.vertical_alignment=0
            tcpr=c._tc.get_or_add_tcPr()
            borders=OxmlElement('w:tcBorders')
            for side in ['top','left','bottom','right']:
                el=OxmlElement('w:'+side);el.set(qn('w:val'),'single');el.set(qn('w:sz'),'4');el.set(qn('w:color'),'D9D9D9');borders.append(el)
            tcpr.append(borders)
            shade=OxmlElement('w:shd');shade.set(qn('w:fill'),'404040' if idx==0 else ('F4F4F4' if idx%2==0 else 'FFFFFF'));tcpr.append(shade)
            margins=OxmlElement('w:tcMar')
            for side in ['top','left','bottom','right']:
                e=OxmlElement('w:'+side);e.set(qn('w:w'),'90');e.set(qn('w:type'),'dxa');margins.append(e)
            tcpr.append(margins)
            p=c.paragraphs[0];p.paragraph_format.space_after=Pt(3);p.paragraph_format.line_spacing=1.05
            runs(p,value)
            for r in p.runs:
                r.font.size=Pt(10.5)
                if idx==0:r.bold=True;r.font.color.rgb=RGBColor(255,255,255)
            if idx==0:p.paragraph_format.keep_with_next=True
    doc.add_paragraph().paragraph_format.space_after=Pt(0)

def build(stem):
    global current_chapter
    current_chapter='front'
    text=(ROOT/(stem+'.md')).read_text()
    doc=Document();sec=doc.sections[0]
    sec.page_width=Inches(8.5);sec.page_height=Inches(11)
    sec.top_margin=sec.bottom_margin=sec.left_margin=sec.right_margin=Inches(1)
    for name,size,bold in [('Normal',12,False),('Title',18,False),('Heading 1',15,True),('Heading 2',13,True),('Heading 3',12,True),('List Bullet',12,False),('Caption',10.5,False),('Header',9,False),('Footer',9,False)]:
        fontstyle(doc.styles[name],size,bold)
    normal=doc.styles['Normal'].paragraph_format
    normal.line_spacing=1.1;normal.space_after=Pt(5)
    for name in ['Heading 1','Heading 2','Heading 3']:
        pf=doc.styles[name].paragraph_format;pf.space_before=Pt(12);pf.space_after=Pt(6);pf.keep_with_next=True
    for border in doc.styles['Title'].element.xpath('./w:pPr/w:pBdr/w:bottom'):border.set(qn('w:val'),'nil')
    hp=sec.header.paragraphs[0];hp.text='Every Frame Counts — Peter Brendan'
    hp.paragraph_format.space_after=Pt(0)
    fp=sec.footer.paragraphs[0];fp.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    fld=OxmlElement('w:fldSimple');fld.set(qn('w:instr'),'PAGE');fp._p.append(fld)
    doc.core_properties.author='Peter Brendan';doc.core_properties.title=stem.replace('-',' ')
    lines=text.splitlines();i=0;first=True;in_notes=False
    while i<len(lines):
        line=lines[i].strip();i+=1
        if not line:continue
        if line.startswith('|'):
            table=[line]
            while i<len(lines) and lines[i].strip().startswith('|'):table.append(lines[i].strip());i+=1
            addtable(doc,table);continue
        if line.startswith('!['):
            m=re.fullmatch(r'!\[([^\]]*)\]\(([^)]+)\)',line)
            imagep=doc.add_paragraph();imagep.paragraph_format.keep_with_next=True
            shape=imagep.add_run().add_picture(str(ROOT/m[2]),width=Inches(6.5))
            shape._inline.docPr.set('descr',m[1]);continue
        if line.startswith('#'):
            depth=len(line)-len(line.lstrip('#'));value=line[depth:].strip()
            ch=re.match(r'Chapter ([0-9]+)',value)
            if ch:current_chapter=ch[1]
            style='Title' if first else ('Heading 1' if depth<=2 else 'Heading 2')
            p=doc.add_paragraph(style=style);runs(p,value);first=False
            if ch and stem.endswith('Manuscript'):p.paragraph_format.page_break_before=True
            if ch:in_notes=False
            if value=='Chapter notes':in_notes=True
            if value=='Editorial checks before publication':in_notes=False
            continue
        if line.startswith('- '):
            p=doc.add_paragraph(style='List Bullet');runs(p,line[2:]);continue
        p=doc.add_paragraph()
        if line.startswith('*Figure '):
            p.style='Caption';p.paragraph_format.keep_with_next=False
            p.paragraph_format.keep_together=True
        runs(p,line)
        if in_notes:
            p.paragraph_format.space_after=Pt(6)
            p.paragraph_format.keep_together=True
            for r in p.runs:r.font.size=Pt(10.5)
            m=re.match(r'(\d+)\. ',line)
            if m:bookmark(p,int(m[1]))
    path=ROOT/(stem+'.docx');doc.save(path)
    print(path)

def assemble():
    books=[('Not-Pulling-Punches','Not Pulling Punches',['I-Pressed-the-Button','The-Punch-Has-Two-Shapes','Just-Out-of-Reach','You-Blocked-It-Now-What','Whose-Turn-Is-It','They-Knew-You-Would-Jump']),('The-Illusion-of-Speed','The Illusion of Speed',['The-Car-in-the-Living-Room','Everything-Happens-at-the-Tyres','The-Weight-of-a-Corner','A-Road-Worth-Learning','Listening-for-the-Limit','Permission-to-Crash'])]
    for slug,title,stems in books:
     chapters=[];numbers=[]
     for stem in stems:
      s=(ROOT/f'{stem}.md').read_text()
      start=s.index('## Chapter ');s=s[start:];s=s.replace('\nPeter Brendan\n','\n')
      s=re.sub(r'^\*Working manuscript draft,.*?\*\n','',s,flags=re.M)
      numbers.append(re.search(r'Chapter (\d+)',s)[1]);chapters.append(s.strip())
     prefix=f'''# Every Frame Counts: {title}
    
    Peter Brendan
    
    ## Working manuscript
    
    Working draft through batch four, 7 December 2026
    
    This manuscript currently contains chapters {', '.join(numbers[:-1])+' and '+numbers[-1]} in the planned reading order. The other chapters, introduction and ending are not yet drafted. Chapter numbers are retained from the agreed contents plan.
    
    ## About the examples
    
    Unattributed exchanges, prototype implementations and worked numerical timelines are explanatory models. They are not reports of a captured match, telemetry from a named vehicle or access to a commercial game's source code. Dated developer accounts and published rules are identified in each chapter's notes. Version-specific gameplay validation remains part of the publication work.
    
    The text stands on its own when an optional engineering passage is skipped.
    
    '''
     prefix='\n'.join(line.lstrip() for line in prefix.splitlines()).rstrip()+'\n\n'
     content=prefix+'\n\n'.join(chapters)+'\n'
     p=ROOT/f'Every-Frame-Counts-{slug}-Manuscript.md';p.write_text(content)
     print(p.name,len(content.split()),'words')

if __name__=='__main__':
    assemble()
    for stem in ['Every-Frame-Counts-Not-Pulling-Punches-Manuscript','Every-Frame-Counts-The-Illusion-of-Speed-Manuscript','Just-Out-of-Reach','Permission-to-Crash']:
        build(stem)



