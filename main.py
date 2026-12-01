import json as j,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set")
D="abcdefgh"
A=[];J=[];I=[];U=[];K=[];W=[];V=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;a=[];l=[]
 for d,e in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+d,f+e;a.append(x*4+(y-x%2)//2 if 0<=x<8 and 0<=y<8 else 32)
  x,y=r+2*d,f+2*e;l.append(x*4+(y-x%2)//2 if 0<=x<8 and 0<=y<8 else 32)
 A.append(a);J.append(l);I.append((7-r)*4+i%4);U.append((0,2,4,6,9,12,16,0)[r]+(7-abs(2*f-7))//2+(4 if r==0 else 0));K.append((7-abs(2*f-7))//2)
for i in range(32):W.append(U[I[i]]);V.append(K[I[i]])
N=[D[(i%4)*2+i//4%2]+str(i//4+1)for i in range(32)]
Z=(U,K,W,V)
class X(Exception):pass
C=[0];L=30000;T={}
def H(p,b):
 r=u.Request(E+p,data=j.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r)as w:return j.load(w)
 except Exception as e:sys.exit(p+":"+str(e))
def B(t):
 b=bytearray(33);b[32]=9
 for i,c in enumerate(t.split()[0]):b[i]=(0,1,2,3,4)[".bBwW".index(c)]
 return b
def G(b,s):
 o=1 if s==0 else 3;C=[];Q=[]
 def D(i,p,t,v,q,d):
  f=0
  for e in d:
   a=A[i][e];l=J[i][e];x=b[a]
   if x and (x>2)==(s==0) and not b[l]:
    f=1;b[i]=0;b[a]=0;b[l]=q
    if q==o and (l>27 if s==0 else l<4):C.append((v+105,p+(l,),t+(a,)))
    else:D(l,p+(l,),t+(a,),v+100+(5 if x%2==0 else 0),q,d)
    b[l]=0;b[a]=x;b[i]=q
  if not f and t:C.append((v,p,t))
 for i,q in enumerate(b[:32]):
  if q==o or q==o+1:
   d=(0,1,2,3) if q==o+1 else ((0,1) if s==0 else (2,3))
   D(i,(i,),(),0,q,d)
   if not C:
    z=Z[q-1]
    for e in d:
     a=A[i][e]
     if not b[a]:Q.append(((10 if q==o and (a>27 if s==0 else a<4) else 0)+z[a]-z[i],(i,a),()))
 return C,Q
def F(b,s):
 d=0;n=0;v=0
 for i,q in enumerate(b[:32]):
  if q:
   n+=1
   if q<3:
    d+=100 if q==1 else 160;d+=Z[q-1][i]
    if q==1:v+=2*(not b[A[i][0]])+2*(not b[A[i][1]])
   else:
    d-=100 if q==3 else 160;d-=Z[q-1][i]
    if q==3:v-=2*(not b[A[i][2]])-2*(not b[A[i][3]])
 d+=v;d+=d*(24-n)//20
 return d+3 if s==0 else 3-d
def Y(b,h,t):
 c=bytearray(b);q=c[h[0]];c[h[0]]=0
 for x in t:c[x]=0
 e=h[-1];c[e]=2 if q==1 and e>27 else 4 if q==3 and e<4 else q
 return c
def Q(b,s,a,be,p):
 C[0]+=1
 if C[0]>L:raise X
 c,q=G(b,s)
 if not c and not q:return p-10000
 v=F(b,s)
 if v>=be:return be
 if v>a:a=v
 if not c:return a
 c.sort(reverse=True)
 for _,h,t in c:
  v=-Q(Y(b,h,t),1-s,-be,-a,p+1)
  if v>a:a=v
  if a>=be:return a
 return a
def S(b,s,d,a,be,p):
 C[0]+=1
 if C[0]>L:raise X
 if d<=0:return Q(b,s,a,be,p)
 c,q=G(b,s)
 if not c and not q:return p-10000
 m=c or q;k=bytes(b)+bytes((s,));e=T.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  else:be=min(be,e[1])
  if a>=be:return e[1]
 if e:
  for j,x in enumerate(m):
   if x[1]==e[3]:m[j]=(x[0]+10000,)+x[1:];break
 m.sort(reverse=True)
 o=a;w=None
 for _,h,t in m:
  v=-S(Y(b,h,t),1-s,d-1,-be,-a,p+1)
  if v>a:a=v;w=h
  if a>=be:break
 if len(T)>200000:T.clear()
 T[k]=(d,a,1 if a>=be else (0 if a>o else 2),w)
 return a
def P(m):
 p=[]
 for k in range(0,len(m),2):
  n=m[k:k+2];r=int(n[1])-1;p.append(r*4+(ord(n[0])-97-(r&1))//2)
 t=[]
 for a,b in zip(p,p[1:]):
  if abs(a//4-b//4)==2:
   r=(a//4+b//4)//2;f=((a%4)*2+(a//4%2)+(b%4)*2+(b//4%2))//2;t.append(r*4+(f-(r&1))//2)
 return (0,tuple(p),tuple(t))
def R(b,s,m):
 if len(m)==1:return m[0][1]
 C[0]=0;o=m[0][1]
 try:
  for d in range(1,64):
   a=-10001;w=None;z=[]
   for _,h,t in m:
    v=-S(Y(b,h,t),1-s,d-1,-10001,-a,1)
    z.append((v,h,t))
    if v>a:a=v;w=h
   if w:o=w
   m=sorted(z,reverse=True)
 except X:pass
 return o
while 1:
 g=H("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b=B(g["position"]);s=0 if g["position"].split()[1]=="b" else 1
  l=g["legal_moves"];m=[P(x)for x in l]
  h=R(b,s,m);v="".join(N[i]for i in h)
  if v not in l:v=l[0]
  g=H("/move",{"game":g["game"],"move":v})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
