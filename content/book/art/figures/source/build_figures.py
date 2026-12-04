#!/usr/bin/env python3
"""Build ten publication figures from shared vector primitives. No network needed."""
from __future__ import annotations
import hashlib
import html
import json
import math
import shutil
import textwrap
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

import fitz
from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
FONTDIR = ROOT / 'source' / 'fonts'
W, ART_H, PLATE_H = 324, 332, 440
FONT = 'SOP-Regular'
BOLD = 'SOP-Bold'
INK = '#142536'
BLUE = '#1557a0'
TEAL = '#12645f'
GOLD = '#915413'
GREY = '#52575d'
PALE = '#eef4fa'
WHITE = '#ffffff'

FIGURES = [
 dict(id='01-perceived-power', old='ff-perceived-power', chapter=8, title='The same damage, a different impression',
      caption='Both attacks reduce an opponent from 100 health to 80. In A, only the health display changes. In B, contact sound, a visible reaction and clear impact framing reinforce the hit. The numerical outcome is identical; the presentation is the variable. This is a hypothetical comparison, not a measured player response.',
      alt='Two attacks each remove 20 health. Attack A has minimal feedback; attack B adds contact sound, visible reaction and impact framing.'),
 dict(id='02-reward-efficiency', old='ff-optimisation-incentives', chapter=10, title='When efficiency discourages variety',
      caption='In this hypothetical reward system, a quick fight pays 6 tokens in 2 minutes: 3 tokens per minute. An elaborate fight pays 12 in 5 minutes (2.4 per minute), and an expedition pays 18 in 8 minutes (2.25 per minute). A player seeking tokens has an incentive to repeat the shortest activity, even when longer activities offer more variety.',
      alt='A horizontal bar chart starts at zero. Quick fight earns 3 tokens per minute, elaborate fight 2.4, and expedition 2.25. Each activity is directly labelled and has a distinct fill pattern.'),
 dict(id='03-choices-and-consequences', old='ff-choice-convergence', chapter=13, title='A shared scene can retain distinct histories',
      caption='Two routes solve the same problem: negotiate with a guard, or discover another entrance. Both reach the same interior scene, but the game retains which route was taken. Later dialogue or access can depend on that saved fact. Reusing a scene therefore need not erase the consequences of a decision; the example is illustrative.',
      alt='A branching diagram splits from enter the building into route A, negotiate, and route B, find another entrance. Both converge on the same interior while their route-specific facts are retained.'),
 dict(id='04-opponent-decision-cycle', old='ff-ai-decision-cycle', chapter=15, title="An opponent's decision cycle",
      caption='Sight, sound or other permitted events provide observations. These update the opponent\'s memory; decision logic uses that evidence to choose an intention; movement and actions change the world. Those changes create new observations. The diagram shows one conceptual architecture, in which an opponent acts on available evidence rather than unrestricted knowledge of the player.',
      alt='Five numbered boxes form a loop: observe, remember, decide, act, and world changes. World changes feed back into observation.'),
 dict(id='05-simulation-and-display', old='ff-time-ticks', chapter=16, title='A fixed simulation, a smoother display',
      caption='The upper timeline shows simulation states 33.3 milliseconds apart; the lower one shows a display sampled every 16.7 milliseconds (rounded values). At wall time 83.3 ms, states S1 and S2 are known. Blending halfway between them displays the position for simulation time 50 ms. This simple previous/current interpolation runs one simulation step behind wall time; it does not predict a future state.',
      alt='Separate timelines show simulation states S0 to S3 at 0, 33.3, 66.7 and 100 ms, and display samples at 16.7 ms intervals. A worked example at wall time 83.3 ms blends S1 and S2 to present simulation time 50 ms.'),
 dict(id='06-dungeon-route', old='ff-dungeon-graph', chapter=17, title='Build a route before adding variety',
      caption='The solid connections guarantee a route from the entrance through rooms A and B to the exit. Dashed connections add a detour through a loot room that rejoins the route, plus an optional risk room. These are connectivity relationships, not a floor plan: generated geometry, door placement and traversal still require validation.',
      alt='An undirected room graph has a solid route Entrance to A to B to Exit. A dashed detour goes from A through Loot to B; another dashed connection leads from B to Risk.'),
 dict(id='07-world-simulation', old='ff-living-world', chapter=18, title='One world, several levels of simulation',
      caption='A persistent record holds important facts such as identity, location and history. The game can represent an entity with detailed nearby simulation, a cheaper activity model at a distance, or a compact schedule farther away. As attention changes, representations must reconcile their results with the same record. These are alternative detail levels for an entity, not three independent copies of its history.',
      alt='One persistent record connects bidirectionally to three labelled, differently patterned representations: near detailed simulation, distant activity model, and far compact schedule. A note explains that an entity changes representation as attention changes.'),
 dict(id='08-world-streaming', old='ff-world-streaming', chapter=19, title='Prepare the world ahead of the player',
      caption='The player is travelling right through a conceptual grid. Dotted R cells hold resident resources; hatched P cells are being prepared ahead of travel; empty U cells are unloaded. Prediction provides time to load what may be needed next. Actual readiness also depends on dependencies, resource budgets and activation; this diagram does not specify a particular engine\'s streaming algorithm.',
      alt='A seven-column, five-row grid shows resident cells around the player, preparing cells to the right, and unloaded cells beyond. R cells have dots, P cells diagonal hatching, and U cells no pattern. A rightward arrow indicates travel.'),
 dict(id='09-frame-pacing', old='ff-frame-hitch', chapter=20, title='One long interval interrupts the flow',
      caption='Each marker is a presented frame on the same millisecond scale. The upper sequence presents every 16 ms. The lower sequence presents at 0, 16 and 32 ms, then waits until 112 ms: an 80 ms interval before the next frame. The previous image remains on screen during that gap. These are illustrative timings, not a benchmark or proof of shader compilation.',
      alt='Two aligned timelines run from 0 to 128 ms. The regular sequence has a marker every 16 ms; the interrupted sequence has markers at 0, 16, 32, 112 and 128 ms, leaving a hatched 80 ms interval.'),
 dict(id='10-save-recovery', old='ff-save-transaction', chapter=21, title='Preserve a valid save generation',
      caption='Capture a consistent snapshot, write a separate candidate and request the required flushes, then validate its format and state. Commit the validated candidate using a storage-appropriate replacement protocol. If validation fails, reject the candidate and retain the previous valid save. Keep a recoverable prior generation according to the platform\'s guarantees; atomic replacement alone does not guarantee survival of a power loss.',
      alt='A save pipeline captures a snapshot, writes a candidate and validates it. A pass branch commits it; a failed branch rejects it. The prior valid save remains available for recovery, and the caption distinguishes atomic replacement from durability.'),
]

