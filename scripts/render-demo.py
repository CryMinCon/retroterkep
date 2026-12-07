"""Render the physical insert and a magnifier that samples the actual map layers.
Requires Pillow and ffmpeg. Run from anywhere; --stills renders review frames only.
"""
from pathlib import Path
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageChops, ImageFilter
import json, math, subprocess, sys
ROOT=Path(__file__).resolve().parents[1]
A=ROOT/'scripts/demo-assets'; OUT=ROOT/'dist/mukodes'; REVIEW=ROOT.parent/'tmp/lens-demo'
REVIEW.mkdir(parents=True,exist_ok=True)
W,H=1600,1200; FPS=25; DURATION=34
INK='#29255c'; PINK='#bb1c5c'; CREAM='#fffaed'; YELLOW='#ffe45c'; MUTED='#625c70'
@lru_cache(None)
def font(s,b=False):return ImageFont.truetype(str(ROOT/'dist/assets/fonts'/('OpenSans-ExtraBold.ttf' if b else 'OpenSans-Regular.ttf')),s)
def center(b):return ((b[0]+b[2])/2,(b[1]+b[3])/2)
def ease(x):return (1-math.cos(math.pi*max(0,min(1,x))))/2
source=Image.open(A/'terkep.webp').convert('RGBA'); CW,CH=source.size
# The left-column brand is a fixed layout element on the map front.
# Keep the original subtitle/country print together above the complete logo.
# This puts the logo below the globe magnifier's path as well as inside the
# column edges, so neither the globe nor the lens can cover the artwork.
map_subtitle=source.crop((4,552,310,680))
ImageDraw.Draw(source).rectangle((3,339,310,775),fill=source.getpixel((100,400)))
source.alpha_composite(map_subtitle,(4,350))
map_brand=Image.open(ROOT/'dist/assets/logos/popart-04.webp').convert('RGBA')
map_brand.thumbnail((285,190),Image.Resampling.LANCZOS)
source.alpha_composite(map_brand,(round((312-map_brand.width)/2),560))
sx,sy=CW/761,CH/530
circles=json.loads((A/'psd_apertures.json').read_text())
sidebar=json.loads((A/'insert-sidebar.json').read_text())
origins=sidebar['origins'];origin_distances=sidebar['distances']
selected={city:(index,str(origin_distances[5][city])) for city,index in
 [('Budapest',69),('Győr',44),('Pécs',166),('Szeged',151),('Debrecen',68)]}
registration=json.loads((A/'insert-registration.json').read_text())
by_object={c['name']:c for c in circles}
# All 232 distance apertures, including the surrounding countries.
chosen={entry['object']:by_object[entry['object']] for entry in registration['glyphs']}
# Bind city names to the reviewed vector apertures, not nearest scan detections.
window_objects = {
 'Budapest':'Object 2123', 'Győr':'Object 2045', 'Pécs':'Object 2106',
 'Szeged':'Object 2158', 'Debrecen':'Object 2023'
}
windows={city:by_object[object_name] for city,object_name in window_objects.items()}
for window in windows.values():chosen[window['name']]=window
mask=Image.new('L',source.size);md=ImageDraw.Draw(mask)
for c in chosen.values():md.ellipse(c['box'],fill=255)
slot=[(x*sx,y*sy) for x,y in json.loads((A/'globe_slot.json').read_text())]
gx,gy=(min(p[0] for p in slot)+max(p[0] for p in slot))/2,(min(p[1] for p in slot)+max(p[1] for p in slot))/2
# Replace the hand-traced, irregular outline with a precise rounded rectangle.
# Supersampling keeps its two parallel edges smooth beneath the magnifier.
slot_shape=Image.new('L',(218*4,34*4))
ImageDraw.Draw(slot_shape).rounded_rectangle((0,0,slot_shape.width-1,slot_shape.height-1),radius=8*4,fill=255)
slot_shape=slot_shape.rotate(72,Image.Resampling.BICUBIC,expand=True)
slot_shape=slot_shape.resize((round(slot_shape.width/4),round(slot_shape.height/4)),Image.Resampling.LANCZOS)
slot_mask=Image.new('L',source.size)
slot_mask.paste(slot_shape,(round(gx-slot_shape.width/2),round(gy-slot_shape.height/2)))
mask=ImageChops.lighter(mask,slot_mask)
front=source.copy();front.putalpha(ImageChops.invert(mask))
reg=registration['registration'];PITCH=reg['column_pitch'];DX=math.ceil(8*PITCH)
# The uncut PDF panel is ONE moving piece of paper. Do not mask it before
# translation: every following name and every following value must travel
# through the fixed openings, including between the registered positions.
panel=Image.open(A/'insert-panel.webp').convert('RGBA')
ImageDraw.Draw(panel).rectangle((0,0,1040,600),fill='white')
paper=panel.transform((CW+DX,CH),Image.Transform.AFFINE,
 (2/reg['scale_x'],0,-2*reg['offset_x_origin0']/reg['scale_x'],
  0,2/reg['scale_y'],-2*reg['offset_y']/reg['scale_y']),
 Image.Resampling.BICUBIC,fillcolor='white')
