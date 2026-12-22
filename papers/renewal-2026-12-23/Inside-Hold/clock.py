"""A wrongly tuned tag, a matched receiver and repeated projective interventions."""
from hold import *
from fractions import Fraction as Q

def spectrum(m,g0,v,taper=False):
    # Squared frequencies for bidiagonal map from odd to even coordinates.
    g=np.ones(m);g[0]=g0
    b=np.ones(m-1)*v
    if taper:b[0]*=sqrt(2.)
    d=g*g
    d[1:]+=b*b
    lam,U=eigh_tridiagonal(d,g[:-1]*b)
    V=U*g[:,None]
    V[:-1]+=b[:,None]*U[1:]
    V/=np.sqrt(lam)
    check(V.T@V,np.eye(m))
    x=U[0]*V[0]
    z=(U[1:]*V[1:]).sum(0)
    assert np.all(x>=-1e-11) and np.sum(x)<=1+1e-10
    assert np.all(np.abs(z)<=1-x+1e-10)
    avg=x@z
    assert avg<=1-1/m+1e-10
    if g0>1+v:
        w=1/(1+(g0*v/(g0*g0-(1+v)**2))**2)
        assert x[-1]>=w-1e-10 and avg<=1-w*w+1e-10
    return (1+avg)/2, U,V,lam

def small(t,tag=1.,N=7,v=.1):
    # Work in the entire physical charge-one sector. The symmetric/antisymmetric
    # charge states are represented by bits 0/1. Bit 0 of each integer is the tag.
    d=2**(N+1)
    H=np.zeros((d,d))
    for i in range(d):
        H[i,i]=.5*tag*(1-2*(i&1)) + N/2 - (i>>1).bit_count()
        for j in range(N):H[i,i^(3<<j)]=v/2
    D,V=np.linalg.eigh(H)
    psi=np.eye(d)[:,:2]/sqrt(2) # purification of the random tag
    out=[];old=0.
    for s in t:
        psi=V@(np.exp(-1j*(s-old)*D)[:,None]*(V.T@psi))
        psi[1::2,:]=0 # observe Z=+1
        out.append(np.linalg.norm(psi)**2)
        old=s
    return np.array(out)

def main():
    print('Mean probability over an arbitrarily long uniform wait. N=m-1, g=1, c=1.')
    print('  m   uniform v=.1   tag=1.3   small tapered v=.0001   quadratic ceiling')
    for m in [2,3,4,8,16,32,128]:
        p,*_=spectrum(m,1.,.1)
        check(p,(1+mean(m-1,1.,.1))/2)
        dis,*_=spectrum(m,1.3,.1)
        sharp,*_=spectrum(m,1.,1e-4,True)
        bound=1-.5/m
        assert abs(bound-sharp)<1e-6
        print('%3d     %.7f    %.7f    %.7f                 %.7f'%(m,p,dis,sharp,bound))
    print('Detuned upper bound for every m>=2: %.8f'%(1-.5*(2304/2473)**2))
    assert 1-Q(1,2)*Q(2304,2473)**2<Q(567,1000)
    print('First measurement, matched versus detuned. m=8.')
    for t in [0,30,60,80,100,120,140,175]:
        p=small([t])[0]
        check(p,(1+trace(7,1,.1,[t])[0])/2)
        print('time %3d  %.8f  %.8f'%(t,p,small([t],1.3)[0]))
    ts=[60,80,100,120,140]
    a=small(ts)
    assert np.all(np.diff(a)<=1e-12)
    assert a[-1]>=1-4*len(ts)*(1-.9928972)
    print('Probability all results so far are right, no reset:')
    for t,b in zip(ts,a):print('time %3d   %.8f'%(t,b))
    print('Long chain. 1199 pairs, v=1/50, g=1.')
    samples=np.linspace(5000,10000,201)
    values=(1+trace(1199,1.,.02,samples))/2
    p=(1+mean(1199,1.,.02))/2
    assert min(values)>.999735 and p>=1-1/10000-1/1200
    print('201 sampled times, minimum %.8f. Infinite-duration mean %.8f.'%(min(values),p))
    # Exact rational inequalities for the separate interval proof.
    b=Q(4,314)+Q(4,2**1200)
    assert b<Q(51,4000)
    assert 1-Q(1,10000)-Q(101,100)*b*b>Q(999735,1000000)
    print('Independent analytic interval floor > 0.999735. Five-read floor > 0.99469.')
if __name__=='__main__':main()
