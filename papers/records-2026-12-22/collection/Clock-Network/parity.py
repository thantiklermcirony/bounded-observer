"""Parallel parity and a setting-independent contrast bound. No physical data."""
from math import isqrt,pi,cos,sin,ceil
from fractions import Fraction as Q
from itertools import product
from budget import clocks,hoeffding
def network(m):
    N,K=clocks(m)[:2]
    T,P=200,400
    U=2500*N+4*K*m*2000+100*K
    d=P*T*(3+2*T*U)*U*10**6*(1+U)
    return K,U,d
def direct(n):
    signs=list(product((-1,1),repeat=n))
    e=[(-1)**j*.25/n**.5 for j in range(n)]
    atten=1
    for x in e:atten*=cos(x)
    for s in signs:
        expected=atten
        for x in s:expected*=x
        values=[]
        for u in signs:
            a=sum((pi/2+ej)*sj*uj for ej,sj,uj in zip(e,s,u))
            y=cos(a-n*pi/2)
            for v in u:y*=v
            values.append(y)
        assert abs(sum(values)/len(values)-expected)<1e-12
if __name__=='__main__':
    piH=Q(22,7)
    assert (Q(3,8)-piH**2/256)/(4*piH*Q(237,2))>Q(1,4500)
    assert (piH/2+Q(1,5))*4500/4<2000
    x=Q(7,32) # sqrt(3)/8 < 7/32
    assert 1-x+x*x/2-x**3/6>Q(4,5)
    for n in range(1,8):direct(n)
    print('all possible sign and mask combinations for 1 to 7 sites checked')
    print('mesh | K | serial d bits | parallel d bits | levels saved factor floor log10 | tolerance floor microradians')
    for m in (1,2,4,8,16):
        K,U,d=network(m)
        d0=clocks(m)[-1]
        print(m,K,(d0-1).bit_length(),(d-1).bit_length(),len(str(d0//d))-1,250000//(isqrt(K-1)+1))
        if m==1:
            print('parallel d',d,'energy bound',7*(K+1)*d//400+1)
        assert d0>10**40*d and K>=2
    e=Q(1,10**6)
    eta=Q(4,5)*Q(31,32)
    assert eta==Q(31,40)
    prob=Q(1,2)+eta*Q(52788,4000000)-e
    cap=Q(1,2)+e
    assert min(prob-Q(505,1000),Q(505,1000)-cap)>Q(499,100000)
    hoeffding(110000,Q(499,100000))
    print('witness probability floor x1e6',int(prob*10**6),'null at most 500001 trials 110000')
    pt=Q(1,2)-eta*Q(4865,100000)+e
    ps=Q(1,2)+eta*Q(9630,100000)-e
    assert min(Q(518,1000)-pt,ps-Q(518,1000))>Q(55,1000)
    hoeffding(1000,Q(55,1000))
    print('tensor ceiling x1e6',ceil(pt*10**6),'scalar floor x1e6',int(ps*10**6),'threshold 0.518 trials 1000')
    h=Q(58,100000)
    theta=Q(3,1000)
    assert Q(142,100)*(h+2*e)<eta*Q(37,100)*(theta-theta**3/6)
    hoeffding(80000000,h,mult=416,scale=Q(1,2))
    print('angle error below 0.003, 80000000 trials per setting, simultaneous risk below 1/200')
