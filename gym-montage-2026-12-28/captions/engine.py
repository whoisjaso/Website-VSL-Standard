"""Olaceo cinema engine: word-timed jump cuts, one-line captions, peak phrases, out-of-body double and rendered inserts.
engine.py PROJECT.json plan | stills T [T..] | render [-j4] | list
Every scene is cached by a hash of its spec, so a merged film reuses scenes from its source videos."""
import cv2,numpy as np,json,sys,subprocess,math,os,hashlib,re
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1);FPS=60;HERE=os.path.dirname(os.path.abspath(__file__));VER=3
VT=bool(os.environ.get("VERT"))   # 9:16 for Reels: cut from the full height of the 4K original (2400x2160 slice from x=800)
SW,SH_=(2400,2160) if VT else (2880,1620);OW,OH=(1080,1920) if VT else (1920,1080);BW=1600 if VT else 1200;CX,CY=OW//2,OH//2;CAPY=1330 if VT else 858
ease=lambda x:(lambda x:x*x*x*(x*(6*x-15)+10))(min(1,max(0,x)))
eo=lambda x:1-(1-min(1,max(0,x)))**3
W=lambda t0,t1,T:min(1,max(0,(T-t0)/(t1-t0)))
FONT="/usr/share/fonts/opentype/inter/InterDisplay-%s.otf";SER=os.environ.get("SERIF","/mnt/skills/examples/canvas-design/canvas-fonts/InstrumentSerif-Regular.ttf")
F=lambda n,s:ImageFont.truetype(n if "/" in n else FONT%n,s)
KEEP={k.lower():k for k in "I I'm I've I'll Bible God Jesus Austin YouTube AI Zach Instagram Pharisees AutoZone Ben Arbotante Ola".split()}|{"blase":"blasé"}
WEAK=set("a an the to of in on my your his her and or but for that i i'm you're is as at with so if when who what how be we you he they it was are not".split())
CLAUSE=set("because but and so if when why what who how or then it's i'm i you're where whose which".split());PAIR={("i","am"),("am","i"),("the","fuck"),("nine","to"),("to","five"),("job","interview"),("soccer","player"),("basketball","player"),("video","game"),("third","person"),("y'all","know")}
# ---------------------------------------------------------------- timeline
def load(p):
    P=json.load(open(p));P["_dir"]=os.path.dirname(os.path.abspath(p));M=P["media"];P["w"]={}
    for c in {s[0] for s in P["seq"]}:
        w=json.load(open(M["words"]%c))
        for k in w:
            q=re.sub(r"[^\w'%-]","",k["w"].strip()).strip("-").lower();k["punct"]=bool(re.search(r"[.,?!]",k["w"]));k["t"]=KEEP.get(q,q)
        for i in range(1,len(w)):   # every "I am" statement is written I Am; questions ("am I") stay lower case
            if w[i]["t"]=="am" and w[i-1]["t"]=="I" and (i<2 or w[i-2]["t"]!="am"):w[i]["t"]="Am"
        for i,t in P.get("fix",{}).get(c,{}).items():w[int(i)]["t"]=t
        for i,t in P.get("times",{}).get(c,{}).items():w[int(i)].update(s=t[0],e=t[1])   # a word the aligner put in the wrong place
        P["w"][c]=w
    return P
def energy(P,c):
    import soundfile as sf
    x,sr=sf.read(P["media"]["vox"]%c,dtype="float32");n=sr//100;x=x[:len(x)//n*n].reshape(-1,n);e=np.sqrt((x**2).mean(1)+1e-12);return np.convolve(e,np.ones(3)/3,"same")
