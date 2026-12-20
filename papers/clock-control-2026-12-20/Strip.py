"""Exact three-clock strip calculation, Python 3.10+."""
from itertools import product,combinations_with_replacement as cwr
from collections import defaultdict
from math import gcd
I=range(4)
P=list(cwr(I,2))
G=((6,5,-5,-5),(6,-5,5,-5),(6,-5,-5,5))
U=(10,12,12,12)
def inside(z):
 return sum(z)%2==0 and all(abs(sum(a*b for a,b in zip(g,z)))<=12 for g in G)
def pts(t):
 s=6*t//5
 return [(t,x,y,z) for x,y,z in product(range(s-3,s+4),repeat=3) if inside((t,x,y,z))]
def p(i,j):return tuple((int(a==i)+int(a==j))%2 for a in I)
def labels(z,ij):
 return [u for u in P if p(*u)==tuple((x+y)%2 for x,y in zip(p(*ij),z))]
def add(z,i,d):
 return z[:i]+(z[i]+d,)+z[i+1:]
def clean(v):return {k:x for k,x in v.items() if x}
def gauge(u,z):
 a,b=u
 out=defaultdict(int)
 for i,j in ((a,b),(b,a)):
  for d in (-1,1):
   out[add(z,i,d),j]+=d
 return clean(out)
def rank(rows):
 piv={}
 for row in rows:
  v=clean(row)
  while v:
   k=min(v)
   if k not in piv:
    piv[k]=v
    break
   q=piv[k];a,b=v[k],q[k]
   w=clean({c:b*v.get(c,0)-a*q.get(c,0) for c in v.keys()|q.keys()})
   g=gcd(*w.values()) or 1
   v={c:x//g for c,x in w.items()}
 return len(piv)
def single(i,j,lo,hi):
 V=[gauge(u,z) for t in range(lo,hi+1) for z in pts(t) for u in labels(z,(i,j))]
 return len(V),len(V)-rank(V)

def kernel(rows):
 piv={}
 out=[]
 for key,row in rows:
  v=clean(row)
  q={key:1}
  while v:
   k=min(v)
   if k not in piv:
    piv[k]=v,q
    break
   w,p=piv[k]
   a,b=v[k],w[k]
   v=clean({c:b*v.get(c,0)-a*w.get(c,0) for c in v.keys()|w.keys()})
   q=clean({c:b*q.get(c,0)-a*p.get(c,0) for c in q.keys()|p.keys()})
   g=gcd(*v.values(),*q.values()) or 1
   if g!=1:
    v={c:x//g for c,x in v.items()}
    q={c:x//g for c,x in q.items()}
  if not v:out.append(q)
 return out

def inner_gate(ij):
 # Rows of gauge operator restricted to controls at times 2,...,8.
 # The boundary step coordinates at times 1,2,8,9 are retained.
 near=[];gap=[]
 for t in range(1,10):
  for z in pts(t):
   for u in labels(z,ij):
    row={k:x for k,x in gauge(u,z).items() if 2<=k[0][0]<=8}
    (gap if 3<=t<=7 else near).append(row)
 r=rank(near)
 R=rank(near+gap)
 assert R==r+len(gap)
 return len(near),r,len(gap),R

def projection(ij,z,u):
 # Coefficients of a given input symmetric component with displacement z.
 v={}
 for i,j in (ij,ij[::-1]) if ij[0]!=ij[1] else (ij,):
  for s in (-1,1):
   v[add(z,i,s),j,u]=s
 return v

def block(ij):
 X=[((z,u),gauge(u,z)) for t in range(-2,3) for z in pts(t) for u in labels(z,ij)]
 B=kernel(X)
 assert len(X)-rank(v for k,v in X)==len(B)==rank(B)
 cols=[]
 for v in B:
  c=defaultdict(int)
  for (z,u),n in v.items():
   for k,x in projection(ij,z,u).items():c[k]+=n*x
  cols.append(clean(c))
 return len(X),cols

def single_generator(a,d):
 # H_{ia,ja} translated by d. Set all scales to one.
 def orientation(i):
  q=(i,a)+tuple(k for k in I if k not in (i,a))
  return (-1)**sum(q[r]>q[s] for r,s in P),q[2:]
 v=defaultdict(int)
 for ij in P:
  i,j=ij
  if a in ij:continue
  s,(k,l)=orientation(i)
  t,(m,n)=orientation(j)
  for b,c,r,h,w in ((k,n,l,m,1),(k,m,l,n,-1),(l,n,k,m,-1),(l,m,k,n,1)):
   for x,y in product((-1,1),repeat=2):
    z=add(add(d,b,x),c,y)
    u=tuple(sorted((r,h)))
    assert inside(z) and -2<=z[0]<=2 and u in labels(z,ij)
    v[ij,z,u]+=s*t*w*x*y
 out=defaultdict(int);grad=defaultdict(int)
 for (ij,z,u),m in v.items():
  for k,x in projection(ij,z,u).items():out[k]+=m*x
  for k,x in gauge(u,z).items():grad[ij,k]+=m*x
 assert not any(out.values()) and not any(grad.values())
 return clean(v)

def run():
 print("Offsets at doubled times 0 through 9:",[len(pts(t)) for t in range(10)])
 print("component, gate (boundary count, boundary rank, gap count, full rank), block count, block gauge rank, free")
 cols=[]
 for ij in P:
  a=inner_gate(ij)
  n,B=block(ij)
  print(ij,a,n,n-len(B),len(B))
  cols.extend(B)
 assert len(cols)==100 and rank(cols)==94
 print("Global output divergence: rank 94 on 100 gauge-invariant row coefficients.")
 gens=[single_generator(a,(0,)*4) for a in I]
 gens.extend(single_generator(0,(s,)*4) for s in (2,-2))
 assert rank(gens)==6
 for a,b in zip(gens,gens[:4]+gens[4:][::-1]):
  for (ij,z,u),m in a.items():
   assert (1+(ij[0]!=ij[1]))*m==(1+(u[0]!=u[1]))*b[u,tuple(-x for x in z),ij]
 print("Six independent contractions. Transposition fixes four and exchanges the shifted pair.")

if __name__=="__main__":
 if not __debug__: raise SystemExit('Enable assertions.')
 run()
