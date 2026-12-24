"""Two launches, two qubits, one phase reference. Direct instruments and joint effects."""
import numpy as np
from math import sqrt,pi,cos,sin,exp
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")
I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])
keys=list(product((1,-1),repeat=2))
def close(a,b):
    np.testing.assert_allclose(a,b,rtol=4e-12,atol=4e-12)
def dag(M):
    return M.conj().T
def effect(s,r,q):
    return (I+q*(s*Z+r*X+s*r*Y))/4
def operators(alpha,q):
    # Incoming order signal, ladder. Outgoing unobserved energy k and returned ladder.
    c,s=cos(alpha),sin(alpha)
    A=np.array([[[1,0],[c,s]], [[s,c],[0,1]]])
    m=q/(c*c)
    assert 0<=m<=1
    M={}
    for f,r in keys:
        L=np.zeros((4,4),complex)
        for i,j,k in product(range(2),repeat=3):
            n=i+j-k
            if n in range(2):
                weight=(1+f*(-1)**k*m)/4
                L[2*k+n,2*i+j]=sqrt(weight)*A[i,j,k]*(r*np.exp(-1j*f*pi/4))**i
        E=np.diag([0.,1.,1.,2.])
        close(L@E,E@L)
        M[f,r]=L
    close(sum(dag(L)@L for L in M.values()),np.eye(4))
    return M
def terminal(M,rho):
    return {key:np.einsum('iajb,ba->ij',(dag(L)@L).reshape(2,2,2,2),rho) for key,L in M.items()}

def joint(d):
    alpha=pi/4-d/2
    u=cos(d)/2
    v=cos(alpha)/2
    first,second=u/sqrt(2),v/sqrt(2)
    rho=(I+X)/2
    K=operators(alpha,first)
    J=operators(pi/4,second)
    effects=terminal(K,rho)
    for key,E in effects.items():
        close(E,effect(*key,first))
    mid=np.kron(I/2,rho)
    out=sum(L@mid@dag(L) for L in K.values())
    sigma=np.trace(out.reshape(2,2,2,2),axis1=0,axis2=2)
    close(sigma,I/2+v*X)
    for key,E in terminal(J,sigma).items():
        close(E,effect(*key,second))
    # Full law as operators on both input qubits. Only the ladder connects launches.
    ket=np.ones(2)/sqrt(2)
    table={}
    for p,L in K.items():
        V=(L@np.kron(I,ket[:,None])).reshape(2,2,2)
        for q,M in J.items():
            W=np.einsum('oma,kai->koim',M.reshape(4,2,2),V).reshape(8,4)
            table[p,q]=dag(W)@W
    close(sum(table.values()),np.eye(4))
    for p in keys:
        close(sum(table[p,q] for q in keys),np.kron(effect(*p,first),I))
        pooled=sum(table[q,p] for q in keys)
        close(np.trace(pooled.reshape(2,2,2,2),axis1=0,axis2=2)/2,effect(*p,second))
    # All six mean contrasts from signed means. First input is hidden on second read.
    for i,target in enumerate([first,second]):
        for axis,score in [(Z,lambda s,r:s),(Y,lambda s,r:s*r),(X,lambda s,r:r)]:
            probe=np.kron(axis,I/2) if i==0 else np.kron(I/2,axis)
            val=sum(score(*pair[i])*np.trace(E@probe) for pair,E in table.items())/2
            close(val,target)
    # Correlation test. Altering the hidden first population affects the second sign.
    second_sign=sum(key[1][0]*E for key,E in table.items())
    bias=np.trace(second_sign@np.kron(Z,I/2)).real/2
    close(bias,second*sin(alpha)**2)
    return bias
def echoes():
    # Matched reset control. Both single-use marginals agree exactly.
    q=sqrt(3/32)
    K=operators(pi/6,q)
    J=operators(pi/4,q)
    rho=(I+X)/2
    fresh=terminal(J,I/2+sqrt(3)*X/4)
    for key in keys:
        close(fresh[key],effect(*key,q))
    P=[]
    values=[]
    for i in (0,1):
        trial=np.kron((I+(-1)**i*Z)/2,rho)
        ref=sum(np.trace((L@trial@dag(L)).reshape(2,2,2,2),axis1=0,axis2=2) for L in K.values())
        P.append(ref[0,0].real)
        values.append(sum(np.trace(E).real/2 for (s,r),E in terminal(J,ref).items() if s==1))
    close(P,[5/8,3/8])
    close(values,[(1+q/4)/2,(1-q/4)/2])
    reset=sum(np.trace(E).real/2 for (s,r),E in fresh.items() if s==1)
    close(reset,.5)
    print('First energy 0 or 1. Returned ground probabilities %.8f %.8f.'%tuple(P))
    print('Reused sign-plus probabilities %.10f %.10f. Reset %.10f for either input.'%(*values,reset))
    # Stationary general second effects with arbitrary nonidentical central diagonals.
    rng=np.random.default_rng(7906)
    for _ in range(500):
        A=rng.normal(size=(8,2))+1j*rng.normal(size=(8,2))
        R=np.linalg.qr(A)[0].reshape((4,2,2))
        mids=np.array([dag(B)@B for B in R])
        ends=rng.dirichlet(np.ones(4),size=2)
        e0,e1=rng.random(2)
        p=(e0+e1)/2
        coh=np.sqrt(p*(1-p))*rng.random()*np.exp(2j*pi*rng.random())
        L,T,W,V=np.sum([s*np.array([ends[0,j],mids[j,0,0].real,mids[j,1,1].real,ends[1,j]])
                        for j,(s,r) in enumerate(keys)],axis=0)
        t=(T-W)/2
        a=(p*(L-W)+(1-p)*(T-V))/2
        m=(L+V-T-W)/2
        H=(e0-e1)*(L-V+W-T)/4
        close(H,(e0-e1)*(a-t-(p-.5)*m))
        amp=sum(abs(M[0,1]) for M in mids)
        assert amp*amp+t*t<=1+3e-12
        F=[np.array([[ends[0,i]*p+(1-p)*M[0,0],coh*M[0,1]],
                     [coh.conjugate()*M[1,0],p*M[1,1]+(1-p)*ends[1,i]]]) for i,M in enumerate(mids)]
        def contrast(A,fn):
            return sum(fn(*pair)*np.trace(A@E).real/2 for E,pair in zip(F,keys))
        close(contrast(Z,lambda s,r:s),a)
        b=contrast(Y,lambda s,r:s*r)
        v=contrast(X,lambda s,r:r)
        assert b*b+v*v+abs(coh)**2*t*t<=abs(coh)**2+1e-12
    print('500 general central-effect tests passed.')

if __name__=='__main__':
    echoes()
    for d in np.linspace(0,pi/2,101):
        joint(d)
    print('101 points. Conserving Kraus maps, 1616 joint effects and both three-contrast marginals passed.')
    print('Separate upper %.12f, joint optimum %.12f'%(sqrt(3/35),sqrt(3/32)))
    print('First input Z to second sign contrast at equal sharing %.12f'%joint(pi/6))
    for systematic in (0.,.001):
        count=500000
        print('For %d pairs per axis, systematic %.4f, false crossing <= %.8g, joint miss <= %.8g.'%(
             count,systematic,6*exp(-count*(.30-sqrt(3/35)-systematic)**2/2),
             6*exp(-count*(sqrt(3/32)-.3-systematic)**2/2)))