def build(P):
    G,ke,E=P.get("max_gap",.55),P.get("keep_gap",.30),{};S=[];T=0
    for ent in P["seq"]:
        c,i0,i1=ent[:3];w=P["w"][c];E.setdefault(c,energy(P,c));e=E[c];th=max(.004,np.percentile(e,95)*.055);runs=[];a=i0
        for k in range(i0+1,i1+1):
            held=any(h[0]==c and h[1]<k<=h[2] for h in P.get("hold",[]))   # one unbroken take, real pauses kept
            if w[k]["s"]-w[k-1]["e"]>G and not held:runs.append((a,k-1));a=k
        runs.append((a,i1))
        k=0
        while k<len(runs)-1:   # a scene under a second keeps its natural pause instead of becoming a flash cut
            (a,b),(a2,b2)=runs[k],runs[k+1];short=min(w[b]["e"]-w[a]["s"],w[b2]["e"]-w[a2]["s"])<.95
            if short and w[a2]["s"]-w[b]["e"]<P.get("bridge",1.0):runs[k:k+2]=[(a,b2)]
            else:k+=1
        for a,b in runs:
            lo=w[a-1]["e"]+.02 if a else 0;hi=w[b+1]["s"]-.03 if b+1<len(w) else len(e)/100
            s=w[a]["s"];k=int(s*100)
            while k>0 and k/100>max(lo,s-.6) and e[k]>th:k-=1
            if e[k]>th:k0=int(max(lo,s-.6)*100);k=k0+int(np.argmin(e[k0:int(s*100)+1]))   # never quiet: take the quietest point
            j=k
            while j>0 and j/100>max(lo,k/100-ke*.25) and e[j-1]<=th:j-=1      # the lead-in stays inside the silence
            s=max(lo,min(s-.04,j/100));z=w[b]["e"];k=int(z*100)
            while k<len(e)-1 and k/100<min(hi,z+.6) and e[k]>th:k+=1
            if e[min(k,len(e)-1)]>th:k0=int(z*100);k=k0+int(np.argmin(e[k0:max(k0+1,int(min(hi,z+.6)*100))]))
            j=k
            while j<len(e)-2 and j/100<min(hi,k/100+ke*.55) and e[j+1]<=th:j+=1
            z=min(hi,max(z+.10,j/100));
            for p in P.get("peaks",[]):   # a scene that ends on a peak keeps enough of the real pause to read it
                if p["c"]==c and p["big"][1]==b:z=max(z,min(hi,w[p["big"][0]+p.get("line_at",[0])[-1]]["s"]+.95))
            q=lambda t0,t1:(int(t0*100)+int(np.argmin(e[int(t0*100):max(int(t0*100)+1,int(t1*100)+1)])))/100+.005
            if a and w[a]["s"]-w[a-1]["e"]<.2 and s-lo<.12:s=q(w[a-1]["e"]-.02,w[a]["s"]+.02)      # tight neighbours: join on the quietest instant
            if b+1<len(w) and w[b+1]["s"]-w[b]["e"]<.2 and hi-z<.12:z=q(w[b]["e"]-.02,w[b+1]["s"]+.02)
            for h in P.get("edges",[]):   # joins placed by hand: [clip, word index, "in"|"out", seconds]
                if h[0]==c and h[1]==a and h[2]=="in":s=h[3]
                if h[0]==c and h[1]==b and h[2]=="out":z=h[3]
            n=round((z-s)*FPS);S.append(dict(c=c,a=round(s,4),n=n,T=T,i0=a,i1=b));T+=n/FPS
    T=0
    for k,s in enumerate(S):
        if k+1<len(S) and S[k+1]["c"]==s["c"] and s["a"]<S[k+1]["a"]<s["a"]+s["n"]/FPS:s["n"]=int((S[k+1]["a"]-s["a"])*FPS)   # neighbours never repeat a sliver of sound
        s["T"]=T;T+=s["n"]/FPS
    P["S"]=S;P["DUR"]=T;return P
def wt(P,c,i,which="s"):
    for s in P["S"]:
        if s["c"]==c and s["i0"]<=i<=s["i1"]:return s["T"]+P["w"][c][i][which]-s["a"]
    raise KeyError((c,i))
def has(P,c,i):return any(s["c"]==c and s["i0"]<=i<=s["i1"] for s in P["S"])
def groups(ws):
    n=len(ws);best=[(0,None)]+[(1e9,None)]*n
    for j in range(1,n+1):
        for k in (1,2,3):
            if j-k<0:continue
            g=ws[j-k:j];tx=" ".join(q["t"] for q in g);c={1:1.3,2:.5,3:.2}[k]+(3 if len(tx)>21 else 0)
            for x,y in zip(g,g[1:]):c+=(4 if y["o"]-x["oe"]>.28 else 0)+(3 if x["punct"] else 0)
            if j<n and g[-1]["t"].lower() in WEAK and not g[-1]["punct"]:c+=.9
            if j<n and (g[-1]["t"].lower(),ws[j]["t"].lower()) in PAIR:c+=6
            c+=sum(.8 for q in g[1:] if q["t"].lower() in CLAUSE)+sum(1.2 for x,y in zip(g,g[1:]) if (x["t"],y["t"])!=("am","I") and y["t"]=="am")*0
            c+=sum(1.2 for i_ in range(1,len(g)-1) if g[i_]["t"]=="am" and g[i_+1]["t"]=="I")
            if best[j-k][0]+c<best[j][0]:best[j]=(best[j-k][0]+c,j-k)
    o=[];j=n
    while j:o.append(ws[best[j][1]:j]);j=best[j][1]
    return o[::-1]
def frame_v(P,s,d,track,out,side):
    """vertical framing: head high in frame, one size per clip with a small tight/wide step to hide cuts, camera drifts with the speaker"""
    c=s["c"];L=s["n"]/FPS;tr=np.array([[k[0],k[1]*4/3-800,k[3]*4/3] for k in track[c]]);tr[1:-1,1]=np.median(np.stack([tr[:-2,1],tr[1:-1,1],tr[2:,1]]),0)
    t=np.arange(s["a"]-2,s["a"]+L+2.05,.05);x=np.interp(t,tr[:,0],tr[:,1]);g=np.exp(-.5*(np.arange(-30,31)*.05/.45)**2);x=np.convolve(np.pad(x,30,"edge"),g/g.sum(),"valid");m=(t>=s["a"])&(t<=s["a"]+L+.05);x=x[m];top=np.interp(t[m],tr[:,0],tr[:,2])
    prev=out[-1] if out else None;same=prev and prev["c"]==c;n=1-prev["alt"] if same else P.get("alt0",0);w=P.get("frame_v",{}).get(c,900)*(1 if n==0 else .885);h=w*16/9
    cy=float(np.percentile(top,12))-.17*h+h/2;cy=min(SH_-h/2,max(h/2,cy))
    if np.ptp(x)<.10*w:x[:]=np.median(x)
    x=np.clip(x,w/2,SW-w/2);d["alt"]=n;d["cam"]=[0,round(cy,1),round(float(w),1)];d["path"]=[round(float(v),1) for v in x[::2]];d["open"]=not out
    if P.get("follow_y") and np.ptp(top)>.10*h:   # walks toward or away from the lens: keep the head on the same line
        ty=np.interp(np.arange(s["a"]-2,s["a"]+L+2.05,.05),tr[:,0],tr[:,2]);ty=np.convolve(np.pad(ty,30,"edge"),g/g.sum(),"valid")[m];d["pathy"]=[round(float(min(SH_-h/2,max(h/2,v-.17*h+h/2))),1) for v in ty[::2]]
    d["push"]=round(L*.55,2) if L>6 and not d["ghost"] else None
    bl=[q for q in P.get("black",[]) if q[0]==c and s["a"]<=q[1]<s["a"]+L];d.update(black=[round(q-s["a"],3) for q in bl[0][1:3]]) if bl else 0
    if s is P["S"][-1] and P.get("mark"):d["mark"]=round(L-P["mark"],3)
