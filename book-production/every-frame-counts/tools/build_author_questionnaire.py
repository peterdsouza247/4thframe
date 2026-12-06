from pathlib import Path
import re
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH

root=Path(__file__).resolve().parents[1]
source=root/'Every-Frame-Counts-Author-Questionnaire.md'
doc=Document()
sec=doc.sections[0]
sec.page_width=Inches(8.5);sec.page_height=Inches(11)
sec.top_margin=sec.bottom_margin=sec.left_margin=sec.right_margin=Inches(1)
for name,size,bold in [('Normal',12,False),('Title',18,False),('Heading 1',15,True),('Heading 2',13,True),('List Bullet',12,False),('Header',9,False),('Footer',9,False)]:
    st=doc.styles[name];st.font.name='Times New Roman';st.font.size=Pt(size);st.font.bold=bold
    st.font.color.rgb=RGBColor(0,0,0)
    rf=st.element.get_or_add_rPr().find(qn('w:rFonts'))
    if rf is None:rf=OxmlElement('w:rFonts');st.element.get_or_add_rPr().insert(0,rf)
    for attr in ['asciiTheme','hAnsiTheme','eastAsiaTheme','cstheme']:rf.attrib.pop(qn('w:'+attr),None)
    for attr in ['ascii','hAnsi','eastAsia','cs']:rf.set(qn('w:'+attr),'Times New Roman')
for border in doc.styles['Title'].element.xpath('./w:pPr/w:pBdr/w:bottom'):border.set(qn('w:val'),'nil')
pf=doc.styles['Normal'].paragraph_format
pf.line_spacing=1.1;pf.space_after=Pt(6)
for name in ['Heading 1','Heading 2']:
    pf=doc.styles[name].paragraph_format;pf.keep_with_next=True;pf.space_before=Pt(12);pf.space_after=Pt(6)
sec.header.paragraphs[0].text='Every Frame Counts — author questionnaire'
foot=sec.footer.paragraphs[0];foot.alignment=WD_ALIGN_PARAGRAPH.RIGHT
field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),'PAGE');foot._p.append(field)
doc.core_properties.author='Peter Brendan'
doc.core_properties.title='Every Frame Counts — Author Questionnaire'
first=True
for line in source.read_text().splitlines():
    line=line.strip()
    if not line:continue
    if line.startswith('#'):
        depth=len(line)-len(line.lstrip('#'))
        p=doc.add_paragraph(line[depth:].strip(),style='Title' if first else ('Heading 1' if depth<=2 else 'Heading 2'))
        first=False
        continue
    p=doc.add_paragraph(style='List Bullet' if line.startswith('- ') else 'Normal')
    if line.startswith('- '):line=line[2:]
    if re.match(r'\*\*Q\d\d\.',line):
        p.paragraph_format.keep_with_next=True
        p.paragraph_format.space_before=Pt(4)
    if line=='Answer:' or line.startswith('Video 1 link') or line.startswith('Video 2 link'):
        p.paragraph_format.space_after=Pt(8)
    for part in re.split(r'(\*\*[^*]+\*\*)',line):
        if not part:continue
        r=p.add_run(part[2:-2] if part.startswith('**') else part)
        if part.startswith('**'):r.bold=True
doc.save(root/'Every-Frame-Counts-Author-Questionnaire.docx')
qs=re.findall(r'^\*\*(Q\d\d)\.',source.read_text(),flags=re.M)
assert qs==[f'Q{i:02}' for i in range(1,64)]
plan=(root/'Every-Frame-Counts-Book-Plans.md').read_text()
rows=[x for x in plan.splitlines() if re.match(r'^\| \d+ \|',x)]
assert len(rows)==32
print('Questionnaire: 63 unique questions; original plan retains all 32 chapter entries.')
print('Questionnaire words:',len(source.read_text().split()))
print(root/'Every-Frame-Counts-Author-Questionnaire.docx')