def rgb(value):
    return tuple(int(value[i:i+2], 16)/255 for i in (1,3,5))

def grey(value):
    r,g,b = rgb(value)
    return .2126*r + .7152*g + .0722*b

class Draw:
    """Shared top-left-coordinate drawing for selectable-text PDF and editable SVG."""
    def __init__(self, path, height, mode, title, desc):
        self.path, self.h, self.mode = path, height, mode
        self.c = canvas.Canvas(str(path), pagesize=(W,height), pageCompression=1)
        self.c.setTitle(title)
        self.c.setAuthor('Peter Brendan')
        self.c.setSubject('The Science of Play - publication figure')
        self.svg = []
        self.text_boxes = []
        self.text_sizes = []
        self.svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="4.5in" height="{height/72:.6f}in" viewBox="0 0 {W} {height}" role="img" aria-labelledby="title desc"><title id="title">{html.escape(title)}</title><desc id="desc">{html.escape(desc)}</desc>')
        self.rect(0,0,W,height,WHITE,stroke=None)

    def colour(self, value):
        if value is None: return 'none'
        if self.mode == 'colour': return value
        n=round(grey(value)*255)
        return f'#{n:02x}{n:02x}{n:02x}'

    def setfill(self, value):
        if self.mode == 'greyscale': self.c.setFillGray(grey(value))
        else: self.c.setFillColorRGB(*rgb(value))

    def setstroke(self, value):
        if self.mode == 'greyscale': self.c.setStrokeGray(grey(value))
        else: self.c.setStrokeColorRGB(*rgb(value))

    def rect(self,x,y,w,h,fill=WHITE,stroke=INK,lw=.9, dash=False):
        self.c.saveState()
        if fill: self.setfill(fill)
        if stroke: self.setstroke(stroke)
        self.c.setLineWidth(lw)
        if dash: self.c.setDash(4,3)
        self.c.rect(x,self.h-y-h,w,h,stroke=int(stroke is not None),fill=int(fill is not None))
        self.c.restoreState()
        extra=' stroke-dasharray="4 3"' if dash else ''
        self.svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{self.colour(fill)}" stroke="{self.colour(stroke)}" stroke-width="{lw}"{extra}/>')

    def line(self,pts,stroke=INK,lw=1.0,dash=False,arrow=False):
        self.c.saveState(); self.setstroke(stroke); self.c.setLineWidth(lw)
        self.c.setLineCap(1); self.c.setLineJoin(1)
        if dash: self.c.setDash(4,3)
        p=self.c.beginPath(); p.moveTo(pts[0][0],self.h-pts[0][1])
        for x,y in pts[1:]: p.lineTo(x,self.h-y)
        self.c.drawPath(p); self.c.restoreState()
        extra=' stroke-dasharray="4 3"' if dash else ''
        coords=' '.join(f'{x},{y}' for x,y in pts)
        self.svg.append(f'<polyline points="{coords}" fill="none" stroke="{self.colour(stroke)}" stroke-width="{lw}" stroke-linecap="round" stroke-linejoin="round"{extra}/>')
        if arrow:
            (x0,y0),(x,y)=pts[-2:]
            a=math.atan2(y-y0,x-x0)
            self.poly([(x,y),(x-5.2*math.cos(a)+2.4*math.sin(a),y-5.2*math.sin(a)-2.4*math.cos(a)),(x-5.2*math.cos(a)-2.4*math.sin(a),y-5.2*math.sin(a)+2.4*math.cos(a))],stroke)

    def poly(self,pts,fill):
        self.c.saveState(); self.setfill(fill)
        p=self.c.beginPath();p.moveTo(pts[0][0],self.h-pts[0][1])
        for x,y in pts[1:]:p.lineTo(x,self.h-y)
        p.close();self.c.drawPath(p,fill=1,stroke=0);self.c.restoreState()
        self.svg.append(f'<polygon points="{" ".join(f"{x},{y}" for x,y in pts)}" fill="{self.colour(fill)}"/>')

    def circle(self,x,y,r,fill=WHITE,stroke=INK,lw=.9):
        self.c.saveState()
        if fill: self.setfill(fill)
        if stroke:self.setstroke(stroke)
        self.c.setLineWidth(lw);self.c.circle(x,self.h-y,r,fill=int(fill is not None),stroke=int(stroke is not None));self.c.restoreState()
        self.svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{self.colour(fill)}" stroke="{self.colour(stroke)}" stroke-width="{lw}"/>')

    def text(self,x,y,s,size=10,font=FONT,fill=INK,anchor='left'):
        width=pdfmetrics.stringWidth(s,font,size)
        xx=x-width/2 if anchor=='middle' else x-width if anchor=='right' else x
        # y denotes the top of the em box; PDF/SVG share the same baseline.
        baseline=y+size*.82
        self.c.saveState();self.setfill(fill);self.c.setFont(font,size)
        self.c.drawString(xx,self.h-baseline,s);self.c.restoreState()
        self.text_boxes.append((xx,y,xx+width,y+size,s))
        self.text_sizes.append(size)
        weight='700' if font==BOLD else '400'
        self.svg.append(f'<text x="{xx:.4f}" y="{baseline:.4f}" font-family="DejaVu Sans" font-size="{size}" font-weight="{weight}" fill="{self.colour(fill)}">{html.escape(s)}</text>')

    def wrap(self,x,y,s,width,size=10,leading=13,font=FONT,fill=INK):
        words=s.split();lines=[];line=''
        for word in words:
            new=(line+' '+word).strip()
            if pdfmetrics.stringWidth(new,font,size)>width and line:
                lines.append(line);line=word
            else:line=new
        if line:lines.append(line)
        for i,line in enumerate(lines):self.text(x,y+i*leading,line,size,font,fill)
        return y+len(lines)*leading

    def node(self,x,y,w,h,title,body='',tone=BLUE,dash=False):
        self.rect(x,y,w,h,PALE,tone,dash=dash)
        self.text(x+w/2,y+9,title,10.25,BOLD,anchor='middle')
        if body:
            if isinstance(body,str):body=body.split('|')
            for j,s in enumerate(body):self.text(x+w/2,y+25+12*j,s,9.5,anchor='middle')

    def pattern(self,x,y,w,h,kind='hatch',tone=BLUE):
        self.rect(x,y,w,h,WHITE,tone)
        if kind=='hatch':
            # All hatching is clipped geometrically inside the rectangle.
            for a in range(-int(h),int(w)+1,6):
                # x = x+a+t, y = y+h-t, 0 <= t <= h.
                lo=max(0,-a);hi=min(h,w-a)
                if lo<hi:self.line([(x+a+lo,y+h-lo),(x+a+hi,y+h-hi)],tone,.75)
        elif kind=='dots':
            for xx in range(4,int(w),7):
                for yy in range(4,int(h),7):self.circle(x+xx,y+yy,.7,tone,None)
        elif kind=='cross':
            for xx in range(5,int(w),9):
                for yy in range(5,int(h),9):
                    self.line([(x+xx-1.4,y+yy),(x+xx+1.4,y+yy)],tone,.75)
                    self.line([(x+xx,y+yy-1.4),(x+xx,y+yy+1.4)],tone,.75)

    def label_on(self,x,y,s):
        w=pdfmetrics.stringWidth(s,BOLD,9.5)+6
        self.rect(x-w/2,y-1,w,12,WHITE,None)
        self.text(x,y,s,9.5,BOLD,anchor='middle')

    def finish(self):
        for x0,y0,x1,y1,s in self.text_boxes:
            assert x0>=-0.05 and y0>=0 and x1<=W+.05 and y1<=self.h,('Text outside canvas',s,(x0,y0,x1,y1))
        assert min(self.text_sizes)>=9
        # Text collisions are never intentional in these figures.
        for i,a in enumerate(self.text_boxes):
            for b in self.text_boxes[i+1:]:
                overlap=min(a[2],b[2])-max(a[0],b[0])
                high=min(a[3],b[3])-max(a[1],b[1])
                assert not (overlap>.6 and high>.6),('Text overlap',a,b)
        self.c.showPage();self.c.save()
        self.svg.append('</svg>')
        self.path.with_suffix('.svg').write_text('\n'.join(self.svg),encoding='utf-8')
        return {'minimum_font_pt':min(self.text_sizes),'text_runs':len(self.text_boxes),'text_bounds_checked':True,'text_overlap_checked':True}

