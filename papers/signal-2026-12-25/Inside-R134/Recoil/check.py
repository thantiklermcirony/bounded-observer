"""Arithmetic witnesses, counterexamples and finite designs."""
from fractions import Fraction as F
from math import ceil,log,sin,pi,sqrt

def rank(a):
    piv={}
    for r in a:
        v=[F(x) for x in r]
        for j in range(len(v)):
            if v[j]==0:continue
            if j not in piv:
                piv[j]=[x/v[j] for x in v]
                break
            v=[x-v[j]*y for x,y in zip(v,piv[j])]
    return len(piv)
def row(N,*entries):
    r=[0]*(N+1)
    for i,w in entries:r[i]+=w
    return r

for N in range(1,34):
    a=[row(N,(0 if 2*i<=N else N,1),(2*i if 2*i<=N else 2*i-N,1),(i,-2))
       for i in range(1,N)]
    assert rank(a)==N-1
    for L in (N,7*N,7*N+1,11*N+N//2):
        H=L+N
        n=ceil(F(L,N))
        z=(n+1)*L-(n-1)*H
        assert L<=z<=H and (n-1)*H < n*L
        b=row(N,(0,n+1),(N,-(n-1)),(z-L,-1))
        assert rank(a+[b])==N
        mass=list(range(L,H+1))
        for r in a+[b]:
            assert sum(x*y for x,y in zip(r,mass))==0
        assert sum(b)==1 and all(sum(r)==0 for r in a)
        w=[F(x,3)+F(2,7)+F(i*(N-i),8*N*N) for i,x in enumerate(mass)]
        def read(r):return sum(x*y for x,y in zip(r,w))
        delta=max([abs(read(r)) for r in a]+[0])
        eta=abs(read(b))
        assert F(2,7)<=eta+delta
        assert max(abs(t-F(x,3)) for t,x in zip(w,mass))<=eta+2*delta
print('132 grids. Adjacent-count stock threshold, rank, hidden offset and tolerance passed.')
L,H=10,13
n=ceil(F(L,H-L))
z=(n+1)*L-(n-1)*H
print('Window',L,H,'compare',n+1,'at',L,'with',n-1,'at',H,'plus one at',z)
assert n==4 and z==11
def measure(m,p,b):
    # E=sqrt((m+b)^2+p^2)-b
    e=sqrt((m+b)**2+p*p)
    return e-b,p/e,(m+b)/e
for b in (0,.25):
    p=.8
    def u(x):
        _,v,r=measure(1,x,b)
        return v/r
    E,v,r=measure(1,p,b)
    lab=v+2*measure(1,-p/2,b)[1]
    d=u(p)+2*u(-p/2)
    assert abs(d)<1e-14 and abs(lab)>.04
    assert abs((E+b)**2-(1+b)**2-p*p)<1e-14
    print('offset %.2f, lab sum %.6f, internal sum 0, E^2-1-p^2 %.6f'%(b,lab,E*E-1-p*p))
p=F(4,5)
lam=F(1,10)
def quartic(x):return (x+2*lam*x**3)/(1-lam*x**4)
def kinetic(x):return x/(1-x*x/2)
for name,u in [('quartic',quartic),('raw parabola',kinetic)]:
    d=u(p)+2*u(-p/2)
    assert d>0
    print(name,'three-tracer sum %.6f'%d)
def ripple(x):return x*(1+.1*sin(2*pi*log(abs(x),2))) if x else 0
assert all(abs(ripple(i/57)+2*ripple(-i/114))<1e-13 for i in range(-57,58))
assert abs(ripple(.9)+ripple(-.3)+ripple(-.6))>.03
print('Dyadic ripple passes half split without rest derivative, fails third split.')
errors=[float(p**2/2**n+F(2**n-1,1000)) for n in range(12)]
print('C=1, p=.8, absolute tolerance .001, best n',errors.index(min(errors)),'bound %.4f'%min(errors))