# Keep the nine original origin names readable inside the diagonal opening.
# Long names are fitted to the same physical slot, rather than cut off.
for column,name in enumerate(origins):
 label=Image.new('RGBA',(430,65));ld=ImageDraw.Draw(label)
 ld.text((215,32),name,font=font(28,True),fill='#272532',anchor='mm')
 label=label.crop(label.getbbox())
 if label.width>180:label=label.resize((180,round(label.height*180/label.width)),Image.Resampling.LANCZOS)
 label=label.rotate(72,Image.Resampling.BICUBIC,expand=True)
 paper.alpha_composite(label,(round(gx+column*PITCH-label.width/2),round(gy-label.height/2)))
FW=1140; S=FW/CW; FH=round(CH*S); PX,PY=34,151
def sheet_column(t):
 if t<.8:return 8.
 if t<7.2:
  step=min(7,int((t-.8)/.8));fraction=(t-.8)-step*.8
  return 8-step-ease(fraction/.55)
 if t<7.7:return 0.
 if t<9.7:return 5*ease((t-7.7)/2)
 if t<28.7:return 5.
 if t<32.3:
  step=min(2,int((t-28.7)/1.2));fraction=(t-28.7)-step*1.2
  return 5+step+ease(fraction/.8)
 return 8.
def sidebar_values(t):
 column=sheet_column(t)
 # An intermediate position shows parts of two columns. Only a registered
 # origin can claim a complete set of distances in the external readout.
 if abs(column-round(column))>=.0001:return None
 return origin_distances[round(column)]
@lru_cache(4)
def native_map(column):
 im=Image.new('RGBA',(CW+DX+16,CH),CREAM)
 x=round(-column*PITCH);im.alpha_composite(paper,(x,0))
 d=ImageDraw.Draw(im)
 d.rounded_rectangle((x+paper.width-4,round(CH*.43),x+paper.width+15,round(CH*.57)),radius=6,fill=PINK)
 im.alpha_composite(front,(0,0))
 return im
@lru_cache(4)
def scaled_map(v):
 scene=native_map(v)
 return scene.resize((round(scene.width*S),FH),Image.Resampling.LANCZOS)
base=Image.new('RGBA',(W,H),CREAM);d=ImageDraw.Draw(base);d.rectangle((0,0,W,6),fill=PINK)
d.text((35,26),'RetroTérkép',font=font(32,True),fill=INK)
d.text((375,26),'VÁLASSZ VÁROST. OLVASD LE A TÁVOLSÁGOT.',font=font(27,True),fill=INK)
d.text((375,76),'A városnevek és kilométeradataik egyetlen 4-oldalas betétlapon csúsznak.',font=font(23),fill=MUTED)
d.text((35,1152),'Az eredeti betétlap nyomtatott adatai · Minden kilométerablakban látható érték.',font=font(19),fill=MUTED)
shadow=Image.new('RGBA',(W,H));sd=ImageDraw.Draw(shadow);sd.rounded_rectangle((PX+4,PY+8,PX+FW+11,PY+FH+11),radius=4,fill=(41,37,92,65));base=Image.alpha_composite(base,shadow.filter(ImageFilter.GaussianBlur(9)))
# Focus includes the actual city label and its neighbouring aperture.
points={'Kecskemét':(gx,gy)}
shifts={'Budapest':(-48,-8),'Győr':(17,5),'Pécs':(18,-3),'Szeged':(-20,-3),'Debrecen':(23,4)}
for name,c in windows.items():
 x,y=center(c['box']);dx,dy=shifts[name];points[name]=(x+dx/S,y+dy/S)
