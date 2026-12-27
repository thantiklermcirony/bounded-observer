"""R298 coherent packet comparison. Exact probabilities and finite matrices."""
from fractions import Fraction as F
from itertools import product
from math import acos, cos, pi, sqrt, sin
from cmath import exp
import numpy as np


def odds(p):
    return p/(1-p)


def direct(p,q):
    z=odds(p)*odds(q)
    return z/(1+z)


def seq(p,h,count):
    # a single coupled pair: p_k = p * (1-cos(k theta))/(1-cos theta)
    c=h/2-1
    a,b=F(1),c
    out=[]
    for _ in range(count):
        out.append(p*(1-b)/(1-c))
        a,b=b,2*c*b-a
    return out


def pair(n,m,h,p):
    # One coupled plane, all other levels stationary.
    theta=acos(float(h/2-1))
    a=sqrt(float(n*p)/(1-float(h)/4))
    assert 0<=a<=1
    c,s=cos(theta/2),sin(theta/2)
    g=sqrt(1-a*a)
    u=np.eye(n+m,dtype=complex)
    u[0,0]=c-1j*s*g
    u[n,n]=c+1j*s*g
    u[0,n]=u[n,0]=-1j*s*a
    assert np.max(abs(u.conj().T@u-np.eye(n+m)))<1e-13
    return u


def response(u,n,k):
    return np.linalg.norm(np.linalg.matrix_power(u,k)[n:,:n])**2/n


def setup(h,p,q,length):
    z=direct(p,q)
    hz=direct(h*p,h*q)/z
    spec=[(4,2,h,p),(2,1,h,q),(4,1,hz,z)]
    counts=[seq(a,b,length) for n,m,b,a in spec]
    gaps=[odds(w)-odds(u)*odds(v) for u,v,w in zip(*counts)]
    return spec,counts,gaps


def finite(u,n):
    # Recover centered-sector phase probabilities without using a paired model.
    from scipy.linalg import schur
    d=len(u)
    tri,v=schur(u,output='complex')
    assert np.max(abs(tri-np.diag(tri.diagonal())))<1e-12
    b=(v[:n,:].conj().T@v[:n,:])-n/d*np.eye(d)
    mu=abs(b)**2/(n*(d-n)/d)
    lam=tri.diagonal()
    phase=lam[:,None]*lam.conj()[None,:]
    assert abs(mu.sum()-1)<1e-12
    for k in range(13):
        x=(mu*phase**k).sum()
        assert abs((d-n)/d*(1-x)-response(u,n,k))<2e-12
    return phase,mu


def examples():
    for name,h,p,q in [('period three',F(1),F(1,8),F(1,4)),
                       ('third look',F(3,2),F(1,20),F(1,20))]:
        spec,counts,gaps=setup(h,p,q,30)
        assert gaps[0]==gaps[1]==0
        print(name,'first three discrepancies:',*gaps[:3])
        for i,(n,m,b,a) in enumerate(spec):
            u=pair(n,m,b,a)
            finite(u,n)
            assert max(abs(response(u,n,k+1)-float(y)) for k,y in enumerate(counts[i]))<2e-13
            loss=n+m-u.trace().real
            if h==1:
                assert abs(loss-1)<1.e-13
                assert all(y==(a if (k+1)%3 else 0) for k,y in enumerate(counts[i]))
            else:
                assert loss<1
            print('  n,m',n,m,'p1',a,'real trace loss %.9f'%loss)
        if h==1:
            assert not any(gaps)
        else:
            assert gaps[2]!=0
