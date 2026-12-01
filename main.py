import json,os,random,urllib.request as u
E=os.getenv("MAKEFUN_ENV_URL") or exit("no env")
def P(p,b):
 r=u.Request(E+p,data=json.dumps(b).encode())
 try:
  with u.urlopen(r) as x:return json.load(x)
 except u.HTTPError as e:exit(e.code)
ST=[-1]*128;JM=[-1]*128
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  a=1-2*(d>1);b=2*(d&1)-1
  r1=r+a;f1=f+b
  if(r1&~7|f1&~7)==0:ST[q*4+d]=r1*4+(f1>>1)
  r2=r1+a;f2=f1+b
  if(r2&~7|f2&~7)==0:JM[q*4+d]=r2*4+(f2>>1)
MP=[ord(c)-104 for c in 'gplphhhgimmjlooknrrosvvrwxxxhhhg']
KP=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6)
A=100;G=200;M=100000;N=16000;DR=((0,1),(2,3),(0,3))
R=random.Random(1)
Z=[[R.getrandbits(64) for _ in range(32)] for _ in range(4)]
ZS=R.getrandbits(64)
S=[0]*10;T={};KH=[0]*1280;ND=[0,0,0];UD=[]
def V(s,k,q):
 v=G+KP[q] if k else A+MP[q if s==0 else 31-q]
 return -v if s else v
def J(f0,q,k,a,b,o,t,c,O):
 y=0
 for d in range(a,b+1):
  l=JM[q*4+d]
  if l<0 or o>>l&1 or not t>>ST[q*4+d]&1:continue
  m=ST[q*4+d];y=1;w=c|(1<<m)
  if not k and (l>>2)==7-7*S[3]:O.append((f0,l,w,1))
  else:J(f0,l,k,a,b,o&~(1<<m),t&~(1<<m),w,O)
 if not y and c:O.append((f0,q,c,0))
def g():
 B,W,K,s=S[0],S[1],S[2],S[3];u=(B,W)[s];h=B+W-u;o=B|W;O=[];m=u
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b;k=K>>q&1
  a,z=DR[2 if k else s]
  J(q,q,k,a,z,o^b,h,0,O)
 if O:return O
 m=u
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b;k=K>>q&1
  a,z=DR[2 if k else s]
  for d in range(a,z+1):
   t=ST[q*4+d]
   if t>=0 and not o>>t&1:O.append((q,t,0,not k and (t>>2)==7-7*s))
 return O
def mk(v):
 f,t,c,r=v;UD.append(S[:])
 B,W,K,s,q,e,a,n,h,p=S;bf=1<<f;bt=1<<t;k=K>>f&1
 h^=Z[s*2+k][f];h^=Z[s*2+(k or r)][t];e-=V(s,k,f);e+=V(s,k or r,t);a+=100-200*s if r else 0;z=c
 while z:
  b=z&-z;j=b.bit_length()-1;z^=b;y=K>>j&1
  h^=Z[(1-s)*2+y][j];e-=V(1-s,y,j);w=G if y else A;a+=w if s==0 else -w;n-=1
 if s==0:B=B^bf|bt;W&=~c
 else:W=W^bf|bt;B&=~c
 K&=~c
 if k:K=K^bf|bt
 elif r:K|=bt
 h^=ZS;S[:]=[B,W,K,s^1,0 if c else q+1,e,a,n,h,p+1]
def sc(d,al,be,pl):
 ND[0]+=1
 if ND[0]>=ND[1]>0:ND[2]=1;return 0
 if S[4]>=40:return 0
 ms=g()
 if not ms:return -M+pl
 if S[9]>=400:return 0
 if d<=0 and not ms[0][2]:
  v=S[5]+int(S[6]*(24-S[7])/96)+len(ms)*4;return v if S[3]==0 else -v
 if d<0:d=0
 kl=400-S[9];ky=S[8]^(S[4]<<40)^(kl if kl<=128 else 0)
 e=T.get(ky);tm=-1;tc=0
 if e:
  tm,tc=e[3],e[4]
  if e[0]>=d and(e[1]==1 or e[1]==2 and e[2]>=be or e[1]==3 and e[2]<=al):return e[2]
 ms.sort(key=lambda v:(v[0]==tm and v[2]==tc,v[2]>0,v[2].bit_count(),v[3],v==KH[pl*2],v==KH[pl*2+1],KH[256+v[0]*32+v[1]]),reverse=True)
 a0=al;bs=-M-1
 for v in ms:
  mk(v);s=-sc(d-1,-be,-al,pl+1);S[:]=UD.pop()
  if ND[2]:return 0
  if s>bs:bs=s;bm=v
  if s>al:al=s
  if al>=be:
   if v[2]==0 and not v[3]:
    KH[pl*2+1]=KH[pl*2];KH[pl*2]=v;KH[256+v[0]*32+v[1]]+=d*d+1
   break
 if len(T)>200000:T.clear()
 T[ky]=(d,3 if bs<=a0 else 2 if bs>=be else 1,bs,bm[0],bm[2])
 return bs
def rt(O):
 ND[0]=0;ND[2]=0;KH[:]=[0]*1280
 if len(O)==1:return O[0]
 nd=N
 for d in range(1,65):
  ND[1]=0 if d==1 else nd;al=-M-1;z=[]
  for v,tx in O:
   mk(v);s=-sc(d-1,-M-1,M+1,1);S[:]=UD.pop()
   if ND[2]:break
   z.append((s,(v,tx)));al=max(al,s)
  if ND[2]:break
  z.sort(reverse=True);O=[p for s,p in z];bs=O[0]
  if z[0][0]>=M-128:break
 return bs
def ps(t):
 q=[(ord(b)-49)*4+((ord(a)-97)>>1) for a,b in zip(t[::2],t[1::2])]
 f=q[0];w=q[-1];c=0
 for a,b in zip(q,q[1:]):
  if abs(a-b)>6:c|=1<<((a+b)//2)
 k=S[2]>>f&1;r=not k and (w>>2)==7-7*S[3]
 return ((f,w,c,r),t)
def st(p,gp):
 b=w=k=s=q=e=a=n=h=0;y=p.split()
 for i,ch in enumerate(y[0]):
  if ch=='.':continue
  z=ch<'a';o=1<<i;j=i if ch in'bB' else 31-i;v=(G+KP[j]) if z else (A+MP[j])
  if z:k|=o
  if ch in'bB':b|=o;e+=v;a+=G if z else A;h^=Z[z][i]
  else:w|=o;e-=v;a-=G if z else A;h^=Z[2+z][i]
  n+=1
 s=y[1]!='b';h^=ZS*s;q=int(y[2])
 S[:]=[b,w,k,s,q,e,a,n,h,gp]
while 1:
 D=P("/game",{})
 if D["status"]<"e":break
 while D["status"]>"v":
  st(D["position"],D["plies"]);L=D["legal_moves"];m=L[0] if len(L)==1 else rt([ps(t) for t in L])[1]
  D=P("/move",{"game":D["game"],"move":m})
