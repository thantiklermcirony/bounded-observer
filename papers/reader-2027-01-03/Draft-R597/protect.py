"""Bounds for the spatially encoded reader. Integer and rational inequalities."""
from band import Q,I,U,here,witness
import re
from itertools import product
from math import gcd
def main():
    data=(here/'adjoint.txt').read_text(encoding='utf8')
    lines=[l for l in data.splitlines() if ' 1/1000 ' in l]
    assert len(lines)==6
    for l in lines:
        z=[tuple(map(int,s)) for s in re.findall(r'\[(-?\d+),(-?\d+)\]',l)]
        assert 0<z[0][0]<=z[0][1]<472000*10**12
        assert 5900000*10**12<z[1][0]<=z[1][1]<6000000*10**12
    nodes,p=witness()
    x=[y/320 for y in nodes]
    v=sum(w*t*t for t,w in zip(x,p))
    var=sum(w*t**4 for t,w in zip(x,p))-v*v
    pi=Q('3.142')
    angle=2*pi*Q('2.001')/1000
    # 1+z^250 vanishes at frequency 2. For 1+z^50 use 2cos(25 theta).
    err=250*2*pi*Q('.001')/1000
    denom=2-(25*angle)**2
    assert err==Q('.001571') and denom>Q('1.9')
    residual=Q('.00083')
    assert err<denom*residual
    assert sum(gcd(n,500)==1 for n in range(1,501))==200
    # A unit Gaussian used here has scaled canonical covariance I/2.
    # Moment comparison to N independent cells: delta=x/N.
    for k,df in zip([1,2,3],[1,3,15]):
        assert (max(x)**2/10**6)**k<df*Q('.025')**(2*k)
    def upper(n,r):
        def root(x):return Q(I(x).sqrt().b,U) if x else 0
        C=504*n+12*r*r
        B=51041*n+Q('.944')*r*r
        return (root(2*v*C+var*B*B)+Q('4.2')*root(n)+Q('3e-12'))**2
    print('Grid span 200. |five-site response| < 0.00083')
    for r0 in [Q(0),Q('.001')]:
        r=residual+5*Q('2.001')*r0
        for n in [10**6,10**7,10**8,10**10]:
            value=upper(Q(1,n),r)
            print('position budget',r0,'N',n,'upper failure %.11g'%value)
        assert upper(Q(1,10**6),r)<Q(33 if r0 else 25,10**6)
    assert upper(Q(0),residual)<Q('1e-8')
    # A second notch using a factor scaled by 7. All sites are distinct.
    sites=[(i+7*j)*50 for i,j in product(range(5),repeat=2)]
    assert len(set(sites))==25 and max(sites)==1600
    # |1+z^350| >= |1+exp(7i pi/5)| - 350*delta_theta
    # = 2 cos(3 pi/10) - 350*delta_theta > 1 by cos x >= 1-x²/2.
    assert 2-(3*pi/10)**2-Q(350,250)*err>1
    assert upper(0,residual*7*err)<Q('1.3e-12')
    print('Limiting upper bounds 5 sites < 1e-8, 25 sites < 1.3e-12')
    # Premises in Gap.md for a uniform lower bound at fixed alphabet and band.
    A=1024;M=10**14;K=(A*M)**2
    assert M*(Q(1,2*10**6))**2>=2
    assert (A-1)*(K-2)>1000*K
    assert (1+4*10**14+2*10**7*A*M**2+A*M**3+A**2*M**4)<2**240
    assert Q(20000*9,2**260)<Q(1,8)
    print('Finite-alphabet predictor bounds verified. Degree',K*(M-1))
if __name__=='__main__':main()
