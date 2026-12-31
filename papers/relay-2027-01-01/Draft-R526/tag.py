"""Direct operator checks on examples. No experimental observations."""
import numpy as np
from math import pi, sin, acos, sqrt, atanh, tanh, cos
rng = np.random.default_rng(526)
def rand(*s):
    return rng.normal(size=s) + 1j*rng.normal(size=s)
def sign(M):
    e, U = np.linalg.eigh(M)
    return (U * np.where(abs(e)<1e-10, 0, np.sign(e))) @ U.conj().T
def tn(M):
    return sum(abs(np.linalg.eigvalsh(M)))
def close(x,y):
    assert np.allclose(x,y,atol=2e-9,rtol=2e-9), (x,y)

def test(V, L, raw=False):
    n = len(V)
    shift = np.arange(n)
    for a in range(0,n-1,2):
        b=a+1
        shift[a],shift[b]=b,a
        V[b] *= np.exp(-1j*np.angle(np.vdot(V[a],V[b])))
    V /= np.linalg.norm(V)
    R = np.array([np.outer(u,u.conj()) for u in V])
    W = [np.eye(V.shape[1])-sign(R[i]-R[t]) for i,t in enumerate(shift)]
    B = sum(tn(R[i]-R[t]) for i,t in enumerate(shift))/2
    lower = upper = B
    for i,t in enumerate(shift):
        w = np.array([np.vdot(u,W[i]@u).real for u in V])
        if i!=t and w[i]>1e-10:
            lower += w[i]/(2*sum((max(w)/w[i])**k for k in range(L//2)))
    basis = [np.eye(n,dtype=complex) for _ in range(L+1)]
    for a in range(0,n-1,2):
        b=a+1
        s = np.linalg.norm(V[[a,b]])**2
        if s<1e-12: continue
        v = min(1.,2*abs(np.vdot(V[a],V[b]))/s)
        D = sqrt(1-v*v)
        if v<1e-9: D=1.
        if 1-v<1e-12: D=0.
        close(tn(R[a]-R[b]),s*D)
        if D==0:
            upper+=s*L*sin(pi/(2*L))**2
        elif D<1:
            upper+=s*(1-D)*(1-tanh((L//2-1)*atanh(D)))
        for j in range(1,L):
            z=1 if D==1 else cos(j*pi/L) if D==0 else tanh((L//2-j)*atanh(D))
            x=acos(z)/2
            basis[j][a:b+1,a:b+1]=[[cos(x),-sin(x)],[sin(x),cos(x)]]
    basis[L]=basis[0][:,shift]
    def measure(j):
        if raw and 0<j<L:
            Q,_=np.linalg.qr(rand(2*n,n))
            return [M.conj().T@M for M in np.split(Q,n)]
        return [np.outer(u,u.conj()) for u in basis[j].T]
    effects = [measure(j) for j in range(L+1)]
    cost=0.
    for j in range(L):
        M,N=effects[j:j+2]
        close(sum(M),np.eye(n))
        X=[[V.T @ (A*B).T @ V.conj() for B in N] for A in M]
        close(sum(np.trace(A) for row in X for A in row),1)
        cost+=sum(np.trace(A).real for i,row in enumerate(X) for k,A in enumerate(row) if i!=k)
    assert lower<=cost+2e-8 and lower<=upper+2e-8
    if not raw: close(cost,upper)
    return B,lower,cost
count=0
for n in range(2,8):
    for d in (1,2,4):
        for L in (4,6,10):
            for raw in (False,True):
                test(rand(n,d),L,raw)
                count+=1
print(count,'complex checks of mixed label spaces, including random joint-block POVMs')
print('Binary, equal priors, L=8. Outside advantage, lower, constructed, guessing')
for v in (1.,.999,.96,.8,.6,0.):
    V=np.array([[1,0],[v,sqrt(1-v*v)]],complex)
    B,low,cost=test(V,8)
    close(B,sqrt(1-v*v))
    print(' '.join(f'{x:.7f}' for x in (B,low,cost,(1+B)/2)))
for V in ([[3,0],[1,0]],[[1,0],[0,0]],[[1,0],[1,0],[0,0],[0,0],[0,1]]):
    test(np.array(V,complex),8)
print('Unequal priors, null labels, empty pair and singleton checked.')
print('L=8, uniform angles, perfect coherence vs partial tag vs full tag')
for v in (1.,.8,0.):
    L=8
    z=np.arange(L+1)*pi/L
    direct=np.sum(1-np.cos(z[:-1])*np.cos(z[1:])-v*np.sin(z[:-1])*np.sin(z[1:]))/2
    pred=L*sin(pi/(2*L))**2+(1-v)*L*cos(pi/L)/4
    close(direct,pred)
    print(f'V={v:.1f} C={direct:.8f} mismatch rate={direct/L:.8f}')