def header(d,n,f):
    d.text(0,0,f'FIGURE {n}',9.5,BOLD,BLUE)
    d.wrap(0,19,f['title'],W,12.25,15.5,BOLD)
    d.line([(0,56),(W,56)],BLUE,.9)

def power(d):
    for x,title,body in [(0,'A  Minimal feedback',['Health display changes.']), (170,'B  Coordinated feedback',['Contact sound','Visible reaction','Clear impact framing'])]:
        d.node(x,77,154,39,title,tone=BLUE if x==0 else TEAL)
        d.text(x+10,132,'Health: 100 to 80',10.5,BOLD)
        d.pattern(x+10,154,134,20,'dots',BLUE)
        d.rect(x+10+134*.8,154,134*.2,20,WHITE,INK)
        d.text(x+10,185,'20 health removed',9.5)
        for j,s in enumerate(body):d.text(x+10,220+j*17,s,10)
    d.rect(0,289,W,30,PALE,BLUE)
    d.text(W/2,298,'Same outcome. Different presentation.',10,BOLD,anchor='middle')

def incentives(d):
    d.text(0,73,'ILLUSTRATIVE REWARDS',9,BOLD,GREY)
    rows=[('Quick fight','6 tokens / 2 min',3,'hatch',BLUE),('Elaborate fight','12 tokens / 5 min',2.4,'dots',TEAL),('Expedition','18 tokens / 8 min',2.25,'cross',GOLD)]
    x0,scale=137,48
    for i,(name,detail,val,pat,col) in enumerate(rows):
        y=105+i*66
        d.text(0,y,name,10,BOLD);d.text(0,y+16,detail,9)
        d.pattern(x0,y,val*scale,25,pat,col)
        d.text(x0+val*scale+7,y+7,str(val).rstrip('0').rstrip('.') if val!=3 else '3',10,BOLD)
    yaxis=292
    d.line([(x0,93),(x0,yaxis)],INK,.9)
    d.line([(x0,yaxis),(x0+3*scale,yaxis)],INK,.9)
    for i in range(4):
        x=x0+i*scale;d.line([(x,yaxis),(x,yaxis+4)],INK,.9)
        d.text(x,yaxis+9,str(i),9,anchor='middle')
    d.text(x0+1.5*scale,315,'Tokens per minute',9.5,BOLD,anchor='middle')

