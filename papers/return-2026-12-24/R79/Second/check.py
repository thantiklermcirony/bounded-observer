"""Two successive reads of the same finite reference. No fresh phase source."""
import numpy as np
from math import sin,cos,sqrt,pi
from flint import ctx, arb as A

if not __debug__:
    raise RuntimeError('Enable assertions')
ctx.prec=194

def close(a,b):
    np.testing.assert_allclose(a,b,atol=3e-12,rtol=3e-12)

def q(g):
    return g/(2+g*g)**.5

def price(D):
    # Monotone scalar optimum via directed brackets in lambda/w_min.
    x=A.pi()/(D+1)
    g=x.cos()
    w=[2*g*((k+1)*x).sin()**2/(D+1) for k in range(D)]
    assert (sum(w)-g).contains(0)
    assert (sum(1/a for a in w)-D*(D+1)*(D+2)/(6*g)).contains(0)
    lo,hi=A(0),A('.9')
    def arc(b):
        return sum((b*w[0]/a).asin() for a in w)-A.pi()/2
    assert arc(lo)<0<arc(hi)
    for _ in range(110):
        mid=(lo+hi)/2
        if arc(mid)>0:
            hi=mid
        else:
            assert arc(mid)<0
            lo=mid
    s=lo.union(hi)*w[0]
    g2=sum((a*a-s*s).sqrt() for a in w)
    assert g2.rad()<A('1e-24') and 0<g2<g
    scale=(g-g2)*D*(D+1)*(D+2)/g
    assert 3<scale<3*A.pi()**2/4
    return float(g),float(g2),float(s),float(scale)

def angles(D,g,s):
    a=np.sqrt(2/(D+1))*np.sin(np.pi*np.arange(1,D+1)/(D+1))
    w=g*a*a
    th=np.r_[0,np.cumsum(np.arcsin(s/w))]
    close(th[-1],pi/2)
    return a,w,th

def check_reader(D,g,h,s):
    a,w,th=angles(D,g,s)
    # Each sector measures the balanced sign, then prepares a sector-dependent vector.
    K=np.zeros((2,2*D,2*D))
    for r,sign in enumerate([1,-1]):
        for k in range(D+1):
            target=np.zeros(2*D)
            bra=np.zeros(2*D)
            if k<D:
                target[k]=cos(th[k])
                bra[k]=1
            if k>0:
                target[D+k-1]=sin(th[k])
                bra[D+k-1]=sign
            K[r]+=np.outer(target,bra)/sqrt(2)
    energy=np.diag(np.r_[np.arange(D),1+np.arange(D)])
    close(K@energy,energy@K)
    close(K[0].T@K[0]+K[1].T@K[1],np.eye(2*D))
    X=np.array([[0,1],[1,0]])
    def obs(sigma):
        E=K[0].T@K[0]-K[1].T@K[1]
        return np.einsum('iakb,ba->ik',E.reshape(2,D,2,D),sigma)
    rho=np.outer(a,a)
    close(obs(rho),g*X)
    mix=np.kron(np.eye(2)/2,rho)
    ref2=sum(np.trace((L@mix@L.T).reshape(2,D,2,D),axis1=0,axis2=2) for L in K)
    close(np.trace(ref2),1.)
    close(np.diag(ref2,1).sum(),h)
    close(obs(ref2),h*X)
    close(np.sum(w*np.cos(np.diff(th))),h)
    # Optimal scalar contrast is attained by retuning the degenerate flag only.
    for vis in (g,h):
        v=1/sqrt(2+vis*vis)
        target=vis*v
        l,r=0.,pi/2
        for _ in range(65):
            m=(l+r)/2
            if cos(m)/np.cosh(m)>v:
                l=m
            else:
                r=m
        b=np.sin(m)/np.cosh(m)
        z=np.tanh(m)
        H=(z*target+b*v)/(1-v*v)
        J=(z*v-b*target)/(1-v*v)
        close(H*H+J*J,1.)
        close([H*z-J*b,vis*(H*b+J*z),vis*v],[target]*3)

def random_kraus(D,g,h,s,rng):
    a,w,th=angles(D,g,s)
    # Include arbitrary stationary energy shifts and complex amplitudes, resolved by output sign.
    # Each interior sector has a common unit vector of Kraus coefficients per readout sign.
    labels=np.arange(-D,D)
    for _ in range(60):
        C=rng.normal(size=(D+1,2,2,2*D))+1j*rng.normal(size=(D+1,2,2,2*D))
        ok=(np.arange(D+1)[:,None]+labels[None,:])
        C*=((ok>=0)&(ok<D))[:,None,None,:]
        C/=np.linalg.norm(C,axis=(2,3),keepdims=True)*sqrt(2)
        p=np.linalg.norm(C[:,:,:,D:].reshape(D+1,-1),axis=1)
        m=np.linalg.norm(C[:,:,:,:D].reshape(D+1,-1),axis=1)
        close(p*p+m*m,1.)
        ref=np.zeros((D,D),dtype=complex)
        for i in [0,1]:
            G=C[i:i+D]*a[:,None,None,None]
            # For i=1 the extra sign on each Kraus vector cancels in the density matrix.
            for k,shift in enumerate(labels):
                target=np.arange(D)+i+shift
                mask=(target>=0)&(target<D)
                B=np.zeros((D,4),complex)
                B[target[mask]]=G[mask,:,:,k].reshape((-1,4))
                ref+=B@B.conj().T/2
        close(np.trace(ref),1.)
        s1=np.abs(np.diag(ref,1)).sum()
        bound=w@(p[:-1]*p[1:]+m[:-1]*m[1:])
        assert s1<=bound+2e-12 and bound<=h+2e-12

if __name__=='__main__':
    rng=np.random.default_rng(792)
    print('D      first X         next X           first q         next q          scaled drop')
    for D in [2,3,4,5,6,7,8,10,12,16,20,32,50,64,100,128]:
        g,h,s,scale=price(D)
        if D<=20:
            check_reader(D,g,h,s)
        if D<=8:
            random_kraus(D,g,h,s,rng)
        print(f'{D:3d}   {g:.11f}   {h:.11f}    {q(g):.11f}   {q(h):.11f}     {scale:.9f}')
    print('Arb bracketing passed at 16 sizes. The scaled drop lies between 3 and 3*pi^2/4.')
    print('11 conserving readers achieved both contrasts. 420 random shift instruments obeyed the upper bounds.')
