"""Finite witnesses in Access.md. All data are synthetic, with hbar=beta=g=1."""
from math import comb, log, ceil, pi
import numpy as np
from scipy.linalg import expm, qr
from scipy.special import logsumexp

def ceildiv(a,b):
    return (a+b-1)//b

def device(n,a):
    k=np.arange(n+1)
    s=2*k-n
    assert (n-a)%4==0 and n-a>=4
    j=np.maximum(0,abs(s)-a)//2
    correction=2*np.where(j==0,0,2*((j-1)//2)+1)
    h=-s+correction
    assert h.min()==-a-2 and h.max()==2*n-a-2 and np.ptp(h)==2*n
    assert np.all(np.isclose(np.exp(-.5j*pi*correction),np.where(j==0,1,-1)))
    counts=[comb(n,jj) for jj in range(n+1)]
    assert sum(c*int(x)*int(y) for c,x,y in zip(counts,s,h))==-n*2**n
    probs=np.array([c/2**n for c in counts])
    c=probs@h+logsumexp(np.log(probs)-h)
    r=sum(x for x,b in zip(counts,correction) if b!=0)
    assert r<=2**(n-1)
    assert r==2*sum(comb(n,k) for k in range((n-a)//2))
    return r, c/n

def full_test(n,a,D):
    # Columns of A are all the occupied states in the candidate device.
    d=2**n
    dim=d*D
    r=device(n,a)[0]
    S=np.array([2*i.bit_count()-n for i in range(d)])
    J=np.maximum(0,abs(S)-a)//2
    odd=np.where(J==0,0,2*((J-1)//2)+1)
    free=np.exp(.5j*pi*S)
    actual=np.exp(-.5j*pi*(-S+2*odd))
    relative=np.repeat(free.conj()*actual,D)
    neg=np.flatnonzero(relative.real<0)
    pos=np.flatnonzero(relative.real>0)
    A=np.zeros((dim,d),complex)
    idx=np.arange(d)
    A[idx,idx]=1/np.sqrt(2.)
    A[idx+d,idx]=1/np.sqrt(2.)
    base=A.copy()
    print("calls, assigned fraction, observed dark probability")
    for i in range(ceildiv(d,D*r)):
        group=np.arange(i*r*D,min(d,(i+1)*r*D))
        left=np.setdiff1d(np.arange(2*d),group)
        mapping=np.full(dim,-1,dtype=int)
        mapping[group]=neg[:len(group)]
        mapping[left]=pos[:len(left)]
        mapping[2*d:]=np.setdiff1d(np.arange(dim),mapping[:2*d])
        assert np.array_equal(np.sort(mapping),np.arange(dim))
        mapped=np.empty_like(A)
        mapped[mapping,:]=A
        A=(relative[:,None]*mapped)[mapping,:]
        assert np.allclose(A.conjugate().T@A,np.eye(d))
        p=np.linalg.norm(A[:d,:]-A[d:2*d,:])**2/(2*d)
        wanted=min(1,(i+1)*r*D/d)
        assert abs(wanted-p)<1e-12
        assert np.linalg.matrix_rank(A-base,tol=1e-10)==round(wanted*d)
        print(i+1,f"{wanted:.6f}",f"{p:.6f}")
    assert np.linalg.norm(base.conjugate().T@A)<1e-10

def comparison():
    # Arbitrary system, nonuniform calibration, noncommuting generator.
    rng=np.random.default_rng(3931)
    n,D=4,3
    def raw(n):
        return rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    H=raw(n)
    H=(H+H.conj().T)/2
    rho=np.array([.17,.19,.37,.27])
    V=qr(raw(n*D))[0][:,:n]
    e,y=np.linalg.eigh(H)
    z=logsumexp(-e)
    t0=abs(y.conj().T)**2
    tmp=abs(np.kron(y.conj().T,np.eye(D))@V)**2
    t1=tmp.reshape(n,D,n).sum(axis=1)
    L=np.log(rho)[None,:]+e[:,None]+z
    assert abs((np.exp(-L)*t0*rho).sum()-1)<1e-11
    assert (np.exp(-L)*t1*rho).sum()<=D
    d=.34
    for u in np.arange(.1,7,.17):
        U=expm(-1j*u*H/n)
        diff=(np.kron(U,np.eye(D))@V-np.exp(1j*u*d)*V@U)*np.sqrt(rho)
        dy=(np.exp(-1j*u*L/n)*(t0-np.exp(-1j*u*d)*t1)*rho).sum()
        assert abs(dy)<=np.linalg.norm(diff)+1e-12
    print("Noncommuting two-arm bound passed for 41 phases")
    for n,k in [(6,5),(8,6),(12,10)]:
        layer=[i for i in range(2**n) if i.bit_count()==k]
        D=ceildiv(2**n,len(layer))
        inject=[(layer[i//D],i%D) for i in range(2**n)]
        assert len(set(inject))==2**n
        for u in [.1,1.,3.,5.]:
            s=np.array([2*i.bit_count()-n for i in range(2**n)])
            phase=np.exp(1j*u*(2*k-n)/n)
            p=np.mean(abs(phase-phase*np.exp(1j*u*s/n))**2)/4
            assert abs(p-.5*(1-np.cos(u/n)**n))<1e-11
    print("Compression comparison passed on 6, 8, 12 clocks")

if __name__=="__main__":
    comparison()
    full_test(8,4,4)
    print("n a exceptional_rank fraction calls_with_2_bits single_call_bits price_per_clock")
    for n,a in [(8,4),(32,16),(64,32),(100,60),(128,64)]:
        r,c=device(n,a)
        count=ceildiv(2**n,4*r)
        b=(ceildiv(2**n,r)-1).bit_length()
        assert (count-1)*4*r<2**n<=count*4*r
        assert 2**(b-1)*r<2**n<=2**b*r
        print(n,a,r,f"{r/2**n:.9g}",count,b,f"{c:.8f}")
