from pathlib import Path
from math import sin, cos, pi
import json,hashlib,zipfile,shutil
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab import rl_config
import fitz
from PIL import Image
from xml.sax.saxutils import escape

ROOT=Path(__file__).resolve().parent
FONT=ROOT/'fonts'
rl_config.useA85=False
for name,file in [('Story','regular.ttf'),('StoryBold','bold.ttf'),('StoryItalic','italic.ttf'),('Modern','OpenSans-Regular.ttf'),('ModernBold','OpenSans-Bold.ttf'),('ModernMedium','OpenSans-Semibold.ttf')]:
 if (FONT/file).is_file():pdfmetrics.registerFont(TTFont(name,str(FONT/file)))
RED='#8D3D32';NAVY='#10254B';COBALT='#154AA0';CYAN='#13CAE7';MAGENTA='#F51BBD';IVORY='#FFF8E9';INK='#292D33'
SCIENCE=ENGINEERING=ORIGINAL=HOME=None
CHECKS=[]
TEXTBOXES=[]

def fill(c,color):c.setFillColor(HexColor(color))
def stroke(c,color,w=1):c.setStrokeColor(HexColor(color));c.setLineWidth(w)
def rect(c,x,y,w,h,color):fill(c,color);c.rect(x,y,w,h,stroke=0,fill=1)
def text(c,s,x,y,size=16,font='Modern',color=INK,align='left',maxwidth=None):
 if maxwidth:
  size=min(size,size*maxwidth/max(pdfmetrics.stringWidth(s,font,size),.001))
 fill(c,color);c.setFont(font,size)
 {'left':c.drawString,'center':c.drawCentredString,'right':c.drawRightString}[align](x,y,s)
 return size
def tracked(c,s,x,y,size=12,spacing=2,color=INK,align='left',font='ModernMedium'):
 c.saveState()
 width=pdfmetrics.stringWidth(s,font,size)+max(0,len(s)-1)*spacing
 if align=='center':x-=width/2
 elif align=='right':x-=width
 fill(c,color);t=c.beginText(x,y);t.setFont(font,size);t.setCharSpace(spacing);t.textOut(s);c.drawText(t);c.restoreState()
def para(c,s,x,y,w,size=14,leading=21,font='Modern',color=INK,align=0):
 p=Paragraph(escape(s),ParagraphStyle('p',fontName=font,fontSize=size,leading=leading,textColor=HexColor(color),alignment=align))
 _,h=p.wrap(w,1000);p.drawOn(c,x,y-h);TEXTBOXES.append({'text':s,'x':x,'y':y-h,'w':w,'h':h})
 if y-h<16:raise ValueError('Text exceeds safe bottom: '+s[:35])
 return y-h
def art(c,path,x,y,w,h):c.drawImage(str(path),x,y,w,h,mask='auto')
def crop_art(c,path,source_box,x,y,w,h):
 # PDF clipping changes the placement, never the supplied raster file.
 iw,ih=Image.open(path).size;sx0,sy0,sx1,sy1=source_box
 scale=max(w/(sx1-sx0),h/(sy1-sy0))
 c.saveState();p=c.beginPath();p.rect(x,y,w,h);c.clipPath(p,stroke=0)
 c.drawImage(str(path),x-sx0*scale,y-(ih-sy1)*scale,iw*scale,ih*scale,mask='auto');c.restoreState()
def barcode(c,w,color='#D7D9DE'):
 rect(c,w-171,25,144,86.4,'#FFFFFF')
 text(c,'ISBN / BARCODE',w-99,64,7.5,'Modern',color,align='center')
def story_key(c,x,y,scale=1,color=RED):
 c.saveState();c.translate(x,y);c.scale(scale,scale);stroke(c,color,.9)
 c.circle(0,0,3.4,stroke=1,fill=0);c.line(0,-3.4,0,-16);c.line(0,-12,4,-12);c.line(0,-15,3,-15);c.restoreState()
def story_sprig(c,x,y,flip=1,color=RED):
 stroke(c,color,.7)
 c.line(x,y,x+flip*22,y+9)
 for i in [5,11,17]:
  px=x+flip*i;py=y+i*.41
  c.ellipse(px-2,py,px+3,py+6,stroke=1,fill=0)
  c.ellipse(px-1,py-5,px+4,py,stroke=1,fill=0)
