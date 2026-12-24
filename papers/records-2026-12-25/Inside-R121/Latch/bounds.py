"""Conservative rational enclosures for the full two-lane comparison. No observed data."""
from fractions import Fraction as Q
from math import isqrt,factorial,comb
def bracket(x):
    n=10**18
    k=isqrt(n*n*x.numerator//x.denominator)
    return Q(k,n),Q(k+1,n)
def log_ratio(x):
    assert 128<x<256
    def log1(y):
        t=(y-1)/(y+1)
        a=sum(2*t**(2*i+1)/(2*i+1) for i in range(20))
        return a,a+2*t**41/(41*(1-t*t))
    return tuple(7*a+b for a,b in zip(log1(Q(2)),log1(x/128)))
def exact():
    # s(u) is the early displacement coefficient. q is dimensionless.
    lam=8192
    A=128
    M=2002
    h=Q(1,50)
    z=1/(1+(Q(1,2)+h)**2)
    Z=1/(1+(Q(1,2)-h)**2)
    w=bracket(Q(17,4)*lam**2)
    def end(w,j):
        s=bracket(w*w+2*M*A+A*A)[j]
        return log_ratio((w*s+w*w+M*A)/(A*(w+M)))[j]
    al=lam*end(w[0],0)/(2*w[1])
    ah=lam*end(w[1],1)/(2*w[0])
    assert Q('1.32530')<al<ah<Q('1.32531')
    assert sum(Q(6)**n/factorial(n) for n in range(17))>400
    assert 128*400**12>10**33
    # The omitted integral from u=72 onward is at most lam*q/D(72).
    for j,k in enumerate([Q('.8'),Q('.4')]):
        C=bracket(2/(3*k))
        center=(al-Q(lam,10**33))*C[0],ah*C[1]
        R=Q('1.46')
        assert (R-center[1] if j==0 else center[0]-R)>Q('.249')
        base=((Q(11,7)/h+1)/bracket(z)[0]+1)/lam
        spread=C[1]*3*h*bracket((Q(1,3)-2/Q(22,7)**2)*Z/z)[1]
        error=((base+spread)/Q('.249'))**2
        if j==0:assert Z*error<Q('.015')
        else:assert z*(1-error)>Q('.765')
        print('k %.1f  center %.8f  rms %.7f  bad fraction %.7f  z+ tail %.7f  z- kept %.7f'%
              (k,center[0],base+spread,error,Z*error,z*(1-error)))
    norms=[bracket(sum(Q(comb(6,i)**2,comb(12,6))*(Q(22,7)*(i-3)/10)**(2*j)
                       for i in range(7)))[1] for j in range(1,5)]
    print('sin^6 derivative upper bounds',*(round(float(x),7) for x in norms))
    p1,p2,p3,p4=norms
    assert p1<Q('.285') and p2<Q('.137')
    dv=p1+p2/4000
    dv2=p2+2*p3/4000+p4/4000**2
    assert 2*dv<Q('.57') and 2*dv2+2*dv**2<Q('.44')
    C=Q('1.3')
    early=C*(Q('.44')/(2*A)+Q('.57')*Q('.0204')/Q('8.46')+Q(72)*2*Q('.137')/4000)
    assert early<Q('.0105')
    # L=200000, |f'|<=400 and |f''|<=241000 on each of two gates.
    L=200000
    a=2*L*400
    b=2*L*241000
    # Integrated bound with exponential weight over t=u-72.
    H=lam**2*(5+12*a*C+6*(b*C+2*a*a*C*C))
    D=10**33
    late=C*((H+5000000)/(2*D)+H*2003/(4*D**2))
    assert late<Q('.00001') and early+late<Q('.011')
    print('Integrated vector errors  early %.10f  late %.12f'%(early,late))
    low=Q(250)
    open_err=((10+low*p1/2000)/(low-111))**2
    closed_err=(1001+p1**2/4000)/L
    assert open_err<Q('.006') and closed_err<Q('.006')
    assert Q(9,10)*(350-72)>250
    # pi in (3.14,22/7), arcsin(.01) bounded by .01/sqrt(1-.01^2).
    narrow=Q('.01')*Q('1.01')/(Q('3.14')*Q('.9999'))
    assert narrow<Q('.0033')
    good=Q(1,2)+Q('.97')/Q(22,7)-narrow-2*Q('.006')-Q('.011')
    bad=Q(1,2)-Q('.53')/Q(22,7)+narrow+Q('.006')+Q('.011')
    assert good>Q('.77') and bad<Q('.36')
    print('Pointer errors  open %.8f  closed %.8f  half-strip %.8f'%(open_err,closed_err,narrow))
    print('A only: lower %.8f vs upper %.8f'%(good,bad))
    def cdf(x):
        return sum(comb(100,i)*x**i*(1-x)**(100-i) for i in range(58))
    a,b=cdf(Q('.77')),1-cdf(Q('.36'))
    assert max(a,b)<Q('.0000075')
    print('100 trials and threshold 58: %.12f %.12f'%(a,b))
if __name__=='__main__':exact()
