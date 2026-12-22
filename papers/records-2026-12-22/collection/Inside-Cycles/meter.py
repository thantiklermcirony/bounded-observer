"""Directly enumerate product configurations. No permutation character or determinant input."""
import numpy as np
from math import sqrt,cosh,atanh,exp
from itertools import combinations, permutations
from scipy.linalg import expm
from bench import same

def pred(n,v):
    w=sqrt(1-v*v)
    if n==2:return (8*v-10*v*w)/(10*w+4*(1+v*v))
    if n==3:return v*(13*v*v-9)/(23+21*v*v)
    return -v/(1+w*cosh(n*atanh(v)))

def calc(n,N):
    dims=(n,)*(2*N)
    count=n**(2*N)
    def act(T,i,j):
        m=T.shape[-1]
        x=T.reshape(dims+(m,))
        if (i<N)==(j<N):
            return x.swapaxes(i,j).reshape(-1,m)
        y=np.moveaxis(x,(i,j),(0,1))
        z=np.zeros_like(y)
        z[np.arange(n),np.arange(n)]=np.trace(y,axis1=0,axis2=1)/n
        return np.moveaxis(z,(0,1),(i,j)).reshape(-1,m)

    indices=np.indices(dims).reshape(2*N,-1)
    B=np.stack([np.all(indices[:N]==indices[[N+j for j in p]],axis=0)
                for p in permutations(range(N))],axis=1)/n**(N/2)
    vals,R=np.linalg.eigh(B.T@B)
    M=B@(R[:,vals>1.e-9]/np.sqrt(vals[vals>1.e-9]))
    D=M.shape[1]
    I=np.eye(D)
    same(M.T@M,I)
    # Verify all incoming neutral directions in the full tensor product.
    for i in (0,N):
        swaps=sum(act(M,i,j) for j in range(2*N) if j!=i and (i<N)==(j<N))
        signal=sum(act(M,i,j) for j in range(2*N) if (i<N)!=(j<N))-M
        same(swaps,n*signal)
        if N==2:same(act(signal,i,i+1),M/n)
    def reduced(i,j):
        x=act(M,i,j)
        r=M.T@x
        same(x,M@r)
        return r
    S=reduced(0,1)
    A,B=reduced(0,N),reduced(1,N)
    F=round(np.trace(S))
    same(np.trace(S),F)
    if N==4:assert (D,F)=={2:(14,4),3:(23,1),4:(24,0)}[n]
    if N==2:same(S@(A+B-I),I/n)
    Z=np.diag([1.,-1.])
    H=np.kron(Z,A+B-I)
    read=np.kron(Z,S)
    def gibbs(s):
        rho=expm(-s*H)
        return np.trace(read@rho)/np.trace(rho)
    if N in (2,4):
        for v in (0.2,0.6,0.8,0.9,0.93,0.97,0.99):
            same(gibbs(n*atanh(v)),pred(n,v) if N==4 else -v)
    if n==2 and N==4:same(gibbs(2*np.log(3)),20/157)

    def charge(f,a,b):
        z=np.zeros(dims,dtype=complex)
        for k in range(2*N):
            i,j=(a,b) if k<N else (b,a)
            np.moveaxis(z,k,0)[i]+=(1 if k<N else -1)*np.moveaxis(f.reshape(dims),k,0)[j]
        return z.ravel()
    def check(f):
        f=f/np.linalg.norm(f)
        v=f.reshape(-1,1)
        pairs=2*N*n+sum(2*(1 if (i<N)==(j<N) else -n)*np.vdot(v,act(v,i,j)).real
                           for i,j in combinations(range(2*N),2))
        energy=sum(np.linalg.norm(charge(f,a,b))**2 for a in range(n) for b in range(n))
        same(pairs,energy)
        outside=1-np.linalg.norm(M.T@f)**2
        assert outside<=energy/(2*n)+1e-10
        return energy
    f=M[:,0]+1j*M[:,-1]
    same(check(f),0)
    rng=np.random.default_rng(180422+n+N*10)
    assert check(rng.normal(size=count)+1j*rng.normal(size=count))>1
    # One off-diagonal matrix unit times N-1 neutral singlets saturates the gap.
    adj=(indices[0]==0)&(indices[N]==1)&np.all(indices[1:N]==indices[N+1:],axis=0)
    same(check(adj.astype(float)),2*n)
    print(f'{n} {N} {count:5d} {D:2d} {F} {gibbs(n*atanh(0.8)):+.7f} {gibbs(n*atanh(0.97)):+.7f}')

if __name__=='__main__':
    print('n N space neutral swap m(v=0.80) m(v=0.97)')
    for n in (2,3,4):
        for N in (2,3,4):
            calc(n,N)
    print('Pair sums, charges, gap witness, and thermal means passed.')
    print('Sampling error bound (2 x 22500 trials, halfwidth 0.02)',round(4*exp(-22500*0.02**2/2),9))
