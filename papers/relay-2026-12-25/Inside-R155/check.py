"""Exact tests of spectral moments, plus a numerical illustration. Python 3 standard library."""
from fractions import Fraction as F
from itertools import combinations, product
from math import hypot

def kron(x,y):
    return [[a*b for a in row for b in line] for row in x for line in y]

def mul(x,y):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*y)] for row in x]

def lin(terms):
    return [[sum(c*m[i][j] for c,m in terms) for j in range(8)] for i in range(8)]

def tr(m):
    return F(sum(row[i] for i,row in enumerate(m)),len(m))

I=[[1,0],[0,1]]
Z=[[1,0],[0,-1]]
X=[[0,1],[1,0]]
U=kron(kron(I,I),I)
C=[kron(kron(X,I),I),kron(kron(Z,X),I),kron(kron(Z,Z),X)]
M=kron(kron(Z,Z),Z)
for a,b in product(C+[M],repeat=2):
    assert lin([(1,mul(a,b)),(1,mul(b,a))]) == lin([(2*int(a==b),U)])

def mat(p,m,z,mu,change=0):
    # Nonorthogonal chart. Same slope change for all components of this block.
    x,y,w=(a+b for a,b in zip(p,z))
    return lin([(mu+2*p[0]-p[1],U),(m,M),(3*x+y+change*y,C[0]),
                (4*y-w,C[1]), (5*w,C[2])])

def obs(p,setting):
    # Direct sum of two equal dimension blocks. Trace computed without diagonalising.
    h=[mat(p,m,setting[0],setting[1],setting[2]*i) for i,m in enumerate(setting[3])]
    center=sum(map(tr,h))/len(h)
    a=[lin([(1,b),(-center,U)]) for b in h]
    a2=[mul(t,t) for t in a]
    v2=sum(map(tr,a2))/len(h)
    v4=sum(tr(mul(t,t)) for t in a2)/len(h)
    return center,v2,v4-v2*v2

o=(0,0,0)
axes=[(1,0,0),(0,1,0),(0,0,1)]
def add(x,y,t=1):
    return tuple(a+t*b for a,b in zip(x,y))

grid=[o]+[add(o,a,t) for a in axes for t in (-2,-1,1,2)]
grid+=[add(a,b,t) for a,b in combinations(axes,2) for t in (1,-1)]
assert len(set(grid))==19
good=((1,-1,0),1,0,(4,7))
wave=(o,0,0,(0,0))
bad=((1,-1,0),1,1,(4,7))
def scan(setting):
    v={p:obs(p,setting) for p in grid}
    tilt=tuple(v[a][0]-v[o][0] for a in axes)
    diag=tuple((v[a][1]+v[add(o,a,-1)][1])/2-v[o][1] for a in axes)
    mixed=tuple((v[add(a,b)][1]-v[add(a,b,-1)][1]-2*(v[b][1]-v[o][1]-diag[j]))/4
        for i,a in enumerate(axes) for j,b in enumerate(axes) if i<j)
    return tilt,diag,mixed,sum(t[2]!=v[o][2] for t in v.values())

g,w,d=map(scan,[good,wave,bad])
assert g==w==((2,-1,0),(9,17,26),(3,0,-4),0) and d[-1]>0
print("Three dimensions, 19 settings, 16 signed bands per setting.")
print("Both models give tilt 2,-1,0. G diagonal 9,17,26. Off diagonal 3,0,-4.")
print("Shear changed in one block. Variance differs from origin at",d[-1],"settings.")
for p in product(range(-1,2), repeat=3):
    x,y,z=add(p,good[0])
    a,b,c=obs(p,good)
    assert a==1+2*p[0]-p[1] and b==(3*x+y)**2+(4*y-z)**2+(5*z)**2+F(65,2)
    assert c==F(33**2,4)
print("27 checks of every centered moment used by the test in the offset model.")

def slow(t):
    return sorted((4+4*t*t,7+4*t*t))
def switch(t):
    return sorted((4+7*t*t,7+t*t))
for t in [-1,0,1]:
    assert slow(t)==switch(t)
assert slow(2)!=switch(2)
print("Squared energies at r=2. Equal speeds",slow(2),"unequal",switch(2))
# Three-axis challenge. Both forms are positive definite by strict diagonal dominance.
def split(x,y,z):
    return sorted((4+4*(x*x+y*y+z*z)+3*x*y,7+4*(x*x+y*y+z*z)-3*x*y))
miss=[p for p in grid if split(*p)!=[4+4*sum(a*a for a in p),7+4*sum(a*a for a in p)]]
assert miss==[(1,-1,0)]
print("A pair of different cones passes 18 complete spectra and fails at",miss[0])

def defect(r,d):
    return hypot(1,3*r+d)-hypot(1,r+d)-2*hypot(1,r-d)

for d in (.01,.05,.1,.25):
    # Bracket a sign change. No monotonicity inference from bisection is needed.
    low,high=0.,100.
    assert defect(low,d)<0<defect(high,d)
    for _ in range(38):
        mid=(low+high)/2
        if defect(mid,d)>0:high=mid
        else:low=mid
    assert defect(low,d)<=0<=defect(high,d)
    print(f"Irreducible offset {d:.2f} changes sign near {mid:.6f}. Limit {2*d:.2f}.")
    for i in range(101):
        r=F(i,10)
        delta=F(str(d))
        v=[(r+s*delta)**2+1 for s in (-1,1)]
        assert (v[0]-v[1])**2/4==4*r*r*delta**2
print("404 exact variance checks in the irreducible example.")
print("PASS")
