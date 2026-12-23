"""Check the conditional quantum background, loads and DESI DR2 distance enclosures."""
from pathlib import Path
from fractions import Fraction as F
from math import sqrt,isqrt
from hashlib import sha256
import numpy as np
here=Path(__file__).resolve().parent
A=F('0.00080594')
C=F('0.00034124')
Y=10600
delta=F(1,10**6)
def table(which,digest):
    raw=(here/('desi_gaussian_bao_ALL_GCcomb_'+which+'.txt')).read_bytes()
    assert sha256(raw).hexdigest()==digest
    return [s.split() for s in raw.decode().splitlines() if s.strip() and not s.startswith('#')]
m=table('mean','9ac154ab583ce759c0f7eef3c978c7c70a6ead2d18774caceadf1a350a640585')
cov=table('cov','252a143274c8a07c78694c119617d36594f6d7965d00319ca611c6ffb886e509')
def upper(q):
    n=10**16
    r=F(isqrt(q.numerator*n*n//q.denominator)+1,n)
    assert (r-F(1,n))**2<=q<r*r
    return r
def free():
    rows=[i for i,row in enumerate(m) if row[2]=='DH_over_rs']
    assert rows==[2,4,6,8,10,11]
    v=[(1+F(m[i][0]),F(m[i][1]),upper(F(cov[i][i]))) for i in rows]
    y,d,err=v[0]
    h,z,sig=v[-1]
    print('Low-z vs high-z expansion momentum from radial rows. Box sizes are sensitivities.')
    for k in (0,1,2,3,4):
        r=(h/y)**3*(z-k*sig)/(d+k*err)
        print(k,'minimum ratio %.8f, max constant squared share %.8f'%(float(r),float(1/r**2)))
        assert r>F('3.7')
def certificate():
    # Worst endpoint in P. All tiny bounds decrease for larger P.
    P,r,sigma=10**90,F(1,10**54),F(1,10**64)
    E=P**2
    mu0=P/r
    h=mu0/E
    assert h<=F('1e-36') and r*Y**3<1 and mu0/Y**3>=1 and A/C<3
    assert 3*16**2 < (4*9)**2 and 2*F(22,7)<7
    kinetic=4*((1+7/(sigma*P))**4-1)
    assert kinetic<F('1e-23')
    pot=(sigma/r)**2
    comm=2*h*h+4*h*h*sigma*P*(1+kinetic)
    assert kinetic+pot <= F('2e-20')
    assert (1+kinetic)*(1+2*pot)+comm+pot**2 <= F('1.01')
    assert (1+kinetic+pot)**2-1<F('1e-18')
    assert (1+kinetic+pot)**2+2*h**2<4
    assert 2*h+4*(2+2*h)<16
    assert F('1.01')**2+16*h*h+128*h<4
    assert 2+2*h<3 and 2+4*h+16*h<3
    assert 1+F(8,3)+1<5
    for n,a,b,t,j,l in [(1,2,6,3,3,18),(2,2,10,5,3,24),(3,3,15,7,4,33)]:
        assert a+4*n<=b and n*b<=t*t and a+3*h*n<=j
        assert 3*t+3*j<=l
    assert 30*(6+1)==210 and 30*(10+2)==360
    assert 3*(210+210)==1260 and 3*(360+210)==1710
    assert 9+F(9,2)+1<=20
    assert max(F(3,2)*18,3*24)<=72
    assert max(F(3,2)*(20+1260+3*18),3*(30+1710+6*24+6*33))<7000
    B=F('3e-15')
    for j in (1,2):
        a=3*j+3
        bound=F('1e-18')+72*r*(1+Y**a)+7000*r*Y**a/a
        assert bound<B
        print('Normalized moment %d error bound %.8g'%(j,float(bound)))
    eps=F(Y**3,E)
    M=3*B+2*eps*B+eps**2
    assert M<F('1e-14')
    assert 1+C*Y**3/A<711000**2
    assert (B+eps)/2+711000*M < F('7e-9')
    L=F('2.2737')
    assert F('7e-9')*L/(L-1)**2<F('1e-8')
    assert (2*upper(C)*Y**4)/(P*A)<F('6e-73')
    for length,err in [(Y-1060,F('.034')),(F('2.33'),F('8.3e-6'))]:
        assert (length*(F('1e-7')+F('1.5e-73')))**2 < A*err**2
    assert (1-F('7e-9'))**2*(1+delta)>1 and (1+F('7e-9'))**2*(1-delta)<1
    print('Relative squared-expansion rms < 1e-7. Mean inverse relative error < 7e-9.')
    print('Integrated response lower-tail bound < 1e-8. Finite k=1 norm bounds 0.034 and 8.3e-6.')
    print('mu_min %.6g, mass in inverse ruler units %.6g, occupation scale %.6g'%
          (float(mu0/Y**3),sqrt(float(C))/float(r),float(P*r/2)))
    # Instantaneous derivative versus a resolved finite secant.
    assert 2*((28/(P*sigma))**2 + F(1,E))<F('1e-48')
    width=F('1e-6')
    # width here is the increase in y, not the log interval.
    t=(1+width)**3
    assert ((B+eps)*(1+t))/(t-1)<F('2.1e-9')
    print('Instantaneous slope / dust slope in alpha: 2 to 1e-48. Secant ratio at y=1.000001: 1 to 2.1e-9.')
    print('Slope diagnostics %.8f and %.8f'%(-1+3*C/(A+C),-1+F(3,2)*C/(A+C)))
def sky():
    # Positive monotone enclosures for proxy integrals. The high-frequency
    # solution lies between the envelopes, no numerical integration of its phase.
    obs=np.array([float(r[1]) for r in m])
    V=np.array(cov,float)
    sig=np.sqrt(np.diag(V))
    pred=[]
    worst=[]
    for j,(z,_,tag) in enumerate(m):
        z=float(z)
        t=np.linspace(0,z,65537)
        f=1/np.sqrt(float(A)+float(C)*(1+t)**3)
        mid=(f[:-1].mean()+f[1:].mean())*z/2
        vals=[]
        for dm,dh in [(z*f[1:].mean()/sqrt(1+float(delta)),f[-1]/sqrt(1+float(delta))),
                      (mid,f[-1]),
                      (z*f[:-1].mean()/sqrt(1-float(delta)),f[-1]/sqrt(1-float(delta)))]:
            vals.append({'DH_over_rs':dh,'DM_over_rs':dm,'DV_over_rs':(dm**2*z*dh)**(1/3)}[tag])
        assert vals[0]<=vals[1]<=vals[2]
        pred.append(vals[1])
        worst.append(max(abs(u-obs[j])/sig[j] for u in vals))
    e=obs-pred
    print('Flat dust proxy squared residual %.8f. Worst marginal enclosure %.9f. Row %d.'%
          (float(e@np.linalg.solve(V,e)),max(worst),np.argmax(worst)+1))
    assert max(worst)<1.98
    def rootinv(t):
        scale=10**20
        n=isqrt(scale**2*t.denominator//t.numerator)
        return F(n,scale),F(n+1,scale)
    cl=C*(1-delta)
    cu=(C+A/1060**3)*(1+delta)
    lo=2*(rootinv(cu*1060)[0]-rootinv(cu*Y)[1])
    hi=2*(rootinv(cl*1060)[1]-rootinv(cl*Y)[0])
    assert F('2.2737')<lo<hi<F('2.2740')
    print('Causal distance between y=10600 and 1060 in (%.9f, %.9f)'%(float(lo)-1e-9,float(hi)+1e-9))
if __name__=='__main__':
    if not __debug__:raise SystemExit('enable assertions')
    free()
    certificate()
    sky()
