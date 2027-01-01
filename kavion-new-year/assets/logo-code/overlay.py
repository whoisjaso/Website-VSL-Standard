
import os,sys,json,subprocess
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
cv2.setNumThreads(2)
FPS=60000/1001
V6='/var/tmp/kev-ny/v6';V7='/var/tmp/kev-ny/v7'
GYM='/var/tmp/gym-v3/work'
sys.path.insert(0,GYM)
os.chdir(GYM)
import text as gt

ON=3.40
DUR=186/FPS
END=ON+DUR

class Overlay:
 def __init__(self,fmt):
  self.fmt=fmt
  if fmt=='L':
   self.W,self.H=3840,2160
   S=2;dx=0;dy=-390  # raise above V6's centered two-line captions; artwork and animation unchanged
  else:
   self.W,self.H=1080,1920
   S=1;dx=0;dy=0
  tx=gt.Text.__new__(gt.Text)
  tx.S=S;tx.W=1920*S;tx.H=1080*S
  tx.items=[];tx.patch=[];tx.logo=None
  tx.mark(ON,END)
  if fmt=='V':
   # Center the same horizontal lockup above the existing vertical captions.
   f1=ImageFont.truetype(gt.FD+'Bold.ttf',118*S)
   f2=ImageFont.truetype(gt.FD+'Regular.ttf',37*S)
   right=max(tx_ for tx_ in [150+250+48-6+f1.getlength('RossFit'),150+250+48+f2.getlength('Friendswood, Texas')])
   left=150
   width=right-left
   dx=(1080-width)/2-left
   # Original logo center is around 825/1080. Put vertical lockup at y=1080,
   # safely below top UI and above V6 captions centered at 1420.
   l=tx.logo
   cy=l['y']+l['m'].shape[0]/2
   dy=1080-cy
   print('vertical lockup width',width,'dx,dy',dx,dy,flush=True)
  self.tx=tx;self.dx=dx;self.dy=dy
  self.caps=json.load(open(V6+'/captions_v6.json'))
  if fmt=='V':self.CY,self.BASE,self.PEAK,self.MAXW=1420,88,124,920
  else:self.CY,self.BASE,self.PEAK,self.MAXW=1790,104,146,2600
  self.cache={}

 def cap(self,i):
  if i in self.cache:return self.cache[i]
  c=self.caps[i];W,H=self.W,self.H
  lines=c['text'].split('|');size=self.PEAK if c['peak'] else self.BASE
  fp='/var/tmp/kev-promo/build/fonts/OlaceoStack-Bold.ttf'
  f=ImageFont.truetype(fp,size)
  d0=ImageDraw.Draw(Image.new('L',(1,1)))
  w=max(d0.textbbox((0,0),ln,font=f)[2]-d0.textbbox((0,0),ln,font=f)[0] for ln in lines)
  if w>self.MAXW:size=int(size*self.MAXW/w)
  f=ImageFont.truetype(fp,size)
  img=Image.new('RGBA',(W,H),(0,0,0,0))
  lh=int(size*1.08);total=lh*len(lines);top=self.CY-total/2
  sh=Image.new('RGBA',(W,H),(0,0,0,0));ds=ImageDraw.Draw(sh)
  placed=[];d=ImageDraw.Draw(img)
  for j,ln in enumerate(lines):
   bb=d.textbbox((0,0),ln,font=f);w=bb[2]-bb[0];h=bb[3]-bb[1]
   x=W/2-w/2-bb[0];y=top+j*lh+(lh-h)/2-bb[1]
   placed.append((x,y,ln))
  for x,y,ln in placed:ds.text((x,y+5*H/1920),ln,font=f,fill=(0,0,0,190))
  sh=sh.filter(ImageFilter.GaussianBlur(12*H/1920))
  img=Image.alpha_composite(img,sh);dd=ImageDraw.Draw(img)
  for x,y,ln in placed:dd.text((x,y),ln,font=f,fill=(255,255,255,255))
  box=img.getbbox()
  self.cache[i]=(img.crop(box),box[:2])
  return self.cache[i]

 def render(self,rgb,t):
  frame=np.asarray(rgb,dtype=np.uint8).copy()
  if ON-.1<=t<END:
   for m,a,x,y,al in self.tx.layers(t):
    x+=self.dx;y+=self.dy
    ix,iy=int(np.floor(x)),int(np.floor(y))
    a=gt.shift(a,x-ix,y-iy)
    if m is not None:m=gt.shift(m,x-ix,y-iy)
    h,w=a.shape
    x0,y0=max(0,ix),max(0,iy);x1,y1=min(self.W,ix+w),min(self.H,iy+h)
    if x1<=x0 or y1<=y0:continue
    A=a[y0-iy:y1-iy,x0-ix:x1-ix,None]*al
    out=frame[y0:y1,x0:x1].astype(np.float32)*(1-A)
    if m is not None:
     M=np.clip(m[y0-iy:y1-iy,x0-ix:x1-ix,None],0,1)*al
     out=out*(1-M)+255*M
    frame[y0:y1,x0:x1]=np.clip(out+.5,0,255).astype(np.uint8)
  im=Image.fromarray(frame)
  for i,c in enumerate(self.caps):
   if c['on']<=t<c['off']:
    patch,pos=self.cap(i)
    im.paste(patch,pos,patch)
  return np.asarray(im)

def grab(path,t,W,H):
 b=subprocess.check_output(['ffmpeg','-v','error','-ss',f'{t:.6f}','-i',path,'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'])
 return np.frombuffer(b,np.uint8).reshape(H,W,3)

if __name__=='__main__':
 for fmt in ['L','V']:
  o=Overlay(fmt)
  ts=[3.48,3.75,4.05,4.9,6.35]
  ims=[]
  for t in ts:
   n=round(t*FPS)
   rgb=grab(f'{V6}/asm/picture_{fmt}.mp4',(n+.1)/FPS,o.W,o.H)
   out=Image.fromarray(o.render(rgb,n/FPS))
   size=(640,360) if fmt=='L' else (360,640)
   out=out.resize(size,Image.Resampling.LANCZOS)
   ImageDraw.Draw(out).text((10,10),f'{n/FPS:.2f}',fill='yellow')
   ims.append(out)
  sheet=Image.new('RGB',(ims[0].width*len(ims),ims[0].height)) if fmt=='V' else Image.new('RGB',(1920,720))
  for i,im in enumerate(ims):
   if fmt=='V':sheet.paste(im,(i*im.width,0))
   else:sheet.paste(im,((i%3)*640,(i//3)*360))
  sheet.save(f'{V7}/preview_{fmt}.jpg',quality=92)