def fit():
    u,v,w=F(81,1042),F(729,3538),F(81,22882)
    a,b,c=F(9,40),F(27,80),F(9,160)
    assert all(direct(p,p)==t for p,t in ((a,u),(b,v),(c,w)))
    def poly(e):
        return (v-u-2*e)**2-(u+e)*(w+e)
    lo,hi=F(32589503321,10**12),F(32589503322,10**12)
    assert poly(lo)>0>poly(hi)
    assert v-u-2*hi>0
    r=F(572261,10**6)
    assert (2*r*(v-u)-r*r*u-w)/(1+4*r+r*r)>lo
    assert F(157,100)<(v-hi)/(u+hi)<(v-lo)/(u+lo)<F(158,100)
    assert (u+lo)/(1-(v-hi)/(4*(u+hi)))>F(181,1000)
    assert (u+hi)/(1-(v-lo)/(4*(u+lo)))<F(183,1000)
    e=float((lo+hi)/2)
    for offset in (0.,e):
        p,q=float(u)+offset,float(v)-offset
        angle=acos(q/(2*p)-1)
        height=p/(1-q/(4*p))
        assert height<.25
        vals=[height*sin(j*angle/2)**2 for j in range(1,4)]
        err=max(abs(x-float(t)) for x,t in zip(vals,(u,v,w)))
        if offset:
            assert abs(err-e)<1.e-11 and abs(vals[-1]-float(w)-offset)<1.e-11
        print('Direct rates',*(f'{x:.9f}' for x in vals),'max gap %.9f'%err)
    print('Exact minimax gap in (0.032589503321,0.032589503322).')



def partly_periodic():
    # First split 8->4, second 4->2, direct 8->2.
    a=F(1,2)
    p=direct(a/2,a/2)
    def planes(n,m,angles,amps):
        u=np.eye(n+m)
        for j,(theta,prob) in enumerate(zip(angles,amps)):
            # Use a real symmetric involution as the rotation generator.
            c=cos(theta/2)
            s=sin(theta/2)
            b=sqrt(prob)
            g=sqrt(1-prob)
            u=u.astype(complex)
            u[j,j]=c-1j*s*g
            u[n+j,n+j]=c+1j*s*g
            u[j,n+j]=u[n+j,j]=-1j*s*b
        return u
    theta=pi/sqrt(2)
    us=[planes(8,4,[pi]*4,[.5]*4),
        planes(4,2,[theta,pi-theta],[1.,1.]),
        planes(8,2,[pi]*2,[4*float(p)]*2)]
    for u,n in zip(us,(8,4,8)):
        finite(u,n)
    for k in range(1,81):
        x,y,z=[response(u,n,k) for u,n in zip(us,(8,4,8))]
        assert abs(z-direct(x,y))<2e-13
        assert abs(y-(.25 if k%2 else .5*sin(k*theta/2)**2))<2e-13
    print('One aperiodic leg, direct period two: 80 repeats checked.')


def test_support():
    # Cyclic finite-phase stress test. S includes both split supports.
    # Test exactly using a histogram of packed coefficients (symmetric measures).
    ncase,npass=0,0
    for d in range(2,13):
        def vec(j):
            x=np.zeros(d,dtype=int)
            for k in (0,j,-j):
                x[k%d]+=1
            return x
        def mul(x,y):
            return sum(a*np.roll(y,k) for k,a in enumerate(x) if a)
        vs=[vec(j) for j in range(d//2+1)]
        for x,y,z in product(vs,repeat=3):
            # q=r=1/2, multiply by 4*27.
            xy=mul(x,y)
            w=9*(6*x+6*y-5*z)-3*(3*xy+mul(x,z)+mul(y,z))-2*mul(xy,z)
            assert w.sum()==0
            S=set(np.flatnonzero(x+y))
            if np.max(abs(np.fft.fft(w)[:len(S)+1]))<1e-9:
                assert not np.any(w)
                H={0}
                for _ in range(d):
                    H|={(a+b)%d for a in H for b in np.flatnonzero(z)}
                assert H<=S
                assert all(a*len(H)%d==0 for a in H)
                assert any(all(a*len(H)%d==0 for a in np.flatnonzero(e)) for e in (x,y))
                npass+=1
            ncase+=1
    print('Symmetric cyclic triples',ncase,'passes',npass)


if __name__=='__main__':
    examples()
    partly_periodic()
    test_support()
    fit()
