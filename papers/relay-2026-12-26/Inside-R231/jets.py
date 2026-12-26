"""Rational degree-four metric jets, retained from R230."""
from fractions import Fraction as Q
from itertools import permutations, product
from math import prod

# Monomials use sorted tuples of coordinate indices, 0 denotes time.
class Jet(dict):
    def __init__(self,d=0):
        if isinstance(d,dict):
            super().__init__((k,Q(v)) for k,v in d.items() if v and len(k)<=4)
        else:super().__init__({():Q(d)} if d else {})
    @property
    def val(self):return self.get((),Q())
    def __add__(self,o):
        if not isinstance(o,Jet):o=Jet(o)
        z=dict(self)
        for k,v in o.items():z[k]=z.get(k,0)+v
        return Jet(z)
    __radd__=__add__
    def __neg__(self):return Jet({k:-v for k,v in self.items()})
    def __sub__(self,o):return self+(-o)
    def __rsub__(self,o):return (-self)+o
    def __mul__(self,o):
        if not isinstance(o,Jet):return Jet({k:v*o for k,v in self.items()})
        z={}
        for k,v in self.items():
            for j,w in o.items():
                if len(k)+len(j)<=4:
                    q=tuple(sorted(k+j));z[q]=z.get(q,0)+v*w
        return Jet(z)
    __rmul__=__mul__
    def d(self,i):return Jet({k[:k.index(i)]+k[k.index(i)+1:]:v*k.count(i)
                              for k,v in self.items() if i in k})
    def cut(self,r):return Jet({k:v for k,v in self.items() if len(k)<=r})
    def tp(self,r):return Jet({k:v for k,v in self.items() if k.count(0)==r})

T,X,Y,Z=[Jet({(i,):1}) for i in range(4)]
I=range(4)
J=range(1,4)
sign=[1,-1,-1,-1]
pairs=[(a,b) for a in I for b in I if a<=b]
def sg(p):return (-1)**sum(u>v for j,u in enumerate(p) for v in p[j+1:])
def M(fn):return [[fn(i,j) for j in I] for i in I]
def get(A,i,j):return A[i][j]
def mm(A,B):return M(lambda i,j:sum(A[i][l]*B[l][j] for l in I))
def det(A):return sum(sg(p)*prod(A[i][p[i]] for i in I) for p in permutations(I))
def trace(A):return sum(A[i][i] for i in I)
def lift(a):return M(lambda i,j:Jet(a[i-1][j-1]) if i*j else Jet())
def series(A,s,k):
    # A has constant one. Binomial series for A^s.
    assert A.val==1
    r=z=Jet(1)
    for j in range(k):
        z=(z*(A-1)).cut(k)*(Q(s-j)/(j+1))
        r+=z
    return r
def inverse(g):
    # Interpolate inverse at diag(1,-1,-1,-1) by a geometric series.
    z=M(lambda i,j: Jet(sign[i]*int(i==j)))
    a=M(lambda i,j:Jet(int(i==j))-sign[i]*g[i][j])
    inv=z
    for l in range(4):
        z=mm(a,z)
        inv=M(lambda i,j:inv[i][j]+z[i][j])
    return inv

def curvature(g):
    u=inverse(g)
    gam={(i,j,k):sum((g[l][j].d(k)+g[l][k].d(j)-g[j][k].d(l))*u[i][l] for l in I).cut(3)*Q(1,2)
         for i,j,k in product(I,repeat=3)}
    rm={}
    for a,b in product(I,repeat=2):
        for c in I:
            rm[a,b,c,c]=Jet()
            for d in range(c+1,4):
                r=gam[a,d,b].d(c)-gam[a,c,b].d(d)+sum(gam[a,c,l]*gam[l,d,b]-gam[a,d,l]*gam[l,c,b] for l in I)
                rm[a,b,c,d]=r.cut(2)
                rm[a,b,d,c]=-rm[a,b,c,d]
    ric=M(lambda b,d:sum(rm[a,b,a,d] for a in I))
    assert all(ric[i][j]==ric[j][i] for i,j in pairs)
    R=sum(u[i][j]*ric[i][j] for i,j in product(I,repeat=2)).cut(2)
    P=(-4*series(-det(g),Q(-1,2),2)*sum(rm[i,j,0,a]*rm[j,i,b,c]
         for a,b,c in ((1,2,3),(2,3,1),(3,1,2)) for i,j in product(I,repeat=2))).cut(2)
    return u,gam,rm,ric,R,P