def story_border(c,x,w,h):
 stroke(c,RED,.9);c.rect(x+14,14,w-28,h-28,stroke=1,fill=0)
 stroke(c,RED,.35);c.rect(x+18,18,w-36,h-36,stroke=1,fill=0)
 story_sprig(c,x+29,h-31,1);story_sprig(c,x+w-29,h-31,-1)
def lines(c,x0,y0,points,color=CYAN,w=.6):
 stroke(c,color,w);p=c.beginPath();p.moveTo(x0,y0)
 for x,y in points:p.lineTo(x,y)
 c.drawPath(p,stroke=1,fill=0)
def circuits(c,w,h,color=CYAN):
 for i in range(7):
  y=65+i*13;xx=38+i*17
  lines(c,22,y,[(xx,y),(xx+27,y+27),(w-30-i*12,y+27)],color,.7)
  c.circle(w-30-i*12,y+27,2.5,stroke=1,fill=0)
 for i in range(3):
  x=w-40-i*15;lines(c,x,218,[(x,170),(x-25,145),(x-25,114)],color,.6)
def city(c,w,h):
 for i in range(14):
  x=20+i*28;ht=[42,75,57,104,62,90,118,55,82,97,61,106,50,76][i]
  color=CYAN if i<7 else MAGENTA;stroke(c,color,.75)
  c.rect(x,55,21,ht,stroke=1,fill=0)
  for yy in range(64,55+ht-6,13):c.line(x+5,yy,x+8,yy);c.line(x+13,yy,x+16,yy)
 for i in range(9):
  stroke(c,CYAN if i<5 else MAGENTA,.45);c.line(w/2,50,10+i*(w-20)/8,4)
def nf_author(c,w,align='center',color=NAVY):
 if align=='center':tracked(c,'PETER BRENDAN',w/2,26,16,1.8,color,'center')
 else:tracked(c,'PETER BRENDAN',36,26,16,1.8,color)

FEN_BODY=[
 'Bramble wants a fireplace, a garden and somewhere to keep the cups. Fennick is fairly sure they also need a laboratory.',
 'Their new cottage has a crooked chimney, their neighbours have opinions, and even an ordinary washing day can go spectacularly wrong.',
 'Eight warm, funny adventures about making friends and finding somewhere to belong.'
]
SCI_BODY=[
 'A jump feels right. A world holds your attention. A game keeps you playing long after you meant to stop. None of it happens by accident.',
 'The Science of Play explores the ideas and difficult decisions behind video games: how they are made, why they matter and why getting them right is such demanding work.',
 'For curious players and anyone who has wondered what happens on the other side of the screen.'
]
ENG_BODY=[
 'A city can look convincing and still fail to feel alive. Streets need traffic, people need purpose, and a thousand small systems have to agree about what happens next.',
 'Engineering the Impossible uses Grand Theft Auto VI as a lens for exploring the craft of building virtual worlds: the choices, compromises and invisible machinery behind the illusion.',
 'A book about how imagined places become believable.'
]

def science(c,variant,w=432,h=648,spine=30):
 front=w+spine
 rect(c,0,0,2*w+spine,h,'#FFFFFF')
 art(c,SCIENCE,front,0,w,h)
 if variant=='A':
  rect(c,0,0,w,h,NAVY);circuits(c,w,h,CYAN)
  yy=565
  for line in ['Good games make','difficult things','look easy.']:
   text(c,line,35,yy,28,'ModernBold',IVORY,maxwidth=365);yy-=34
  yy-=18
  for p in SCI_BODY:yy=para(c,p,35,yy,355,13.8,20,'Modern',IVORY)-14
  cx=front+w/2
  tracked(c,'THE',cx,604,16,3,NAVY,'center')
  text(c,'SCIENCE',cx,548,56,'ModernBold',NAVY,'center',365)
  text(c,'OF PLAY',cx,492,52,'ModernBold',NAVY,'center',365)
  para(c,'How Video Games Are Made, Why They Matter, and Why They Are So Difficult to Get Right',front+36,468,360,12.8,17,'Modern',NAVY,1)
 else:
  rect(c,0,0,w,h,'#F6F9FD')
  stroke(c,'#E2EBF7',.3)
  for x in range(18,int(w),18):c.line(x,18,x,h-18)
  for y in range(18,int(h),18):c.line(18,y,w-18,y)
  rect(c,26,250,w-52,370,'#F6F9FD')
  yy=566
  for line in ['There is a world','behind every game.']:
   text(c,line,37,yy,29,'ModernMedium',NAVY,maxwidth=358);yy-=37
  yy-=18
  for p in SCI_BODY:yy=para(c,p,37,yy,352,13.8,20,'Modern',NAVY)-14
  circuits(c,w,h,COBALT)
  stroke(c,COBALT,.6);c.rect(front+14,14,w-28,h-28,stroke=1,fill=0)
  text(c,'The Science',front+36,584,40,'ModernMedium',NAVY,maxwidth=360)
  text(c,'of Play',front+36,528,59,'ModernBold',NAVY,maxwidth=360)
  para(c,'How Video Games Are Made, Why They Matter, and Why They Are So Difficult to Get Right',front+36,495,360,13,18,'Modern',NAVY)
 rect(c,w,0,spine,h,COBALT)
 c.saveState();c.translate(w+spine/2,h/2);c.rotate(-90)
 text(c,'THE SCIENCE OF PLAY',0,-3,11,'ModernMedium',IVORY,'center');c.restoreState()
 c.saveState();c.translate(front,0);nf_author(c,w,'center' if variant=='A' else 'left',NAVY);c.restoreState()
 barcode(c,w)

