"""Rigorous uniform envelopes. Rational arithmetic, Python 3.12 standard library."""
from fractions import Fraction as F
from math import comb, factorial

def atan_inv(b,n):
    return sum(F((-1)**i,(2*i+1)*b**(2*i+1)) for i in range(n))
# Machin identity pi = 16 atan(1/5) - 4 atan(1/239); alternating bounds
pi0=F(3141592653589793,10**15)
assert pi0<16*atan_inv(5,18)-4*atan_inv(239,19)
assert 16*atan_inv(5,19)-4*atan_inv(239,18)<pi0+F(1,10**15)

def halves(a):
    b=[a[0]]
    c=[a[-1]]
    while len(a)>1:
        a=[(x+y)/2 for x,y in zip(a,a[1:])]
        b.append(a[0]);c.append(a[-1])
    return b,c[::-1]

def prove(w,eps):
    # In z = 4q, the target is 4z(1-z). Each single-setting
    # probability is averaged over the two signs of sqrt(q).
    N=24
    a=[F(0)]*(N//2+2)
    a[1]=-4
    a[2]=4
    tail=F(0)
    for j,weight in w.items():
        # |lambda| in [1/4,3/4], p/(2 lambda^2) <= 2
        tail+=abs(weight)*2*((F(3*j,4)*pi0)**(2*N+2)/factorial(2*N+2)+F(j,10**15))
        for n in range(1,N+1):
            r=weight*(-1)**(n+1)*(j*pi0)**(2*n)/(8*factorial(2*n))
            for k in range((n-1)//2+1):
                s=r*comb(n-1,2*k)*F(5,16)**(n-1-2*k)*F(1,16)**k
                a[k]+=s
                a[k+1]-=s
    d=len(a)-1
    b=[sum(a[k]*F(comb(i,k),comb(d,k)) for k in range(i+1)) for i in range(d+1)]
    stack=[b]
    for _ in range(5): stack=[t for s in stack for t in halves(s)]
    bound=max(abs(x) for block in stack for x in block)+tail
    print('j',tuple(w),'weights',tuple(map(float,w.values())),
          'envelope %.10f'%float(bound),'norm %.7f'%float(sum(map(abs,w.values()))))
    assert bound < eps

if __name__=='__main__':
    if not __debug__: raise SystemExit('Enable assertions')
    prove({2:F('-0.7675054'),3:F('3.4250573'),4:F('-0.5034535')},F('0.00067'))
    prove({3:F('1.4093223'),4:F('1.1405506'),5:F('-0.6611957'),6:F('0.156723')},F('0.00034'))