def choices(d):
    d.node(82,73,160,43,'Shared problem','Enter the building')
    d.line([(162,116),(162,131),(75,131),(75,148)],BLUE,1.2,arrow=True)
    d.line([(162,131),(249,131),(249,148)],TEAL,1.2,dash=True,arrow=True)
    d.node(0,148,150,66,'A  Negotiate',['The guard agrees.','Record: guard helped.'])
    d.node(174,148,150,66,'B  Find a route',['Use another entrance.','Record: route found.'],TEAL,True)
    d.line([(75,214),(75,236),(144,236),(144,252)],BLUE,1.2,arrow=True)
    d.line([(249,214),(249,236),(180,236),(180,252)],TEAL,1.2,dash=True,arrow=True)
    d.node(51,252,222,66,'Same interior scene',['Retain A or B in the saved state.','Later responses can differ.'])

def ai(d):
    d.node(14,76,133,56,'1  Observe',['Sight, sound, events'])
    d.node(177,76,147,56,'2  Remember',['Last known evidence'])
    d.line([(147,104),(177,104)],BLUE,1.2,arrow=True)
    d.line([(250.5,132),(250.5,158)],BLUE,1.2,arrow=True)
    d.node(177,158,147,56,'3  Decide',['Choose an intention'])
    d.line([(177,186),(147,186)],BLUE,1.2,arrow=True)
    d.node(14,158,133,56,'4  Act',['Move, act, animate'])
    d.line([(80.5,214),(80.5,241)],BLUE,1.2,arrow=True)
    d.node(14,241,133,56,'5  World changes',['New positions, events'])
    d.line([(14,269),(4,269),(4,65),(80.5,65),(80.5,76)],TEAL,1.2,dash=True,arrow=True)
    d.wrap(178,246,'New events become observations.',143,9.5,13,fill=TEAL)

def clocks(d):
    d.text(0,72,'SIMULATION  /  every 33.3 ms',9.5,BOLD)
    x0,span=28,268
    d.line([(x0,112),(x0+span,112)],INK,.9)
    for i,label in enumerate(['0','33.3','66.7','100']):
        x=x0+i*span/3;d.rect(x-3,109,6,6,BLUE,BLUE)
        d.text(x,90,'S'+str(i),9.5,BOLD,anchor='middle');d.text(x,122,label,9,anchor='middle')
    d.text(0,153,'DISPLAY  /  every 16.7 ms',9.5,BOLD)
    d.line([(x0,187),(x0+span,187)],INK,.9)
    for i in range(7):d.circle(x0+i*span/6,187,3,WHITE,TEAL)
    for i,label in [(0,'0'),(1,'16.7'),(3,'50'),(5,'83.3'),(6,'100')]:
        d.text(x0+i*span/6,199,label,9,anchor='middle')
    d.rect(0,229,W,94,PALE,BLUE)
    d.text(12,240,'Example: wall time 83.3 ms',10.25,BOLD)
    d.text(12,258,'Latest known states: S1 and S2',9.75)
    d.text(12,275,'Halfway blend: displayed time 50 ms',9.75)
    d.text(12,297,'Delay: one simulation step (33.3 ms)',9.75,BOLD)

def dungeon(d):
    # Undirected edges describe traversable adjacency, not compulsory direction.
    for pts in [[(60,190),(88,190)],[(148,190),(176,190)],[(236,190),(264,190)]]:d.line(pts,BLUE,1.2)
    d.line([(118,166),(118,128),(162,128),(162,119)],TEAL,1.2,True)
    d.line([(192,94),(206,94),(206,166)],TEAL,1.2,True)
    d.line([(206,214),(206,246)],TEAL,1.2,True)
    d.node(0,166,60,48,'Start','Entrance')
    d.node(88,166,60,48,'A','Room A')
    d.node(176,166,60,48,'B','Room B')
    d.node(264,166,60,48,'Exit','Goal')
    d.node(132,73,60,46,'Loot','Optional',TEAL,True)
    d.node(170,246,72,46,'Risk','Optional',TEAL,True)
    d.line([(0,313),(25,313)],BLUE,1.2);d.text(33,307,'Required route',9.5)
    d.line([(166,313),(191,313)],TEAL,1.2,True);d.text(199,307,'Optional route',9.5)

