"""Geometric readout at late times. Uses finite integrals of the evolved
solution, not an integration of the entire far future. No random data."""
import numpy as np
from math import sqrt, log, sin, pi
from scipy.interpolate import CubicSpline
from scipy.integrate import simpson
from flow import integrate

P=(2/3)**.25
p=P/2
H0=sqrt(2/3+1/sqrt(6))
m=sqrt(P*P+2)/2
C=p/m
def signal(n,values,side):
    angle=side*values*np.expm1(side*values)
    if n==1:
        return 4*np.sin(angle)
    return 4*np.sin(angle/2)**2
def run(stop,tol):
    U,H,_,y,*_=integrate(p,p,homothety=True,stop=stop,tolerance=tol)
    N=np.linspace(0,stop,y.shape[1])
    assert abs(H-H0)<1e-12 and min(y[4])>0
    phi=CubicSpline(N,y[0],extrapolate=False)
    def rate(r):
        z=np.log1p(H*r)
        return p*U*np.exp(-phi(z)-z)
    data=[]
    for age in (10.,100.,1000.,1e4,1e6,1e8):
        times=age*np.linspace(1.,2.,2049)
        k=rate(times)
        assert np.all(np.diff(k)<0)
        row=[age,simpson(k/p,x=times)]
        for n in (1,2):
            for b in (0.,1-1/(2*n)):
                ell=age**b
                assert max(ell*k*np.expm1(ell*k))<pi/2
                row.append(simpson(signal(n,k,ell),x=times))
        data.append(row)
    return np.array(data)
def prob(x):return .5*(1+sin(min(pi/2,x)))
def main():
    data=run(22.,5e-13)
    ref=run(21.,2e-12)
    err=np.max(abs(ref/data-1))
    assert err<1e-5
    print('age   direct ruler  referenced fixed   side sqrt(t)   plain fixed    side t^.75')
    for row in data: print('%7.0g '%row[0]+' '.join('%14.7g'%v for v in row[1:]))
    t,r,fix,critical,raw,critical2=data[-1]
    A=2*C*C
    B=7*C**4/24
    print('Predicted limits ruler, reference and plain',*(round(x,8) for x in [log(2)/m,A,B]))
    print('Limiting successes at L/hbar=1',*(round(prob(x),8) for x in [log(2)/m,A,B]))
    print('Relative change after horizon and tolerance variation %.2g'%err)
    assert abs(r-log(2)/m)<1e-6
    assert abs(t*fix/A-1)<1e-5 and abs(t**3*raw/B-1)<1e-5
    assert abs(critical/A-1)<.001 and abs(critical2/B-1)<.01
if __name__=='__main__':main()
