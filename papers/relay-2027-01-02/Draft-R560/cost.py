"""Finite cost comparison for the five-door fold. Standard library, integer intervals."""
from fractions import Fraction as F
from math import isqrt, factorial
from itertools import combinations_with_replacement
from collections import Counter
if not __debug__: raise RuntimeError("Enable assertions")
B=10**28
class Box:
    def __init__(self,a,b):
        assert type(a)==type(b)==int and a<=b
        self.l,self.h=a,b
    def __neg__(self):
        return Box(-self.h,-self.l)
    def __add__(self,x):
        x=box(x)
        return Box(self.l+x.l,self.h+x.h)
    __radd__=__add__
    def __sub__(self,x):return self+-box(x)
    def __rsub__(self,x):return box(x)+-self
    def __mul__(self,x):
        x=box(x)
        t=[a*b for a in (self.l,self.h) for b in (x.l,x.h)]
        return Box(min(t)//B,-(-max(t)//B))
    __rmul__=__mul__
    def __truediv__(self,x):
        x=box(x)
        assert x.l>0
        return self*Box(B*B//x.h,-(-B*B//x.l))
    def sqrt(self):
        assert self.l>0
        return Box(isqrt(B*self.l),isqrt(B*self.h)+1)
    def log(self):
        x=self
        for _ in range(4):
            x=x.sqrt()
        t=(x-1)/(x+1)
        assert 5*max(abs(t.l),abs(t.h))<=B
        v=t*t
        q=t
        value=t
        for j in range(3,25,2):
            q=q*v
            value=value+q/j
        err=box(F(32,25*5**25)*F(25,24)).h
        return 32*value+Box(-err,err)
def box(x):
    if isinstance(x,Box):return x
    if isinstance(x,int):return Box(B*x,B*x)
    assert isinstance(x,F)
    return Box((B*x).__floor__(),(B*x).__ceil__())

# cos(2pi/5) and sin(2pi/5) from radicals.
# Use 1/15 = 2/5 - 1/3. Build all 15 powers and enclose their real parts.
def mul(x,y):
    a,b=x
    c,d=y
    return (a*c-b*d,a*d+b*c)
def cosines():
    c=(box(5).sqrt()-1)/4
    s=(1-c*c).sqrt()
    z=mul(mul((c,s),(c,s)),(box(F(-1,2)),-box(3).sqrt()/2))
    p=(box(1),box(0))
    out=[]
    for _ in range(15):
        out.append(p[0])
        p=mul(p,z)
    assert p[0].l<=B<=p[0].h and p[1].l<=0<=p[1].h
    return out
cos=cosines()
def cost(a):
    # p=sum z, c=(5 sum z^2 - p^2)/4. Use integer coefficients.
    P=Counter(a)
    C=Counter()
    for j in a:
        C[(2*j)%15]+=5
        for k in a:C[(j+k)%15]-=1
    def norm(x):
        u=v=0
        for j,b in x.items():
            for k,d in x.items():
                y=cos[(j-k)%15]
                s,t=b*d*y.l,b*d*y.h
                u+=min(s,t);v+=max(s,t)
        return Box(u,v)
    r=norm(P)
    b=(25-r)/4
    w=2-3*r/25
    c2=norm(C)/16
    a0=box(F(41,20))
    t=w*w
    R=(t*t+2*t*b+c2).sqrt()
    det=a0*a0+(2*a0*w*(2*(t+b+R)).sqrt()+4*t)/R
    return -det.log()

def main():
    n=15
    group=n**4
    counts=[0,0,0]
    sums=[box(0),box(0),box(0)]
    for t in combinations_with_replacement(range(n),4):
        # Permute these four entries and condition on the first.
        c=Counter(t);mult=factorial(4)
        for v in c.values():mult//=factorial(v)
        z=cost((0,)+t)
        for j,v in c.items():
            assert (mult*v)%4==0
            copies=mult*v//4
            counts[j%3]+=copies
            sums[j%3]=sums[j%3]+copies*z
    assert counts==[group//3]*3
    uniform=sum(sums)/group
    restricted=sums[0]/counts[0]
    delta=restricted-uniform
    assert delta.h*10**6 < -19*B and delta.l*10**6 > -20*B
    def show(x):return (x.l*10**12//B,-(-x.h*10**12//B))
    print('Ordered record pairs include the diagonal. Bounds in units of 1e-12.')
    print('Records',group,'difference residues',*counts)
    print('Full grid cost per ordered pair',*show(uniform))
    print('Restricted grid cost per ordered pair',*show(restricted))
    print('Restricted minus full',*show(delta))
    print('Frequency 5 averaged on finite grid',*show(delta/2))
    print('Strict advantage confirmed in (19,20) times 1e-6 per ordered pair.')
if __name__=='__main__':main()