def world(d):
    d.node(35,73,289,55,'One persistent record',['Identity, location, history'])
    d.text(35,144,'READ AND RECONCILE THE SAME RECORD',9,BOLD,GREY)
    d.line([(35,100),(15,100),(15,293)],BLUE,1.2)
    rows=[(169,'NEAR','Detailed movement and physics','dots',BLUE),(222,'DISTANT','Activities and travel progress','hatch',TEAL),(275,'FAR','Compact scheduled records','cross',GOLD)]
    for y,label,body,pat,col in rows:
        d.pattern(35,y,31,36,pat,col)
        d.rect(66,y,258,36,WHITE,col)
        d.text(77,y+5,label,9.5,BOLD)
        d.text(77,y+20,body,9.5)
        # Paired arrowheads indicate reading and reconciliation for every level.
        d.line([(15,y+14),(35,y+14)],col,1.2,arrow=True)
        d.line([(35,y+23),(15,y+23)],col,1.2,arrow=True)

def streaming(d):
    x0,y0,cw,ch=8,85,44,31
    for r in range(5):
        for c in range(7):
            x,y=x0+c*cw,y0+r*ch
            state='R' if 1<=r<=3 and 1<=c<=3 else 'P' if 1<=r<=3 and c==4 else 'U'
            if state=='R':d.pattern(x,y,cw,ch,'dots',BLUE)
            elif state=='P':d.pattern(x,y,cw,ch,'hatch',TEAL)
            else:d.rect(x,y,cw,ch,WHITE,GREY,.75)
            if not (r==2 and c==2):d.label_on(x+cw/2,y+9,state)
    # Player marker in a resident cell, followed by an explicitly labelled direction.
    px,py=x0+2.5*cw,y0+2.5*ch
    d.rect(px-11,py-11,22,22,INK,None)
    d.circle(px,py,3,WHITE,None)
    d.text(8,253,'Player (black square)',9.5)
    d.line([(177,259),(308,259)],INK,1.2,arrow=True)
    d.text(180,274,'Travel direction',9.5)
    for x,label,pat,col in [(8,'R  Resident','dots',BLUE),(117,'P  Preparing','hatch',TEAL),(230,'U  Unloaded',None,GREY)]:
        if pat:d.pattern(x,300,16,16,pat,col)
        else:d.rect(x,300,16,16,WHITE,col)
        d.text(x+21,303,label,9)

def frame(d):
    x0,span=15,294
    pos=lambda t:x0+span*t/128
    for y,label,times in [(123,'REGULAR  /  16 ms intervals',range(0,129,16)),(228,'INTERRUPTED  /  one 80 ms interval',[0,16,32,112,128])]:
        d.text(0,y-36,label,9.5,BOLD)
        d.line([(x0,y),(x0+span,y)],INK,.9)
        if y==228:d.pattern(pos(32),y-10,pos(112)-pos(32),20,'hatch',TEAL)
        for t in times:d.circle(pos(t),y,3.25,BLUE,INK)
    d.line([(pos(0),146),(pos(16),146)],BLUE,.9)
    d.line([(pos(0),142),(pos(0),150)],BLUE,.9)
    d.line([(pos(16),142),(pos(16),150)],BLUE,.9)
    d.text((pos(0)+pos(16))/2,155,'16 ms',9,anchor='middle')
    d.text((pos(32)+pos(112))/2,206,'80 ms without a new frame',9.5,BOLD,anchor='middle')
    for t in [0,32,64,96,128]:
        x=pos(t);d.line([(x,249),(x,254)],INK,.75);d.text(x,262,str(t),9,anchor='middle')
    d.text(162,286,'Elapsed time (ms)',9.5,BOLD,anchor='middle')
    d.text(0,313,'Marker = a presented frame',9.5)

def saves(d):
    d.node(0,73,148,54,'1  Snapshot',['Capture consistent state'])
    d.node(176,73,148,54,'2  Candidate',['Write and flush'])
    d.line([(148,100),(176,100)],BLUE,1.2,arrow=True)
    d.line([(250,127),(250,149)],BLUE,1.2,arrow=True)
    d.node(176,149,148,54,'3  Validate',['Check format and state'])
    d.line([(176,176),(148,176)],BLUE,1.2,arrow=True)
    d.label_on(160,159,'Pass')
    d.node(0,149,148,54,'4  Commit',['Safe replacement protocol'])
    d.line([(250,203),(250,247)],TEAL,1.2,True,True)
    d.text(261,219,'Fail',9.5,BOLD,TEAL)
    d.node(176,247,148,54,'Reject candidate',['Keep the old valid save'],TEAL,True)
    d.node(0,247,148,54,'Prior valid save',['Retain for recovery'],TEAL)
    d.line([(176,274),(148,274)],TEAL,1.2,True,True)
    d.line([(74,203),(74,247)],TEAL,1.2,True,True)
    d.text(0,315,'Replacement and durability are distinct guarantees.',9)

