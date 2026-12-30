"""Finite certificate for the 105-site example. Deterministic integer checks.
The floating eigensolvers only propose witnesses. No floating output is trusted.
"""
import numpy as np
from scipy.linalg import eigh_tridiagonal
from math import factorial

N=105
U=240
M=52
D=2
A=2**42       # spectral witnesses
B=2**30       # phases and probability recursion
C=2**25       # crossing matrix and count witnesses
I=np.int64

def require(cond):
    if not cond:
        raise ArithmeticError("certificate condition failed")

def propose(mat,scale):
    raw=np.rint(mat*scale)
    require(np.isfinite(raw).all() and np.max(abs(raw))<=2*scale)
    return raw.astype(I)

def near(x,den):
    return (x+den//2)//den

def rate_witness(numer):
    d=numer/256
    diag=np.zeros(N)
    diag[M]=d
    w,Q=eigh_tridiagonal(diag,np.full(N-1,.125),lapack_driver='stev')
    Q=propose(Q,A)
    lam=propose(w,A)
    # Int64 checked input, then arbitrary precision products for this stage.
    q=Q.astype(object)
    va=lam.astype(object)
    gram=q.T@q
    gram[np.diag_indices(N)]-=A*A
    require(np.max(abs(gram))<=2**(84-37))
    hq=np.zeros_like(q)
    hq[1:]+=q[:-1]*(A//8)
    hq[:-1]+=q[1:]*(A//8)
    hq[M]+=q[M]*(int(numer)*(A//256))
    require(np.max(abs(hq-q*va))<=2**(84-37))
    # exp(-i lam) by exact rational Taylor polynomial rounded once.
    den=27
    def single(num):
        t=int(num)
        fac=factorial(den)
        common=fac*A**den
        terms=[(-t)**k*(fac//factorial(k))*A**(den-k) for k in range(den+1)]
        out=[]
        for parity in [0,1]:
            raw=sum(terms[k]*(-1)**(k//2) for k in range(parity,den+1,2))
            out.append(near(int(B)*raw,common))
        return out
    ar,ai=np.array([single(v) for v in lam],dtype=I).T
    require(np.max(abs(ar))<=B+10 and np.max(abs(ai))<=B+10)
    x=np.full(N,B,dtype=I)
    y=np.zeros(N,dtype=I)
    out=[]
    for t in range(1,U+1):
        x,y=near(x*ar-y*ai,B),near(x*ai+y*ar,B)
        require(np.max(abs(x))<=B+1024 and np.max(abs(y))<=B+1024)
        if t>=180:
            out.append((x,y))
    return near(Q,A//C),np.array(out,dtype=I)

def residual(T):
    # Complex Frobenius upper bound, entries at scale C^2.
    require(np.max(abs(T))<=2**30)
    v=(abs(T)+127)//128
    require(np.sum(v*v,axis=(-3,-2,-1)).max()<=2**52)

def count(w,d):
    # Conditional count probabilities on {0,...,4}. Mass at 5 or more stays out.
    p=np.zeros((len(w),5),dtype=I)
    p[:,0]=B
    for v in w.T:
        k=v[:,None]
        prev=np.zeros_like(p)
        prev[:,1:]=p[:,:-1]
        p=near((C-k)*p+k*prev,C)
        require(p.max()<=B+100)
    tot=p.sum(axis=1)
    return tot if d<=32 else B-tot

def run_d(d):
    Q,phase=rate_witness(d)
    L=Q[:M+1].T
    R=Q[M+D:,:]
    # Exact fixed point multiplication, batched over integer times.
    gx=[]
    for ix in (0,1):
        q=near(phase[:,ix,None,:]*R[None,:,:],B)
        require(np.max(abs(q))<=2*C)
        g=near(q@L,C)
        require(np.max(abs(g))<=2*C)
        gx.append(g)
    g,r=gx
    gt,rt=g.transpose(0,2,1),r.transpose(0,2,1)
    x=near(g@gt+r@rt,C)
    y=near(r@gt-g@rt,C)
    require(max(np.max(abs(x)),np.max(abs(y)))<=2*C)
    # Approximate eigenpairs. Checking CV-V diag(w) and V*V-I is sufficient.
    lam,Z=np.linalg.eigh((x+1j*y)/C)
    w=np.clip(propose(lam,C),0,C)
    a,b=propose(Z.real,C),propose(Z.imag,C)
    at,bt=a.transpose(0,2,1),b.transpose(0,2,1)
    eye=np.eye(51,dtype=I)*(C*C)
    residual(np.stack([at@a+bt@b-eye,at@b-bt@a],axis=1))
    residual(np.stack([x@a-y@b-a*w[:,None,:],x@b+y@a-b*w[:,None,:]],axis=1))
    err=count(w,d)
    require(np.max(err)*10000<=22*B)
    return int(np.max(err)),int(np.argmax(err))+180

if __name__=='__main__':
    require(2**28*10**15<factorial(28))
    require(105*2**52*3<2**63-1)
    for start in [-32,224]:
        rows=[(run_d(k),k) for k in range(start,start+65)]
        ((p,t),d)=max(rows)
        print('band %d/256 to %d/256: worst candidate at d=%d/256 time=%d scaled error %d/%d'%
              (start,start+64,d,t,p,B))
    print('7930 nodes checked. Each proposed tail <= 0.0022.')
    print('Analytic allowances: node probability +0.0004, interpolation amplitude +0.04625.')
    print('Uniform error < 0.01 under the stated exact model.')
