"""Rational enclosure, then a separate Laurent series for the density."""
from math import comb,fsum,sqrt,pi
from fractions import Fraction as F
import numpy as np

def S(m,n=180):
    # K(m) = pi*S(m)/2. Both power series have positive coefficients.
    a=[F(comb(2*j,j)**2,16**j) for j in range(n)]
    t,v=F(0),F(0)
    for j in reversed(range(n)):
        t=a[j]+m*t
        if j:v=j*a[j]+m*v
    ts=m**n/(1-m)
    vs=m**(n-1)*(n-(n-1)*m)/(1-m)**2
    return (t,t+ts),(v,v+vs)

def D(m):return 16*m*(1-m)-1
def test(m):
    (l,u),(p,q)=S(m)
    assert D(m)>0 and 1-2*m<0
    return D(m)*p+4*(1-2*m)*u,D(m)*q+4*(1-2*m)*l
def atan_bounds(x,n):
    s=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n))
    t=s+(-1)**n*x**(2*n+1)/(2*n+1)
    return min(s,t),max(s,t)
def enclose():
    l=F(7097215255210475271,10**19)
    u=l+F(1,10**19)
    assert test(l)[0]>0 and test(u)[1]<0
    a,b=atan_bounds(F(1,5),24)
    c,d=atan_bounds(F(1,239),8)
    pl,pu=16*a-4*d,16*b-4*c
    low=256*D(u)*(pl*S(l)[0][0]/2)**4
    high=256*D(l)*(pu*S(u)[0][1]/2)**4
    assert F('11215.12892394832260')<low<high<F('11215.12892394832263')
    print('Rational enclosure  0.7097215255210475271 < m < 0.7097215255210475272')
    print('Rational enclosure  11215.12892394832260 < C2 < 11215.12892394832263')
    return float((low+high)/2),float((l+u)/2)

def series(C,m):
    # In t=2*distance to the nearest endpoint, f=sum f_n*t^(2n-2).
    a=2*(1-2*m)*sqrt(C/D(m))
    f=[48.,0.,-C/80,(a**3/3+C*a)/(336*16)]
    g=[0.,0.,0.,(a*a+C)/(336*16)]
    for n in range(4,100):
        den=8*(2*n-2)*(2*n-3)-96
        f.append(fsum(f[i]*f[n-i] for i in range(1,n))/den)
        g.append(2*fsum(g[i]*f[n-i] for i in range(1,n))/den)
    mass=fsum(g[i]/(2*i-1) for i in range(1,len(g)))
    assert abs(fsum(f)-a)<1e-10 and abs(fsum(g)-1)<1e-11
    for v in (g,f):assert abs(fsum((2*i-2)*x for i,x in enumerate(v)))<1e-10
    return np.array(f), np.array(g)/mass

def score(g):
    t,w=np.polynomial.legendre.leggauss(150)
    t=(t+1)/2
    h=np.polynomial.polynomial.polyval(t*t,g[3:])
    c=np.arange(3,len(g))*2-2
    k=4*np.polynomial.polynomial.polyval(t*t,g[3:]*c*(c-1))
    return (k*k/h)@w/2
def profile(x,g):
    t=2*np.minimum(x,1-x)
    return t**4*np.polynomial.polynomial.polyval(t*t,g[3:])
def deficit(p,c,r,lam):
    w=np.convolve(p,r);z=np.convolve(c,r)
    mask=w>0
    w=w[mask];z=z[mask]
    y=np.clip(abs(z/w)**2,0.,1.)
    loss=(1-lam)**2*y/(1-lam*y+np.sqrt((1-y)*(1-lam*lam*y)))
    a=w@loss
    return a*(2-a)
def run():
    C,m=enclose()
    f,g=series(C,m)
    x=np.linspace(0,1,1001)
    assert np.min(profile(x,g))>=0
    assert abs(score(g)-C)<1.e-7
    print('Independent integral of density score %.7f'%score(g))
    print('W    W^2 error / pi^2   W^4 error / (C2/16)   W^4 error with sine clock')
    for W in [16,32,64,128,256,512,1024,2048,4096,8192]:
        x=np.arange(W+1)/W
        r=np.sin(np.pi*x)**2
        r[[0,-1]]=0
        r/=sum(r)
        q=profile(x,g);q/=sum(q)
        p=np.array([.5,.5])
        b=np.array([.25,.5,.25])
        def e2(t):return deficit(b,b*[1,-1,1],t,0)
        s1=W**2*deficit(p,p*[1,-1],r,0)/pi**2
        s2=W**4*e2(q)/(C/16)
        print('%4d     %.7f          %.7f             %.2f'%(W,s1,s2,W**4*e2(r)))
    assert abs(s1-1)<.001 and abs(s2-1)<.003
    p=np.zeros(6);p[[0,2,5]]=1/3
    c=p.astype(complex)
    c[[2,5]]*=np.exp(2j*pi*np.array([1,2])/3)
    assert abs(c.sum())<1e-13
    pref=abs(c@np.arange(6))**2*(1-.55)**2*4*pi*pi
    ratio=W**2*deficit(p,c,r,.55)/pref
    assert abs(ratio-1)<.003
    print('Complex phases on 0,2,5. Scaled error divided by prediction %.7f'%ratio)
if __name__=='__main__':run()