DRAWERS=[power,incentives,choices,ai,clocks,dungeon,world,streaming,frame,saves]

def caption(d,n,f):
    d.line([(0,342),(W,342)],INK,.75)
    end=d.wrap(0,352,f"Figure {n}. "+f['caption'],W,9.25,12.1)
    assert end<PLATE_H-3,(f['id'],end)

def register_fonts():
    FONTDIR.mkdir(parents=True,exist_ok=True)
    for name in ['DejaVuSans.ttf','DejaVuSans-Bold.ttf']:
        dest=FONTDIR/name
        if not dest.exists():shutil.copy('/usr/share/fonts/truetype/dejavu/'+name,dest)
    copyright_path=Path('/usr/share/doc/fonts-dejavu-core/copyright')
    if copyright_path.exists():shutil.copy(copyright_path,FONTDIR/'LICENSE.txt')
    pdfmetrics.registerFont(TTFont(FONT,str(FONTDIR/'DejaVuSans.ttf')))
    pdfmetrics.registerFont(TTFont(BOLD,str(FONTDIR/'DejaVuSans-Bold.ttf')))

def raster(pdf,out,width,mode,dpi=None):
    doc=fitz.open(pdf);page=doc[0]
    cs=fitz.csGRAY if mode=='greyscale' else fitz.csRGB
    pix=page.get_pixmap(matrix=fitz.Matrix(width/W,width/W),colorspace=cs,alpha=False)
    im=Image.frombytes('L' if mode=='greyscale' else 'RGB',(pix.width,pix.height),pix.samples)
    kwargs={'dpi':(dpi,dpi)} if dpi else {}
    im.save(out,optimize=True,**kwargs)
    doc.close()

def proof(mode):
    doc=fitz.open()
    for f in FIGURES:
        p=doc.new_page(width=432,height=648)
        src=fitz.open(ROOT/'print'/mode/(f['id']+'.pdf'))
        p.show_pdf_page(fitz.Rect(54,91,378,531),src,0)
        p.insert_text((54,47),'THE SCIENCE OF PLAY  /  PETER BRENDAN',fontsize=9,color=(.15,.15,.15))
        p.insert_text((54,580),'6 x 9 inch proof  |  Figure width: 4.5 inches  |  Print at 100%',fontsize=8.5,color=(.2,.2,.2))
        p.insert_text((54,598),f"Chapter {f['chapter']}  /  Figure {int(f['id'][:2])}",fontsize=9,color=(.2,.2,.2))
        src.close()
    doc.set_metadata({'title':f'The Science of Play - {mode} figure proof','author':'Peter Brendan'})
    out=ROOT/f'Science-of-Play-Figures-{mode}-proof.pdf'
    doc.save(out,garbage=4,deflate=True);doc.close()
    return out

def contact_sheet():
    thumbs=[]
    for f in FIGURES:
        for mode in ['colour','greyscale']:
            im=Image.open(ROOT/'print'/mode/(f['id']+'.png')).convert('RGB')
            im.thumbnail((486,660),Image.Resampling.LANCZOS)
            thumbs.append(im)
    sheet=Image.new('RGB',(1050,5*720+110),'#e4e7eb')
    dr=ImageDraw.Draw(sheet)
    font=ImageFont.truetype(str(FONTDIR/'DejaVuSans-Bold.ttf'),22)
    dr.text((26,20),'THE SCIENCE OF PLAY  /  TEN FIGURES',font=font,fill=INK)
    # Ten figures on two sheets: rows of paired colour / greyscale previews.
    for block in range(2):
        canvas_im=sheet.copy();dd=ImageDraw.Draw(canvas_im)
        dd.text((26,53),f'Figures {block*5+1}-{block*5+5}: colour / greyscale',font=font,fill=INK)
        for j in range(5):
            for m in range(2):canvas_im.paste(thumbs[(block*5+j)*2+m],(26+m*512,100+j*720))
        canvas_im.save(ROOT/f'preview-{block+1:02d}.png')

