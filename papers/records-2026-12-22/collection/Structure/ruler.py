"""All assertions rational. The cone arrival is a travel bound, not a peak fit."""
from fractions import Fraction as F
from math import isqrt
from transfer import C,A,w,Y
D=1060
unit=10**20

def sqrt_bound(q):
    integer=isqrt(q.numerator*unit**2//q.denominator)
    lo,hi=F(integer,unit),F(integer+1,unit)
    assert lo**2<=q<hi**2
    return lo,hi

def interval(y):
    # H^2/y^3 lies between these constants on the specified interval
    assert D<=y<=Y
    l,r=sqrt_bound(1/F(D))
    d,u=sqrt_bound(1/F(y))
    h=sqrt_bound(C*(1+F(3,100000))+A/D**3)[1]
    g=sqrt_bound(C*(1-F(3,100000)))[0]
    return 2*(l-u)/h,2*(r-d)/g

def main():
    low,hi=interval(Y)
    assert F('2.27379')<low<hi<F('2.27387')
    assert F('.4397')<1/hi<1/low<F('.4400')
    assert w*hi**2<F(1,10**6)
    a,b=F('2167.65'),F('2167.71')
    assert interval(a)[1]<1<interval(b)[0]
    for y in [Y,a,b]:
        l,r=interval(y)
        print('launch %.2f   arc in rulers %.10f .. %.10f'%(y,float(l),float(r)))
    tol=F('.00028')
    ratio=(1+tol)/(1-tol)
    assert ratio-1<F('.00057')
    assert ratio**2-1<F('.00113')
    assert ratio**4-1<F('.00225')
    print('Phase-only, power response ratio across modes at fixed time < 1.00113')
    print('Ratio of two such power ratios between epochs < 1.00225')
    for c in [F(1,5),F(2),F(8)]:
        for n in [2,190,191]:
            B=(c/2-1)*w
            ell=n*(n+2)
            for j,u in enumerate((ell-4+2*c,ell-3+2*c,ell+2*c)):
                assert (u-ell)*w==4*B+j*j*w
    print('Common offset and squared-index spacings checked at three couplings.')
if __name__=='__main__':main()
