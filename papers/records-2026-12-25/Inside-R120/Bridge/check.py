"""Recover the gravitational factor without assuming its value. Synthetic tests."""
from math import comb, isqrt, sqrt
from fractions import Fraction as Q
import numpy as np

def speed(p,b,c):
    return c*p/np.hypot(p,b)
def recover(v,w,d):
    return ((v+w)*d*d-2*d*v*w)/(2*d-v-w)
def synthetic():
    rng=np.random.default_rng(120015)
    for _ in range(500):
        k=rng.uniform(.1,2)
        l=rng.uniform(.5,3)
        b=rng.uniform(1.5,4)*l
        C=sqrt(2/(3*k))
        p,q=np.sort(rng.uniform(.1,3,2))*l
        q+=l/4
        v,w=speed(p,b,C),speed(q,b,C)
        d=C*(np.hypot(q,b)-np.hypot(p,b))/(q-p)
        assert 2*d>v+w
        rec=recover(v,w,d)
        assert abs(2/(3*rec)-k)<1e-9
        bp=(q-p)/(w/sqrt(rec-w*w)-v/sqrt(rec-v*v))
        assert abs(bp-b)<2e-8
        law=rng.dirichlet(np.ones(15))
        x=rng.uniform(p,q,15)
        V=speed(x,b,C)
        eta=law/(1+(x/l)**2)
        z=eta.sum()
        assert abs(eta@(V**2/(rec-V**2))*(b/l)**2+z-1)<5e-9
        lo,hi=max(V),max(V)*100
        for _ in range(65):
            y=(lo+hi)/2
            if eta@(V**2/(y*y-V**2))*(b/l)**2>1-z:lo=y
            else:hi=y
        assert abs(y-C)<1e-10
    print('500 pure endpoint and filtered speed inversions. Fixed calibrated ratio for speed method.')
    for p,q in ((.2,3.),(.4,.6)):
        b,C=2.,sqrt(5/6)
        v,w=speed(p,b,C),speed(q,b,C)
        d=C*(np.hypot(q,b)-np.hypot(p,b))/(q-p)
        print('p=%.1f..%.1f  edge speeds %.7f %.7f  chord %.7f  denominator %.7f  kappa %.7f'%
              (p,q,v,w,d,2*d-v-w,2/(3*recover(v,w,d))))
    for _ in range(250):
        k=rng.uniform(.1,3)
        C=sqrt(2/(3*k))
        energies=rng.uniform(0,30,13)
        mu=rng.dirichlet(np.ones(13))
        rows=[]
        for low in (.3,2.):
            p=rng.uniform(low,low+.3,27)
            r=rng.dirichlet(np.ones(27))/(1+p*p)
            r/=r.sum()
            W=C*p[:,None]/np.sqrt(p[:,None]**2+4+energies[None,:])
            rows.append((r@(1/p**2),r@(1/W**2)@mu))
        (a,y),(b,z)=rows
        h=(a*z-b*y)/(a-b)
        assert abs(2*h/3-k)<1e-12
        assert abs((y-z)/(a-b)/h-4-energies@mu)<1e-10
    print('250 two-preparation recoveries with a hidden independent energy law.')
    for A in (4.25,8.):
        d=4.25
        print('p^2+b^2=%.2f  twin/baseline speed %.7f with hidden energy %.2f'%(A,sqrt(2*A/(A+d)),d))

def bracket(x):
    n=10**20
    u=isqrt(x.numerator*n*n//x.denominator)
    return Q(u,n),Q(u+1,n)
def calibration():
    lo,hi=Q('1.9'),Q('2.1')
    z,Z=1/(1+hi**2),1/(1+lo**2)
    Q0=(Q(110,7)+1)/bracket(z)[0]+1
    for k in (Q('.8'),Q('.4')):
        a=bracket(2*lo**2/(3*k*(4+lo**2)))[0]
        b=bracket(2*hi**2/(3*k*(4+hi**2)))[1]
        y=(a+b)/2
        t=((Q0/2000+(b-a)/2)/(y-Q('.77')))**2
        if k>Q('.5'):
            assert y<Q('.77') and Z*t<Q('.019')
        else:
            assert y>Q('.77') and z*(1-t)>Q('.168')
        print('kappa %.1f  wrong-side fraction <= %.7f   z+ tail %.7f   z- retained %.7f'%
              (k,t,Z*t,z*(1-t)))
    def odds(p):
        return sum(comb(140,j)*p**j*(1-p)**(140-j) for j in range(10))
    a,b=1-odds(Q('.019')),odds(Q('.168'))
    assert a<Q('.000375') and b<Q('.000237')
    print('Exact binomial tails at 10 flags of 140: %.10f %.10f'%(float(a),float(b)))

def finite():
    for kap in (.8,.4):
        vals=[]
        for n in [2**16,2**17]:
            p=8*(np.arange(n)/n-.5)
            r=2*np.pi*(np.arange(n)-n//2)/8
            f=np.where(abs(p-2)<.1,np.cos(np.pi*(p-2)/.2),0)
            f=f/np.linalg.norm(f)
            g=(-1j/(p-1j))*f*np.exp(-2000j*np.sqrt(2/(3*kap))*np.hypot(p,2))
            F=np.fft.fftshift(np.fft.ifft(np.fft.ifftshift(g),norm='ortho'))
            assert abs(np.linalg.norm(F)**2-np.linalg.norm(g)**2)<1e-11
            vals.append(np.sum(abs(F*(.5+.5*np.tanh(r-1540)))**2))
        assert abs(vals[0]-vals[1])<2e-8
        print('kappa %.1f  finite packet probability %.8f'%(kap,vals[1]))
if __name__=='__main__':
    synthetic()
    calibration()
    finite()
