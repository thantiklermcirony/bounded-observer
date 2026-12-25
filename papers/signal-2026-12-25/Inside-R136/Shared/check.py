"""Test the finite conic calculation and all words of four generators."""
from fractions import Fraction as F
from itertools import product

def moves(t,x,y,d,k,p):
    det=t*d-x*y
    def a(z):
        e,q=z
        return t*e+x*q+k,y*e+d*q+p
    def i(z):
        e,q=z
        e-=k
        q-=p
        return (e*d-q*x)/det,(q*t-e*y)/det
    def j(z):return z[0],-z[1]
    return dict(A=a,B=lambda z:j(a(j(z))),a=i,b=lambda z:j(i(j(z))))

def trial(t,x,y,d,k,p):
    m=moves(t,x,y,d,k,p)
    def run(w):
        z=F(0),F(0)
        for a in reversed(w):z=m[a](z)
        return z
    assert all(run(w)==(0,0) for w in ('Aa','Bb','aA','bB'))
    for n in range(1,5):
        if min(run(w)[0] for w in product(m,repeat=n))<0:return
    u,v,w=[run(s)[0] for s in ['AB','ABA','ABB']]
    assert run('AA')[0]+u==2*k*(1+t)
    if v>u:return u,v,w

for label,t,x,y in [('ellipse',F(3,5),F(4,5),-F(4,5)),('parabola',F(1),F(1),F(0)),('hyperbola',F(5,4),F(3,4),F(3,4))]:
    p=8*x
    k=x*p/(1+t)
    assert t*t-x*y==1 and p*p==16*k+(y/x)*k*k
    u,v,w=trial(t,x,y,t,k,p)
    assert u==0 and v==w==k
    print(label,'K, P, kappa, cost ratio, positive unit ray retained:',k,p,y/x,2*(1+t),y==x)
    assert (m:=moves(t,x,y,t,k,p))['B']((k,p))==(0,0)
    assert m['A']((k,p))[0]/k==2*(1+t)
# Keep the ray but remove the input comparison.
t,x,y,d,k,p=F(9,4),F(3,4),F(5,4),F(7,4),F(1),F(41,10)
assert t+x==y+d
u,v,w=trial(t,x,y,d,k,p)
assert v!=w and t*d-x*y!=1
print('Asymmetric response. All 340 words nonnegative. det / AB / ABA / ABB:',t*d-x*y,u,v,w)
# Distort the calibration outside a finite observed list while keeping each motion reversible.
# On an integer state ladder n -> n+1, parity n -> -n, use hyperbolic values until |n|=4.
def ladder(n):
    r=F(2)**n
    return (4*(r+1/r-2)+max(0,abs(n)-4)**2,4*(r-1/r))
a=moves(F(5,4),F(3,4),F(3,4),F(5,4),F(2),F(6))['A']
assert all(a(ladder(n))==ladder(n+1) for n in range(-4,4))
assert a(ladder(4))!=ladder(5)
print('Fifth launch predicted / actual:',a(ladder(4))[0],ladder(5)[0])
