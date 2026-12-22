"""Scalar estimates in Escape, plus the oscillator changes of variables."""
from fractions import Fraction as F
from math import ceil, log
T=101600
def main():
    pi=F(22,7)
    assert (1+F(3,2)*pi/(4*T))*(1+pi/(4*T))<2
    assert pi*(2440**2+(T*F('0.024'))**2)<7000**2
    assert pi*2*F('1.8')**2<5**2
    for cap,r,cl,a in [(5*10**9,142000,7000,6),(1000,64,5,F('0.0025'))]:
        assert 4*cap<r**2 and pi*(2*(r+cl))**2<(a*T)**2
    assert 2*(142000+7000)<300000
    assert 142000**2< F('3.14')*81000**2
    assert 4*81000<996000 and 4*81<600
    assert 997000-1200*F(3,4)>996000
    assert 4*6<200 and 4*F('0.0025')<F('0.015')
    print('Energy conversions, enlarged shells and tail ratios passed.')
    print('Scaling example eta=b^4. M and upper bound on extra shell energy.')
    for k in range(6,15,2):
        b=2.**(-k)
        eta=b**4
        m=ceil(16*log(1/(b*eta)))
        growth=(m+4)*2*T*eta/b
        assert growth<1000
        print(k,m,'%.7g'%growth)
    # Explicit integration of the residual weight for the power-law split.
    # Integral from 1 to u0 of a/u plus from u0 to infinity of c/u^(9/8).
    for ratio in (1,2,100,1000000):
        u0=ratio**8
        assert abs(log(u0)+8*ratio*u0**(-1/8)-(8*log(ratio)+8))<1e-11
    print('Integrated mean-tail weight identity passed.')
if __name__=='__main__':main()
