"""Plateau: rational guard inequalities and an illustrative quadrature."""
from fractions import Fraction as F
from math import exp, sqrt, fsum, sin, pi

# |B'| and |B''|, using e > 2.7 and max t^k exp(-t) = (k/e)^k
def J(k):
    return (F(k,1)/F('2.7'))**k
assert 4*J(2)<3
assert 8*J(2)+16*(J(4)+2*J(3))<130
assert F(3,10)**2*6<F(3,4)**2
assert F(3,4)**2*5>F(3,2)**2
assert F(3,10)-F(130,1000)>0 and F(3,2)-F(3+6*130,1000)>0
assert 2/F(3,4)**3<5 and 7>6 and F(7,8)<5
assert 16*F(1,1000)/12<F(1,100)
assert F('1.02')**3*F('0.95')**2<1
assert F('0.95')*F('0.6')>F('0.5')
assert F('0.4')**2/2>F('0.28')**2
print("Smooth profile, derivative and sensitivity inequalities checked.")

def basic(a):
    # q_l = a M_l/g. Two complete registers, with l copies of the bump.
    x=7/a**3
    z=1-4*(x-5.5)**2
    bump=0 if z<=0 else exp(-1/z)
    return 2*(6*2**1.5+5+7**1.5)/sqrt(a),.001*a**4*bump

assert all(basic(a)[1]==0 for a in [.75,.9,1,1.04,1.12,1.5,2,2.25])

def replay(n):
    lo,hi=(7/6)**(1/3),(7/5)**(1/3)
    h=(hi-lo)/n
    terms=[]
    for i in range(n):
        q,d=basic(lo+h*(i+.5))
        t,u,v=map(sqrt,(q,q+d,q+2*d))
        terms.append((q,d,2*d*d/((u+t)*(v+u)*(v+t)),d/(u+t)))
    lam=pi/(h*fsum(r[2] for r in terms))
    phi=lam*h*fsum(r[3] for r in terms)
    def diff(p):
        def kernel(q,d):
            x,y=sqrt(q+p*d),sqrt(q+(1-p)*d)
            return (1-2*p)*d*d/(2*x*y*(x+y))
        return lam*h*fsum(kernel(q,d) for q,d,_,_ in terms)
    a,b=.2,.5
    for _ in range(44):
        m=(a+b)/2
        if diff(m)>pi/2:a=m
        else:b=m
    p=(a+b)/2
    return lam,phi,p,sqrt(p*(1-p))*sin(diff(p)/2)

x,y=replay(1024),replay(2048)
assert all(abs(a-b)<1e-10*abs(b) for a,b in zip(x,y))
assert .2<y[2]<.5 and y[3]>.28
print("Numerical illustration at tuned mixed phase pi")
print("lambda %.6g   local phase %.6g   population %.6f   trace distance %.6f"%y)
print("PASS")
