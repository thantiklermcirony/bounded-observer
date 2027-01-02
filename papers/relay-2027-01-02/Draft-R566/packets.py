"""Finite tests of the trip, decoder, and velocity support in the paired walk."""
from math import asin, ceil, pi, sin, sqrt
from itertools import product
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions.")
rng=np.random.default_rng(566)
s=np.ones(5)/sqrt(5)
G=2*np.outer(s,s)-np.eye(5)
ids=np.eye(5,dtype=int)
origin=(0,)*5

def exact_walk():
    # Each component is an integer divided by sqrt(5)*25^t.
    steps=[[tuple(int(a-b) for a,b in zip(ids[i],ids[j])) for j in range(5)] for i in range(5)]
    states={origin:[1]*5}
    print("trips, reachable sites with nonzero probability, E(||N||^2)/t^2, strict-endpoint probability")
    for t in range(1,9):
        out={}
        for x,v in states.items():
            total=sum(v)
            for j in range(5):
                h=2*total-5*v[j]
                if not h:continue
                for i in range(5):
                    d=steps[i][j]
                    y=tuple(x[k]+d[k] for k in range(5))
                    out.setdefault(y,[0]*5)[i]+=(2-5*(i==j))*h
        states=out
        den=5*(25**(2*t))
        weights={x:sum(y*y for y in v) for x,v in states.items() if any(v)}
        assert sum(weights.values())==den
        assert all(sum(n)==0 and sum(abs(i) for i in n)<=2*t for n in weights)
        extreme=weights[(t,-t,0,0,0)]
        assert extreme*5*25**(2*t-1)==den*4**(2*t-1)
        if t==1:
            assert weights[origin]*25==9*den
            assert all(125*w==4*den for x,w in weights.items() if x!=origin)
        moment=sum(w*sum(k*k for k in x) for x,w in weights.items())
        print(f"{t:2}  {len(weights):6}  {moment/den/t**2:.9f}  {extreme/den:.9g}")
    # Compare all five port amplitudes with Fourier-space time evolution.
    for _ in range(6):
        theta=rng.uniform(-pi,pi,5)
        Z=np.diag(np.exp(1j*theta))
        ref=np.linalg.matrix_power(Z@G@Z.conj()@G,8)@s
        result=np.exp(1j*(np.array(list(states))@theta))@np.array(list(states.values()))/sqrt(den)
        assert np.linalg.norm(ref-result)<1e-12
    print("Exact normalization, reach, first return and extreme paths passed. Six Fourier comparisons passed.")

def velocity():
    for i in range(160):
        y=rng.normal(size=5) if i>=2 else np.array(([1.,-1,0,0,0],[4.,-1,-1,-1,-1])[i])
        y=y-y.mean()
        y/=np.linalg.norm(y)
        h=np.argmax(abs(y))
        for branch in [1,-1]:
            for f in [.2,.75,1.]:
                tau=f/abs(y[h])
                v=tau*y
                c=np.sqrt(np.maximum(0,1-v*v))
                c[h]*=branch
                z=c+1j*v
                p=z.sum()
                assert abs(p.imag)<1e-12 and p.real>0 and abs(p)<5
                gradient=2*np.imag(z*np.conj(p)/abs(p))/sqrt(25-abs(p)**2)
                assert np.linalg.norm(gradient - 2*tau*y/sqrt(25-abs(p)**2))<1e-11
                assert np.linalg.norm(gradient)<=2/sqrt(5)+1e-12
        for a in [.03,.2,.9]:
            f=np.exp(a*y)
            tilted=f[:,None]*G/f[None,:]
            b=sqrt(np.mean(f*f)*np.mean(1/(f*f)))
            assert abs(np.linalg.norm(tilted,2)-(b+sqrt(b*b-1)))<1e-12
    print("160 centered directions, both branches and three tilted reflection norms passed.")

