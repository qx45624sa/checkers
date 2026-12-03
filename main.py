import json,os,sys,urllib.request as R
U=os.getenv("MAKEFUN_ENV_URL")or sys.exit(1)
NB=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 NB.append([x*4+(y-x%2)//2 if 0<=x<8 and 0<=y<8 else -1 for a,b in((1,1),(1,-1),(-1,1),(-1,-1))for x,y in[(r+a,f+b)]])
D=((0,1),(2,3))
X=Exception
class E:
 def __init__(s):
  s.b=s.w=s.k=0;s.s=0;s.q=0
  s.mv,s.cp,s.ph=[[[]for _ in range(64)]for _ in range(3)]
  s.tt={};s.nn=0
  s.st=[]
 def sp(s,t):
  a=t.split();z=a[0]
  s.b,s.w,s.k=[sum(1<<i for i in range(32)if z[i]in x)for x in('bB','wW','BW')]
  s.s=a[1]>'b';s.q=int(a[2])
 def jc(s,b,w,k,q,pa,cp,kg,out):
  en=w if s.s==0 else b
  ds=range(4)if kg else D[s.s]
  an=0
  for d in ds:
   m=NB[q][d];t=NB[m][d] if m>=0 and en>>m&1 else -1
   if t<0 or (b|w)>>t&1:continue
   an=1;l=1<<m;Q=1<<q;T=1<<t
   if s.s==0:nb=b&~Q|T;nw=w&~l
   else:nw=w&~Q|T;nb=b&~l
   nk=k&~l
   if kg:nk=nk&~Q|T
   elif t//4==7-s.s*7:
    out.append((pa+(t,),cp|l,1));continue
   s.jc(nb,nw,nk,t,pa+(t,),cp|l,kg,out)
  if not an and len(pa)>1:out.append((pa,cp,0))
 def gn(s,p):
  b,w,k,sd=s.b,s.w,s.k,s.s
  me=b if sd==0 else w
  caps=[]
  for q in range(32):
   if me>>q&1:s.jc(b,w,k,q,(q,),0,k>>q&1,caps)
  mv=[];cp=[];ph=[]
  if caps:
   mv,cp,ph=zip(*[(a[0][0]|a[0][-1]<<5|a[2]<<10,a[1],a[0])for a in caps])
  else:
   mv=[q|t<<5|(1024 if not k>>q&1 and t//4==7-sd*7 else 0)for q in range(32)if me>>q&1 for d in(range(4)if k>>q&1 else D[sd])for t in[NB[q][d]]if t>=0 and not(b|w)>>t&1]
   cp=[0]*len(mv);ph=[(m&31,m>>5&31)for m in mv]
  s.mv[p]=mv;s.cp[p]=cp;s.ph[p]=ph
  return len(mv)
 def mk(s,m,c,p):
  fb=1<<(m&31);tb=1<<(m>>5&31)
  kg=s.k&fb;ck=s.k&c
  if s.s==0:s.b=s.b&~fb|tb;s.w&=~c
  else:s.w=s.w&~fb|tb;s.b&=~c
  s.k&=~(fb|c)
  if kg or m>>10&1:s.k|=tb
  s.st.append((fb,tb,c,kg,ck,s.q))
  s.q=0 if c else s.q+1
  s.s^=1
 def un(s):
  fb,tb,c,kg,ck,q=s.st.pop()
  s.s^=1
  if s.s==0:s.b=s.b&~tb|fb;s.w|=c
  else:s.w=s.w&~tb|fb;s.b|=c
  s.k&=~tb
  if kg:s.k|=fb
  s.k|=ck
  s.q=q
 def ev(s):
  sc=0;n=0;k=s.k
  for x,v in((s.b,1),(s.w,-1)):
   m=x
   while m:
    l=m&-m;i=l.bit_length()-1;m^=l;n+=1
    kg=k&l
    sc+=v*((167-abs(i//4-3)-abs((i%4)*2+i//4%2-3))if kg else 100+7*(i//4 if v>0 else 7-i//4))
  if n<=10:sc=sc*5//4
  return[sc,-sc][s.s]
 def os(s,i,p):
  m=s.mv[p][i]
  return s.cp[p][i].bit_count()*20+15*(m>>10&1)+(1000 if m==s.tm else 0)
 def sr(s,d,a,be,p):
  s.nn+=1
  if s.nn>s.lim:raise X
  key=(s.b,s.w,s.k,s.s)
  e=s.tt.get(key)
  if e and e[0]>=d:
   if e[2]==0:return e[1]
   if e[2]==1:a=max(a,e[1])
   if e[2]==2:be=min(be,e[1])
   if a>=be:return e[1]
  n=s.gn(p)
  if n==0:return -99999+p
  if d<=0 and not s.cp[p][0]:return s.ev()
  s.tm=e[3] if e else 0
  o=sorted(range(n),key=lambda i:-s.os(i,p))
  bs=-99999;bm=0;fl=2
  for i in o:
   m=s.mv[p][i]
   s.mk(m,s.cp[p][i],p);v=-s.sr(d-1,-be,-a,p+1);s.un()
   if v>bs:bs=v;bm=m
   if bs>a:a=bs;fl=0
   if a>=be:fl=1;break
  s.tt[key]=(d,bs,fl,bm)
  return bs
 def rt(s,ms,md,cp):
  best=ms[0][0]
  s.nn=0
  s.lim=BG[-1][1]
  for d in range(2,md+1):
   try:
    a=-99999;bd=best
    for m,c,_,_ in ms:
     s.mk(m,c,0);v=-s.sr(d-1,-99999,-a,1);s.un()
     if v>a:a=v;bd=m
    best=bd
   except X:break
  while s.st:s.un()
  return best
 def mp(t):
  sq=[(r:=int(t[i+1])-1)*4+(ord(t[i])-97-r%2)//2 for i in range(0,len(t),2)]
  c=0
  for a,b in zip(sq,sq[1:]):
   if abs(a//4-b//4)==2:
    for d in range(4):
     m=NB[a][d]
     if m>=0 and NB[m][d]==b:c|=1<<m
  return sq[0],sq[-1],c
BG=((0,9000),)
mp=E.mp
def post(p,b):
 q=R.Request(U+p,json.dumps(b).encode(),{"content-type":"application/json"})
 return json.load(R.urlopen(q))
def main():
 e=E()
 while 1:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   e.sp(g["position"])
   n=e.gn(0)
   if n==1:pa=e.ph[0][0]
   else:
    ms=[(*z,0,0)for z in zip(e.mv[0],e.cp[0])]
    m=e.rt(ms,12,400)
    pa=e.ph[0][e.mv[0].index(m)]
   g=post("/move",{"game":g["game"],"move":"".join(chr(97+(j%4)*2+j//4%2)+str(j//4+1)for j in pa)})
  print("game",g['game'],g['outcome'],g['reason'],file=sys.stderr)
if __name__=="__main__":main()