def specs(P,track):
    """one self-contained spec per scene, in scene-local time"""
    out=[];alt=0
    for si,s in enumerate(P["S"]):
        c=s["c"];L=s["n"]/FPS;loc=lambda i,k="s":round(P["w"][c][i][k]-s["a"],4);inn=lambda i:s["i0"]<=i<=s["i1"]
        d=dict(c=c,a=s["a"],n=s["n"],caps=[],peaks=[],ins=[],ghost=None);used=set();side=None
        for p in P.get("peaks",[]):
            if p["c"]==c and inn(p["big"][0]):
                su=[i for i in range(p["setup"][0],p["setup"][1]+1) if inn(i)] if p.get("setup") else [];bg=list(range(p["big"][0],p["big"][1]+1));used|=set(su)|set(bg);end=min(L,loc(bg[-1],"e")+p.get("hold",.55))
                nx=bg[-1]+1
                if inn(nx):end=min(end,max(loc(nx),loc(bg[-1],"e")+.12))
                side=p.get("side");d["peaks"].append(dict(setup=[[P["w"][c][i]["t"],loc(i)] for i in su],brk=p.get("brk"),text=p["text"],on=[loc(bg[min(j,len(bg)-1)]) for j in p.get("line_at",[0])],end=round(end,4),side=side,echo=p.get("echo",False)))
        for q in P.get("inserts",[]):
            if q["c"]==c and inn(q["w"][0]):
                t0=max(0,loc(q["w"][0])-.03);t0=0 if t0<.35 else t0;t1=min(L,loc(min(q["w"][1],s["i1"]),"e")+.12);t1=L if L-t1<.4 else t1;d["ins"].append(dict(shot=q["shot"],t0=round(t0,4),t1=round(t1,4)))
        for g in P.get("ghosts",[]):
            a,b=g["w"]
            if g["c"]==c and s["i0"]<=b and s["i1"]>=a:d["ghost"]=dict(t0=loc(a),t1=round(loc(a)+1.08,3),dx=g.get("dx",-470),first=inn(a))
        for q in P.get("cites",[]):   # scripture reference: under the peak phrase when there is one, else under the small caption
            a,b=q["w"]
            if q["c"]!=c or s["i0"]>b or s["i1"]<a:continue
            pk_=[p for p,o in zip(d["peaks"],[o for o in P.get("peaks",[]) if o["c"]==c and inn(o["big"][0])]) if o["big"][0]<=b and o["big"][1]>=a]
            if pk_:pk_[0]["cite"]=q["text"]
            else:
                t0=loc(a) if inn(a) else 0;t1=min(L,max(loc(b,"e")+.5,t0+1.6)) if inn(b) else L;d.setdefault("cites",[]).append([round(t0,4),round(t1,4),q["text"],inn(a),inn(b)])
        ws=[];
        for i in range(s["i0"],s["i1"]+1):
            k=P["w"][c][i]
            if i in used or not k["t"]:
                if ws:ws[-1]["punct"]=True
                continue
            ws.append(dict(t=k["t"],o=loc(i),oe=loc(i,"e"),punct=k["punct"]))
        gs=groups(ws) if ws else [];pk=[x["setup"][0][1] if x["setup"] else x["on"][0] for x in d["peaks"]]
        for j,g in enumerate(gs):
            nx=gs[j+1][0]["o"] if j+1<len(gs) else L;nx=min([nx]+[t for t in pk if t>g[0]["o"]]);d["caps"].append([round(g[0]["o"],4),round(min(nx,g[-1]["oe"]+.45,L),4),[[x["t"],x["o"]] for x in g]])
        for p in d["peaks"]:   # a peak needs time to be read: hold it 0.85 s and let the next small caption wait
            w_=min(p["on"][-1]+P.get("peak_min",.85),L);nxt=[g for g in d["caps"] if g[1]>p["on"][-1]+.05 and g[0]>=p["on"][-1]]
            if nxt:w_=min(w_,nxt[0][1]-.40)
            if w_>p["end"]:
                p["end"]=round(w_,4)
                if nxt:nxt[0][0]=round(max(nxt[0][0],w_+.06),4)
        if VT:frame_v(P,s,d,track,out,side);out.append(d);continue
        # framing: hold him still inside the scene; tight/wide alternate to hide jump cuts
        tr=[k for k in track[c] if s["a"]-.2<=k[0]<=s["a"]+L+.2] or [min(track[c],key=lambda k:abs(k[0]-s["a"]))];cx=np.array([k[1] for k in tr]);hd=min(k[3] for k in tr)
        lo,hi=np.percentile(cx,6),np.percentile(cx,94);prev=out[-1] if out else None;same=prev and prev["c"]==c and abs(prev["a"]+prev["n"]/FPS-s["a"])<6
        alt=1-alt if same else 0;base=P.get("frame",{}).get(c,2060)*(1.0 if alt==0 else .93);w=max(base,(hi-lo)+1250);w=min(2880,w)
        ch=lambda w:w*9/16;need=hd-.055*ch(w);cy=ch(w)/2+max(0,min(need,1620-ch(w)));fr={"L":.68,"R":.32}.get(side,.60 if (lo+hi)/2>1380 else .42);x=(lo+hi)/2
        ccx=x-(fr-.5)*w;ccx=min(2880-w/2,max(w/2,ccx));d["cam"]=[round(float(ccx),1),round(float(cy),1),round(float(w),1)];d["open"]=si==0;bl=[q for q in P.get("black",[]) if q[0]==c and s["a"]<=q[1]<s["a"]+L];d.update(black=[round(q-s["a"],3) for q in bl[0][1:3]]) if bl else 0;d["push"]=round(L*.55,2) if L>6 and not d["ghost"] else None
        if d["ghost"]:
            w=max(2000,w);d["cam"]=[round(float(min(2880-w/2,max(w/2,x-.17*w))),1),d["cam"][1],round(float(w),1)]
        d["cam"][1]=round(min(1620-d["cam"][2]*9/32,max(d["cam"][2]*9/32,d["cam"][1])),1);out.append(d)
    return out
