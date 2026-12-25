"""Four physical arms versus one effective path. Units J = hbar = 1."""
import numpy as np
from scipy.linalg import eigh_tridiagonal
from math import ceil
# Rows are arms. Columns are launch, +, -, spare.
W=np.array([[1,1,1,1],[1,1,-1,-1],[1,-1,-1,1],[1,-1,1,-1]],float)/2
assert np.array_equal(W.T@W,np.eye(4))
def design(d):
    k=2*d+1
    w=ceil(d**.75)
    return k,k+3*w,min(1.,(8./d)**.25),(k+w)/2,(k+2*w)/2

def reduced(L,g,times):
    weights=np.ones(L)
    weights[0]=g
    E,Q=eigh_tridiagonal(np.zeros(L+1),weights)
    return Q@(Q[0,:,None]*np.exp(-1j*np.outer(E,times)))

def full(d,L,g,s,times,offset=0.):
    k=2*d+1
    n=L-k
    size=4*(d+1)+2*n
    H=np.zeros((size,size))
    H[4:8,0:4]=W@np.diag([g,1,1,1])
    for j in range(1,d):
        H[4*j+4:4*j+8,4*j:4*j+4]=np.eye(4)
    for b in (1,2):
        j=4*(d+1)+(b-1)*n
        path=[b]+list(range(j,j+n))
        for a,c in zip(path,path[1:]):H[a,c]=1.
    H+=H.T
    H[4*d:4*d+4,4*d:4*d+4]=np.diag([1.,s,-1.,-s+offset])
    e,Q=np.linalg.eigh(H)
    state=Q@(Q[0,:,None]*np.exp(-1j*np.outer(e,times)))
    p=abs(state)**2
    ans=[]
    for b in (1,2):
        j=4*(d+1)+(b-1)*n
        ans.append(p[b]+np.sum(p[j:j+n],axis=0))
    if offset==0:
        P=np.zeros((size,L+1))
        P[0,0]=1
        b=1 if s==1 else 2
        for j in range(1,d+1):
            P[4*j:4*j+4,j]=W[:,0]
            P[4*j:4*j+4,k-j]=W[:,b]
        P[b,k]=1
        for j in range(n):P[4*(d+1)+(b-1)*n+j,k+1+j]=1
        w=np.ones(L)
        w[0]=g
        A=np.diag(w,1)+np.diag(w,-1)
        assert np.max(abs(P.T@P-np.eye(L+1)))<1.e-13
        assert np.max(abs(H@P-P@A))<1.e-13
        v=reduced(L,g,times)
        assert np.max(abs(P@v-state))<1.e-10
        assert np.max(abs(ans[::s][0]-np.sum(abs(v[k:])**2,axis=0)))<1.e-11
        assert np.max(ans[::s][1])<1.e-20
    return ans[::s]

if __name__=='__main__':
    count=0
    for d in (1,2,3,4,6,9,13,16,20):
        k,L0,g0,a,b=design(d)
        for L in (k,L0):
            for g in (1.,g0,.32):
                for s in (1,-1):
                    times=np.linspace(0,4*L,23)
                    full(d,L,g,s,times)
                    count+=len(times)
    print(count,'times and settings checked on full matrices, including unshaped and weak entrances')
    print('A deliberate mismatch on the last terminal. d=16, source sign +. No inspections before t.')
    k,L,g,a,b=design(16)
    for eta in (0,.02,.1,.5):
        ok,bad=full(16,L,g,1,[a,(a+b)/2,b],eta)
        for t,p,q in zip([a,(a+b)/2,b],ok,bad):
            print('shift %.2f   time %5.1f   right %.7f  wrong %.7f  blank %.7f'%(eta,t,p,q,1-p-q))
