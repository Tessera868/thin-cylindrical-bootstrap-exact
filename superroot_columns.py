from formulas import number
from collections import deque
from math import lcm,gcd
def solve_graph(adj,out):
 labels=[None]*len(adj)
 for i in range(len(adj)):
  if labels[i] is not None:continue
  q=[i];labels[i]=i;z=degree=0
  while q:
   a=q.pop();z+=1;degree+=len(adj[a])
   for b in adj[a]:
    if labels[b] is None:labels[b]=i;q.append(b)
  if degree!=2*(z-1):return
 rem={labels[0]:-1};c=0;S=[]
 for i in out:
  if i is None:S.append(0);continue
  l=labels[i]
  if l not in rem:c+=1;rem[l]=c
  S.append(rem[l])
 return tuple(S)
def add(adj,a,b):
 adj[a].append(b);adj[b].append(a)
def setup(n,u,v):
 adj=[[] for _ in range(2*n+1)]
 for z,mask in enumerate((u,v)):
  for j in range(n):
   k=1+z*n+j
   if mask>>j&1:
    if j==0 or j==n-1:add(adj,0,k)
    if j+1<n and mask>>(j+1)&1:add(adj,k,k+1)
 for j in range(n):
  if u>>j&1 and v>>j&1:add(adj,1+j,1+n+j)
 return solve_graph(adj,[1+z*n+j if mask>>j&1 else None for z,mask in enumerate((u,v)) for j in range(n)])
def advance(n,s,u):
 idx={x:i for i,x in enumerate(sorted({-1}|(set(s)-{0})))}
 assert idx[-1]==0
 a=len(idx);adj=[[] for _ in range(a+n)]
 for j in range(n):
  if u>>j&1:
   if j==0 or j==n-1:add(adj,0,a+j)
   if j+1<n and u>>(j+1)&1:add(adj,a+j,a+j+1)
   if s[n+j]:add(adj,idx[s[n+j]],a+j)
 return solve_graph(adj,[idx[x] if x else None for x in s[:n]]+[a+j if u>>j&1 else None for j in range(n)])
def close(n,s):
 idx={x:i for i,x in enumerate(sorted({-1}|(set(s)-{0})))}
 adj=[[] for _ in idx]
 for j in range(n):
  if s[j] and s[n+j]:add(adj,idx[s[j]],idx[s[n+j]])
 return solve_graph(adj,[]) is not None
def calc(n):
 a,b=(3,2) if n==3 else (n+1,3);K=8
 top={}
 for u in range(1<<n):
  for v in range(1<<n):
   s=setup(n,u,v)
   if s is not None:top[s]=min(top.get(s,10**9),b*(2*n-u.bit_count()-v.bit_count())-2*a)
 ids={s:i for i,s in enumerate(top)};q=deque(top);E=[];F=[]
 while q:
  s=q.popleft();assert ids[s]==len(E);arcs=[]
  for u in range(1<<n):
   t=advance(n,s,u)
   if t is None:continue
   if t not in ids:ids[t]=len(ids);q.append(t)
   arcs.append((ids[t],b*(n-u.bit_count())-a))
  E.append(arcs);F.append(close(n,s))
 d=[0 if f else 10**9 for f in F]
 for it in range(len(d)):
  dd=[min([x]+[w+d[j] for j,w in arcs if d[j]<10**9]) for x,arcs in zip(d,E)]
  if dd==d:break
  d=dd
 else:raise AssertionError('no pot')
 assert max(d)<10**9
 assert all(d[i]<=0 for i in range(len(d)) if F[i])
 assert all(d[i]<=w+d[j] for i,arcs in enumerate(E) for j,w in arcs)
 V=[10**9]*len(E)
 for s,w in top.items():
  i=ids[s]
  if w+d[i]<=K:V[i]=w
 hist={}
 for m in range(2,301):
  if m>=3:
   val=min(v for v,f in zip(V,F) if f);assert val<=K and val==b*number(m,n)-a*m,(m,n,val)
   key=tuple(V)
   if key in hist:
    st=hist[key];p=m-st
    assert a*p%b==0
    inc=a*p//b
    for k in range(m,m+lcm(p,12)+24):assert number(k+p,n)==number(k,n)+inc
    print(n,len(E),sum(map(len,E)),st,p,inc,'pot',it,min(d),max(d),'PASS',flush=True);return
   hist[key]=m
  W=[10**9]*len(E)
  for i,vi in enumerate(V):
   if vi>=10**9:continue
   for j,w in E[i]:
    if vi+w+d[j]<=K:W[j]=min(W[j],vi+w)
  V=W
 raise AssertionError((n,'no period'))
for n in range(2,7):calc(n)
