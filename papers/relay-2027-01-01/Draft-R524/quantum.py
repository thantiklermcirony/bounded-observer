"""Synthetic checks for a monitored reversible clock. Needs NumPy only."""
import os
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[key]="1"

from collections import Counter
from math import exp, expm1, log
import numpy as np


def adj(x):
    return x.conj().T


def norm(x):
    return np.linalg.norm(x,"fro")


def tr(x):
    z=np.trace(x)
    assert abs(z.imag)<1e-9
    return z.real


def close(x,y):
    assert np.max(np.abs(x-y))<1e-9


def history(U,P,T):
    """A = effects of T plus. Return the minus probabilities separately."""
    m=len(P)
    A=np.zeros_like(U)
    minus_state=np.zeros_like(U)
    for x in range(m):
        plus=minus=P[x]
        for i in range(1,T+1):
            plus=P[(x+i)%m] @ U @ plus
            minus=P[(x-i)%m] @ U @ minus
        A+=adj(plus) @ plus
        minus_state+=minus @ adj(minus)
    return A,minus_state


def direct(U,P,rho,directions):
    """Forward density update. Include the first measurement explicitly."""
    m=len(P)
    states=[p @ rho @ p for p in P]
    for delta in directions:
        states=[p @ U @ states[(i-delta)%m] @ adj(U) @ p for i,p in enumerate(P)]
    return tr(sum(states))


def theta_basis(image):
    """Real structure is reflection of the classical state and conjugation."""
    eye=np.eye(len(image))
    basis=[]
    for j,k in enumerate(image):
        assert image[k]==j
        if j==k:
            basis.append(eye[j])
        elif j<k:
            basis.append((eye[j]+eye[k])/np.sqrt(2))
            basis.append(1j*(eye[j]-eye[k])/np.sqrt(2))
    S=np.array(basis).T
    close(adj(S) @ S,eye)
    close(S[image,:].conj(),S)
    return S


def device(T,m=3,shuttles=1,pairs=0):
    dest=[]
    reversal=[]
    labels=[]
    for _ in range(shuttles):
        a=len(dest)
        for j in range(2*T):
            dest.append(a+(j+1)%(2*T))
            reversal.append(a+(-j)%(2*T))
            labels.append(min(j,2*T-j)%m)
    for _ in range(pairs):
        a=len(dest)
        for v in [1,-1]:
            for j in range(m):
                k=int(v<0)
                dest.append(a+k*m+(j+v)%m)
                reversal.append(a+(1-k)*m+j)
                labels.append(j)
    S=theta_basis(reversal)
    n=len(dest)
    U=adj(S) @ np.eye(n)[:,dest] @ S
    P=[]
    for x in range(m):
        p=adj(S) @ np.diag(np.array(labels)==x) @ S
        close(p,np.rint(p.real))
        P.append(np.rint(p.real))
    return U,P


def random_basis(n,rng):
    X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    Q,R=np.linalg.qr(X)
    return Q*(R.diagonal()/abs(R.diagonal()))


def lower(T,p):
    """Proposed bound with the trivial branch at and below one half."""
    r=1/(2*T)
    if p<=.5:
        return 0.
    if p<=1-r:
        return (2*p-1)*log(2*T-1)
    if p>=1.:
        return -log(r)
    return p*log(p/r)+(1-p)*log((1-p)/(1-r))


def gibbs(M,t):
    vals,V=np.linalg.eigh(M)
    w=np.exp(t*(vals-vals.max()))
    return (V*(w/w.sum())) @ V.T


def launch(U,P,T,A,rho,direct_test=False):
    n=len(U)
    close(rho,rho.real)
    close(rho,adj(rho))
    close(tr(rho),1.)
    p=tr(rho @ A)
    if direct_test:
        close(p,direct(U,P,rho,[1]*T))
    probs=np.linalg.eigvalsh(rho)
    assert probs.min()>-1e-10
    probs=probs[probs>0]
    D=np.sum(probs*np.log(n*probs))
    assert D>=lower(T,p)-1e-9
    assert max(2*p-1,0)**2 <= tr(rho@rho)*tr(A@A.conj())+1e-9
    return p,D


