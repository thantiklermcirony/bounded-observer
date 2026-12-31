"""Check constants, projector identities and a positive non-CP example in Errors.md."""
import numpy as np
from itertools import combinations


def trdist(x,y):
    return np.abs(np.linalg.eigvalsh(x-y)).sum()/2


def ray(v):
    return np.outer(v,v.conj())/np.vdot(v,v)


for m in range(2,9):
    I = np.eye(m,dtype=complex)
    slots = [ray(x) for x in I]
    pairs = list(combinations(I,2))
    signs = [ray(x+a*y) for x,y in pairs for a in (1,-1,1j,-1j)]
    lhs = sum(np.kron(P,P) for P in signs)+(3-m)*sum(np.kron(P,P) for P in slots)
    II = np.eye(m*m)
    S = II.reshape(m,m,m,m).swapaxes(0,1).reshape(m*m,m*m)
    assert np.allclose(lhs,II+S)
    probes = slots + [ray(x+a*y) for x,y in pairs for a in (1,1j)]
    assert len(probes)==m*m
    def L(P):
        return np.kron(I/m,P.T)
    for j,k in combinations(range(m),2):
        for z in (1,1j):
            X = ray(I[j]+z*I[k])-ray(I[j]-z*I[k])
            Z = slots[j]-slots[k]
            def avg(t):
                def fail(s):
                    P = (slots[j]+slots[k]+t*X+s*np.sqrt(1-t*t)*Z)/2
                    return 1-np.trace(np.kron(I,P)@L(P)).real
                return (fail(-1)+fail(1))/2
            assert abs(8*avg(.5)+avg(-1)-6*avg(0)-3*avg(1))<1e-12
    # Basis averaged transpose is Y -> (Y + Tr(Y)I)/(m+1).
    # On both carriers take full transpose, a positive joint map.
    d = m
    B = lambda X: (m-1)/(m+1)*X.T
    b = np.trace(B(I)).real
    def C(X):
        return (m-1)*X.T-m*B(X)+np.trace(X)*B(I)
    def T(X):
        return (C(X)+m*np.trace(B(X))*I/m)/(m-1+b)
    for func in [C,T]:
        choi = sum(np.kron(func(E.reshape(m,m)),E.reshape(m,m)) for E in II)
        assert np.linalg.eigvalsh(choi).min()>-1e-10
    assert np.allclose(np.trace(choi.reshape(m,m,m,m),axis1=0,axis2=2),I)
    v = np.arange(1,m*m+1)*np.exp(1j*np.arange(m*m))
    W = ray(v)
    rho = np.trace(W.reshape(m,m,m,m),axis1=1,axis2=3)
    mu = np.trace(W.reshape(m,m,m,m),axis1=0,axis2=2)
    nu = (m-1)/(m+1)*mu
    Fbar = (W.reshape(m,m,m,m).transpose(2,1,0,3).reshape(m*m,m*m)+np.kron(rho.T,I))/(m+1)
    assert np.linalg.eigvalsh(Fbar).min()>-1e-12
    Tjoint = sum(np.kron(T(I[:,[i]]@I[[j],:]),W.reshape(m,m,m,m)[i,:,j,:])
                 for i in range(m) for j in range(m))
    check = np.kron(B(I),mu)+np.kron(I,nu)-np.kron(B(rho),I)-b*Fbar
    assert np.allclose((m-1+b)*(Tjoint-Fbar),check)
    # Saturating exponent on a memory phase, including small errors.
    for theta in (.1,.01,.0001):
        U = I.copy()
        U[0,0] = np.exp(1j*theta)
        loss = max(1-np.trace(P@U@P@U.conj().T).real for P in probes)
        D = max(trdist(P,U@P@U.conj().T) for P in probes)
        assert abs(D-np.sin(theta/2))<1e-13 and abs(loss-D*D)<1e-13
    print(f"m={m}: {len(probes)} tests, moment, missing signs, channel repair, phase exponent passed")
