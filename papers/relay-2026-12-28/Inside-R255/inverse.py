"""Recover a model-dependent stiffness and phase from two readings. No fit."""
from math import sqrt
import numpy as np
from twist import ratio
import spectrum as s

def proposed(K,theta):
    # theta in units of pi
    a=K/5
    b=K*(.4-theta)
    d=1+a*a+b*b
    T=2*a*a/d
    D=2*a*b/d
    return np.array([3*T-4*D,4*T+3*D,-5*T,5*D])

def recover(left,neutral):
    T,D=-left/5,neutral/5
    delta=2*T-T*T-D*D
    if delta<=0:raise ValueError('No finite positive parameter pair')
    A,B=T/sqrt(delta),D/sqrt(delta)
    return 5*A,.4-B/(5*A)

def check():
    assert np.allclose(proposed(5,.4),[3,4,-5,0])
    assert np.allclose(proposed(1,.4),np.array([3,4,-5,0])/13)
    count=0
    for K in np.linspace(.8,11,102):
        for theta in np.linspace(.28,.52,97):
            v=proposed(K,theta)
            assert np.allclose(recover(*v[2:]),(K,theta),rtol=0,atol=2.e-13)
            count+=1
    for v in [(0,0),(-10,0),(1,1),(-5,6)]:
        try:recover(*v)
        except ValueError:pass
        else:raise AssertionError(v)
    print(count,'algebraic inversions. Four impossible/boundary points rejected.')

def rows():
    print('L   apparent K     theta/pi    withheld R3 error    withheld R4 error')
    for L in (6,10):
        v=np.array([ratio(L,a,b) for a,b in [(2,-1),(1,2),(2,1),(-1,2)]])
        K,theta=recover(*v[2:])
        err=v-proposed(K,theta)
        print(f'{L:2d} {K:12.7f} {theta:12.7f} {err[0]:19.7f} {err[1]:19.7f}')
        s.ground.cache_clear()

def control():
    from math import cos,sin,pi
    def gap(L,a,b,h,f):
        return sum((1-cos(pi*n/L)*cos((-pi*h*n/5+q*f)/L))/sin(pi/L)
                   for n,q in [(a,2),(b,1)])
    print('Free-chain control. Ratios for the same four labels. Limit is 1/13 of target.')
    for L in (6,10,66,258,1026):
        values=[]
        for a,b,h in [(2,-1,1),(1,2,1),(2,1,-1),(-1,2,-1)]:
            g=lambda f:gap(L,a,b,h,f)
            values.append(-10*(g(pi/20)-g(-pi/20))/g(0))
        print(f'{L:4d}',*(f'{v:11.7f}' for v in values))
    assert np.max(abs(values-np.array([3,4,-5,0])/13))<5.e-6

if __name__=='__main__':
    check()
    rows()
    control()