hsh=lambda d:hashlib.sha1((str(VER)+json.dumps(d,sort_keys=True)).encode()).hexdigest()[:14]
# ---------------------------------------------------------------- drawing
def shadowed(draw,size,blur=9,op=.62,deep=False):
    L=Image.new("L",size,0);draw(ImageDraw.Draw(L));m=np.asarray(L,np.float32)/255;s=cv2.GaussianBlur(m,(0,0),blur)*op;s=np.maximum(s,cv2.GaussianBlur(m,(0,0),2.5)*.5)
    if deep:s=1-(1-np.clip(cv2.GaussianBlur(m,(0,0),17)*1.15,0,.5))*(1-np.clip(cv2.GaussianBlur(m,(0,0),5)*.85,0,.5))   # bright shirts and paper: more soft shade, never an edge
    return m,np.roll(s,2,0)
def put(img,m,s,x,y,col=(255,255,255),a=1.):
    h,w=m.shape;x=int(round(x));y=int(round(y));x0,y0,x1,y1=max(0,x),max(0,y),min(OW,x+w),min(OH,y+h)
    if x1<=x0 or y1<=y0 or a<=0:return
    r=img[y0:y1,x0:x1];mm=(m[y0-y:y1-y,x0-x:x1-x]*a)[...,None]
    if s is not None:r*=1-(s[y0-y:y1-y,x0-x:x1-x]*a)[...,None]
    r[:]=r*(1-mm)+np.array(col[::-1],np.float32)*mm
CP=80 if VT else 40;OUTL=VT and os.environ.get("OUTLINE","0")=="1"   # off: the same clean captions as 16:9. OUTLINE=1 brings back the black outline
cf=F("SemiBold" if OUTL else "Medium",68 if VT else 56);gy,gx_=np.mgrid[0:OH,0:OW].astype(np.float32)
vg=np.clip(1-((gx_/CX-1)**2*.10+(gy/CY-1)**2*.10),.8,1)[...,None]
def outlined(txt,x,y,size,px=5):
    out=[]
    for k in(0,px):L=Image.new("L",size,0);ImageDraw.Draw(L).text((x,y),txt,font=cf,fill=255,anchor="ls",stroke_width=k);out.append(np.asarray(L,np.float32)/255)
    return tuple(out)
def cap_art(ws):
    tx=" ".join(w for w,_ in ws);x=CX-cf.getlength(tx,features=["-liga"])/2;it=[]
    for w,on in ws:
        w0=int(x)-CP;fx=x-w0;it.append((w0,on,outlined(w,fx,50+CP,(int(cf.getlength(w))+80+2*(CP-40),130+2*(CP-40))) if OUTL else shadowed(lambda d:d.text((fx,50+CP),w,font=cf,fill=255,anchor="ls"),(int(cf.getlength(w))+80+2*(CP-40),130+2*(CP-40)),deep=VT)));x+=cf.getlength(w+" ")
    return it
