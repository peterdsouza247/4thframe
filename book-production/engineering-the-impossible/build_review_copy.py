#!/usr/bin/env python3
"""Create a compact, monochrome A4 reading proof, retaining all body text and notes."""
import argparse
import hashlib
from html import escape
import json
import math
from pathlib import Path
import re
import subprocess

import fitz
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate, Paragraph, Table, TableStyle, CondPageBreak

HERE=Path(__file__).resolve().parent
FONT_ROOT=Path('/usr/share/fonts/truetype/liberation')

def make_proof(source,output):
    source_text=source.read_text(encoding='utf-8')
    intro=re.search(r'^# Introduction — ',source_text,re.M)
    if not intro:raise ValueError('Introduction missing')
    body=source_text[intro.start():]
    definitions=re.findall(r'^\[\^(c\d+-\d+)\]: (.+)$',body,re.M)
    assert len(definitions)==152 and len({key for key,_ in definitions})==152
    body=re.sub(r'^\[\^c\d+-\d+\]: .+$','',body,flags=re.M)
    notes={key:(n,text) for n,(key,text) in enumerate(definitions,1)}
    refs=re.findall(r'\[\^(c\d+-\d+)\]',body)
    assert set(refs)==set(notes)
    body=re.sub(r'\[\^(c\d+-\d+)\]',lambda m:'^'+str(notes[m[1]][0])+'^',body)
    body=re.sub(r'^---\s*$','',body,flags=re.M)
    # No front cover, duplicate contents, forced chapter starts, or blank recto pages.
    prepared=body+'\n\n# Source notes\n\n'+'\n\n'.join(f'{n}. {text}' for n,text in notes.values())+'\n'
    ast=json.loads(subprocess.check_output(['pandoc','--from=markdown','--to=json'],input=prepared,text=True))
    for suffix,filename in [('', 'LiberationSerif-Regular.ttf'),('-Bold','LiberationSerif-Bold.ttf'),('-Italic','LiberationSerif-Italic.ttf'),('-BoldItalic','LiberationSerif-BoldItalic.ttf')]:
        path=FONT_ROOT/filename
        if not path.is_file():raise FileNotFoundError('Install Liberation Serif fonts: '+str(path))
        pdfmetrics.registerFont(TTFont('ReviewSerif'+suffix,str(path)))
    pdfmetrics.registerFontFamily('ReviewSerif',normal='ReviewSerif',bold='ReviewSerif-Bold',italic='ReviewSerif-Italic',boldItalic='ReviewSerif-BoldItalic')
    pw,ph=A4
    margin,gutter=28.35,18
    col=(pw-2*margin-gutter)/2
    usable=ph-2*margin-25
    styles={
       'body':ParagraphStyle('body',fontName='ReviewSerif',fontSize=10,leading=11.6,spaceAfter=3.1,alignment=TA_LEFT,splitLongWords=True,allowWidows=0,allowOrphans=0,textColor=colors.black),
       'h1':ParagraphStyle('h1',fontName='ReviewSerif-Bold',fontSize=12,leading=13.3,spaceBefore=8,spaceAfter=4,keepWithNext=True),
       'h2':ParagraphStyle('h2',fontName='ReviewSerif-Bold',fontSize=11,leading=12.2,spaceBefore=7,spaceAfter=3,keepWithNext=True),
       'h3':ParagraphStyle('h3',fontName='ReviewSerif-Bold',fontSize=10,leading=11.6,spaceBefore=5,spaceAfter=2.5,keepWithNext=True),
       'note':ParagraphStyle('note',fontName='ReviewSerif',fontSize=8.5,leading=9.8,spaceAfter=3.2,splitLongWords=True),
       'small':ParagraphStyle('small',fontName='ReviewSerif',fontSize=8.5,leading=10,spaceAfter=5),
       'table':ParagraphStyle('table',fontName='ReviewSerif',fontSize=9,leading=10.3,spaceAfter=0,splitLongWords=True),
       'title':ParagraphStyle('title',fontName='ReviewSerif-Bold',fontSize=15,leading=16,spaceAfter=4),
    }
    def inline(items):
        out=[]
        for item in items:
            t,c=item['t'],item.get('c')
            if t=='Str':out.append(escape(c))
            elif t in ('Space','SoftBreak'):out.append(' ')
            elif t=='LineBreak':out.append('<br/>')
            elif t in ('Emph','Strong','Superscript','Subscript','Strikeout','SmallCaps'):
                tag={'Emph':'i','Strong':'b','Superscript':'super','Subscript':'sub','Strikeout':'strike','SmallCaps':'font'}[t]
                out.append('<'+tag+'>'+inline(c)+'</'+tag+'>')
            elif t=='Code':out.append(escape(c[1]))
            elif t=='Math':out.append(escape(c[1]))
            elif t=='Link':out.append('<link href="'+escape(c[2][0],quote=True)+'" color="black">'+inline(c[1])+'</link>')
            elif t=='Quoted':
                a,b=('“','”') if c[0]['t']=='DoubleQuote' else ('‘','’')
                out.append(a+inline(c[1])+b)
            elif t=='Span':out.append(inline(c[1]))
            elif t=='Cite':out.append(inline(c[1]))
            else:raise ValueError('Unhandled inline type: '+t)
        return ''.join(out)
    counts={'body_paragraphs':0,'headings':0,'tables':0,'source_notes':152}
    story=[Paragraph('Engineering the Impossible',styles['title']),Paragraph('What Grand Theft Auto VI Teaches Us About Building Virtual Worlds<br/><b>Peter Brendan</b>',styles['body']),Paragraph('Economical review copy. Full main text and all 152 source-note definitions. A4, two columns, 10 pt body text. Read down the left column, then the right. Print one PDF page per A4 side at 100%; black and white; duplex if available. Research cut-off: 4 December 2026.',styles['small'])]
    endnotes=False
    def blocks(items,style='body',prefix=''):
        nonlocal endnotes
        output=[]
        for block in items:
            t,c=block['t'],block.get('c')
            if t in ('Para','Plain'):
                output.append(Paragraph(prefix+inline(c),styles['note' if endnotes else style]));counts['body_paragraphs']+=1
                prefix=''
            elif t=='Header':
                text=inline(c[2]);level=c[0]
                if text=='Source notes':endnotes=True
                output.extend([CondPageBreak(40),Paragraph(text,styles['h'+str(min(level,3))])]);counts['headings']+=1
            elif t=='OrderedList':
                start=c[0][0]
                for n,entry in enumerate(c[1],start):output.extend(blocks(entry,style,f'<b>{n}.</b> '))
            elif t=='BulletList':
                for entry in c:output.extend(blocks(entry,style,'• '))
            elif t=='BlockQuote':output.extend(blocks(c,style))
            elif t=='HorizontalRule':pass
            elif t=='Table':
                rows=list(c[3][1])
                for table_body in c[4]:rows.extend(table_body[2]);rows.extend(table_body[3])
                rows.extend(c[5][1])
                ncols=len(c[2]);rendered=[]
                for row in rows:
                    cells=[]
                    for cell in row[1]:
                        assert cell[2:4]==[1,1], 'Spanning table cell needs a layout rule'
                        text='<br/>'.join(inline(b['c']) for b in cell[4] if b['t'] in ('Plain','Para'))
                        cells.append(Paragraph(text,styles['table']))
                    rendered.append(cells)
                table=Table(rendered,colWidths=[col/ncols]*ncols,repeatRows=1,hAlign='LEFT')
                table.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),3),('RIGHTPADDING',(0,0),(-1,-1),3),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3),('LINEBELOW',(0,0),(-1,0),.4,colors.black)]))
                output.append(table);counts['tables']+=1
            elif t=='CodeBlock':output.append(Paragraph(escape(c[1]).replace('\n','<br/>'),styles['body']))
            else:raise ValueError('Unhandled block type: '+t)
        return output
    story.extend(blocks(ast['blocks']))
    def page_header(c,doc):
        c.saveState();c.setFillGray(0);c.setFont('ReviewSerif',8)
        c.drawString(margin,ph-20,'ENGINEERING THE IMPOSSIBLE  |  PETER BRENDAN  |  REVIEW COPY')
        c.drawRightString(pw-margin,17,str(doc.page));c.restoreState()
    output.parent.mkdir(parents=True,exist_ok=True)
    doc=BaseDocTemplate(str(output),pagesize=A4,title='Engineering the Impossible - economical review copy',author='Peter Brendan',pageCompression=1)
    frames=[Frame(margin,margin+8,col,usable,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0,id='left'),Frame(margin+col+gutter,margin+8,col,usable,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0,id='right')]
    doc.addPageTemplates(PageTemplate(id='A4-two-column',frames=frames,onPage=page_header))
    doc.build(story)
    with fitz.open(output) as pdf:
        page_count=len(pdf)
        plain='\n'.join(p.get_text(sort=True) for p in pdf)
        assert all(abs(p.rect.width-pw)<.05 and abs(p.rect.height-ph)<.05 for p in pdf)
        assert '\ufffd' not in plain
        chapter_titles=re.findall(r'^## (\d+)\. (.+)$',body,re.M)
        assert [int(n) for n,_ in chapter_titles]==list(range(1,43))
        def norm(s):
            return re.sub(r'\s+',' ',s.translate(str.maketrans({'’':"'",'‘':"'",'“':'"','”':'"','\u00ad':''}))).strip()
        # Extract each column separately: global geometric sorting interleaves columns.
        reading='\n'.join(p.get_text(clip=fitz.Rect(margin-1,27,margin+col+1,ph-28))+p.get_text(clip=fitz.Rect(margin+col+gutter-1,27,pw-margin+1,ph-28)) for p in pdf)
        for n,title in chapter_titles:assert norm(title) in norm(reading),f'Chapter missing: {n}'
        assert 'Source notes' in plain and counts['tables']==3
        for page in pdf:
            for b in page.get_text('blocks'):
                assert b[0]>=margin-2 and b[2]<=pw-margin+2 and b[1]>=8 and b[3]<=ph-8,(page.number,b[:4])
        for index in sorted({0,page_count//2,page_count-1}):
            pdf[index].get_pixmap(matrix=fitz.Matrix(1.4,1.4),colorspace=fitz.csGRAY,alpha=False).save(output.parent/f'economy-proof-page-{index+1}.png')
    report={'title':'Engineering the Impossible','author':'Peter Brendan','source_sha256':hashlib.sha256(source_text.encode()).hexdigest(),'full_main_text':True,'chapters':42,'parts':7,'interludes':6,'source_note_definitions':152,'tables':counts['tables'],'pages':page_count,'original_pages':219,'page_reduction_percent':round(100*(219-page_count)/219,1),'body_font_pt':10,'notes_font_pt':8.5,'paper':'A4','columns':2,'cost_at_5_rupees_per_printed_page':page_count*5,'cost_at_10_rupees_per_printed_page':page_count*10,'duplex_sheets':math.ceil(page_count/2),'note':'Prices use the user-provided per-printed-page rates. Duplex saves paper; ask whether the shop bills each printed side.'}
    output.with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2));print('OUTPUT_PDF='+str(output.resolve()))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source',type=Path,default=HERE/'manuscript.md')
    parser.add_argument('--output',type=Path,default=HERE/'editions/engineering-the-impossible-economy-review.pdf')
    args=parser.parse_args();make_proof(args.source,args.output)
