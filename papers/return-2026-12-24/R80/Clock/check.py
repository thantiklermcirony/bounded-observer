"""Static and one-way clocks for the two-read experiment. Local numerical replay."""
from math import sqrt, pi, cos, sin, exp, factorial
from itertools import product
import numpy as np
from scipy import sparse
from scipy.linalg import expm
from scipy.sparse.linalg import expm_multiply
from scipy.special import jv

if not __debug__:
    raise RuntimeError('Enable assertions')
q=sqrt(3/32)
keys=list(product((1,-1),repeat=2))
axes=(np.array([[1.,0.],[0.,-1.]]),np.array([[0.,1.],[1.,0.]]),np.array([[0.,-1j],[1j,0.]]))
seeds=[np.linalg.eigh(o)[1][:,k] for o in axes for k in [1,0]]
charge=np.array([int(i).bit_count() for i in range(8)])
energy=charge.repeat(25)
unit=np.eye(200,dtype=complex)
blank=np.arange(8)*25

def adj(A):
    return A.conj().T
def close(A,B,tol=4.e-11):
    np.testing.assert_allclose(A,B,atol=tol,rtol=tol)

def writer(first):
    # Signal 1 or 2 and the same ladder. Notebook zero is reserved for blank.
    a=pi/6 if first else pi/4
    m=q/(cos(a)**2)
    transfer=np.array([[[1.,0.],[cos(a),sin(a)]],[[sin(a),cos(a)],[0.,1.]]])
    W=np.zeros((200,200),complex)
    def slot(i,h,j,r,g):
        coords=[i,h,j,r,g] if first else [h,i,j,g,r]
        return np.ravel_multi_index(coords,(2,2,2,5,5))
    for i,j,h,g in product(range(2),range(2),range(2),range(5)):
        for t,(s,r) in enumerate(keys):
            for k in (0,1):
                amp=transfer[i,j,k]*sqrt((1+(-1)**k*s*m)/4)*(r*np.exp(-1j*s*pi/4))**i
                if amp:
                    W[slot(k,h,i+j-k,t+1,g),slot(i,h,j,0,g)]=amp
    close(adj(W)@W@W,0.)
    U=unit+W+adj(W)-W@adj(W)-adj(W)@W
    close(adj(U)@U,unit)
    close((energy[:,None]-energy[None,:])*U,0.)
    return U

def prepare(state):
    # Use independent sector rotations. Only the first column of each block is needed.
    S=np.eye(8,dtype=complex)
    for k in range(4):
        ix=np.where(charge==k)[0]
        w=state[ix]
        if np.linalg.norm(w)<1.e-14:
            continue
        scale=np.linalg.norm(w)
        basis=np.eye(len(ix),dtype=complex)
        basis[:,0]=w/scale
        Q,_=np.linalg.qr(basis)
        Q[:,0]=w/scale
        S[np.ix_(ix,ix)]=Q
    close(adj(S)@S,np.eye(8))
    close((charge[:,None]-charge[None,:])*S,0.)
    return np.kron(S,np.eye(25))

def chain(L,offset=0.):
    base=np.diag(np.ones(L),1)
    return base+base.T+offset*np.eye(L+1)

def run_clock(U,start,sector):
    L=len(U)
    H=sparse.block_diag([sparse.diags(energy,dtype=float)]*(L+1),format='csr',dtype=complex)
    for j,G in enumerate(U):
        e=sparse.csr_matrix(([1.],([j+1],[j])),shape=(L+1,L+1))
        B=sparse.kron(e,sparse.csr_matrix(G),format='csr')
        H=H+B+B.conj().T
    close((H-H.conj().T).data,0.)
    pre=[start]
    for G in U: pre.append(G@pre[-1])
    pre=np.stack(pre)
    E,V=np.linalg.eigh(chain(L))
    history=(V[:,-1,None]*pre).ravel()
    close(H@history,(E[-1]+sector)*history)
    init=np.zeros_like(history)
    init[:200]=start
    for t in [1.41,4.37,8.1]:
        y=expm_multiply(-1j*t*H,init).reshape((L+1,-1))
        a=V@(V[0,:]*np.exp(-1j*t*(E+sector)))
        close(y,a[:,None]*pre)
        close(np.sum(abs(y)**2,axis=1),abs(a)**2)
        # Cut between both meters. The idle pair has identical data and no relative phase channel.
        close(y[2:4]@adj(y[2:4]),np.outer(a[2:4],a[2:4].conj()))

