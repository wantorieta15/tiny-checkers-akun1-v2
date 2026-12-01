import json as j,os,sys,urllib.request as q
B=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set")
D=((1,-1),(1,1),(-1,-1),(-1,1))
def _(r,f):return r*4+(f-(r&1))//2 if 0<=r<8 and 0<=f<8 else 32
S,L,M,K=[],[],[],[]
for s in range(32):
 r,f=s//4,(s%4)*2+(s//4)%2
 S.append([_(r+a,f+b) for a,b in D]);L.append([_(r+2*a,f+2*b) for a,b in D])
 u=(7-abs(2*f-7))//2;M.append((0,2,4,6,9,12,16,0)[r]+u+(4 if r==0 else 0));K.append(u)
Z=(M,K,[M[(7-s//4)*4+s%4]for s in range(32)],[K[(7-s//4)*4+s%4]for s in range(32)])
N=[chr(97+(s%4)*2+(s//4)%2)+str(s//4+1)for s in range(32)]
class X(Exception):pass
class E:
 T={};O=0
 def call(s,p,b):
  r=q.Request(B+p,data=j.dumps(b).encode(),headers={"content-type":"application/json"})
  try:
   with q.urlopen(r)as w:return j.load(w)
  except Exception:sys.exit(p)
 def choose(s,b,sd,m):
  T=s.T;C=[0];P=30000 if s.O<3e7 else 10000
  def moves(bd,si):
   o=1 if si==0 else 3;C=[];Q=[]
   def J(i,p,t,v,pc,d):
    f=0
    for e in d:
     a=S[i][e];l=L[i][e];x=bd[a]
     if x and (x>2)==(si==0) and not bd[l]:
      f=1;bd[i]=0;bd[a]=0;bd[l]=pc
      if pc==o and (l>27 if si==0 else l<4):C.append((v+105,p+(l,),t+(a,)))
      else:J(l,p+(l,),t+(a,),v+100+(5 if x%2==0 else 0),pc,d)
      bd[l]=0;bd[a]=x;bd[i]=pc
    if not f and t:C.append((v,p,t))
   for i,pc in enumerate(bd):
    if pc in(o,o+1):
     d=(0,1,2,3)if pc==o+1 else((0,1)if si==0 else(2,3))
     J(i,(i,),(),0,pc,d)
     if not C:
      z=Z[pc-1]
      for e in d:
       a=S[i][e]
       if not bd[a]:Q.append(((10 if pc==o and(a>27 if si==0 else a<4)else 0)+z[a]-z[i],(i,a),()))
   return C,Q
  def ev(bd,si):
   d=0;n=0;v=0
   for i,pc in enumerate(bd[:32]):
    if pc:
     n+=1
     if pc<3:
      d+=(100,160)[pc==2];d+=Z[pc-1][i]
      if pc==1:v+=2*(not bd[S[i][0]])+2*(not bd[S[i][1]])
     else:
      d-=(100,160)[pc==4];d-=Z[pc-1][i]
      if pc==3:v-=2*(not bd[S[i][2]])-2*(not bd[S[i][3]])
   d+=v;d+=d*(24-n)//20
   return d+3 if si==0 else 3-d
  def apply(bd,h,t):
   c=bytearray(bd);pc=c[h[0]];c[h[0]]=0
   for x in t:c[x]=0
   e=h[-1];c[e]=2 if pc==1 and e>27 else 4 if pc==3 and e<4 else pc
   return c
  def qui(bd,si,a,be,p):
   C[0]+=1
   if C[0]>P:raise X
   c,q=moves(bd,si)
   if c==[]==q:return p-10000
   v=ev(bd,si)
   if v>=be:return be
   if v>a:a=v
   if not c:return a
   if len(c)>1:c.sort(reverse=True)
   for _,h,t in c:
    v=-qui(apply(bd,h,t),1-si,-be,-a,p+1)
    if v>a:a=v
    if a>=be:return a
   return a
  def search(bd,si,d,a,be,p):
   C[0]+=1
   if C[0]>P:raise X
   if d<=0:return qui(bd,si,a,be,p)
   c,q=moves(bd,si)
   if c==[]==q:return p-10000
   ms=c or q;k=bytes(bd)+bytes((si,));e=T.get(k)
   if e and e[0]>=d:
    if e[2]==0:return e[1]
    if e[2]==1:a=max(a,e[1])
    else:be=min(be,e[1])
    if a>=be:return e[1]
   if e:
    for j,x in enumerate(ms):
     if x[1]==e[3]:ms[j]=(x[0]+10000,)+x[1:];break
   if len(ms)>1:ms.sort(reverse=True)
   o=a;w=None
   for _,h,t in ms:
    v=-search(apply(bd,h,t),1-si,d-1,-be,-a,p+1)
    if v>a:a=v;w=h
    if a>=be:break
   if len(T)>5e5:T.clear()
   T[k]=(d,a,1 if a>=be else(0 if a>o else 2),w)
   return a
  o=m[0][1]
  try:
   for d in range(1,64):
    a=-10001;w=None;z=[]
    for _,h,t in m:
     v=-search(apply(b,h,t),1-sd,d-1,-10001,-a,1)
     z.append((v,h,t))
     if v>a:a=v;w=h
    if w:o=w
    m=sorted(z,reverse=True)
  except X:pass
  s.O+=C[0]
  return o
def parse_move(m):
 p=[]
 for k in range(0,len(m),2):
  n=m[k:k+2];r=int(n[1])-1;p.append(r*4+(ord(n[0])-97-(r&1))//2)
 t=[]
 for a,b in zip(p,p[1:]):
  if abs(a//4-b//4)==2:
   r=(a//4+b//4)//2;f=((a%4)*2+(a//4%2)+(b%4)*2+(b//4%2))//2;t.append(r*4+(f-(r&1))//2)
 return (0,tuple(p),tuple(t))
e=E()
while 1:
 g=e.call("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b=bytearray(33);b[32]=9
  for i,c in enumerate(g["position"].split()[0]):b[i]=(0,1,2,3,4)[".bBwW".index(c)]
  sd=0 if g["position"].split()[1]=="b" else 1
  m=[parse_move(x)for x in g["legal_moves"]]
  h=e.choose(b,sd,m);v="".join(N[i]for i in h)
  g=e.call("/move",{"game":g["game"],"move":v})