def peak_v(p):   # vertical: one centred block over the chest, where the small captions live
    sf_=F(SER,92);tl=p["text"].split("\n");sz=250
    while max(F("ExtraBold",sz).getlength(t) for t in tl)>860:sz-=4
    bf=F("ExtraBold",sz);lh=int(sz*.94);lines=[[]]
    for w,t in p["setup"]:
        if lines[-1] and sf_.getlength(" ".join(a for a,_ in lines[-1])+" "+w)>800:lines.append([])
        lines[-1].append((w,t))
    lines=lines if p["setup"] else [];A=[];H_=len(lines)*96+int(sz*.08)+int(sz*.80)+(len(tl)-1)*lh+(90 if p.get("cite") else 0);y=min(1355-H_//2,1455-H_)   # the block always ends above the wordmark
    for ln in lines:
        x=CX-sf_.getlength(" ".join(a for a,_ in ln))/2;y+=96
        for w,t in ln:A.append(("s",x-40,y-100,t,shadowed(lambda d:d.text((40,100),w,font=sf_,fill=255,anchor="ls"),(int(sf_.getlength(w))+80,150))));x+=sf_.getlength(w+" ")
    y+=int(sz*.08)
    for j,t in enumerate(tl):y+=lh if j else int(sz*.80);wd=bf.getlength(t);A.append(("b",CX-wd/2-60,y-sz-30,p["on"][min(j,len(p["on"])-1)],shadowed(lambda d:d.text((60,sz+30),t,font=bf,fill=255,anchor="ls"),(int(wd)+130,sz+110),16,.5)))
    if p.get("cite"):cf_=F(SER,60);y+=90;w_=cf_.getlength(p["cite"]);A.append(("s",CX-w_/2-40,y-90,p["on"][0]+.10,shadowed(lambda d:d.text((40,90),p["cite"],font=cf_,fill=255,anchor="ls"),(int(w_)+80,130))))
    return A,np.exp(-(np.abs((gx_-CX)/700)**3+np.abs((gy-1370)/430)**3))[...,None]
def peak_art(p):
    if VT:return peak_v(p)
    left=p["side"]!="R";sf_=F(SER,84);lines=[[]];tot=sf_.getlength(" ".join(a for a,_ in p["setup"]));lim=790 if tot<=790 else max(tot/math.ceil(tot/700)*1.12,sf_.getlength(max((a for a,_ in p["setup"]),key=len)))
    for j,(w,t) in enumerate(p["setup"]):
        if lines[-1] and sf_.getlength(" ".join(a for a,_ in lines[-1])+" "+w)>lim:lines.append([])
        lines[-1].append((w,t))
    if not p["setup"]:lines=[]
    tl=p["text"].split("\n");sz=300
    while max(F("ExtraBold",sz).getlength(t) for t in tl)>(690 if len(tl)<3 else 640) or sz*len(tl)*.92>430:sz-=4
    bf=F("ExtraBold",sz);lh=int(sz*.94);H=len(lines)*88+len(tl)*lh;y=max(150,500-H//2);A=[];X=150
    ex=lambda width:X if left else 1920-X-width
    for ln in lines:
        x=ex(sf_.getlength(" ".join(a for a,_ in ln)));y+=88
        for w,t in ln:A.append(("s",x-40,y-90,t,shadowed(lambda d:d.text((40,90),w,font=sf_,fill=255,anchor="ls"),(int(sf_.getlength(w))+80,140))));x+=sf_.getlength(w+" ")
    y+=int(sz*.06)
    for j,t in enumerate(tl):
        y+=lh if j else int(sz*.80);wd=bf.getlength(t);x=ex(wd);A.append(("b",x-60,y-sz-30,p["on"][min(j,len(p["on"])-1)],shadowed(lambda d:d.text((60,sz+30),t,font=bf,fill=255,anchor="ls"),(int(wd)+130,sz+110),16,.5)))
    if p.get("cite"):   # smaller than the setup line, same edge
        cf_=F(SER,62);x=ex(cf_.getlength(p["cite"]));y+=int(sz*.24)+66;A.append(("s",x-40,y-90,p["on"][0]+.10,shadowed(lambda d:d.text((40,90),p["cite"],font=cf_,fill=255,anchor="ls"),(int(cf_.getlength(p["cite"]))+80,130))))
    cx=400 if left else 1520;D=np.exp(-(np.abs((gx_-cx)/620)**3+np.abs((gy-470)/340)**3))[...,None];return A,D
_r=np.random.default_rng(8);SMK=np.zeros((1500,2500),np.float32)
for o in range(5):SMK+=cv2.resize(_r.random((3*2**o,5*2**o)).astype(np.float32),(2500,1500),interpolation=cv2.INTER_CUBIC)/2**o
SMK=SMK.T.copy() if VT else SMK;SMK=np.clip((SMK-SMK.min())/(SMK.max()-SMK.min())*1.7-.35,0,1);DST=[(_r.random()*OW,_r.random()*OH,_r.random(),_r.random()*6.28) for _ in range(70)]
DIS=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);G8=lambda z,s:cv2.cvtColor(cv2.resize(z,s,interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
class Shot:
    """24 fps Blender PNG sequence -> 60 fps, with smoke, dust, bloom, dispersion and grain"""
    def __init__(s,dir_,k):
        s.p=f"{dir_}/{k}_%04d.png";s.N=0;s.c={};s.f={}
        while os.path.exists(s.p%(s.N+1)):s.N+=1
        s.ok=s.N>1
    def raw(s,i):
        i=min(max(i,1),s.N)
        if i not in s.c:
            s.c={k:v for k,v in s.c.items() if k>=i-2};s.c[i]=cv2.resize(cv2.imread(s.p%i),(OW,OH),interpolation=cv2.INTER_LANCZOS4)
        return s.c[i]
    def at(s,t):
        if not s.ok:im=np.full((OH,OW,3),30,np.float32);cv2.putText(im,"SHOT "+s.p.split("/")[-1],(60,500),0,2,(255,255,255),3);return im
        x=t*24;i=int(x);u=x-i;a,b=s.raw(i+1),s.raw(i+2)
        if u<.05 or i+2>s.N:g=a.astype(np.float32)
        else:
            if i not in s.f:q=[G8(z,(CX,CY)) for z in(a,b)];s.f={i:[cv2.resize(DIS.calc(q[m],q[1-m],None),(OW,OH))*2 for m in(0,1)]}
            f0,f1=s.f[i];rm=lambda im,fl,h:cv2.remap(im,gx_+fl[...,0]*h,gy+fl[...,1]*h,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32);g=rm(a,f1,u)*(1-u)+rm(b,f0,1-u)*u
        w=cv2.warpAffine(SMK,np.float32([[1,0,-60-46*t],[0,1,-300+58*t]]),(OW,OH));w2=cv2.warpAffine(SMK[::-1],np.float32([[1,0,-300+38*t],[0,1,-340+82*t]]),(OW,OH));d=(w*w2)**1.1
        wm=np.clip(1-gx_/(OW*.78),0,1)[...,None];smk=d[...,None]*(wm*np.array([26,70,120],np.float32)+(1-wm)*np.array([92,74,30],np.float32))*1.15;g=255-(255-g)*(1-smk/255)
        for px,py,pz,ph in DST:
            x=(px+30*pz*t+9*math.sin(t*1.3+ph))%OW;y=(py-24*pz*t)%OH;r=1.1+2.6*pz;al=.20+.35*abs(math.sin(ph+t*1.1));x0,y0=int(x)-9,int(y)-9
            if x0<0 or y0<0 or x0>OW-20 or y0>OH-20:continue
            sl=np.s_[y0:y0+18,x0:x0+18];g[sl]+=np.exp(-((gx_[sl]-x)**2+(gy[sl]-y)**2)/(2*r*r))[...,None]*al*np.array([120,165,205],np.float32)*(1.25-pz)
        hi=cv2.resize(np.clip(g-165,0,None),(OW//4,OH//4),interpolation=cv2.INTER_AREA);g+=cv2.resize(cv2.GaussianBlur(hi,(0,0),9)*.55+cv2.GaussianBlur(hi,(0,0),30)*.45,(OW,OH))
        g[...,2]=cv2.warpAffine(g[...,2],np.float32([[1.0016,0,-.0008*OW],[0,1.0016,-.0008*OH]]),(OW,OH),borderMode=cv2.BORDER_REPLICATE)
        return g+cv2.resize(np.random.default_rng(int(t*24)).normal(0,3.0,(CY,CX)).astype(np.float32),(OW,OH))[...,None]
# ---------------------------------------------------------------- footage
class Clip:
    """frame-accurate reader for variable-rate footage, optical-flow interpolated to any time"""
    def __init__(s,M,c,t0,box):
        s.P=np.loadtxt(M["pts"]%c);s.k=max(0,int(np.searchsorted(s.P,t0))-3);ss=0 if s.k==0 else (s.P[s.k-1]+s.P[s.k])/2
        s.p=subprocess.Popen(["ffmpeg","-v","quiet","-threads","2","-ss",f"{ss:.5f}","-i",M["video"]%c,"-vf","settb=1/1000,setpts=N*40","-fps_mode","passthrough","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE,bufsize=SW*SH_*3);s.i=s.k-1;s.b={};s.fl={}
        s.x0=int(max(0,min(SW-BW,box-BW//2)));s.x1=s.x0+BW;s.yy,s.xg=np.mgrid[0:SH_,0:BW].astype(np.float32)
    def f(s,i):
        while s.i<i:
            r=s.p.stdout.read(SW*SH_*3);s.i+=1
            if len(r)<SW*SH_*3:s.b[s.i]=s.b[s.i-1];continue
            s.b[s.i]=np.frombuffer(r,np.uint8).reshape(SH_,SW,3)
            for k in [k for k in s.b if k<s.i-14]:del s.b[k]
        return s.b[max(i,min(s.b))]
    def at(s,t,al=None):
        P=s.P;i=min(max(int(np.searchsorted(P,t,"right")-1),0),len(P)-2);u=float((t-P[i])/(P[i+1]-P[i]));a,b=s.f(i),s.f(i+1);X=np.s_[:,s.x0:s.x1]
        if u<.04:return a,(al(i) if al else None)
        if u>.96:return b,(al(i+1) if al else None)
        if i not in s.fl:
            g=[G8(z[X],(600,810)) for z in(a,b)];s.fl={k:v for k,v in s.fl.items() if k>=i-9};s.fl[i]=[cv2.resize(DIS.calc(g[m],g[1-m],None),(BW,SH_))*(BW/600) for m in(0,1)]
        f,g=s.fl[i];rm=lambda im,fl,k:cv2.remap(im,s.xg+fl[...,0]*k,s.yy+fl[...,1]*k,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        wa,wb=rm(a[X],g,u),rm(b[X],f,1-u);sm=lambda z:cv2.resize(z,(300,405),interpolation=cv2.INTER_AREA);err=cv2.GaussianBlur(cv2.absdiff(sm(wa),sm(wb)).astype(np.float32)@np.full(3,1/3,np.float32),(0,0),1.5)
        bl=cv2.addWeighted(wa,1-u,wb,u,0)
        if err.max()>12:   # where the two warps disagree, show the nearer one instead of a ghost
            bad=cv2.resize(np.clip((err-12)/14,0,1),(BW,SH_));bl=cv2.blendLinear(bl,wa if u<.5 else wb,1-bad,bad)
        n=a if u<.5 else b;o=n.copy();o[X]=bl
        for z in ([0] if s.x0>0 else [])+([1] if s.x1<SW else []):
            q=np.s_[:,:40] if z==0 else np.s_[:,-40:];e=np.linspace(z,1-z,40,dtype=np.float32)[None,:,None];o[X][q]=(bl[q]*e+n[X][q]*(1-e)+.5).astype(np.uint8)
        return o,(rm(al(i),g,u)*(1-u)+rm(al(i+1),f,1-u)*u if al else None)
def view(v,dx=0,dy=0,ox=0):k=OW/v[2];return np.float32([[k,0,CX-(v[0]-ox-dx)*k],[0,k,CY-(v[1]-dy)*k]])
class Scene:
    def __init__(s,P,d,track):
        s.P,s.d,s.ct,s.mk=P,d,{},None;L=d["n"]/FPS;tr=[k[1]*4/3-800 if VT else k[1] for k in track[d["c"]] if d["a"]-.3<=k[0]<=d["a"]+L+.3] or [SW/2];s.c=Clip(P["media"],d["c"],d["a"]-(.2 if d["ghost"] else 0),float(np.median(tr)))
        s.caps=[(a,b,cap_art(w)) for a,b,w in d["caps"]];s.pk=[(p,*peak_art(p)) for p in d["peaks"]];s.sh={q["shot"]:Shot(P["media"]["shots"],q["shot"]) for q in d["ins"]};s.al=None
        if d["ghost"]:
            import matte;s.al=matte.Live(P["media"]["modnet"],s.c)
    def cam(s,t):
        x,y,w=s.d["cam"]
        if VT:p=s.d["path"];x=float(np.interp(t/.1,np.arange(len(p)),p));q_=s.d.get("pathy");y=float(np.interp(t/.1,np.arange(len(q_)),q_)) if q_ else y
        if s.d["open"]:w*=1-.09*(1-ease(t/.5))
        if s.d["push"]:w*=1-.045*ease((t-s.d["push"])/.55)
        return x,y,w
    def frame(s,n):
        t=n/FPS;d=s.d
        for q in d["ins"]:
            if q["t0"]<=t<q["t1"]:return s.over(s.sh[q["shot"]].at(t-q["t0"]),t)
        v=s.cam(t);g=d["ghost"];f,a=s.c.at(d["a"]+t,s.al);M=view(v);im=cv2.warpAffine(f,M,(OW,OH),flags=cv2.INTER_AREA if v[2]>OW*1.09 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        gh=(ease(W(g["t0"],g["t1"],t)) if g["first"] else 1.) if g else 0
        if gh>0:
            ox=s.c.x0;fg=lambda a,M:np.clip((cv2.warpAffine(a.astype(np.float32),M,(OW,OH))/255-.06)/.9,0,1);base=im.copy();m=fg(a,view(v,ox=ox))[...,None];wd=.16*gh
            im=im*(1-wd*1.6)+im.mean(2,keepdims=True)*wd*1.6*np.array([1.05,1,.93],np.float32);im*=1-wd*.7
            f2,a2=s.c.at(max(s.c.P[s.c.k],d["a"]+t-.12*gh),s.al);V=dict(dx=(g["dx"]*.62 if VT else g["dx"])*gh,dy=-46*gh+8*math.sin((t-g["t0"])*2.1)*gh);h=cv2.warpAffine(f2,view(v,**V),(OW,OH)).astype(np.float32);ga=fg(a2,view(v,ox=ox,**V))
            h=h*.28+np.clip(h.mean(2,keepdims=True)*1.12+34,0,255)*np.array([1.0,.955,.90],np.float32)*.72;im+=(255-im)*(cv2.GaussianBlur(ga,(0,0),18)*.30*gh)[...,None]*np.array([.96,.92,.86],np.float32);op=(ga*.74*min(1,gh*2.2))[...,None];im=im*(1-op)+h*op;im=im*(1-m)+base*m
        bl=d.get("black");im=im*vg*(1-ease(W(bl[0],bl[1],t)) if bl else 1);return s.over(im,t)
    def over(s,im,t):
        for p,A,D in s.pk:
            t0=min(q[3] for q in A)-.02
            pe=p["end"]-(.18 if VT and any(p["end"]-.1<=c_[0]<p["end"]+.25 for c_ in s.caps) else 0)   # vertical shares one text zone: clear it before the next caption
            if t0<=t<pe+.2:
                o=1-W(pe,pe+.2,t);im[:]=im*(1-.62*eo(W(t0,t0+.37,t))*o*D)
                for k,x,y,on,(m,sh) in A:
                    if t<on-.017:continue
                    e=eo(W(on-.017,on+.15,t))
                    if k=="s":put(im,m,sh,x,y+10*(1-e),a=e*o);continue
                    z=1.07-.07*e;q=(m,sh)
                    if z>1.001:h,w=m.shape;Mz=np.float32([[z,0,-60*(z-1)],[0,z,-(h-80)*(z-1)]]);q=[cv2.warpAffine(k_,Mz,(w,h)) for k_ in q]
                    dr=ease(W(on+.28,on+.72,t)) if p["echo"] else 0
                    if dr>0:put(im,m,None,x-120*dr,y-14*dr,(220,235,244),.42*o*(1-.5*dr))
                    put(im,q[0],q[1],x,y,a=e*o)
        for t0,t1,it in s.caps:
            if t0-.02<=t<t1+1e-6:
                for pas in (0,1):   # every shadow first, so a new word never dims the one before it
                    for x,on,(m,sh) in it:
                        if t>=on-.017:e=eo(W(on-.017,on+.10,t));put(im,m if pas else m*0,None if pas else sh,x,CAPY-(CP-40)+7*(1-e),a=e)
        for t0,t1,tx,i_,o_ in s.d.get("cites",[]):
            if t0<=t<t1:
                if tx not in s.ct:f_=F(SER,46);w_=int(f_.getlength(tx));s.ct[tx]=(CX-w_/2-40,shadowed(lambda d:d.text((40,90),tx,font=f_,fill=255,anchor="ls"),(w_+80,130)))
                x,(m,sh)=s.ct[tx];a=(eo(W(t0,t0+.2,t)) if i_ else 1)*((1-W(t1-.2,t1,t)) if o_ else 1);put(im,m,sh,x,CAPY+(70 if VT else 60),a=.92*a)
        if s.d.get("mark") is not None and t>=s.d["mark"]:   # reels: wordmark over the last second instead of an end card, so the loop never hits black
            if s.mk is None:a=cv2.imread(HERE+"/mark.png",-1)[...,3].astype(np.float32)/255;s.mk=(a,np.clip(cv2.GaussianBlur(a,(0,0),5)*1.1+cv2.GaussianBlur(np.pad(a,0),(0,0),13)*1.1,0,.62))
            put(im,s.mk[0],s.mk[1],CX-s.mk[0].shape[1]/2,1480,a=.95*eo(W(s.d["mark"],s.d["mark"]+.3,t)))
        return np.clip(im+.5,0,255).astype(np.uint8)
ENC="-vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset veryfast -crf 11 -threads 1 -colorspace bt709 -color_primaries bt709 -color_trc bt709"
def render_scene(a):
    pj,k=a;P=build(load(pj));tk=json.load(open(P["media"]["track"]));d=specs(P,tk)[k];o=f"{P['media']['cache']}/{hsh(d)}.mp4"
    if os.path.exists(o):return o
    s=Scene(P,d,tk);p=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {OW}x{OH} -r 60 -i - {ENC} {o}.part.mp4".split(),stdin=subprocess.PIPE)
    for n in range(d["n"]):p.stdin.write(s.frame(n).tobytes())
    p.stdin.close();s.c.p.kill()
    if p.wait()==0:os.rename(o+".part.mp4",o)
    print("scene",k,d["n"],flush=True);return o
if __name__=="__main__":
    pj,cmd=sys.argv[1:3];P=build(load(pj));tk=json.load(open(P["media"]["track"])) if os.path.exists(P["media"]["track"]) else {c:[[0,1440,1000,200]] for c in P["w"]}
    D=specs(P,tk);os.makedirs(P["media"]["cache"],exist_ok=True)
    if cmd=="plan":
        ins=[(round(P["S"][k]["T"]+q["t0"],2),round(q["t1"]-q["t0"],2),q["shot"]) for k,d in enumerate(D) for q in d["ins"]]
        print(P["name"],"duration",round(P["DUR"],2),"scenes",len(D),"\ninserts",ins);[print(f"{P['S'][k]['T']:6.1f} {d['c']} cam{d['cam']} "+" | ".join(" ".join(w for w,_ in g[2]) for g in d["caps"])+("  ## "+" / ".join(" ".join(w for w,_ in p["setup"])+" >> "+p["text"].replace("\n"," ") for p in d["peaks"]) if d["peaks"] else "")) for k,d in enumerate(D)]
    elif cmd=="stills":
        for q in sys.argv[3:]:
            T=float(q);k=max(i for i,s in enumerate(P["S"]) if s["T"]<=T);cv2.imwrite(f"st_{P['name']}_{T:06.2f}.jpg",Scene(P,D[k],tk).frame(min(D[k]["n"]-1,int(round((T-P["S"][k]["T"])*FPS)))),[1,92])
    elif cmd=="render":
        from multiprocessing import Pool
        todo=sorted([k for k,d in enumerate(D) if not(os.environ.get("NO_PROPS") and d["ins"]) and not os.path.exists(f"{P['media']['cache']}/{hsh(d)}.mp4")],key=lambda k:-D[k]["n"]);print("to render",len(todo),"of",len(D),flush=True)
        with Pool(int(os.environ.get("JOBS","4"))) as po:list(po.imap_unordered(render_scene,[(pj,k) for k in todo],chunksize=1))
        open(f"{P['name']}.txt","w").write("".join(f"file '{os.path.abspath(P['media']['cache'])}/{hsh(d)}.mp4'\n" for d in D));print("SCENES DONE",P["name"])
