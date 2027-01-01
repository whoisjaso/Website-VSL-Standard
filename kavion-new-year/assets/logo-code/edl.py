FPS=60000/1001
F=lambda t:round(t*FPS)
# v2. video piece: (chunk,in,out,grade,framing[,2 = half speed]). framing: (z0,z1,cx,cy) or follow keyframes ((src frame,zoom,cx,cy,roll),...)
# audio piece '-' = silence. captions: '|' groups, '{setup / peak}', '~' spoken not captioned
Z=(1,1,.5,.5)
B=[]
vl=lambda p:(p[2]-p[1])*(p[5] if len(p)>5 else 1)-(len(p)>5 and p[5]==3)
def beat(n,A,V,txt,kind='vo',**k):
    la=sum(b-a for _,a,b in A);lv=sum(map(vl,V))
    if lv<la:raise SystemExit(f'{n}: video {lv} < audio {la}')
    B.append(dict(n=n,A=A,V=V,txt=txt,kind=kind,len=lv,**k))
still=lambda a,b,z,cx,cy,z1=None:((a,z,cx,cy,0),(b,z1 or z,cx,cy,0))
LOGO=(152,338)       # frames into the lights beat
# ------------ the drive
beat('year',[('0021_c03',49,F(3.2))],[('0021_c03',49,220,'car_b',(1,1.03,.5,.42))],"yeah this year's | definitely been | fucking crazy")
beat('learned',[('0021_c04',F(1.47),193),('0021_c05',0,F(3.22))],[('0021_c04',F(1.47),193,'car_b',(1,1.015,.5,.42)),('0021_c05',0,205,'car_b',(1.015,1.05,.5,.42))],
  "I've learned | a lot about myself | I've learned a lot | about {what it takes to actually become / successful}",side='L',lim=760)
beat('lift',[('0021_c06',F(2.50),198),('0021_c07',0,F(3.24))],[('0021_c06',F(2.50),198,'car_c',Z),('0021_c07',0,76,'car_c',Z),('0025_c01',2,61,'lot',Z,2)],"so I'm about to | go get this lift in | with my boy K Moolah | he's finna work me | the fuck out")
# ------------ RossFit
beat('here',[('0025_c01',F(1.02),F(3.60))],[('0025_c01',F(1.02),255,'lot',Z)],"we here | yes Lord | yes Lord")
beat('kmoolah',[('0025_c02',F(1.10),F(5.56))],[('0025_c02',F(1.10),F(5.60),'lot',Z)],"K Moolah in the cut | oh look at | the whip though")
beat('rossfit',[('-',0,14),('0025_c04',F(1.38),F(2.80))],[('0025_c04',98,206,'lot',Z,2)],"oh | RossFit")
beat('reveal',[('0025_c05',F(.80),F(3.50)),('-',0,184),('0025_c06',F(2.14),F(4.08))],
  [('0025_c05',F(.80),160,'dark',Z),('0025_c05',160,266,'room',(1,1.03,.5,.4)),('0025_c06',0,265,'room',Z)],"are you | crazy | the playground | come on now",kind='reveal')