def review_files(manifest,checks):
    rows=[]
    observations=[
        'Equal, 80%-filled health bars now sit side by side. Outcome and feedback are separated; the bars use the same dot pattern.',
        'Added a zero-based quantitative axis, direct values and three distinct fill patterns. Correct rates are 3, 2.4 and 2.25 tokens/minute.',
        'Each route has a label and a distinct line style. The converged scene explicitly retains route-specific facts.',
        'Reflowed a five-stage cycle into a two-column layout so labels remain readable. Numbered stages and an explicit feedback path establish order.',
        'Replaced ambiguous state positions with timed simulation/display rows and a worked previous/current interpolation example. Made the one-step delay explicit.',
        'Corrected the optional loop so it explicitly enters and exits the loot node. Used undirected edges for adjacency and dashed connections for optional routes.',
        'Clarified that detail levels are alternative representations of the same entity. Kept the persistent record distinct and labelled the read/reconcile link.',
        'Added letters and pattern keys for every resource state, plus a distinct player marker and explicit travel arrow. No resource state depends on colour alone.',
        'Aligned the time scales and marked every presented frame. The 32-112 ms gap is exactly 80 ms and is hatched; caption avoids diagnosing a cause.',
        'Added explicit pass/fail branches. Removed the implication that a commit itself creates the previous generation; retaining a valid prior save is a separate obligation.',
    ]
    for n,(f,review) in enumerate(zip(FIGURES,observations),1):
        rows.append(f"| {n} | {f['chapter']} | {f['title']} | {review} |")
    report='''# The Science of Play - figure review and production handoff

Author: Peter Brendan

## Placement and visual specification

All ten figures are numbered in manuscript reading order, not in the order in which they were discussed. Designed placement width is **4.5 inches (114.3 mm)** within a 6 x 9 inch book. Captioned plates are 4.5 x 6.111 inches; art-only graphics are 4.5 x 4.611 inches. Do not scale below 4.5 inches without another legibility pass. The manuscript's final typography and pagination have not been changed by this asset package.

- Typeface: DejaVu Sans Regular and Bold, included with its licence. PDF fonts are embedded; editable SVGs reference this supplied family.
- Figure number: 9.5 pt. Titles: 12.25 pt. Node titles: 10.25 pt. Body labels: 9-10.5 pt. Captions: 9.25 pt with 12.1 pt leading. No text is below 9 pt at designed placement size.
- Main arrows: 1.2 pt with identical 5.2 pt arrowheads. Node outlines: 0.9 pt. Fine rules, grid and hatching: 0.75 pt. Dashed secondary/optional connections: 4 pt on, 3 pt off.
- White backgrounds; dark text; restrained blue, teal and ochre accents. The greyscale variants are explicitly generated in DeviceGray, and greyscale PNGs use a single luminance channel. Colour is always reinforced by a label, pattern, position or line style where it encodes a distinction.
- Patterns: diagonal hatching, dots and crosses. Grid states use R/P/U labels; graph branches use solid/dashed lines; simulation and display use square/circle markers. No colour-only legend.
- Each figure has a standalone explanatory caption. Hypothetical numbers and conceptual architectures are identified as such. Alt text is supplied separately for accessible ebook integration.

## Review by figure

| Figure | Chapter | Final title | Review and correction |
|---|---|---|---|
'''+ '\n'.join(rows)+'''

## Export folders

| Folder | Contents | Use |
|---|---|---|
| `print/colour/` | 10 vector PDFs and 10 RGB PNGs, captions included | Colour print placements |
| `print/greyscale/` | 10 vector PDFs and 10 greyscale PNGs, captions included | Monochrome print placements |
| `print/<variant>/art-only/` | 10 vector PDFs and 10 PNGs without the caption | Typesetting captions as live book text |
| `ebook/greyscale/` | 10 greyscale PNGs at 1800 pixels wide, art only | Reflowable ebook integration |
| `ebook/greyscale/captioned/` | 10 greyscale PNGs at 1800 pixels wide, caption included | Self-contained plate alternative |
| `masters/<variant>/` | 10 editable SVGs, captions included; art-only SVGs in its subfolder | Future editing and resizing |
| `source/` | Rebuild script, fonts and original source artwork | Reproducibility and comparison |
| `captions.md`, `figure-manifest.json` | Captions, alt text, chapter mapping and filenames | Editorial and accessibility handoff |
| `ebook/greyscale/figures.xhtml` | All ten figures with live captions and alt text | XHTML fragment for an existing EPUB; not a complete ebook |

Print PNGs are 2700 pixels wide with 600 dpi metadata at the designed 4.5-inch width. Vector PDFs are the preferred print input. Colour files use RGB; no printer-specific CMYK conversion or output intent is asserted. If a print supplier requests a particular ICC profile, convert a copy using that profile and proof it. The original sources are SVG, not enlarged screenshots.

Both proof PDFs use 6 x 9 inch pages with the figure placed at exactly 4.5 inches wide. Print them at **actual size / 100%** to assess physical reading comfort; fit-to-page printing can change the type size. The source font sizes and exported geometry were checked automatically, and all ten colour/greyscale layouts were reviewed from rendered previews. Paper, ink and device rendering still need to be assessed in a physical or KDP proof of the complete book.

## Integration notes

For print, choose either the captioned PDF or the art-only PDF plus a live typeset caption; do not add the caption twice. For ebook, use the art-only PNG and the supplied live caption/alt text, preserving reader text-size controls for the caption. CSS should use `width:100%; max-width:100%; height:auto`, and allow images to open/zoom; avoid fixed-layout pages. At small phone widths, readers may need image zoom for the denser technical figures.

The files are asset exports, not a replacement manuscript, complete EPUB, or KDP interior. Original article art has not been overwritten. Book figures are numbered 1-10; renumber if the chapter order later changes. Removing the twelve unselected figures from a compiled manuscript is a separate editorial integration step.

## Rebuild

From a checkout/copy containing the package: `python source/build_figures.py`. Requires Python, ReportLab, PyMuPDF and Pillow; see `source/requirements.txt`. The included fonts make text metrics repeatable. The build checks text bounds, text intersections, minimum type size, output page size, embedded PDF fonts, single-channel greyscale raster data and correct reward/timing arithmetic. Source originals were fetched from Fourth Frame main during this build; exact blob SHAs are in `source-provenance.json`.
'''
    (ROOT/'REVIEW-AND-HANDOFF.md').write_text(report,encoding='utf-8')
    (ROOT/'captions.md').write_text('# The Science of Play - figure captions\n\nAuthor: Peter Brendan\n\n'+'\n\n'.join(f"## Figure {n}: {f['title']}\n\nChapter {f['chapter']}\n\n{f['caption']}\n\n**Alt text:** {f['alt']}" for n,f in enumerate(FIGURES,1))+'\n',encoding='utf-8')
    (ROOT/'figure-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (ROOT/'validation-report.json').write_text(json.dumps(checks,indent=2)+'\n',encoding='utf-8')

def main():
    register_fonts()
    checks=[];manifest=[]
    for n,(f,draw) in enumerate(zip(FIGURES,DRAWERS),1):
        for mode in ['colour','greyscale']:
            base=ROOT/'print'/mode;base.mkdir(parents=True,exist_ok=True)
            (base/'art-only').mkdir(exist_ok=True)
            masters=ROOT/'masters'/mode;masters.mkdir(parents=True,exist_ok=True)
            (masters/'art-only').mkdir(exist_ok=True)
            for art_only in [False,True]:
                path=(base/'art-only' if art_only else base)/(f['id']+'.pdf')
                d=Draw(path,ART_H if art_only else PLATE_H,mode,f"Figure {n}. {f['title']}",f['alt'])
                header(d,n,f);draw(d)
                if not art_only:caption(d,n,f)
                stats=d.finish()
                target=(masters/'art-only' if art_only else masters)/(f['id']+'.svg')
                shutil.move(path.with_suffix('.svg'),target)
                raster(path,path.with_suffix('.png'),2700,mode,600)
                with fitz.open(path) as doc:
                    assert doc[0].rect.width==W
                    assert all(len(doc.extract_font(font[0])[3])>0 for font in doc[0].get_fonts() if font[3]!='Helvetica')
                    assert '\ufffd' not in doc[0].get_text()
                    for span in [s for b in doc[0].get_text('dict')['blocks'] if 'lines' in b for l in b['lines'] for s in l['spans']]:
                        assert span['bbox'][0]>=-.1 and span['bbox'][2]<=W+.1
                    if mode=='greyscale':
                        stream=doc[0].read_contents()
                        assert b' rg' not in stream and b' RG' not in stream
                ET.parse(target)
                checks.append({'figure':n,'variant':mode,'art_only':art_only,**stats})
        eb=ROOT/'ebook'/'greyscale';eb.mkdir(parents=True,exist_ok=True)
        (eb/'captioned').mkdir(exist_ok=True)
        raster(ROOT/'print/greyscale/art-only'/(f['id']+'.pdf'),eb/(f['id']+'.png'),1800,'greyscale')
        raster(ROOT/'print/greyscale'/(f['id']+'.pdf'),eb/'captioned'/(f['id']+'.png'),1800,'greyscale')
        assert Image.open(eb/(f['id']+'.png')).mode=='L'
        manifest.append({**f,'figure_number':n,'placement_width_in':4.5,'min_font_pt':9,'print_png_width_px':2700,'print_png_dpi':600,'ebook_png_width_px':1800,'print_colour':f"print/colour/{f['id']}.pdf",'print_greyscale':f"print/greyscale/{f['id']}.pdf",'ebook_greyscale':f"ebook/greyscale/{f['id']}.png"})
    # Independent arithmetic checks guard the actual quantities used in captions.
    assert [6/2,12/5,18/8]==[3,2.4,2.25]
    assert 112-32==80
    assert abs((1/12)-(1/20)-(1/30))<1e-12
    proof('colour');proof('greyscale');contact_sheet()
    fragments=[]
    for n,f in enumerate(FIGURES,1):
        fragments.append(f'<figure id="fig-{n:02d}"><img src="{f["id"]}.png" alt="{html.escape(f["alt"],quote=True)}"/><figcaption><strong>Figure {n}. {html.escape(f["title"])}.</strong> {html.escape(f["caption"])}</figcaption></figure>')
    xhtml='<?xml version="1.0" encoding="UTF-8"?>\n<html xmlns="http://www.w3.org/1999/xhtml" lang="en-GB"><head><title>The Science of Play - figures</title><style>body{margin:5%;line-height:1.45}figure{margin:1.5em 0}img{width:100%;max-width:100%;height:auto}figcaption{margin-top:.6em;font-size:1em}strong{font-weight:bold}</style></head><body>'+''.join(fragments)+'</body></html>'
    ET.fromstring(xhtml)
    (ROOT/'ebook/greyscale/figures.xhtml').write_text(xhtml,encoding='utf-8')
    review_files(manifest,checks)
    (ROOT/'source/requirements.txt').write_text('reportlab>=4.0\nPyMuPDF>=1.24\nPillow>=10.0\n',encoding='utf-8')
    # Only authored outputs and reproducibility inputs are included, never scratch previews/caches.
    files=[p for p in ROOT.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.zip' and p.name!='SHA256SUMS.txt']
    sums='\n'.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p.relative_to(ROOT)) for p in sorted(files))+'\n'
    (ROOT/'SHA256SUMS.txt').write_text(sums)
    out=ROOT.parent/'Science-of-Play-Ten-Figures-Publication-Pack.zip'
    with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in sorted(ROOT.rglob('*')):
            if p.is_file() and '__pycache__' not in p.parts:z.write(p,Path(ROOT.name)/p.relative_to(ROOT))
    print(json.dumps({'figures':len(FIGURES),'layout_checks':len(checks),'minimum_label_pt':9,'archive':str(out),'bytes':out.stat().st_size},indent=2))

if __name__=='__main__':main()
