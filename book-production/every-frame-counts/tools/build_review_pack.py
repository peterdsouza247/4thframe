from pathlib import Path
import re
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH

ROOT=Path(__file__).resolve().parents[1]
FIG=ROOT/'figures'
FIG.mkdir(exist_ok=True)

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'savefig.facecolor':'white'})
fig,axs=plt.subplots(2,1,figsize=(6.5,4.3),gridspec_kw={'height_ratios':[1.5,1]},layout='constrained')
ax=axs[0]
ax.broken_barh([(0,35)],(1.2,.5),facecolors='#dadada',edgecolors='black')
ax.text(17.5,1.45,'Opponent cannot defend',ha='center',va='center')
parts=[(0,2,'Display', '#efefef',''),(2,17,'Recognise and decide','#d0d0d0','//'),(19,1,'Input','#a1a1a1',''),(20,4,'Move','#b1b1b1','..'),(24,8,'Attack to contact','#898989','xx')]
for x,w,label,col,hatch in parts:
    ax.broken_barh([(x,w)],(.2,.55),facecolors=col,edgecolors='black',hatch=hatch)
    if w>6: ax.text(x+w/2,.475,label.replace(' to ','\nto '),ha='center',va='center',fontsize=9,bbox=dict(facecolor=col,edgecolor='none',pad=1))
    else:
        if label=='Move':ax.text(x+w/2,-.13,label,ha='center',fontsize=9)
        else:ax.text(x if label=='Display' else x+w/2,.91,label,ha='left' if label=='Display' else 'center',fontsize=9)
ax.axvline(32,0,.8,c='black',ls='--',lw=1)
ax.text(32,1.87,'Contact at 32',ha='center',fontsize=9)
ax.axvline(35,0,.85,c='black',lw=1.3)
ax.text(35,2.1,'Guard at 35',ha='center',fontsize=9)
ax.set_xlim(0,38);ax.set_ylim(-.5,2.4);ax.set_yticks([])
ax.set_xticks(range(0,36,5));ax.set_xlabel('Hypothetical simulation ticks')
ax.set_title('Timing permits the hit',loc='left',fontweight='bold',fontsize=12)
for side in ['left','right','top']:ax.spines[side].set_visible(False)
ax=axs[1]
ax.broken_barh([(0,27)],(.3,.5),facecolors='#d0d0d0',edgecolors='black',hatch='//')
ax.text(13.5,.55,'Target remains within reach',ha='center',va='center',fontsize=9,bbox=dict(facecolor='#d0d0d0',edgecolor='none',pad=1))
ax.axvline(27,c='black',lw=1.3);ax.axvline(32,c='black',ls='--',lw=1)
ax.text(27,1.02,'Retracts at 27',ha='center',fontsize=9,bbox=dict(facecolor='white',edgecolor='none',pad=1))
ax.text(32,.03,'Contact attempt at 32',ha='center',fontsize=9,bbox=dict(facecolor='white',edgecolor='none',pad=1))
ax.set_xlim(0,38);ax.set_ylim(-.35,1.3);ax.set_yticks([]);ax.set_xticks(range(0,36,5))
ax.set_xlabel('Hypothetical simulation ticks')
ax.set_title('Geometry can still prevent it',loc='left',fontweight='bold',fontsize=12)
for side in ['left','right','top']:ax.spines[side].set_visible(False)
fig.savefig(FIG/'whiff-timing.png',dpi=180);plt.close(fig)

fig,ax=plt.subplots(figsize=(6.5,4.5),layout='constrained')
ax.set_xlim(0,9);ax.set_ylim(0,5);ax.axis('off')
def box(x,y,w,h,label,shade='#eeeeee'):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.08',fc=shade,ec='black',lw=1))
    ax.text(x+w/2,y+h/2,label,ha='center',va='center',fontsize=11)
def arrow(a,b):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-|>',mutation_scale=12,color='black',lw=1))
box(3.2,4.08,2.6,.55,'Detected impact')
for x,label in [(0.2,'Physical response\nMotion and contact'),(3.2,'Rule evaluation\nEligibility and credit'),(6.2,'Presentation\nCamera, damage, sound')]:
    box(x,2.65,2.6,.75,label)
    arrow((4.5,4),(x+1.3,3.48))
    arrow((x+1.3,2.57),(4.5,1.87))
box(3,1.23,3,.55,'Readable result','#d3d3d3')
arrow((4.5,1.15),(4.5,.75))
box(3,.1,3,.55,'Next player decision')
fig.savefig(FIG/'crash-consequences.png',dpi=180);plt.close(fig)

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
        if m:hyperlink(p,part,anchor='note_'+m[1]);continue
        r=p.add_run(part.strip('*') if part.startswith('*') else part)
        if part.startswith('**'):r.bold=True
        elif part.startswith('*'):r.italic=True

def bookmark(p,n):
    start=OxmlElement('w:bookmarkStart');start.set(qn('w:id'),str(n));start.set(qn('w:name'),'note_'+str(n))
    end=OxmlElement('w:bookmarkEnd');end.set(qn('w:id'),str(n))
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
    text=(ROOT/(stem+'.md')).read_text()
    doc=Document();sec=doc.sections[0]
    sec.page_width=Inches(8.5);sec.page_height=Inches(11)
    sec.top_margin=sec.bottom_margin=sec.left_margin=sec.right_margin=Inches(1)
    for name,size,bold in [('Normal',12,False),('Title',18,False),('Heading 1',15,True),('Heading 2',13,True),('Heading 3',12,True),('List Bullet',12,False),('Caption',10.5,False),('Header',9,False),('Footer',9,False)]:
        fontstyle(doc.styles[name],size,bold)
    normal=doc.styles['Normal'].paragraph_format
    normal.line_spacing=1.1;normal.space_after=Pt(6)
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
            style='Title' if first else ('Heading 1' if depth<=2 else 'Heading 2')
            p=doc.add_paragraph(style=style);runs(p,value);first=False
            if value=='Chapter notes':in_notes=True
            if value=='Editorial checks before publication':in_notes=False
            continue
        if line.startswith('- '):
            p=doc.add_paragraph(style='List Bullet');runs(p,line[2:]);continue
        p=doc.add_paragraph()
        if line.startswith('*Figure '):
            p.style='Caption';p.paragraph_format.keep_with_next=False
        runs(p,line)
        if in_notes:
            p.paragraph_format.space_after=Pt(8)
            for r in p.runs:r.font.size=Pt(10.5)
            m=re.match(r'(\d+)\. ',line)
            if m:bookmark(p,int(m[1]))
    path=ROOT/(stem+'.docx');doc.save(path)
    print(path)

for name in ['Every-Frame-Counts-Chapter-Briefs','Just-Out-of-Reach','Permission-to-Crash']:build(name)
