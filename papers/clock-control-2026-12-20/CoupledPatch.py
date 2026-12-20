"""Exact rank and constraint-symbol checks for CoupledPatch. No evolution solver."""
from itertools import combinations_with_replacement as cwr,product
from fractions import Fraction as Q
if not __debug__:
    raise SystemExit("Run with assertions enabled.")
I=range(4)
D=range(1,4)
S=list(cwr(D,2))
def rank(rows):
    piv={}
    for row in rows:
        v=list(map(Q,row))
        for i,r in sorted(piv.items()):
            if v[i]:
                v=[x-v[i]*y for x,y in zip(v,r)]
        if any(v):
            i=next(k for k,u in enumerate(v) if u)
            piv[i]=[x/v[i] for x in v]
    return len(piv)
def metric(pair,der):
    def g(a,b,c,d):
        return int(tuple(sorted((a,b)))==pair and tuple(sorted((c,d)))==der)
    def twice(a,b,c,d):
        return g(a,d,b,c)+g(b,c,a,d)-g(a,c,b,d)-g(b,d,a,c)
    signs=[1,-1,-1,-1]
    ric=[[sum(signs[a]*twice(a,b,a,d) for a in I) for d in I] for b in I]
    trace=sum(signs[i]*ric[i][i] for i in I)
    G=[2*ric[i][j]-(signs[i]*trace if i==j else 0) for i,j in cwr(I,2)]
    return [twice(*k) for k in product(I,repeat=4)],G
def em(a,der):
    def A(x,y,z):
        return int(a==x and tuple(sorted((y,z)))==der)
    def H(x,y,z):
        return A(z,x,y)-A(y,x,z)
    M=[H(0,0,z)-sum(H(i,i,z) for i in D) for z in I]
    return [H(*k) for k in product(I,repeat=3)],M
r=rank([metric(p,x)[0] for p in S for x in cwr(I,2)])
h=rank([em(i,x)[0] for i in D for x in cwr(I,2)])
assert (r,h)==(20,20)
gauss=[metric((2,2),(1,1))[1][:4]]+[metric(pair,(0,1))[1][:4] for pair in [(2,2),(1,2),(1,3)]]
normal=[metric(p,(0,0))[1][4:] for p in S]
assert rank(gauss)==4 and rank(normal)==6
assert all(not any(metric(p,(0,0))[1][:4]) for p in S)
assert em(1,(0,1))[1][0]!=0 and rank([em(i,(0,0))[1][1:] for i in D])==3
print("Gaussian metric two-jet image:",r,"temporal potential derivative of F image:",h)
print("Einstein constraint columns (scaled rows):",gauss)
print("Ranks of solved spatial constraints: 4 metric, 1 Maxwell. Time accelerations: 6 metric, 3 Maxwell.")
def inner(k,l):
    return k[0]*l[0]-sum(k[i]*l[i] for i in D)
def matrix(k,z):
    return [sum(z[i-1][j-1]*k[a]*k[b]*metric((i,j),(a,b))[1][t]
        for i,j in S for a,b in cwr(I,2)) for t in range(10)]
gr=[]
for t in range(1,6):
    k=(1+t*t+t**4,2*t,2*t*t,1-t*t-t**4)
    e=(0,1-t*t+t**4,-2*t**3,-2*t)
    f=(0,-2*t**3,1+t*t-t**4,-2*t*t)
    assert inner(k,k)==inner(k,e)==inner(k,f)==0
    for w in [lambda i,j:e[i]*e[j]-f[i]*f[j],lambda i,j:e[i]*f[j]+f[i]*e[j]]:
        z=[[w(i,j) for j in D] for i in D]
        assert not any(matrix(k,z))
        def term(a,b,c,d):
            return k[a]*k[c]*w(b,d)-k[b]*k[c]*w(a,d)-k[a]*k[d]*w(b,c)+k[b]*k[d]*w(a,c)
        gr.append([term(*inds) for inds in product(I,repeat=4)])
assert rank(gr)==10
lights=[]
for i,s in product(D,(-1,1)):
    k=(1,*(s*int(j==i) for j in D))
    for a in D:
        if i!=a: lights.append((k,(0,*(int(j==a) for j in D))))
lights.extend([((3,1,2,2),(0,2,-1,0)),((3,1,2,2),(0,2,0,-1))])
for k,z in lights:
    assert z[0]==0 and inner(k,k)==inner(k,z)==0
    assert not any(sum(z[i]*k[a]*k[b]*em(i,(a,b))[1][j]
        for i in D for a,b in cwr(I,2)) for j in I)
print("Ten independent Ricci-free polarizations and fourteen current-free optical amplitudes verified.")
print("Algebra only. Analytic existence uses the separate Cauchy argument.")
