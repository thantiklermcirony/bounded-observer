"""Analytic witnesses by rational elimination + finite examples (no experimental data)."""
from fractions import Fraction as F
from itertools import product

if not __debug__:raise RuntimeError("Run with assertions on.")
d,r=F(9,20),F(3,5)
L=1/r**2
def raw(a,b,c,s,q):
    p=a+b+2*s*c
    w=q*(a+s*c)
    return a+p+2*w,d*d*p,d*(p+w)
def witness(t):
    y=(1+t*d*(1-1/L))/(L-d*d-t*d)
    z=t*(1-1/L+y)
    q=(L-d*d*y)/(2+d*z)-1
    print('sign relation',t,'witness',y,z,'q*',q, float(q))
    for v in [(1,0,0),(0,1,0),(0,0,1)]:
        a,b,c=v
        A,B,C=raw(a,b,c,t,q)
        assert A+y*B+z*C==L*(a+y*b+z*c)
    assert 2+d*z>0 and t*z>0 and 0<q<1
    assert 1-abs(z)*d>F(1,3)
    return q
lo=witness(1)
hi=witness(-1)
assert lo==F(58000,1574361) and hi==F(6886000,9839223)
def evaluate(q):
    # enumerate both next choices at every node with exact rational states
    layer=[(F(1,5),F(1,5),F(0))]
    for _ in range(9):
        next_layer=[]
        for a,b,c in layer:
            for sign in (1,-1):
                A,B,C=raw(a,b,c,sign,q)
                assert A>0 and 0<=B<=d*d*A and 0<=C<=d*A and C*C<=A*B
                m=r*r/(1+A+B)
                next_layer.append((m*A,m*B,m*C))
        layer=next_layer
    return len(layer)
qs=[F(0),lo,F(1,2),hi,F(1)]
print('exact 9-cycle leaves',sum(evaluate(q) for q in qs))
def simulate(q,sign,n):
    # Alternate implemented in the original lab frame, not the witness frame.
    a,b,c=.2,.2,0.
    for j in range(n):
        s=sign**j
        p=a+b+2*s*c
        w=float(q)*(c+s*a)
        a,b,c=a+p+2*s*w,.45**2*p,.45*(s*p+w)
        k=.36/(1+a+b)
        a,b,c=a*k,b*k,c*k
    return a+b
def fmt(x):return ("%.9g"%x if x>=1e-280 else "below reporting floor 1e-280")
for q in qs:
    print('q',float(q))
    for n in [30,300,3000]:
        print(n,'cycles, repeat vs alternate',fmt(simulate(q,1,n)),fmt(simulate(q,-1,n)))
assert simulate(.5,1,300)>.05 and simulate(.5,-1,300)<1e-10
