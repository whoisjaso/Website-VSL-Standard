import re,json,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from edl import *
FD='/var/tmp/gym-v3/work/font/OlaceoStack-'
WORDS=json.load(open('words.json'))
def parse(b):
    """-> captions [(words,[on],end)], peaks [(setup,[on],lines,[on],end)] in beat seconds"""
    w=WORDS[b['n']];i=0;C=[];K=[];buf=[]
    def flush():
        nonlocal buf
        if buf:C.append(buf);buf=[]
    for part in re.split(r'(\{[^}]*\}|\|)',b['txt']):
        if part=='|':flush();continue
        if part.startswith('{'):
            flush();a,p=part[1:-1].split('/');sw=[]
            for x in a.split():sw.append(w[i]);i+=1
            L=[]
            for ln in p.strip().split('\n'):
                n=len(ln.split());L.append((ln.strip(),w[i][1],w[i+n-1][2]));i+=n
            K.append((sw,L));continue
        if part.strip().startswith('~'):i+=len(part.replace('~','').split());continue
        for x in part.split():buf.append(w[i]);i+=1
    flush();return C,K
class Text:
    def __init__(s,S):
        s.S=S;s.W=1920*S;s.H=1080*S
        s.cf=ImageFont.truetype(FD+'Bold.ttf',52*S);s.sf=ImageFont.truetype(FD+'Regular.ttf',50*S)
        s.items=[];s.patch=[];s.logo=None
        for b in B:
            if b['n']=='reveal':s.mark((b['t']+LOGO[0])/FPS,(b['t']+LOGO[1])/FPS)
        sides=iter([])
        for b in B:
            t0=b['t']/FPS;C,K=parse(b);end=(b['t']+b['len'])/FPS;sd=b.get('side','L')
            ks=[(k[0][0][1] if k[0] else k[1][0][1])+t0 for k in K]
            for j,c in enumerate(C):
                e=c[-1][2]+t0+.45;nx=[C[j+1][0][1]+t0] if j+1<len(C) else [];nx+=[q for q in ks if q>c[0][1]+t0]
                e=min([e,end]+[n-1/FPS for n in nx]);s.cap(c,t0,e)
            for j,k in enumerate(K):
                e=end
                aft=[c[0][1]+t0 for c in C if c[0][1]>k[1][-1][1]]
                e=min([k[1][-1][2]+t0+(.75 if not b.get('hold') else .95),end]+[a-1/FPS for a in aft]) if b['n']!='moneyup' else end
                s.peak(k,t0,e,sd[min(j,len(sd)-1)],b.get('lim',760))
    def mark(s,on,e):          # the gym's own RF mark, brushed on, with its name in the olaceo type
        S=s.S;z=250*S;x,y=150*S,700*S
        im=Image.open('font/rossfit-rf.png').convert('RGBA');bb=im.getchannel('A').getbbox();im=im.crop(bb);h=int(z*im.height/im.width)
        m=np.asarray(im.resize((z,h),Image.LANCZOS),np.float32);m=m[...,3]/255*m[...,:3].mean(-1)/255;p=30*S;m=np.pad(m,p);a=np.maximum(cv2.GaussianBlur(m,(0,0),10*S)*.5,cv2.GaussianBlur(m,(0,0),2.5*S)*.4)
        gy,gx=np.mgrid[0:m.shape[0],0:m.shape[1]].astype(np.float32);u=(gx-p)/z*2-1;v=(gy-p)/h*2-1;rr=np.hypot(u,v);an=((np.degrees(np.arctan2(v,u))+200)%360)/360
        o=np.where(rr>.80,an*.62,.30+(u+.85)/1.7*.62).astype(np.float32)          # ring first, letters through it
        s.logo=dict(m=m,a=a,o=o,x=x-p,y=y-p,on=on,e=e)
        f1=ImageFont.truetype(FD+'Bold.ttf',118*S);f2=ImageFont.truetype(FD+'Regular.ttf',37*S);tx=x+z+48*S
        for t_,f,yy,d in(('RossFit',f1,y+h//2+20*S,.55),('Friendswood, Texas',f2,y+h//2+82*S,.80)):
            m2,a2,px,py=s.art(t_,f);s.items.append(dict(k='s',m=m2,a=a2,x=tx-px-(6*S if f is f1 else 0),y=yy-py,on=on+d,e=e,w=''))
        cx,cy,rx,ry=640*S,y+h/2,760*S,300*S;gy,gx=np.mgrid[0:s.H//4,0:s.W//4].astype(np.float32)*4;D=np.exp(-(np.abs((gx-cx)/rx)**3+np.abs((gy-cy)/ry)**3))
        s.patch.append(dict(D=cv2.resize(D,(s.W,s.H)),on=on,e=e))
    def art(s,txt,f,blur=9,op=.62):
        S=s.S;pad=40*S;asc=int(f.size*1.05);w=int(f.getlength(txt))+2*pad;h=int(f.size*1.35)+2*pad
        L=Image.new('L',(w,h),0);ImageDraw.Draw(L).text((pad,pad+asc),txt,font=f,fill=255,anchor='ls',features=['-liga']);m=np.asarray(L,np.float32)/255
        a=cv2.GaussianBlur(m,(0,0),blur*S)*op;a=np.maximum(a,cv2.GaussianBlur(m,(0,0),2.5*S)*.5);return m,np.roll(a,2*S,0),pad,pad+asc
    def cap(s,c,t0,e):
        tx=' '.join(w[0] for w in c);x=s.W/2-s.cf.getlength(tx)/2
        for w,on,_,_ in c:
            m,a,px,py=s.art(w,s.cf);s.items.append(dict(k='c',m=m,a=a,x=x-px,y=948*s.S-py,on=on+t0,e=e,w=w));x+=s.cf.getlength(w+' ')
    def peak(s,k,t0,e,side,lim):
        S=s.S;setup,L=k;big=lim*S;lim=big/.94 if len(L)==1 else big/(.82 if lim>700 else 1)*(1);sz=300*S;mk=lambda z:ImageFont.truetype(FD+'Bold.ttf',int(z))
        while max(mk(sz).getlength(l[0]) for l in L)>lim*(.94 if len(L)==1 else .82) or sz*len(L)*.92>430*S:sz-=4*S
        f=mk(sz);lh=int(sz*.94);H=66*S+len(L)*lh;y=max(150*S,500*S-H//2);X=150*S
        ex=lambda w:X if side=='L' else s.W-X-w
        ln=[[]];wmax=max(big,430*S)
        for w in setup:
            if ln[-1] and s.sf.getlength(' '.join(q[0] for q in ln[-1]+[w]))>wmax:ln.append([])
            ln[-1].append(w)
        if len(ln)==2:       # balance the two lines
            al=ln[0]+ln[1];h=min(range(1,len(al)),key=lambda h:abs(s.sf.getlength(' '.join(q[0] for q in al[:h]))-s.sf.getlength(' '.join(q[0] for q in al[h:]))));ln=[al[:h],al[h:]]
        y-=30*S*(len(ln)-1);bx=[X,y+14*S];sw=max(s.sf.getlength(' '.join(q[0] for q in l)) for l in ln)
        for l in ln:
            x=ex(s.sf.getlength(' '.join(q[0] for q in l)));y+=62*S
            for w,on,_,_ in l:
                m,a,px,py=s.art(w,s.sf);s.items.append(dict(k='s',m=m,a=a,x=x-px,y=y-py,on=on+t0,e=e,w=w));x+=s.sf.getlength(w+' ')
        y+=int(sz*.02)+20*S
        for j,(tx,on,_) in enumerate(L):
            y+=lh if j else int(sz*.80);wd=f.getlength(tx);m,a,px,py=s.art(tx,f,16,.5);s.items.append(dict(k='b',m=m,a=a,x=ex(wd)-px-(sz*.04 if side=='L' else 0),y=y-py,on=on+t0,e=e,w=tx))
        wm=max(max(f.getlength(l[0]) for l in L),sw)
        cx=(ex(wm)+wm/2);cy=(bx[1]+y)/2;rx=wm/2+190*S;ry=(y-bx[1])/2+150*S
        gy,gx=np.mgrid[0:s.H//4,0:s.W//4].astype(np.float32)*4;D=np.exp(-(np.abs((gx-cx)/rx)**3+np.abs((gy-cy)/ry)**3))
        s.patch.append(dict(D=cv2.resize(D,(s.W,s.H)),on=(setup[0][1] if setup else L[0][1])+t0,e=e))
    def layers(s,T):
        """yield (alpha_text, alpha_shadow, x, y)"""
        for p in s.patch:
            if p['on']-.1<=T<p['e']:yield None,p['D'],0,0,.55*min(1,(T-p['on']+.1)/.25)*min(1,(p['e']-T)/.2)
        q=s.logo
        if q and q['on']<=T<q['e']:
            u=(T-q['on'])/.95;u=min(1,u);u=1-(1-u)**2;w=np.clip((u*1.08-q['o'])/.06,0,1);yield q['m']*w,q['a']*w,q['x'],q['y'],min(1,(q['e']-T)/.3)
        for i in s.items:
            on=i['on']-1/FPS
            if not(on<=T<i['e']):continue
            S=s.S;u=min(1,(T-on+1/FPS)/(.10 if i['k']!='b' else .17));q=1-(1-u)**3
            if i['k']=='c':yield i['m'],i['a'],i['x'],i['y']+7*S*(1-q),q
            else:
                fo=min(1,(i['e']-T)/.2) if i['e']-T<.2 else 1
                if i['k']=='s':yield i['m'],i['a'],i['x'],i['y']+10*S*(1-q),q*fo
                else:
                    z=1.07-.07*q
                    if z>1.0005:
                        h,w=i['m'].shape;M=np.float32([[z,0,w/2*(1-z)],[0,z,h/2*(1-z)]]);m=cv2.warpAffine(i['m'],M,(w,h),flags=cv2.INTER_CUBIC);a=cv2.warpAffine(i['a'],M,(w,h))
                    else:m,a=i['m'],i['a']
                    yield np.clip(m,0,1),a,i['x'],i['y'],q*fo
def shift(m,fx,fy):
    if abs(fx)<.02 and abs(fy)<.02:return m
    return cv2.warpAffine(m,np.float32([[1,0,fx],[0,1,fy]]),(m.shape[1],m.shape[0]))
def comp(Y,U,Vv,tx,T):
    H,W=Y.shape
    for m,a,x,y,al in tx.layers(T):
        ix,iy=int(np.floor(x)),int(np.floor(y));a=shift(a,x-ix,y-iy);m=None if m is None else shift(m,x-ix,y-iy)
        h,w=a.shape;x0,y0=max(0,ix)//2*2,max(0,iy)//2*2;x1,y1=min(W,ix+w)//2*2,min(H,iy+h)//2*2
        s_=lambda q:q[y0-iy:y1-iy,x0-ix:x1-ix] if (y0>=iy and x0>=ix) else None
        if y0<iy or x0<ix:y0+=2*(y0<iy);x0+=2*(x0<ix)
        A=a[y0-iy:y1-iy,x0-ix:x1-ix]*al;r=Y[y0:y1,x0:x1];r[:]=64+(r-64)*(1-A)
        ds=lambda q:cv2.resize(q,((x1-x0)//2,(y1-y0)//2),interpolation=cv2.INTER_AREA)
        k=ds(1-A)
        if m is not None:
            Mm=m[y0-iy:y1-iy,x0-ix:x1-ix]*al;r[:]=r*(1-Mm)+940*Mm;k=k*ds(1-Mm)
        for C in(U,Vv):
            c=C[y0//2:y1//2,x0//2:x1//2];c[:]=512+(c-512)*k