def steady_cycle():
    # In the dressed basis, every work jump acts as identity on the tape.
    for m in [1,2,4,8]:
        for slowdown in [.1,1.,4.]:
            for reset in [.01,.25,1.]:
                rates=np.ones(m+1)
                rates[0]=1/slowdown
                rates[m]=reset
                G=(np.roll(np.eye(m+1),1,axis=0)-np.eye(m+1))@np.diag(rates)
                J=1/(1/rates).sum()
                w=J/rates
                close(G@w,0.)
                close(w.sum(),1.)
                close(rates*w,J*np.ones(m+1))
                assert m*J<=max(rates[:m])*(1-w[m])+1.e-12
                if slowdown==1.:
                    close(m*J,1-w[m])
                if m==4 and slowdown==1. and reset==.01:
                    print('Steady loop with 4 unit hops and reset 0.01. Ready %.9f. Current %.9f.'%(w[m],J))
    print('36 steady loops passed the current bound.')

def pair():
    A,B=writer(True),writer(False)
    rows={}
    for i,j in product(range(6),repeat=2):
        ket=np.kron(np.kron(seeds[i],seeds[j]),np.ones(2)/sqrt(2))
        U=prepare(ket)
        direct=(B@A@(unit[:,blank]@ket)).reshape((8,5,5))
        mass=np.sum(abs(direct)**2,axis=0)
        close(mass[0],0.)
        close(mass[:,0],0.)
        law=np.zeros((5,5))
        for k in range(4):
            idx=np.where(charge==k)[0]
            p=np.linalg.norm(ket[idx])**2
            if p<1.e-15: continue
            start=unit[:,blank[idx[0]]]
            branch=B@A@U@start
            law+=p*np.sum(abs(branch.reshape(8,5,5))**2,axis=0)
            if i==2 and j==4:
                run_clock([U,A,unit,B]+[unit]*4,start,k)
        close(law,mass)
        close(law.sum(),1.)
        rows[i,j]=law[1:,1:]
    signs=np.array(keys)
    resp=[]
    for meter in [0,1]:
        for k,c in enumerate([signs[:,0],signs[:,1],signs[:,0]*signs[:,1]]):
            score=c[:,None] if meter==0 else c[None,:]
            value=0.
            for t,w in rows.items():
                if t[meter]//2==k:
                    value+=(-1.)**t[meter]*np.sum(score*w)/12
            resp.append(value)
    close(resp,[q]*6)
    prob=[sum(rows[i,j][:,:2].sum() for j in range(6))/6 for i in [0,1]]
    close(prob,[.5+q/8,.5-q/8])
    print('36 sector preparations matched all 16 two-notebook probabilities.')
    print('Four stationary histories and 12 propagations checked on 1800 amplitudes.')
    print('Six responses %.12f. Positive second sign %.12f or %.12f.'%(q,*prob))

