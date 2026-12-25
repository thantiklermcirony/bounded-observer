"""Two hidden charge offsets and three independent comparisons."""
from math import sqrt
from fractions import Fraction as F


def state(m,w,k):
    r=sqrt(1-w*w)
    f=m*r-k*w**2/2
    p=m*w/r+k*w
    return f,p,f+w*p


def check():
    for a in range(-5,6):
        for b in range(-5,6):
            x,y=F(a,7),F(b,9)
            # Tests of sums and differences have best common factor 1/2.
            assert max(abs(x),abs(y))*2==abs(x+y)+abs(x-y)
    print('121 rational sum/difference checks passed.')
    print('speed  single branch shell residual   beat residual    pair shift    odd split')
    for w in (.1,.3,.5,.7):
        k=.13
        f,p,E=state(2.,w,k)
        g=state(3.,w,k)[0]
        r=sqrt(1-w*w)
        defect=E**2-p**2-4
        assert abs(defect-(-2*k*w*w/r+k*k*(w**4/4-w**2)))<1e-12
        assert abs(g-f-r)<1e-12
        positive=state(2.,w,k)[0]
        negative=state(2.,w,-k)[0]
        assert abs(positive+negative-4*r)<1e-13
        print(f'{w:.1f}         {defect:+.8f}                 {abs(g-f-r):.2e}        '
              f'{2*f-4*r:+.5f}     {positive-negative:+.5f}')
    print('Even example fails the sum. Opposite offsets fail the difference.')


if __name__=='__main__':
    check()
