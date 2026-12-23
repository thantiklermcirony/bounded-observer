"""Exact near-end test on the full 36-bit clock and direct smaller analogues."""
from fractions import Fraction as F
from math import comb,sqrt,pi
import numpy as np
from scipy.linalg import expm
import sympy as sp
m=18
B=F(1,1024)
nu=F(1,10**8)
gamma=(B/2-F(5,4)*nu)/m
T=pi/(2*float(gamma))
upper=4*nu*58000
assert F(22,7)/(2*gamma)<58000 and upper**2+F(2,10**18)<F(54,10**7)
print("nu",nu,"gamma",gamma,"T=%.8f max missed or incorrect < 0.0000054"%T)

def edges(word,m):
    h=0
    vals=[0]
    for i,x in enumerate(word,1):
        h+=1 if x else -1
        vals.append(max(i%2,h))
    assert h==0
    out=tuple(b-a for a,b in zip(vals,vals[1:]))
    assert all(abs(z)==1 for z in out)
    return out
def nxt(w):
    for j in range(1,len(w)):
        if w[j]!=w[j-1]:
            yield w[:j-1]+(w[j],w[j-1])+w[j+1:],j
def levels(a,depth):
    s={a}
    seen=set()
    out=[]
    for i in range(depth+1):
        out.append(s)
        if i==depth:break
        seen.update(s)
        s={y for x in s for y,j in nxt(x)}-seen
    return out

start=(0,)*m+(1,)*m
end=start[::-1]
ea=edges(start,m)
eb=edges(end,m)
assert len(ea)==2*m and ea[0]==eb[0] and ea[-1]==eb[-1]
# Exact distance via prefix occupations, without enumerating the full graph.
first=[]
for i in range(-16,17):
    t=2+i%2
    k=(t+i+18)//2
    first.append(k*(k-i))
assert min(first)==36
print("Nearest physical change from initial clock at 36 raises.")
R=levels(end,17)
certificate=[]
needed=set()
for i in range(-16,17):
    n=abs(i)+1
    word=end
    route=[0]+[int(np.sign(i))*a for a in range(1,n)]
    for pos in route:
        j=m+pos
        assert word[j-1:j+1]==(1,0)
        prev=word
        word=word[:j-1]+(0,1)+word[j+1:]
    assert word in R[n]
    row=[a-b for a,b in zip(edges(prev,m),edges(word,m))]
    assert row[m+i-1:m+i+1]==[2,-2] and sum(map(abs,row))==4
    certificate.append(row)
    needed|={m+i-1,m+i}
assert len(needed)==34 and sp.Matrix(certificate).rank()==33
print("33 independent two-link equations from 17 reverse levels force one common charge on 34 links.")
assert 34>32 and sum(comb(34,i)*comb(30,32-i) for i in range(2,33))==comb(64,32)
print("Balanced two-sign sectors excluded from perfect transfer:",comb(64,32))

# Feedback on the two central links. Use the positive comparison matrix
# for the sixth moments in the units of H/gamma, in an unnormalized ladder.
eta=nu/gamma
v=4*eta
gap=2*v*v*m*m*(m*m-1)
D=m*m
p=[F(1)]+[F(0)]*6
for z in range(6):
    tmp=[x*v for x in p]
    for r in range(6):
        tmp[r+1]+=p[r]
        tmp[r]+=p[r+1]*(r+1)*(D-r)
    p=tmp
W=F(1)
L2=F(0)
for r in range(7):
    L2+=p[r]**2*W
    W*=(r+1)*(D-r)
lower=gap**2/(8*L2)
print("6th moment gap in gamma units %.12g, all-time failure floor %.10g"%(gap,lower))
# Coherent state regularization. An alternative exterior arrangement.
for sign in (1,-1):
    f=[sign]*34+[-sign]*26+[-2*sign]*4
    assert sum(f)==0
    assert sum((-1)**j*(x*x-1) for j,x in enumerate(f))==0

def direct(m,r):
    a=(0,)*m+(1,)*m
    words=[s for row in levels(a,m*m) for s in sorted(row)]
    idx={x:i for i,x in enumerate(words)}
    assert len(words)==comb(2*m,m)
    H=np.zeros((len(words),)*2)
    for w,k in idx.items():
        es=edges(w,m)
        H[k,k]=-2*r*(es[m-1]+es[m])
        for y,j in nxt(w):
            H[k,idx[y]]=sqrt(j*(2*m-j))
    assert np.array_equal(H,H.T)
    H3=H@H@H
    observed=H3[-1]@H3[-1]-H3[0]@H3[0]
    assert abs(observed-2*(4*r)**2*m*m*(m*m-1))<1e-8
    amp=expm(-1j*pi/2*H)[-1,0]
    fail=1-abs(amp)**2
    assert fail<=(4*r*pi/2)**2+1e-11
    return fail
for k in [4,6]:
    vals=[direct(k,r) for r in (0.,float(eta),0.10)]
    assert abs(vals[0])<1e-11 and 0<vals[1]<vals[2]
    print("m=%d transfer-time failures for zero, design ratio, exaggerated ratio: zero within 1e-11, %.7g, %.7g"%(k,vals[1],vals[2]))