beat('owngym',[('0025_c09',F(.14),F(2.52)),('0025_c09',F(3.08),F(5.08))],[('0025_c07',4,171,'room',Z),('0025_c08',0,150,'room',Z)],"absolutely insane bro | he got his own gym | RossFit | y'all go ahead | and tap in bro")
# ------------ the work
beat('warm',[('0028_c01',0,235)],[('0028_c01',0,235,'gym',(1,1.05,.45,.5))],"",kind='amb')
beat('clean',[('0028_c02',70,300)],[('0028_c02',70,300,'rack',(1,1.04,.35,.5))],"",kind='amb')
beat('hang',[('0028_e03',108,288)],[('0028_e03',108,198,'rack',((108,1.62,.36,.40,0),(150,1.62,.36,.36,0),(198,1.68,.36,.33,0)),2)],"",kind='amb')
beat('good',[('0028_c03',46,215)],[('0028_c03',46,215,'rack',((46,1.46,.34,.55,0),(118,1.46,.34,.55,0),(165,1.42,.34,.35,0),(215,1.42,.34,.35,0)),2)],"",kind='amb')
beat('squat',[('-',0,110),('0030_c01',F(.95),F(2.6))],[('0030_c01',22,190,'rack',(1,1.10,.42,.5),2)],"good | yes",k=1)
beat('push',[('0030_c02',F(.10),F(2.62))],[('0030_c02',F(.10),170,'rack',((6,1.5,.40,.44,0),(58,1.5,.40,.44,0),(98,1.46,.40,.34,0),(170,1.5,.40,.34,0)))],"push | push | yes",k=1)
beat('yell1',[('0030_c03',F(.30),F(2.60))],[('0030_c03',F(.30),F(3.0),'rack',(1.03,1.06,.45,.45))],"",kind='yell')
beat('body',[('0030_c05',F(.30),F(4.95))],[('0030_c05',F(.30),335,'rack',(1,1.08,.38,.42))],"come on | I know your body | telling you no | I got your back",k=1)
beat('money',[('-',0,34),('0030_c04',3,150)],[('0030_c04',46,117,'rack',[(46,1.45,.64,.345,0),(75,1.5,.64,.42,0),(100,1.53,.64,.42,0),(117,1.55,.64,.36,0)],3)],"money",kind='yell')
beat('revolution',[('-',0,130),('0030_c07',F(1.02),258),('0030_c08',0,F(4.02))],
  [('0030_c07',4,84,'gym',Z),('0030_c06',2,186,'gym',(1,1.05,.5,.45)),('0030_c07',195,258,'gym',(1,1.01,.55,.45)),('0030_c08',0,150,'gym',(1.01,1.05,.55,.45)),('0031_c01',2,62,'gym',(1.1,1.12,.7,.55),2)],
  "it's called the | New Year's Revolution | right here man | it's the real | New Year's Revolution | you gotta start | before New Year's | {that's how you really / reach\nyour goals}",side='L',k=1,lim=700)
beat('hurdles',[('-',0,144),('0031_e04',F(4.60),F(5.62))],[('0031_e04',204,359,'gym',still(204,359,1.35,.62,.55,1.42),2)],"good",k=1)
# ------------ chains and lunges, front then side
beat('chains',[('0031_c02',0,F(2.28))],[('0031_c02',0,198,'gym',(1,1.05,.5,.45))],"in between steps | we don't cheat ourselves",k=1)
beat('lunge',[('-',0,150),('0031_e06',F(.98),234),('0031_c05',0,F(2.05))],
  [('0031_c03',0,100,'gym',((0,1.40,.41,.62,0),(24,1.40,.395,.62,0),(48,1.38,.375,.60,0),(72,1.36,.375,.58,0),(130,1.32,.38,.56,0)),2),
   ('0031_c04',128,255,'gym',((128,1.34,.36,.63,1),(154,1.36,.36,.63,3),(186,1.38,.37,.62,6),(218,1.36,.38,.58,8),(250,1.34,.38,.55,8),(255,1.34,.38,.55,8)),2)],
  "yo break is my turn | that's how we do it | over here | you got a partner",k=1)
beat('iced',[('-',0,38),('0031_c06',F(1.62),F(2.78))],[('0031_c05',76,206,'close',Z)],"we real iced out now",k=1)
beat('moneyup',[('-',0,18),('0021_c08',F(1.33),F(2.81))],[('0031_c02',198,275,'gym',still(198,275,1.12,.45,.42,1.2),2)],"stop being a bitch | and {get your / money up}",side='R',lim=720)
J=24
SEAMS={('0021_c04',193,'0021_c05'),('0021_c06',198,'0021_c07'),('0031_e06',234,'0031_c05'),('0030_c07',258,'0030_c08'),('0031_c05',176,'0031_c06')}
for b in B:
    for q in 'AV':
        L=[list(p) for p in b[q]]
        for p,r in zip(L,L[1:]):
            if (p[0],p[2],r[0]) in SEAMS and r[1]==0:p[2]+=J;r[1]=J
        b[q]=[tuple(p) for p in L]
OUTRO=111
t=0
for b in B:b['t']=t;t+=b['len']
VO=t;TOTAL=t+OUTRO
if __name__=='__main__':
    for b in B:print(f"{b['n']:11s} {b['t']/FPS:6.2f} +{b['len']/FPS:5.2f}")
    print('total',TOTAL/FPS,TOTAL)
