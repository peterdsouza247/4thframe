"""Render the approved book covers with fresh spines from actual interior page counts."""
from pathlib import Path
import json,subprocess
from PIL import Image
import fitz
from reportlab.pdfgen import canvas
import cover_design as D
from cover_geometry import paperback,hardcover

ROOT=Path(__file__).resolve().parent
WORK=OUT=SRC=BACK=FRONT=SKYLINE=DEST=None

def panel_art(path,side):
 """Render a PDF-clipped panel as a mechanical 300 ppi print export."""
 w,h,sp=504,720,13.51872;total=2*w+sp
 p=WORK/f'fennick-{side}-art.pdf';c=canvas.Canvas(str(p),pagesize=(w,h))
 shift=0 if side=='back' else -(w+sp)
 D.art(c,path,shift,0,total,h);c.showPage();c.save()
 pg=fitz.open(p)[0];pix=pg.get_pixmap(matrix=fitz.Matrix(360/72,360/72),alpha=False)
 dst=WORK/f'fennick-{side}-360ppi.jpg'
 Image.frombytes('RGB',(pix.width,pix.height),pix.samples).save(dst,quality=97,subsampling=0,dpi=(360,360))
 return dst

def story_frame(c,w,h):
 D.stroke(c,D.RED,.9);c.rect(24,24,w-48,h-48,stroke=1,fill=0)
 D.stroke(c,D.RED,.35);c.rect(28,28,w-56,h-56,stroke=1,fill=0)
 D.story_sprig(c,35,h-41,1);D.story_sprig(c,w-35,h-41,-1)

def fennick_panel(c,side):
 w,h=504,720;D.art(c,BACK if side=='back' else FRONT,0,0,w,h);story_frame(c,w,h)
 if side=='front':
  cx=w/2
  D.text(c,'Fennick &',cx,626,45,'StoryBold',D.RED,'center',420)
  D.text(c,'Bramble',cx,577,50,'StoryBold',D.RED,'center',420)
  D.text(c,'Find a Home',cx,531,31,'StoryBold',D.RED,'center',400)
  D.story_key(c,cx-7,511,.65)
  D.text(c,'Peter Brendan',cx,475,19,'Story',D.RED,'center',390)
 else:
  yy=665
  for line in ['A little house.','A great deal of possibility.']:
   D.text(c,line,65,yy,25,'StoryBold',D.RED,maxwidth=385);yy-=28
  yy-=5
  for i,p in enumerate(D.FEN_BODY):yy=D.para(c,p,49,yy,250 if i==2 else 325,15.2,20,'Story',D.INK)-10

def panels(book):
 w,h=(504,720) if book=='Fennick' else (432,648)
 path=WORK/f'{book}-panels.pdf';c=canvas.Canvas(str(path),pagesize=(w,h),pdfVersion=(1,4))
 c.setTitle(D.TITLES[book]);c.setAuthor('Peter Brendan')
 for side in ['back','front']:
  if book=='Fennick':fennick_panel(c,side)
  else:
   sp=30;c.saveState()
   if side=='front':c.translate(-(w+sp),0)
   (D.science if book=='Science' else D.engineering)(c,'A',w,h,sp)
   c.restoreState()
  c.showPage()
 c.save()
 return path,w,h

def cmyk(src,dst):
 subprocess.run(['gs','-q','-dBATCH','-dNOPAUSE','-sDEVICE=pdfwrite','-dCompatibilityLevel=1.3',
 '-sColorConversionStrategy=CMYK','-dProcessColorModel=/DeviceCMYK','-dEmbedAllFonts=true','-dSubsetFonts=true',
 '-dDownsampleColorImages=false','-dDownsampleGrayImages=false','-dDownsampleMonoImages=false',
 '-sOutputFile='+str(dst),str(src)],check=True)

def background(book,c,x,y,w,h):
 if book=='Fennick':
  D.rect(c,0,0,w,h,D.IVORY)
 else:D.rect(c,0,0,w,h,'#FFFFFF' if book=='Science' else '#000000')

