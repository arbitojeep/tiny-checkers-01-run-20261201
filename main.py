import json,os,sys,urllib.request as u
U=os.environ['MAKEFUN_ENV_URL']
T=b'\0\3\10\17\30\44\62\0'
NB=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;q=[]
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  x=r+a;y=f+b;q.append(x*4+(y-x%2)//2 if 0<=x<8 and 0<=y<8 else-1)
 NB.append(tuple(q))
CR=(0xF0000000,15);FW=(3,12)
TT={};ND=0;NBUD=25000
class B(Exception):pass
def post(p,b):
 try:
  r=u.Request(U+p,json.dumps(b).encode(),{'content-type':'application/json'})
  with u.urlopen(r) as s:return json.load(s)
 except Exception:return {'_e':1}
def bits(b):
 while b:
  x=b&-b;yield x.bit_length()-1;b^=x
def ev(m,k,M,K):
 s=100*(m.bit_count()-M.bit_count())+250*(k.bit_count()-K.bit_count())
 for i in bits(m):s+=T[i//4]
 for i in bits(M):s-=T[(31-i)//4]
 return s
def gen(m,k,M,K,sd):
 E_=M|K;oc=m|k|E_;out=[]
 def jp(s,cap,o,pth,kg):
  f=False
  for d in range(4):
   if not kg and not FW[sd]>>d&1:continue
   t=NB[s][d]
   if t<0 or not(E_>>t)&1 or(cap>>t)&1:continue
   l=NB[t][d]
   if l<0 or(o>>l)&1:continue
   f=True;c2=cap|1<<t;o2=(o&~(1<<t)&~(1<<s))|1<<l
   if not kg and(CR[sd]>>l)&1:out.append((pth+(l,),c2,1))
   else:jp(l,c2,o2,pth+(l,),kg)
  if not f and len(pth)>1:out.append((pth,cap,0))
 for s in bits(m|k):jp(s,0,oc,(s,),(k>>s)&1)
 if out:return out
 for s in bits(m|k):
  kg=(k>>s)&1
  for d in range(4):
   if not kg and not FW[sd]>>d&1:continue
   t=NB[s][d]
   if t>=0 and not(oc>>t)&1:out.append(((s,t),0,1 if not kg and(CR[sd]>>t)&1 else 0))
 return out
def ap(m,k,M,K,x):
 p,c,cr=x;f=p[0];t=p[-1]
 if(k>>f)&1:k2=k^(1<<f)|(1<<t);m2=m
 elif cr:m2=m&~(1<<f);k2=k|1<<t
 else:m2=m^(1<<f)|(1<<t);k2=k
 return m2,k2,M&~c,K&~c
def qs(m,k,M,K,sd,al,be,pl,nc):
 global ND
 ND+=1
 if ND>NBUD:raise B
 if nc>=40:return 0
 v=ev(m,k,M,K) if sd==0 else -ev(M,K,m,k)
 if v>=be:return be
 if v>al:al=v
 if pl>60:return al
 g=gen(m,k,M,K,sd)
 if not g:return -99999+pl
 mv=[x for x in g if x[1]]
 if not mv:return al
 mv.sort(key=lambda x:x[1].bit_count(),reverse=True)
 for x in mv:
  m2,k2,M2,K2=ap(m,k,M,K,x)
  s=-qs(M2,K2,m2,k2,1-sd,-be,-al,pl+1,0)
  if s>al:al=s
  if al>=be:break
 return al
def neg(m,k,M,K,sd,dep,al,be,pl,nc):
 global ND
 ND+=1
 if ND>NBUD:raise B
 if nc>=40:return 0
 key=(m,k,M,K,sd,nc);e=TT.get(key);bm=None
 if e:
  if e[0]>=dep:
   _,v,fl,bm=e
   if fl==0:return v
   if fl==1 and v>al:al=v
   if fl==2 and v<be:be=v
   if al>=be:return v
  else:bm=e[3]
 if dep<=0:return qs(m,k,M,K,sd,al,be,pl,nc)
 mv=gen(m,k,M,K,sd)
 if not mv:return -99999+pl
 mv.sort(key=lambda x:(9999 if bm and x[0]==bm else 1000*x[1].bit_count()+50*x[2]),reverse=True)
 best=-10**9;bb=None;ao=al
 for x in mv:
  m2,k2,M2,K2=ap(m,k,M,K,x)
  s=-neg(M2,K2,m2,k2,1-sd,dep-1,-be,-al,pl+1,0 if x[1] else nc+1)
  if s>best:best=s;bb=x
  if s>al:al=s
  if al>=be:break
 TT[key]=(dep,best,2 if best<=ao else 1 if best>=be else 0,bb[0])
 if len(TT)>300000:TT.clear()
 return best
def choose(pos,sd,nc):
 global ND
 b=pos.split()[0];m=k=M=K=0
 for i,ch in enumerate(b):
  if ch=='b':m|=1<<i
  elif ch=='B':k|=1<<i
  elif ch=='w':M|=1<<i
  elif ch=='W':K|=1<<i
 if sd:m,k,M,K=M,K,m,k
 mv=gen(m,k,M,K,sd)
 if not mv:return None
 if len(mv)==1:return mv[0]
 mv.sort(key=lambda x:1000*x[1].bit_count()+50*x[2],reverse=True)
 best=mv[0];ND=0
 for dep in range(1,11):
  try:
   al=-10**9;bb=best
   for x in mv:
    m2,k2,M2,K2=ap(m,k,M,K,x)
    s=-neg(M2,K2,m2,k2,1-sd,dep-1,-10**9,-al,1,0 if x[1] else nc+1)
    if s>al:al=s;bb=x
   best=bb
   if al>90000:break
  except B:break
 return best
while True:
 g=post('/game',{})
 if g.get('status')=='done':break
 if '_e' in g:sys.exit(1)
 while g.get('status')=='your_move':
  p=g['position'].split();sd=0 if p[1]=='b' else 1;nc=int(p[2])
  mv=choose(g['position'],sd,nc)
  s=''.join(chr(97+(i%4)*2+(i//4)%2)+str(i//4+1)for i in mv[0]) if mv else g['legal_moves'][0]
  r=post('/move',{'game':g['game'],'move':s})
  if '_e' in r:
   r=post('/move',{'game':g['game'],'move':g['legal_moves'][0]})
   if '_e' in r:sys.exit(1)
  g=r
 print(g['game'],g.get('outcome'))
print('done',g.get('wins'),g.get('draws'),g.get('losses'))