# Each stop lasts long enough to read; travel is eased, never an abrupt jump.
stops=[('Kecskemét',9.7),('Budapest',12.9),('Győr',15.9),('Pécs',18.9),('Szeged',21.9),('Debrecen',24.9)]
def lens_state(t):
 if t<.2 or t>28.4:return None
 if t<9.7:return ('Kecskemét',points['Kecskemét'],ease((t-.2)/.5))
 previous=stops[0][0]
 for name,start in stops[1:]:
  if t<start:return (previous,points[previous],1)
  if t<start+.85:
   q=ease((t-start)/.85);a=points[previous];b=points[name]
   # A destination is selected only after the lens has actually reached it.
   # During travel there is deliberately no city/distance readout.
   return (None,(a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q),1)
  previous=name
 return (previous,points[previous],1-ease((t-27.6)/.8))

def magnifier(im,scene,point,opacity):
 cx,cy=PX+point[0]*S,PY+point[1]*S
 r=146;zoom=2.25;radius_native=r/(S*zoom)
 crop=scene.crop((round(point[0]-radius_native),round(point[1]-radius_native),round(point[0]+radius_native),round(point[1]+radius_native))).resize((r*2,r*2),Image.Resampling.LANCZOS)
 circle=Image.new('L',(r*2,r*2));ImageDraw.Draw(circle).ellipse((0,0,r*2-1,r*2-1),fill=255);crop.putalpha(circle)
 layer=Image.new('RGBA',(W,H));ld=ImageDraw.Draw(layer)
 # Upper-facing handle at low stops keeps it away from the caption.
 angle=.80 if cy<610 else -.80;ux,uy=math.cos(angle),math.sin(angle)
 a=(cx+ux*(r-3),cy+uy*(r-3));b=(cx+ux*(r+110),cy+uy*(r+110))
 sh=Image.new('RGBA',(W,H));shd=ImageDraw.Draw(sh)
 shd.line((a[0]+9,a[1]+14,b[0]+9,b[1]+14),fill=(20,18,35,95),width=44)
 shd.ellipse((cx-r+8,cy-r+12,cx+r+8,cy+r+12),fill=(20,18,35,85))
 layer=Image.alpha_composite(layer,sh.filter(ImageFilter.GaussianBlur(11)));ld=ImageDraw.Draw(layer)
 ld.line((*a,*b),fill='#1b1926',width=39);ld.ellipse((b[0]-19,b[1]-19,b[0]+19,b[1]+19),fill='#1b1926')
 ld.line((a[0]-4,a[1]-4,b[0]-4,b[1]-4),fill='#565260',width=8)
 for offset,color in [(9,'#282532'),(6,'#c7c4cd'),(2,'#514d5b')]:
  ld.ellipse((cx-r-offset,cy-r-offset,cx+r+offset,cy+r+offset),fill=color)
 layer.alpha_composite(crop,(round(cx-r),round(cy-r)));ld=ImageDraw.Draw(layer)
 ld.arc((cx-r-5,cy-r-5,cx+r+5,cy+r+5),195,285,fill='#ffffff',width=4)
 ld.arc((cx-r+11,cy-r+11,cx+r-11,cy+r-11),205,253,fill=(255,255,255,130),width=3)
 if opacity<1:layer.putalpha(layer.getchannel('A').point(lambda a:round(a*opacity)))
 return Image.alpha_composite(im,layer)
