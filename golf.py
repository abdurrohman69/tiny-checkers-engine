import json,os,sys,urllib.request
S=[];J=[]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);a=[];b=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+dr,f+df;a.append(x*4+(y>>1)if 0<=x<8 and 0<=y<8 and(x+y)%2==0 else-1)
  x,y=r+2*dr,f+2*df;b.append(x*4+(y>>1)if 0<=x<8 and 0<=y<8 and(x+y)%2==0 else-1)
 S.append(tuple(a));J.append(tuple(b))
D=((0,1,2,3),(2,3),(),(0,1),(0,1,2,3))
A=[0]*32;K=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 A[q]=r*r+(4 if 2<=f<=5 else 0)+(6 if r==0 else 0)-(3 if f in(0,7)else 0)
 K[q]=8-(min(r,7-r)+min(f,7-f))
x=0x9E3779B97F4A7C15
def R():
 global x;x=(x*6364136223846793005+1442695040888963407)&0xFFFFFFFFFFFFFFFF;return x
Z=[[R()for _ in range(32)]for _ in range(4)];Y=R()
def I(p):return 0 if p==1 else 1 if p==2 else 2 if p==-1 else 3
L=int(os.environ.get("CK_NODES","36000"));n=[0];t={};k=[[None,None]for _ in range(64)];h=[[0]*32 for _ in range(32)]
class E(Exception):pass
def V(b):
 s=0;m=0;c=0
 for q,p in enumerate(b):
  if p==1:s+=100+A[q];m+=100;c+=1
  elif p==2:s+=260+K[q];m+=260;c+=1
  elif p==-1:s-=100+A[31-q];m-=100;c+=1
  elif p==-2:s-=260+K[q];m-=260;c+=1
 return s+m*(24-c)//64
def C(b,q,p,s,a,u,v,o,d,w):
 y=0
 for z in d:
  i=S[q][z];l=J[q][z]
  if i<0 or l<0:continue
  g=b[i]
  if g and g*s<0 and b[l]==0:
   y=1;b[l]=p;b[q]=0;b[i]=0;a.append(l);u.append(i);v.append(g)
   if w and((s>0 and l>=28)or(s<0 and l<4)):o.append((tuple(a),tuple(u),tuple(v)))
   else:C(b,l,p,s,a,u,v,o,d,w)
   a.pop();u.pop();v.pop();b[l]=0;b[q]=p;b[i]=g
 if not y and len(a)>1:o.append((tuple(a),tuple(u),tuple(v)))
def P(b,s):
 o=[]
 for q,p in enumerate(b):
  if p*s>0:C(b,q,p,s,[q],[],[],o,D[p+2],p*p==1)
 return o
def Q(b,s):
 for q,p in enumerate(b):
  if p*s>0:
   for z in D[p+2]:
    w=S[q][z]
    if w>=0 and b[w]==0:return 1
 return 0
def G(b,s):
 c=P(b,s)
 if c:return c,1
 o=[]
 for q,p in enumerate(b):
  if p*s>0:
   for z in D[p+2]:
    w=S[q][z]
    if w>=0 and b[w]==0:o.append(((q,w),(),()))
 return o,0
def M(b,v,s,z):
 a,u,w=v;f=a[0];e=a[-1];p=b[f];z^=Z[I(p)][f]
 for c,g in zip(u,w):b[c]=0;z^=Z[I(g)][c]
 b[f]=0
 if p*p==1 and((s>0 and e>=28)or(s<0 and e<4)):p=2 if s>0 else-2
 b[e]=p;z^=Z[I(p)][e];z^=Y;return p,z
def U(b,v,s,o,z):
 a,u,w=v;f=a[0];e=a[-1];p=b[e];z^=Z[I(p)][e];b[e]=0
 for c,g in zip(u,w):b[c]=g;z^=Z[I(g)][c]
 b[f]=o;z^=Z[I(o)][f];z^=Y;return z
def O(v,w,y):
 def F(m):
  s=100000 if m==w else 0
  for g in m[2]:s+=abs(g)*10
  if k[y][0]==m:s+=5000
  elif k[y][1]==m:s+=4000
  return -(s+h[m[0][0]][m[0][-1]])
 v.sort(key=F);return v
def F(b,s,d,a,e,y,z,c=0):
 n[0]+=1
 if n[0]>L:raise E()
 if c>=40:return 0
 q=a;w=t.get(z) if c<30 else None;g=None
 if w and w[0]>=d:
  v=w[1];j=w[2]
  if j==0:return v
  if j==1 and v>a:a=v
  elif j==2 and v<e:e=v
  if a>=e:return v
  g=w[3]
 if d<=0:
  m=P(b,s)
  if not m:
   if not Q(b,s):return -100000+y
   return V(b)*s
  o=V(b)*s
  if o>=e:return e
  if o>a:a=o
  if y>40:return a
  v=m;B=1
 else:
  v,B=G(b,s)
  if not v:return -100000+y
 O(v,g,y);X=-10**9;N=v[0]
 for i,m in enumerate(v):
  o=b[m[0][0]];p,z=M(b,m,s,z);H=d-1
  if d>=3 and i>=3 and not m[1] and not B:H=d-2
  r=-F(b,-s,H,-e,-a,y+1,z,0 if m[1]else c+1)
  if H<d-1 and r>a:r=-F(b,-s,d-1,-e,-a,y+1,z,0 if m[1]else c+1)
  z=U(b,m,s,o,z)
  if r>X:X=r;N=m
  if r>a:a=r
  if a>=e:
   if not m[1]:
    if k[y][0]!=m:k[y][1]=k[y][0];k[y][0]=m
    h[m[0][0]][m[0][-1]]+=d*d
   break
 if X<=q:j=2
 elif X>=e:j=1
 else:j=0
 if abs(X)<90000 and c<30:t[z]=(d,X,j,N)
 return X
def W(b,s,z,c=0):
 v,B=G(b,s)
 if len(v)==1:return v[0]
 global L
 L=14000 if sum(1 for p in b if p)<=8 else 32000
 n[0]=0;X=v[0];A=10**9
 for d in range(2,11):
  try:
   O(v,None,0);v.remove(X);v.insert(0,X);Y=X;Z=-A
   for i,m in enumerate(v):
    o=b[m[0][0]];p,z=M(b,m,s,z)
    if i==0:r=-F(b,-s,d-1,-A,-Z,1,z,0 if m[1]else c+1)
    else:
     r=-F(b,-s,d-1,-Z-1,-Z,1,z,0 if m[1]else c+1)
     if r>Z:r=-F(b,-s,d-1,-A,-Z,1,z,0 if m[1]else c+1)
    z=U(b,m,s,o,z)
    if r>Z:Z=r;Y=m
   X=Y
  except E:break
 return X
def H(o):
 p=o.split();m={'.':0,'b':1,'B':2,'w':-1,'W':-2};b=[m[c]for c in p[0]];s=1 if p[1]=='b'else-1;z=0
 for q,x in enumerate(b):
  if x:z^=Z[I(x)][q]
 if s<0:z^=Y
 v=W(b,s,z,int(p[2]));return"".join("abcdefgh"[(q&3)*2+((q>>2)&1)]+str((q>>2)+1)for q in v[0])
U2=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set")
def T(a,y):
 q=urllib.request.Request(U2+a,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(q)as r:return json.load(r)
while 1:
 g=T("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  m=H(g["position"])
  if m not in g["legal_moves"]:m=g["legal_moves"][0]
  g=T("/move",{"game":g["game"],"move":m})