def invariant():
    # Number m of writer positions and n completed positions.
    for m,n in product([1,2,4,7],[1,2,3,4,9,20,21,60,61]):
        N=m+n
        H=chain(N-1)
        E,V=np.linalg.eigh(H)
        weights=(V[m:]**2).sum(axis=0)
        ready=V@np.diag(weights)@V.T
        close(H@ready,ready@H)
        assert np.min(weights)>0
        close(ready[0,0],(n+.5)/(N+1))
        close(ready[-1,-1],ready[0,0])
        close(ready@np.linalg.inv(ready),np.eye(N))
        # Equal currents in a completed interval of n edges including the entry bond.
        k=n//2
        if n%2:
            delta=np.array([1/(k+1) if j%2==0 else 0 for j in range(n)])
        else:
            delta=np.array([(k-j//2 if j%2==0 else j//2+1)/(k*(k+1)) for j in range(n)])
        f=np.r_[np.zeros(m),delta.cumsum()]
        close(f[-1],1.)
        P=np.diag(f)
        cap=1/sqrt((n//2+1)*((n+1)//2))
        close(np.linalg.norm(H@P-P@H,2),cap)
        # Test the matrix witness against a nondiagonal positive contraction on the same interval.
        rng=np.random.default_rng(80*N+n)
        Y=rng.normal(size=(n-1,n-1))+1j*rng.normal(size=(n-1,n-1))
        R=np.zeros((N,N),complex)
        if n>1:R[m:-1,m:-1]=(Y@adj(Y))/np.linalg.norm(Y,2)**2
        R[-1,-1]=1.
        e=np.zeros(N)
        o=np.zeros(N)
        for j in range(n+1):
            (e if j%2==0 else o)[m-1+j]=(-1)**(j//2)
        close(e@(H@R-R@H)@o,1.)
        assert np.linalg.norm(H@R-R@H,2)>=cap-1e-11
    print('36 invariant averages, optimal ramps and fully coherent pointer witnesses passed.')
    for n in [4,8,16,64]:
        print('n=%2d. Averaged completion %.9f. Minimum commutator %.9f in hop units.'%
              (n,(n+.5)/(4+n+1),1/sqrt((n//2+1)*((n+1)//2))))
    # Same position frequencies, perfectly distinguishable order phases.
    ket=np.array([1.,1.])/sqrt(2)
    other=ket*[1,-1]
    close(abs(ket)**2,abs(other)**2)
    close(ket@other,0.)

def directed():
    for m in [1,2,4,8]:
        G=np.diag(-np.ones(m+1))+np.diag(np.ones(m),-1)
        G[-1,-1]=0
        for x in [.1,1.,5.,16.,32.]:
            y=expm(x*G)[:,0]
            complete=1-exp(-x)*sum(x**k/factorial(k) for k in range(m))
            close(y[-1],complete)
            if m==4:
                print('One-way age %.1f. Ready %.12f.'%(x,complete))
        for n in [1,4,16]:
            for gap in [0.,2.,6.]:
                b=np.ones(m+n)
                b[m:]*=exp(gap)
                T=np.zeros((len(b),len(b)))
                for k in range(len(b)-1):
                    T[k+1,k]=1
                    T[k,k+1]=b[k]/b[k+1]
                T-=np.diag(T.sum(axis=0))
                close(T@b,0.)
                close((b/b.sum())[m:].sum(),n*exp(gap)/(m+n*exp(gap)))
    print('20 directed preparations and 36 detailed balance plateaus passed.')

def escape():
    # Clock speed and time in units with hop strength = 1.
    size=1025
    K=sparse.diags([np.ones(size-1)]*2,[-1,1],format='csr')
    start=np.zeros(size); start[0]=1
    for x in [1.,3.,35.,60.,120.]:
        psi=expm_multiply(-1j*x*K,start)
        j=np.arange(size)
        half=(-1j)**j*(j+1)*jv(j+1,2*x)/x
        close(psi,half)
        miss=np.linalg.norm(psi[:4])**2
        assert miss<=8/x**2+1e-10
        if x>=35:
            print('Tail age %.0f. Miss %.10f. Uniform half-line allowance %.10f.'%(x,miss,8/x**2))
    assert 2*240**size*10**180<factorial(size)
    print('Finite 1025-site state error below 1e-180 through age 120 by integer arithmetic.')

if __name__=='__main__':
    pair()
    invariant()
    directed()
    steady_cycle()
    escape()