def decoder():
    # Small nonuniform one-dimensional test of the general decoder.
    # q=11, a protected reference for one factor, fixed other moving vector.
    q=11
    B=np.arange(-3,4)
    D=len(B)
    theta=np.arange(q)*2*pi/q + rng.normal(size=q)*.016
    z=np.exp(1j*theta)
    v=rng.normal(size=q)+1j*rng.normal(size=q)
    v/=np.linalg.norm(v)
    w=np.kron(np.eye(q).reshape(-1)/sqrt(q),v)
    # Order: traveling factor, its stationary reference, second moving factor.
    Q=np.kron(np.kron(z,np.ones(q)),np.conj(z))
    powers=Q[None,:]**B[:,None]
    V=(powers*w).T
    gram=V.conj().T@V
    delta=np.linalg.norm(gram-np.eye(D),2)
    eta=sum(abs(np.mean(z**n))**2 for n in range(-6,7) if n)
    assert 1e-6<delta<=min(.5,sqrt(12*eta))
    val,M=np.linalg.eigh(gram)
    W=V@((M/np.sqrt(val))@M.conj().T)
    assert np.linalg.norm(W.conj().T@W-np.eye(D))<1e-12
    k=ceil((pi/(2*asin(1/sqrt(D)))-1)/2)
    alpha=pi/(4*k+2)
    gamma=sqrt(D)*sin(alpha)
    flag=np.array([sqrt(max(0,1-gamma**2)),gamma])
    # Trial image of the entire blank-input subspace and its adjoint.
    def A(x):
        return flag[:,None,None]*(np.conj(powers)*x)[None,:,:]/sqrt(D)
    def adj(h):
        return np.sum(powers*np.einsum("i,ijk->jk",flag,h),axis=0)/sqrt(D)
    for _ in range(10):
        u=rng.normal(size=D)+1j*rng.normal(size=D)
        u/=np.linalg.norm(u)
        h=A(W@u)
        assert np.linalg.norm(adj(h)-W@u)<1e-12
        for _ in range(k):
            h[1]-=2*(h[1]@np.conj(w))[:,None]*w
            h=2*A(adj(h))-h
        target=np.zeros_like(h)
        target[1]=u[:,None]*w
        assert np.linalg.norm(h-target)<=2*delta
        spectrum=np.sin((2*k+1)*np.arcsin(np.sqrt(val)*sin(alpha)))
        assert np.linalg.norm(h[1]@np.conj(w)-M@(spectrum*(M.conj().T@u)))<1e-12
    print(f"Ten coherent inputs decoded. D={D}, delta={delta:.8f}, amplifier iterations={k}.")

def paired_step():
    x=np.array(list(product(range(3),repeat=4)))*2*pi/3
    B=np.array(list(product(range(-1,2),repeat=4)))
    q=len(x)
    # A q-fold protected reference lets us suppress the inert reference index
    # because its value follows the first traveling factor in this basis.
    z=np.column_stack((np.exp(1j*x), np.ones(q)))
    phases=z.T[:,:,None]*np.conj(z.T[:,None,:])
    v=rng.normal(size=q)+1j*rng.normal(size=q)
    v/=np.linalg.norm(v)
    seed=np.ones((q,1))/sqrt(q)*v
    T=np.exp(1j*(B@x.T))
    V=((T[:,:,None]*np.conj(T[:,None,:]))*seed).reshape(len(B),-1).T
    assert np.linalg.norm(V.conj().T@V-np.eye(len(B)))<1e-11
    start=s[:,None,None]*seed
    def scatter(packet):return (G@packet.reshape(5,-1)).reshape(5,q,q)
    after=phases*scatter(np.conj(phases)*scatter(start))
    decoded=after.reshape(5,-1)@np.conj(V)
    ref=np.zeros_like(decoded)
    lookup={tuple(x):i for i,x in enumerate(B)}
    for i in range(5):
        for j in range(5):
            n=tuple((ids[i]-ids[j])[:4])
            ref[i,lookup[n]]+=G[i,j]/sqrt(5)
    assert np.linalg.norm(decoded-ref)<1e-12
    assert abs(np.linalg.norm(decoded)-1)<1e-12
    print("81-label paired trip with one protected half matches the ideal tally at every output port.")

if __name__=="__main__":
    exact_walk()
    velocity()
    decoder()
    paired_step()
