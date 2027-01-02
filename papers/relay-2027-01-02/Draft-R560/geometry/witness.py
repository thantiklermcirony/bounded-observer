"""Exact tally checks and an interval certificate on the commuting phase sector.
Standard library, Python 3.10+.  Do not run with -O.
"""
from fractions import Fraction as F
from itertools import combinations,permutations
from math import isqrt
if not __debug__: raise RuntimeError("Use assertions")

def scores(q,a):
    dif=[x-y for x,y in combinations(a,2)]
    mix=[x-y+z-w for x,y,z,w in permutations(a,4) if x<z and y<w]
    return [F(sum(v%q==0 for v in l),len(l)) for l in [dif,[2*v for v in dif],mix]]
a=(0,1,2,4,7)
sums=[x+y for x,y in combinations(a,2)]
assert sorted(sums)==list(range(1,10))+[11]
assert all(scores(q,a)==[0]*3 for q in [11,13,*range(15,200)])
assert a[1]-a[0]==a[2]-a[1]
assert sorted((x-y)%11 for x,y in permutations(a,2))==sorted(list(range(1,11))*2)
print("q=11,13 or q >= 15: distinct pair sums",sorted(sums),"and zero near, twice, mixed")
print("q = 8: near, twice, mixed",*scores(8,(0,1,2,3,5)))
steps={x-y for x,y in permutations(a,2)}|{0}
states={0}
for r in range(1,11):
    states={x+y for x in states for y in steps}
    if r in (1,2,4,8,10):print("r",r,"unwrapped return states",len(states),"q11 residues",len({x%11 for x in states}))

# Fixed point interval arithmetic on integer endpoints scaled by B.
B=10**24
def I(x):
    if isinstance(x,Box):return x
    if isinstance(x,int):return Box(x*B,x*B)
    assert isinstance(x,F)
    return Box((x*B).__floor__(),(x*B).__ceil__())
class Box:
    def __init__(self,l,u):
        assert isinstance(l,int) and isinstance(u,int) and l<=u
        self.l,self.u=l,u
    def __neg__(self):return Box(-self.u,-self.l)
    def __add__(self,b):
        b=I(b);return Box(self.l+b.l,self.u+b.u)
    __radd__=__add__
    def __sub__(self,b):return self+-I(b)
    def __rsub__(self,b):return I(b)+(-self)
    def __mul__(self,b):
        b=I(b);m=[x*y for x in [self.l,self.u] for y in [b.l,b.u]]
        return Box(min(m)//B,-(-max(m)//B))
    __rmul__=__mul__
    def inv(self):
        assert self.l>0
        return Box(B*B//self.u,-(-B*B//self.l))
    def __truediv__(self,b):return self*I(b).inv()
    def root(self):
        assert self.l>0
        return Box(isqrt(B*self.l),isqrt(B*self.u)+1)

def atan1(n):
    t=sum(F((-1)**k,(2*k+1)*n**(2*k+1)) for k in range(24))
    return Box(I(t).l,I(t+F(1,49*n**49)).u)
pi=16*atan1(5)-4*atan1(239)
def trig(k,odd):
    k=(k+5)%11-5
    x=pi*2*k/11
    term=x if odd else I(1)
    total=term
    # alternating terms decrease once n>=3, because |x|<3.
    for n in range(2+odd,66+odd,2):
        term=-term*x*x/(n*(n-1));total+=term
    err=max(abs(term.u),abs(term.l))
    return total+Box(-err,err)
cs=[trig(k,0) for k in range(11)]
sn=[trig(k,1) for k in range(11)]

def J(x):
    return x if isinstance(x,Jet) else Jet(x,0,0)
class Jet:
    def __init__(self,x,d,dd):self.x,self.d,self.dd=map(I,[x,d,dd])
    def __neg__(self):return Jet(-self.x,-self.d,-self.dd)
    def __add__(self,t):
        t=J(t);return Jet(self.x+t.x,self.d+t.d,self.dd+t.dd)
    __radd__=__add__
    def __sub__(self,t):return self+-J(t)
    def __rsub__(self,t):return J(t)+(-self)
    def __mul__(self,t):
        t=J(t);return Jet(self.x*t.x,self.x*t.d+self.d*t.x,
                         self.x*t.dd+2*self.d*t.d+self.dd*t.x)
    __rmul__=__mul__
    def inv(self):
        r=self.x.inv()
        return Jet(r,-r*r*self.d,2*r*r*r*self.d*self.d-r*r*self.dd)
    def root(self):
        r=self.x.root()
        d=self.d/(2*r)
        return Jet(r,d,(self.dd-2*d*d)/(2*r))
    def logdd(self):return self.dd/self.x-(self.d/self.x)*(self.d/self.x)

def pairdd(delta,vec):
    def power(m):
        x=y=J(0)
        for index,step in zip(a,vec):
            k=index*delta*m%11;c,s=cs[k],sn[k];r=m*step
            x+=Jet(c,-s*r,-c*r*r);y+=Jet(s,c*r,-s*r*r)
        return x,y
    x,y=power(1);u,v=power(2)
    p=x*x+y*y
    assert p.x.l>2*B and p.x.u<4*B
    w=2-F(3,25)*p
    A=F(1,4)*(25-p)
    L=F(1,4)*(5*u-x*x+y*y)
    R=F(1,4)*(5*v-2*x*y)
    E=(A*A-L*L-R*R).root()
    return -sum((F(41,20)+2*w*(w*w+A+t).root().inv()).logdd() for t in [E,-E])
def hessian(delta):
    e=[[int(i==j) for j in range(5)] for i in range(1,5)]
    diag=[pairdd(delta,x) for x in e]
    return [[diag[i] if i==j else (pairdd(delta,[x+y for x,y in zip(e[i],e[j])])-diag[i]-diag[j])/2
            for j in range(4)] for i in range(4)]
H=[hessian(d) for d in range(1,11)]
def check(k):
    A=[[sum(2*(1-cs[k*d%11])*H[d-1][i][j] for d in range(1,11))
          for j in range(4)] for i in range(4)]
    # subtract 0.10 times identity, certify positive pivots.
    for i in range(4): A[i][i]-=F(1,10)
    pivots=[]
    for i in range(4):
        pivot=A[i][i]; assert pivot.l>0
        pivots.append(pivot.l*100000//B)
        for j in range(i+1,4):
            for m in range(i+1,4):
                A[j][m]-=A[j][i]*A[i][m]/pivot
    print("mode",k,"pivots after subtracting 1/10, lower x 100000",*pivots)
for k in range(1,11):check(k)
print("Strict phase minimum modulo shifts.")
# Conservative bounds in the transverse estimate. 4/pi < 4/3, sqrt(3) < 2.
assert pi.l>3*B
g=F(41,25)
m=F(1,20)
h=F(3,25)
X2=4*11
P2=5*X2
Q2=5*X2+4*(2*h)**2*3*P2
DD=4*X2 +4*h*(2*5*X2+2*P2)
off=(DD+F(4,3)*Q2)/(2+m)
core=20*(2/(1+g))**2/m
ring=2*33*(25-3)
assert off+core<800<ring
print("Transverse ring",ring,"matter cost below",800,"net curvature above",ring-800)