def wrapper(book,panel_file,w,h,pages,ink,edition,binding='paperback'):
 out=DEST/edition;out.mkdir(exist_ok=True)
 if binding=='hardcover':
  g=hardcover(w,h,pages,ink);W,H=g['media'];bx,by=g['back'];fx=g['right_edge']-w;fy=by
  sl,sr=g['folds'];bar=g['barcode']
 else:
  g=paperback(w,h,pages,ink);W,H=g['media'];bx,by=g['back'];fx=g['right_edge']-w;fy=by
  sl,sr=g['folds'];bar=g['barcode']
 rgb=WORK/f'{book}-{edition}-rgb.pdf';c=canvas.Canvas(str(rgb),pagesize=(W,H),pdfVersion=(1,4))
 c.setTitle(D.TITLES[book]+' / '+edition);c.setAuthor('Peter Brendan')
 background(book,c,0,0,W,H)
 # Continue face backgrounds across bleed, case edges and hinges, without any live lettering there.
 for side,x,y in [('back',bx,by),('front',fx,fy)]:
  if book=='Fennick':D.art(c,BACK if side=='back' else FRONT,x-18,y-18,w+36,h+36)
  elif side=='back':D.rect(c,0,0,sl,H,D.NAVY if book=='Science' else '#000000')
 # Place each vector-lettered panel at its exact trim rectangle.
 c.showPage();c.save()
 base=fitz.open(rgb);src=fitz.open(panel_file)
 for i,x,y in [(0,bx,by),(1,fx,fy)]:
  base[0].show_pdf_page(fitz.Rect(x,H-y-h,x+w,H-y),src,i,keep_proportion=False)
 placed=WORK/f'{book}-{edition}-placed.pdf';base.save(placed,garbage=4,deflate=True);base.close()
 # Spine and barcode are separate vector layers, following the downloaded template.
 overlay=WORK/f'{book}-{edition}-overlay.pdf';c=canvas.Canvas(str(overlay),pagesize=(W,H))
 if book=='Science':
  D.stroke(c,D.NAVY,1);c.rect(bx,by,w,h,stroke=1,fill=0)
 D.rect(c,sl,0,sr-sl,H,D.RED if book=='Fennick' else (D.COBALT if book=='Science' else '#000000'))
 if book!='Fennick' or binding=='hardcover':
  c.saveState();c.translate((sl+sr)/2,H/2);c.rotate(-90)
  D.text(c,D.TITLES[book],0,-3,9 if book=='Fennick' else 11,'StoryBold' if book=='Fennick' else 'ModernMedium',D.IVORY,'center',h-100)
  c.restoreState()
 D.rect(c,*bar,'#FFFFFF')
 c.showPage();c.save()
 d=fitz.open(placed);ov=fitz.open(overlay);d[0].show_pdf_page(d[0].rect,ov,0)
 merged=WORK/f'{book}-{edition}-merged.pdf';d.save(merged,garbage=4,deflate=True);d.close()
 final=out/('cover-case-laminate.pdf' if binding=='hardcover' else 'cover-wrap.pdf');cmyk(merged,final)
 # Review images include the complete print file; they are not upload covers.
 d=fitz.open(final);d[0].get_pixmap(matrix=fitz.Matrix(1.15,1.15),alpha=False).save(out/'cover-review.png')
 assert final.stat().st_size<40_000_000
 g.update({'ink':ink,'pages':pages,'trim_inches':[w/72,h/72],'spine_inches':(sr-sl)/72,'edition':edition,'cover':str(final.relative_to(DEST)),'finish':'Matte','paper':'White','isbn':'KDP assigned, not printed in supplied files'})
 return g


def build(config_path,output,work,pages):
 global WORK,OUT,SRC,BACK,FRONT,SKYLINE,DEST
 config_path=Path(config_path).resolve();cfg=json.loads(config_path.read_text(encoding='utf-8'))
 WORK=Path(work).resolve();OUT=Path(output).resolve().parent;SRC=config_path.parent
 WORK.mkdir(parents=True,exist_ok=True);Path(output).mkdir(parents=True,exist_ok=True)
 book=cfg['book'];out=Path(output).resolve();DEST=out
 D.TITLES[book]=cfg['title'];D.barcode=lambda *args,**kwargs:None
 old_rect=D.rect
 D.rect=lambda c,x,y,w,h,color:old_rect(c,x,y,w,h,'#000000' if color in ['#030307','#11121B'] else color)
 if book=='Fennick':
  BACK=panel_art((SRC/cfg['back_art']).resolve(),'back')
  FRONT=panel_art((SRC/cfg['front_art']).resolve(),'front')
 else:
  art=(SRC/cfg['front_art']).resolve()
  if book=='Science':D.SCIENCE=art
  else:
   D.ENGINEERING=art;SKYLINE=(SRC/cfg['skyline_art']).resolve()
   D.city=lambda c,w,h:D.art(c,SKYLINE,18,105,w-36,(w-36)/3)
 (out/'Kindle').mkdir(exist_ok=True)
 panel,w,h=panels(book)
 pg=fitz.open(panel)[1];pix=pg.get_pixmap(matrix=fitz.Matrix(300/72,300/72),alpha=False)
 image=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
 image.save(out/'Kindle/cover-colour.jpg',quality=97,subsampling=0,dpi=(300,300))
 image.save(out/'Kindle/cover-colour.png',dpi=(300,300))
 records=[]
 for variant in cfg['print_variants']:
  records.append(wrapper(book,panel,w,h,pages,variant['ink'],variant['paperback'],'paperback'))
  records.append(wrapper(book,panel,w,h,pages,variant['ink'],variant['hardcover'],'hardcover'))
 manifest={'book':cfg['title'],'author':cfg['author'],'selected_concept':cfg['selected_concept'],'editions':records,
  'art_provenance':'Print raster exports include mechanical enlargement from smaller generated originals. Export PPI is not evidence of newly resolved native detail. Physical proofs remain necessary.'}
 (out/'Production').mkdir(exist_ok=True)
 (out/'Production/cover-manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
 return manifest