def examine(U,P,T,rng,census):
    n=len(U)
    eye=np.eye(n)
    close(U,U.T)
    close(U @ adj(U),eye)
    close(sum(P),eye)
    for x in P:
        close(x @ x,x)
        close(x,x.T)
        close(x,x.real)
    A,minus=history(U,P,T)
    B=A.conj()
    close(B,minus)
    close(adj(A),A)
    ev,V=np.linalg.eigh(A)
    assert ev[0]>-1e-10 and ev[-1]<1+1e-10
    q=tr(A)/n
    g=tr(A@B)/n
    close(q,direct(U,P,eye/n,[1]*T))
    close(g,direct(U,P,eye/n,[-1]*T+[1]*T))
    assert -1e-10<=g<=q+1e-10
    assert q+(T-1)*g<=.5+1e-10
    M=(A+B).real
    vals,Z=np.linalg.eigh(M)
    assert vals[0]>-1e-10 and vals[-1]<2+1e-10
    assert sum(np.maximum(vals-1,0)**2)<=n*g+1e-9
    assert g<=1/(2*T)+1e-9
    noncommuting=norm(A@B-B@A)>1e-6
    census["devices"]+=1
    census["noncommuting"]+=int(noncommuting)
    # For B=conj(A), its eigencolumns can be chosen as conj(V).
    overlaps=np.abs(adj(V) @ V.conj())**2
    ts=(0.,.02,.1,.4,1.,log(2*T-1),2.,3.,5.,9.,16.)
    for t in ts:
        lhs=np.mean(np.exp(t*vals))
        a=np.exp(t*ev)
        gt=(a @ overlaps @ a)/n
        middle=1+2*q*expm1(t)+g*expm1(t)**2
        upper=max(exp(t),1+expm1(2*t)/(2*T))
        chain=(lhs,gt,middle,upper)
        for x,y in zip(chain,chain[1:]):
            assert x <= y+2e-10*max(1,abs(y)),chain
        census["exponential"]+=1
    Y=rng.normal(size=(n,3))
    R=Y @ Y.T
    pure=np.outer(Z[:,-1],Z[:,-1])
    states=[gibbs(M,t) for t in ts]+[R/tr(R),pure]
    for i,rho in enumerate(states):
        p,D=launch(U,P,T,A,rho,i==len(states)-1)
        census["states"]+=1
        if noncommuting and p>.5+1e-7:
            census["above_half"]+=1
            if p>1-1/(2*T)+1e-7:
                census["upper_branch"]+=1
            elif p<1-1/(2*T)-1e-7:
                census["lower_branch"]+=1
    return A,q,g,norm(A@B-B@A),vals[-1]/2


def main():
    rng=np.random.default_rng(524)
    census=Counter()
    saturated=0
    strict=0
    rows=[]
    for T in (2,3,4,5,8,12):
        r=1/(2*T)
        for shuttle,pair in [(1,0),(0,1),(1,1),(1,2),(2,1)]:
            U,P=device(T,shuttles=shuttle,pairs=pair)
            A,q,g,comm,_=examine(U,P,T,rng,census)
            close(q+(T-1)*g,.5)
            close(comm,0.)
            lam=2*T*shuttle/len(U)
            close(g,lam*r)
            M=(A+A.conj()).real
            rho=gibbs(M,log(2*T-1))
            p,D=launch(U,P,T,A,rho,True)
            close(p,.5+lam*(.5-r))
            close(D,lower(T,p))
            saturated+=1
            if pair==0:
                for weight in [1-r,1-r/2,1-r/8,1.]:
                    rho=weight*A.real + (1-weight)*(np.eye(len(A))-A.real)/(len(A)-1)
                    p,D=launch(U,P,T,A,rho,True)
                    close(p,weight)
                    close(D,lower(T,p))
                    saturated+=1
        for m,pairs in ((3,0),(4,0),(3,1)):
            U,P=device(T,m,pairs=pairs)
            n=len(U)
            if not pairs and n//2+1<m:
                continue
            for rep in range(3):
                # Perturb the one-step unitary coherently, holding P fixed.
                X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
                vals,V=np.linalg.eigh(X+adj(X))
                vals/=np.max(np.abs(vals))
                for eps in (.02,.08,.2,.4,.8):
                    L=(V*np.exp(1j*eps*vals)) @ adj(V)
                    W=L @ U @ L.T
                    A,q,g,comm,pmax=examine(W,P,T,rng,census)
                    if rep==0 and m==3 and eps==.2 and pairs==1:
                        p,D=launch(W,P,T,A,gibbs((A+A.conj()).real,5.),True)
                        assert comm>1e-4 and p>.5
                        rows.append((T,q,g,comm,pmax,p,D,lower(T,p)))
                    if comm>1e-4 and pmax>.5+1e-7:
                        strict+=1
                L=random_basis(n,rng)
                examine(L @ L.T,P,T,rng,census)
    print("Synthetic checks. No experimental inputs.")
    print("T   q         g         comm_F    p_max     p(t=5)    KL        bound")
    for T,*row in rows:
        print(f"{T:2d}  "+"  ".join(f"{v:.6f}" for v in row))
    for key in ("devices","noncommuting","exponential","states","above_half","lower_branch","upper_branch"):
        print(key,census[key])
    print("perturbed devices above one half with commutator norm > 0.0001",strict)
    print("verified equality launches",saturated)
    assert min(strict,census["lower_branch"],census["upper_branch"])>0
    print("All checks passed.")


if __name__=="__main__":
    main()
