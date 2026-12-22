"""Check constants in the all-frequency bound. Exact rational arithmetic."""
from fractions import Fraction as F
from math import factorial,isqrt
from floor import certificate
def root(q):
    h=10**18
    return F(1+isqrt(q.numerator*h*h//q.denominator),h)
def calc():
    w,C,A,Y,m=F('1e-7'),F('.00034124'),F('.00080594'),10600,10**11
    e=F('4.4e-7')
    # Existing low-band propagator estimate for all b_start<=2.
    c=(F('4.6')+250*F(2,3))*e
    err=(F('4.6')*e+c)/(1-c)
    assert err<F('.00008')
    assert (F('.6')+err)*(1+F('1.5')*e)<F('.6001')
    # Early, high-frequency regime b>=2.
    mult=1+F('1.5')*e
    assert mult<F('1.000001')
    assert mult**2<F('1.000002')
    assert (1+8*e)**2*3/4<F('.86603')**2
    # J/(2H k) <= 1.5 H/k. H/k <= (H/m)^.5 / (4*.89/(1+8e))^.25
    assert e**2*(1+8*e)/(4*F('.89'))<F('.0005')**4
    exponent=10*F('4.125')*e+mult**2*(F('.86603')+10*F('1.5')*F('.0005'))
    assert exponent<F('.875')
    z=F('.875')
    exp_hi=sum(z**i/factorial(i) for i in range(12))+z**12/factorial(12)/(1-z/13)
    assert exp_hi<F('2.4')
    assert root(3)*mult*exp_hi<F('4.16')
    assert root(1+8*e)/2<F('.500001')
    assert root(3)*F('.0005')<F('.00087')
    assert F('4.16')*mult*(F('.500001')+F('.00087'))<F('2.09')
    assert 12*e**2/(1-8*e)<F('.0013')**4
    assert mult/(1-3*e**2)<F('1.00001')
    assert F('4.43')**2*F('.89')>(F('1.00001')*F('4.16')*F('1.0013'))**2
    assert (1+err)*(F('4.43')+F('2.09'))<7
    print('All epochs and harmonic degrees. Impulse caps 0.6001 for b_start <= 2, 7 otherwise.')
    # high degree suppression by finite radial bins
    assert 7800**4*Y<12*m*m*C
    t=F(7000)
    assert F(100,110)*7800>t
    correction=110*(1/(1-F(6,10000)**2/6)-1)
    assert 110*F(24000,331)*(2+F('3.1')*t)/t**3+correction<F('.00052')
    gain=F('.602')
    assert 49*F('.00052')<gain**2
    assert F('1.004')*F('.6001')**2<gain**2
    # BOSS bounds for all frequencies
    gamma=2*w/(3*C*(1-F('3e-5')))
    U=root(F(8,3))*(F('.25')+3*469*w*F('1.6'))
    assert U*gamma*gain<F('4.81e-5')
    assert U*gamma*7<F('5.60e-4')
    print('Density RMS <= 5.60e-4 P/y. Weighted survey bound <= (4.81e-5 R P/y)^2.')
    for j,y in enumerate(map(F,['1.38','1.51','1.61'])):
        lower,data,limit=certificate(j,True)
        broad=lower*y*y/F('5.60e-4')**2
        assert limit<F('1.004')
        sharp=data*y*y/F('4.81e-5')**2
        min_broad=isqrt(broad.numerator//broad.denominator)
        min_sharp=isqrt(sharp.numerator//sharp.denominator)
        print('y=%.2f: total RMS gain times P > %d. Per-degree gain times P > %d.'%(y,min_broad,min_sharp))
if __name__=='__main__':calc()