def engineering(c,variant,w=432,h=648,spine=30):
 front=w+spine;rect(c,0,0,2*w+spine,h,'#030307')
 art(c,ENGINEERING,front,0,w,h)
 if variant=='A':
  yy=568
  for line in ['Believable worlds.','Invisible systems.']:
   text(c,line,35,yy,28,'ModernBold','#FFFFFF',maxwidth=365);yy-=36
  stroke(c,MAGENTA,1.5);c.line(35,yy+12,145,yy+12)
  yy-=15
  for p in ENG_BODY:yy=para(c,p,35,yy,355,13.7,20,'Modern','#E3E5EE')-14
  city(c,w,h)
  cx=front+w/2
  text(c,'ENGINEERING',cx,600,40,'ModernBold','#FFF8EF','center',372)
  text(c,'THE IMPOSSIBLE',cx,551,38,'ModernBold','#FFF8EF','center',372)
  para(c,'What Grand Theft Auto VI Teaches Us About Building Virtual Worlds',front+34,510,364,13.2,18,'Modern','#FFFFFF',1)
 else:
  yy=567
  for line in ['The work behind','a living world.']:
   text(c,line,36,yy,31,'ModernMedium','#FFFFFF',maxwidth=360);yy-=39
  yy-=15
  for p in ENG_BODY:yy=para(c,p,36,yy,352,13.8,20,'Modern','#E3E5EE')-14
  stroke(c,CYAN,1.2);c.arc(47,60,385,245,startAng=0,extent=180)
  stroke(c,MAGENTA,1.2);c.arc(47,60,385,245,startAng=180,extent=180)
  lines(c,36,210,[(130,210),(159,181),(230,181)],CYAN,.8)
  lines(c,396,92,[(313,92),(283,122),(224,122)],MAGENTA,.8)
  stroke(c,CYAN,.6);c.line(front+14,15,front+14,h-15);c.line(front+14,h-15,front+w/2,h-15)
  stroke(c,MAGENTA,.6);c.line(front+w-14,15,front+w-14,h-15);c.line(front+w/2,15,front+w-14,15)
  text(c,'Engineering',front+35,596,41,'ModernMedium','#FFF8EF',maxwidth=362)
  text(c,'the Impossible',front+35,548,40,'ModernBold','#FFF8EF',maxwidth=362)
  para(c,'What Grand Theft Auto VI Teaches Us About Building Virtual Worlds',front+35,508,362,13.2,18,'Modern','#FFFFFF')
 rect(c,w,0,spine,h,'#11121B')
 stroke(c,CYAN,1);c.line(w+2,0,w+2,h);stroke(c,MAGENTA,1);c.line(w+spine-2,0,w+spine-2,h)
 c.saveState();c.translate(w+spine/2,h/2);c.rotate(-90)
 text(c,'ENGINEERING THE IMPOSSIBLE',0,-3,10,'ModernMedium','#FFFFFF','center');c.restoreState()
 c.saveState();c.translate(front,0);nf_author(c,w,'center' if variant=='A' else 'left','#FFF8EF');c.restoreState()
 barcode(c,w)


TITLES={'Fennick': 'Fennick & Bramble Find a Home', 'Science': 'The Science of Play', 'Engineering': 'Engineering the Impossible'}
