"""Coherent sign bit for the zero transverse mode. Exact rational autocorrelation
polynomial integration and an independent quadrature on the logarithmic kernel.
E=I in canonically normalized incident energy units.
"""
from fractions import Fraction as Q
from math import comb,log,exp,sqrt,pi
from scipy.integrate import quad

def closed(t,side):
    x=2*t-side
    return (1-2*side)*64*x**3*(1-x)**3

def pieces(t,half):
    if half==0:return [(0,Q(1,2)-t,0,0),(Q(1,2)-t,Q(1,2),0,1),(Q(1,2),1-t,1,1)]
    return [(0,1-t,0,1)]

def poly_integral(t,half):
    val=Q(0)
    # exact monomials of signed profiles on each overlap
    for l,r,i,j in pieces(t,half):
        def coeff(offset,sign):
            return [sign*64*sum((-1)**h*comb(3,h)*comb(3+h,k)*2**k*offset**(3+h-k)
                for h in range(4) if k<=3+h) for k in range(7)]
        a=coeff(Q(-i),1-2*i)
        b=coeff(2*t-j,1-2*j)
        val+=sum(a[k]*b[n]*Q(r**(k+n+1)-l**(k+n+1),k+n+1) for k in range(7) for n in range(7))
    return val

def interpolate(half):
    # degree at most 13 from two sixth-degree polynomials and one moving integral
    xs=[Q(half,2)+Q(i,26) for i in range(14)]
    out=[Q(0)]*14
    for x in xs:
        p=[poly_integral(x,half)]
        for t in xs:
            if t!=x:
                p=[(a-b*t)/(x-t) for a,b in zip([0]+p,p+[0])]
        out=[a+b for a,b in zip(out,p)]
    t=Q(half,2)+Q(1,19)
    assert sum(c*t**k for k,c in enumerate(out))==poly_integral(t,half)
    return out

def primitive(cs,b):
    # integral of z^n log(z) at endpoints 1 or 1/2. Pair means rational + log(2) coefficient.
    if not b:return (Q(0),Q(0))
    return (-sum(c*b**(k+1)/(k+1)**2 for k,c in enumerate(cs)),
            -sum(c*b**(k+1)/(k+1) for k,c in enumerate(cs)) if b==Q(1,2) else Q(0))

def main():
    total=[Q(0),Q(0)]
    numeric=0.
    for h in range(2):
        coeff=interpolate(h)
        l,r=Q(h,2),Q(h+1,2)
        total=[a-2*(b-c) for a,b,c in zip(total,primitive(coeff,r),primitive(coeff,l))]
        def corr(z):
            return sum(quad(lambda x:closed(x,i)*closed(x+z,j),float(a),float(b),epsabs=1e-12)[0]
                for a,b,i,j in pieces(z,h))
        numeric-=2*quad(lambda z:corr(z)*log(z),l,r,epsabs=2e-12,epsrel=1.e-11)[0]
    energy=poly_integral(Q(0),0)
    nu=(float(total[0])+float(total[1])*log(2))/pi
    assert abs(nu-numeric/pi)<1e-10
    assert 0<nu<float(energy)/pi
    print('Unit width, unit amplitude, hbar=1. I=',energy)
    print('pi*N =',total[0],'+ (',total[1],') log(2)')
    factor=nu/float(energy)
    print('N = %.10f, efficiency N*hbar/(I*L) = %.9f, general bound %.9f'%(nu,factor,1/pi))
    print('Dimensionless exposure I*L/hbar  ideal sign success')
    for x in [.00001,.001,.01,.1,1.,10.]:
        print('%10.5g                 %.8f'%(x,(1+sqrt(1-exp(-4*x*factor)))/2))
    print('target success, exposure for this pulse, necessary arbitrary closed coherent exposure')
    for p in [.75,.9,.99]:
        need=-log(1-(2*p-1)**2)/4
        print('%.2f   %.8f  %.8f'%(p,need/factor,need*pi))
if __name__=='__main__':main()
