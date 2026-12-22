"""Analytic timing margins and numerical tests of the energy-sweep blindness."""
from math import isqrt
from fractions import Fraction as F
import numpy as np
K=10**12
def main():
    scale=10**6
    r=[F(isqrt((scale**2 * 10**4)//(10**4+500*j**4)),scale) for j in range(1,7)]
    assert all((1+500*F(i,10)**4)*x**2<=1 for i,x in enumerate(r,1))
    assert sum(r)/10>F('.27')
    print('Six-interval lower bound %.7f'%float(sum(r)/10))
    assert 1+100/(1+F(500,K))>100
    assert F(22,7)/40<F('.079')<F('.30')*F('.27')
    assert F('1.65')*F('.008')<F('.05')*F('.27')
    L=np.pi/2
    N=32768
    w=np.linspace(0,L,N+1)
    def integral(v):return (L/N)*(v[0]/2+v[-1]/2+np.sum(v[1:-1]))
    count=0
    for g in (400,450,500):
        for p,v in [(1.,1.),(.5,2.),(-.25,.7),(2.,3.)]:
            for n in range(1,101):
                f=g*np.sin(n*w)**4
                d=(v*v+p*p*f/(1+f/K))**(-.5)
                tx=integral(p*d/(1+f/K))
                t=integral(d)
                m=integral(d[:N//2+1])
                if n==1:base=t,tx,m
                assert abs(t-base[0])<2e-12 and abs(tx-base[1])<2e-12
                a=base[2]-base[0]/2
                pred=t/2+(0 if n%2==0 else (-1)**(n//2)*a/n)
                # A trapezoid half interval has nonzero derivative at its upper end.
                assert abs(pred-m)<1e-7
                if p==v==1.:
                    assert (m-.65*t>.0132) if n==1 else (.65*t-m>.0132)
                    y=d**(-2)-1
                    assert np.max(np.abs(y/(1-y/K)-f))<1e-9
                    if n in (1,2,3,5): print('g=%d n=%d half %.7f end %.7f fraction %.6f'%(g,n,m,t,m/t))
                count+=1
    print(count,'profile and launch comparisons passed.')
if __name__=='__main__':main()

def calibrated():
    # Integrate on [0,1.57] using monotonicity of the actual integrand.
    # At the sample points enclose sin by rational Taylor polynomials.
    step=F(157,100*256)
    scale=10**8
    def down(z):
        q=isqrt((scale**2*z.denominator)//z.numerator)
        assert q*q*z<=scale**2<(q+1)**2*z
        return F(q,scale)
    lo=F(0)
    hi=F(1,1000)
    for k in range(257):
        x=step*k
        a=x-x**3/6
        b=a+x**5/120
        if k:lo+=step*down(1+500*b**4)
        if k<256:hi+=step*(down(1+399*a**4)+F(1,scale))
    assert F(400)/(1+F(500,K))>399
    assert lo>F('.384') and hi<F('.417')
    print('Calibrated launch, rational bounds %.9f < T < %.9f (display rounded)'%(lo,hi))
    assert F('.384')-F('.079')==F('.305')
    assert F('.6')*F('.417')<F('.251')
    a=F(1,5)-F(1,5)**3/6
    assert 1+399*a**4>F('1.26')**2
    assert F('.20')+F('.07')*F('1.26')>F('.288')
    assert F(22,28)-F('.030')<F('.76')
    assert F('3.14')/4+F('.019')>F('.80')
    print('Single-gate clock and three output bands passed.')
if __name__=='__main__':calibrated()
