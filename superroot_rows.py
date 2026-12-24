from formulas import number
from collections import deque
from math import lcm
def advance(s,mask,end):
 m=len(s); active=[i for i in range(m) if mask>>i&1]
 idx={x:j for j,x in enumerate(sorted({-1}|(set(s)-{0})))}
 old=len(idx);root=idx[-1];new={i:old+j for j,i in enumerate(active)}
 adj=[[] for _ in range(old+len(active))]
 def e(a,b):adj[a].append(b);adj[b].append(a)
 for i in active:
  if end:e(root,new[i])
  if s[i]:e(idx[s[i]],new[i])
  if (i+1)%m in new:e(new[i],new[(i+1)%m])
 seen=[None]*len(adj);c=0
 for i in range(len(adj)):
  if seen[i] is not None:continue
  st=[i];seen[i]=i;z=0;degree=0
  while st:
   a=st.pop();z+=1;degree+=len(adj[a])
   for b in adj[a]:
    if seen[b] is None:seen[b]=i;st.append(b)
  if degree!=2*(z-1):return None
 rep={seen[root]:-1};out=[];c=0
 for i in range(m):
  if i not in new:out.append(0);continue
  r=seen[new[i]]
  if r not in rep:c+=1;rep[r]=c
  out.append(rep[r])
 return tuple(out)
def calc(m):
 top={s:m-u.bit_count() for u in range(1<<m) if (s:=advance((0,)*m,u,True)) is not None}
 ids={s:i for i,s in enumerate(top)};q=deque(top);E=[];F=[]
 while q:
  s=q.popleft();assert ids[s]==len(E);arcs=[];f=m
  for u in range(1<<m):
   t=advance(s,u,False);w=m-u.bit_count()
   if t is None:continue
   if t not in ids:ids[t]=len(ids);q.append(t)
   arcs.append((ids[t],w))
   if w<f and advance(s,u,True) is not None:f=w
  E.append(arcs);F.append(f)
 N=len(E);V=[10**9]*N
 for s,w in top.items():V[ids[s]]=w
 hist={};vals=[]
 for n in range(2,501):
  val=min(v+f for v,f in zip(V,F));assert val==number(m,n),(m,n,val);vals.append(val)
  base=min(V);key=tuple(v-base if v<10**9 else 10**9 for v in V)
  if key in hist:
   s,h=hist[key];p=n-s;inc=base-h
   for k in range(n,n+lcm(p,12)+24):
    assert number(m,k+p)==number(m,k)+inc
   print(m,N,sum(map(len,E)),s,p,inc,'PASS',flush=True);return
  hist[key]=(n,base);W=[10**9]*N
  for i,vi in enumerate(V):
   if vi>=10**9:continue
   for j,w in E[i]:W[j]=min(W[j],vi+w)
  V=W
 raise AssertionError((m,'no period'))
for m in range(3,9):calc(m)