def frame(t):
 column=round(sheet_column(t),5);reading=9.7<=t<28.7
 values=sidebar_values(t)
 scene=native_map(column);im=base.copy()
 im.alpha_composite(scaled_map(column),(PX,PY))
 d=ImageDraw.Draw(im);d.rectangle((PX-1,PY-1,PX+FW+1,PY+FH+1),outline=INK,width=2)
 lens=lens_state(t);name=lens[0] if lens else None
 d.text((1320,169),'KIINDULÓ VÁROS',font=font(16,True),fill=MUTED)
 origin=origins[round(column)] if abs(column-round(column))<.0001 else 'Városok váltása…'
 size=27
 while font(size,True).getlength(origin)>246:size-=1
 d.text((1320,203),origin,font=font(size,True),fill=PINK)
 d.line((1320,266,1566,266),fill='#d8cfdf',width=2)
 if name and name!='Kecskemét' and reading:
  d.text((1320,301),'A NAGYÍTÓ ALATT',font=font(15,True),fill=MUTED)
  d.text((1320,343),name,font=font(27,True),fill=INK)
  d.text((1320,393),selected[name][1]+' km',font=font(38,True),fill=PINK)
 elif lens and name is None:
  d.text((1320,301),'NAGYÍTÓ MOZGÁSBAN',font=font(15,True),fill=MUTED)
  d.text((1320,347),'A következő\nvárosra közelítünk.',font=font(20),fill=INK,spacing=7)
 else:
  d.text((1320,307),'A földgömb\nnyílásában\nválasztható ki\na kiinduló város.',font=font(20),fill=INK,spacing=7)
 for j,(city,(_,value)) in enumerate(selected.items()):
  yy=544+j*78;active=city==name and reading
  d.rounded_rectangle((1312,yy-9,1566,yy+54),radius=9,fill=YELLOW if active else '#f0eaf5')
  d.text((1326,yy),city,font=font(20,active),fill=INK)
  if values:d.text((1549,yy+29),str(values[city])+' km',font=font(17,active),fill=PINK if active else MUTED,anchor='rm')
 if lens and lens[2]>0:im=magnifier(im,scene,lens[1],lens[2])
 d=ImageDraw.Draw(im)
 if t<7.7:phase='CSÚSZTATÁS KÖZBEN A VÁROSNEVEK ÉS A SZÁMOK EGYÜTT MOZOGNAK'
 elif t<9.7:phase='VÁLASSZUK KI KECSKEMÉTET A BETÉTLAP CSÚSZTATÁSÁVAL'
 elif t<12.9:phase='A FÖLDGÖMB NYÍLÁSÁBAN: KECSKEMÉT'
 elif t<28.7:phase='A VÁROS MELLETTI NYÍLÁSBAN OLVASHATÓ A KILOMÉTER'
 else:phase='A BETÉTLAP VISSZACSÚSZIK · ÚJ VÁROS VÁLASZTHATÓ'
 d.rounded_rectangle((34,1040,1566,1110),radius=11,fill=INK)
 d.text((800,1075),phase,font=font(23,True),fill=CREAM,anchor='mm')
 return im.convert('RGB')
def main():
 for t in [0,.5,1.4,2.2,3,3.8,4.6,5.4,6.2,7,8.5,10.7,14.2,17.2,20.2,23.2,26.2,30.5]:frame(t).save(REVIEW/f'frame-v8-{t}.jpg',quality=93)
 frame(14.2).save(OUT/'terkep-04-logo-v8.webp',quality=93,method=6)
 if '--stills' in sys.argv:return
 command=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-vcodec','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(OUT/'terkep-04-logo-v8.mp4')]
 process=subprocess.Popen(command,stdin=subprocess.PIPE)
 stationary_frames={}
 for i in range(DURATION*FPS):
  t=i/FPS;state=lens_state(t)
  key=state[0] if state and state[0] and state[2]==1 and 9.7<=t<=27.6 else None
  if key and key not in stationary_frames:stationary_frames[key]=frame(t).tobytes()
  process.stdin.write(stationary_frames[key] if key else frame(t).tobytes())
  if i%125==0:print(f'{i}/{DURATION*FPS}',flush=True)
 process.stdin.close()
 if process.wait()!=0:raise RuntimeError('ffmpeg failed')
 print('Done:',OUT/'terkep-04-logo-v8.mp4',flush=True)

if __name__ == "__main__":main()
