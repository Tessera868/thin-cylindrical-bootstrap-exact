# Column transfer preserving initial column.
from collections import deque
import math,sys
class UF:
 def __init__(self,n):self.p=list(range(n));self.r=[0]*n
 def f(self,x):
  while self.p[x]!=x:x=self.p[x]
  return x
 def add(self,a,b):
  a,b=self.f(a),self.f(b)
  if a==b or self.r[a]+self.r[b]>1:return False
  self.p[b]=a;self.r[a]+=self.r[b];return True
def get(s,N):
 d=UF(N);rep={}
 for i,x in enumerate(s):
  if x:
   if x not in rep:rep[x]=i;d.r[i]=int(x<0)
   else:d.p[i]=rep[x]
 return d
def state(d,s):
 rep={};out=[]
 for i in s:
  if i is None:out.append(0);continue
  r=d.f(i)
  if r not in rep:rep[r]=(len(rep)+1)*(-1 if d.r[r] else 1)
  out.append(rep[r])
 return tuple(out)
def setup(n,u,v):
 d=UF(2*n)
 for t,m in enumerate((u,v)):
  for j in (0,n-1):d.r[t*n+j]=int(bool(m>>j&1))
  for j in range(n-1):
   if m>>j&3==3 and not d.add(t*n+j,t*n+j+1):return
 for j in range(n):
  if u>>j&1 and v>>j&1 and not d.add(j,n+j):return
 return state(d,[t*n+j if m>>j&1 else None for t,m in enumerate((u,v)) for j in range(n)])
def step(n,s,u):
 d=get(s,3*n)
 for j in (0,n-1):d.r[2*n+j]=int(bool(u>>j&1))
 for j in range(n-1):
  if u>>j&3==3 and not d.add(2*n+j,2*n+j+1):return
 for j in range(n):
  if s[n+j] and u>>j&1 and not d.add(n+j,2*n+j):return
 return state(d,[j if s[j] else None for j in range(n)]+[2*n+j if u>>j&1 else None for j in range(n)])
def close(n,s):
 d=get(s,2*n)
 for j in range(n):
  if s[j] and s[n+j] and not d.add(j,n+j):return False
 return True
def solve(n):
 # a/b asymptotic w.r.t. circumference m.
 a,b=(3,2) if n==3 else ((n+1)//math.gcd(n+1,3),3//math.gcd(n+1,3))
 K=2*n+12;INF=10**9
 top={}
 for u in range(1<<n):
  for v in range(1<<n):
   if (s:=setup(n,u,v)) is not None:
    h=b*(2*n-u.bit_count()-v.bit_count())-2*a
    top[s]=min(top.get(s,INF),h)
 Q=deque(top);ids={s:i for i,s in enumerate(top)};T=[];F=[]
 while Q:
  s=Q.popleft();assert ids[s]==len(T)
  ts=[]
  for u in range(1<<n):
   if (t:=step(n,s,u)) is None:continue
   if t not in ids:ids[t]=len(ids);Q.append(t)
   ts.append((ids[t],b*(n-u.bit_count())-a))
  T.append(ts);F.append(0 if close(n,s) else INF)
 print('N',n,'states',len(ids),'arcs',sum(map(len,T)),flush=True)
 # compute shortest-to-closure (m>=3: first do one step)
 d=F[:]
 for it in range(len(T)):
  new=[min([d[i]]+[w+d[j] for j,w in ts if d[j]<INF]) for i,ts in enumerate(T)]
  if new==d:break
  d=new
 else:raise Exception('negative cycle?')
 assert all(d[i]<=0 for i,f in enumerate(F) if f==0)
 assert all(d[i]<=w+d[j] for i,ts in enumerate(T) for j,w in ts if d[j]!=INF)
 assert all(D<INF for D in d) # all can close after all-infected column
 print('DIST',it,min(d),max(d),flush=True)
 V=[INF]*len(T)
 for s,h in top.items():
  i=ids[s]
  if h+d[i]<=K:V[i]=h
 hist={};H=[]
 for m in range(2,501):
  if m>=3:
   h=min(v for v,f in zip(V,F) if f==0)
   assert h<=K and (h+a*m)%b==0;H.append(h)
   key=tuple(V)
   if key in hist:
    start=hist[key];print('PERIOD',start,m-start,'NORMAL',H,flush=True);return
   hist[key]=m
  W=[INF]*len(V)
  for i,v in enumerate(V):
   if v==INF:continue
   for j,w in T[i]:
    x=v+w
    if x+d[j]<=K and x<W[j]:W[j]=x
  V=W
 raise Exception('no period')
if __name__=='__main__':
 for n in map(int,sys.argv[1:]):solve(n)
