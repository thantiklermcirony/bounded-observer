"""Three labels, three multiples. Python 3.10+, synthetic and offline."""
from fractions import Fraction as F
from math import sqrt,log
from random import Random

def radius(z,u,h):
    q=z*(z-1)
    d=(q-u*h)/((z+h)*(z+h-1))
    assert u>=1 and h>0 and d>0
    return (1-d)*(u*u-d)/(4*d)

def reading(z,u,r):
    a=(u-1)/2
    x,y,w=(sqrt((a+j)**2+r) for j in (0,1,z))
    return z*(2*a+z)/(2*a+1)*(x+y)/(x+w)

def chord(z,u,h):
    x,y,t=h
    return ((t-y)*log(radius(z,u,x))+(y-x)*log(radius(z,u,t)))/(t-x)-log(radius(z,u,y))

def solve(z,h,n):
    x,y,t=h
    assert z>1 and 0<x<y<t<z*(z-1)
    j,k,l=n
    assert 0<j<k<l
    target=2*(((t-y)*log(j)+(y-x)*log(l))/(t-x)-log(k))
    if target<=chord(z,1,h):return None
    a,b=1,z*(z-1)/t
    for _ in range(70):
        u=(a+b)/2
        if u==a or u==b:break
        if chord(z,u,h)>target:b=u
        else:a=u
    u=a
    rho=radius(z,u,x)/(j*j)
    return u,rho,max(abs(reading(z,u,rho*m*m)-v-z) for m,v in zip(n,h))

def polynomial(u):
    return (((153275220*u-217195353)*u-1956520580)*u+627241600)*u+2514784000

def root(l,h):
    l,h=F(l),F(h)
    assert polynomial(l)*polynomial(h)<0
    for _ in range(80):
        m=(l+h)/2
        if polynomial(m)*polynomial(l)>0:l=m
        else:h=m
    assert polynomial(l)*polynomial(h)<0
    return l,h

def main():
    # Independently check a quartic identity by interpolation.
    # After cancelling the denominator, both sides have degree at most four.
    a,b=F(1,20),F(3,20)
    for u in range(1,6):
        assert (radius(2,u,b)-4*radius(2,u,a))*68122320*(u-40)*(3*u-40)==polynomial(u)
    neg=[root(-3,-2),root(-2,-1)]
    assert all(h<0 for l,h in neg)
    print('Rest 2. At one step 2.05, at two steps 2.15.')
    print('Quartic identity checked. Two negative roots, two physical roots.')
    for left,right,lower,upper in [(1,2,'2.26186','2.26187'),(4,5,'2.24132','2.24133')]:
        l,h=root(left,right)
        # For all u in [l,h], R_u(H) is increasing in u and in H.
        # Bracket the exact prediction H at the third multiple.
        assert radius(2,h,F(lower)-2)<9*radius(2,l,a)
        assert radius(2,l,F(upper)-2)>9*radius(2,h,a)
        u=float((l+h)/2)
        rho=radius(2.,u,.05)
        print('u %.10f   m0 %.10f   scale %.10f'%(u,(u-1)/2,rho))
        x=[reading(2.,u,rho*j*j) for j in [1,2,3]]
        print('Predicted third ratio in ('+lower+', '+upper+'). Rational certificate.')
        sol=solve(2.,[v-2 for v in x],[1,2,3])
        assert abs(sol[0]-u)<1e-9 and sol[2]<1e-11
    assert F('2.26186')-F('2.24133')>F(2,100)
    print('Even +/-0.01 on third ratio separates fits with first readings exact.')
    rng=Random(157)
    errors=[]
    for _ in range(500):
        z=rng.uniform(1.5,4)
        u=rng.uniform(1.05,6)
        rho=rng.uniform(.08,2.)
        n=sorted(rng.sample(range(1,8),3))
        vals=[reading(z,u,rho*j*j)-z for j in n]
        v,w,r=solve(z,vals,n)
        errors.append(max(abs(u-v),abs(rho-w),r))
        small=rng.uniform(1.,u)
        x,y,t=vals
        lower=(u*u-small**2)*(y-x)*(t-y)/(2*(z*(z-1))**2)
        assert chord(z,u,vals)-chord(z,small,vals)>lower
    assert max(errors)<1e-7
    print('500 synthetic floating inversions and curvature comparisons passed at 1e-7 recovery tolerance.')
    # Chord equation alone need not be sufficient.
    bad=solve(2.,[.05,.15,.25],[1,2,3])
    assert bad is not None and bad[2]>.001
    print('Inconsistent reports 2.05, 2.15, 2.25. Chord root %.8f, maximum ratio error %.8f.'%(bad[0],bad[2]))
    print('PASS')
if __name__=='__main__':main()
