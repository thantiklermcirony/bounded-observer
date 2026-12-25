"""Signed swap chains and an initially unknown carrier. Synthetic only."""
import numpy as np
from turns import randU, adj, eq, half, Z, X, I, tensor

def signs(M):
    d = int(round(len(M)**.5))
    T = np.eye(d*d)
    S = T.reshape(d,d,d,d).transpose(1,0,2,3).reshape(d*d,d*d)
    return sum(s*((T+s*S)@M@(T+s*S))/4 for s in (1,-1))

def advance(A,B):
    d = len(A)
    return np.einsum("ikjk->ij",signs(np.kron(A,B)).reshape(d,d,d,d))

def double(A,B,U,V):
    T = tensor(U,V)
    return np.trace(signs(T@signs(tensor(A,B))@adj(T))).real

def data(rho,k):
    rows = [rho]
    e = [1.]
    for n in range(1,k+1):
        if n>1:rows.append(advance(rows[-1],rho))
        eq(rows[-1],np.linalg.matrix_power(rho,n))
        e.append(sum((-1)**(j-1)*e[n-j]*np.trace(rows[j-1]).real for j in range(1,n+1))/n)
    return rows,e

def coeff(e,r):
    return np.array([(-1)**(j-1)*e[r-j]/(r*e[r]) for j in range(1,r+1)])

def combine(rows,c):
    return sum(t*A for t,A in zip(c,rows))

def run():
    rng = np.random.default_rng(399)
    for d in range(2,7):
        for _ in range(5):
            A,B = [u@np.diag(rng.normal(size=d))@adj(u) for u in (randU(rng,d),randU(rng,d))]
            U,V = randU(rng,d),randU(rng,d)
            eq(advance(A,B),(A@B+B@A)/2)
            eq(double(A,B,U,V),(np.trace(A@adj(V)@U)*np.trace(B@adj(V)@U).conjugate()).real)
    print("25 signed two-arm tests using explicit projectors and indefinite inputs.")
    base = randU(rng,6)
    def embed(X):
        M = np.zeros((6,6),complex)
        M[:4,:4] = X
        M[4:,4:] = randU(rng,2)
        return base@M@adj(base)
    def inner(A):return (adj(base)@A@base)[:4,:4]
    active = [tensor(X,I),tensor(I,X),half(tensor(Z,I)),half(tensor(I,Z))]
    letters = [embed(A) for A in active]
    rho = base[:,0:1]@adj(base[:,0:1])
    ranks = []
    for _ in range(7):
        rows,e = data(rho,7)
        r = next(i for i in range(1,8) if abs(e[i])<1e-12)-1
        ranks.append(r)
        if len(ranks)>1 and ranks[-1]==ranks[-2]:break
        rho = (rho+sum(U@rho@adj(U) for U in letters))/(len(letters)+1)
    assert ranks==[1,3,4,4]
    print("Saturated ranks",ranks,"on six available levels. Two stay inaccessible.")
    c = coeff(e,r)
    A = combine(rows,c)
    eq(A,base[:,:4]@adj(base[:,:4])/4)
    raw,correct = [],[]
    for u,v in [(2,None),(3,None),(0,None),(1,2),(2,3)]:
        U = letters[u]
        V = letters[v] if v is not None else np.eye(6)
        raw.append(double(rho,rho,U,V))
        ans = sum(c[i]*c[j]*double(rows[i],rows[j],U,V) for i in range(r) for j in range(r))
        eq(ans,abs(np.trace(inner(adj(V)@U))/4)**2)
        correct.append(ans)
    assert abs(raw[0]-correct[0])>.01
    print("Before correction",*[round(x+1e-13,6) for x in raw])
    print("After correction",*[round(x+1e-13,6) for x in correct])
    # The normalized Newton polynomial is positive even below full support rank.
    cases = 0
    for d in range(2,7):
        for _ in range(4):
            Q = randU(rng,d)
            lam = np.sort(rng.uniform(.25,1,size=d))[::-1]
            R = Q@np.diag(lam/lam.sum())@adj(Q)
            rows,e = data(R,d)
            for k in range(1,d+1):
                F = combine(rows,coeff(e,k))
                P = Q[:,:k]@adj(Q[:,:k])
                vals = np.linalg.eigvalsh(F)
                assert -1e-10<=vals[0] and vals[-1]<=1/k+1e-10
                eq(F.trace(),1.)
                eta = 2*(1-k*(F@F).trace().real)
                assert np.linalg.norm(F-P/k,ord='nuc')<=eta+2e-10
                U = randU(rng,d)
                V = randU(rng,d)
                wf = abs(np.trace(F@adj(V)@U))**2
                wp = abs(np.trace(P@adj(V)@U)/k)**2
                assert abs(wf-wp)<=2*eta+2e-10
                assert abs(k*np.trace(F@U@F@adj(U))-np.trace(P@U@P@adj(U))/k)<=2*eta+2e-10
                cases += 1
    print(cases,"truncated Newton and purity checks.")
    rows,e = data(np.diag([.6,.3999,.0001]),3)
    A = combine(rows,coeff(e,2))
    delta = 2*(1-2*np.trace(A@A))
    print("Two selected levels out of three. Trace norm %.8f, bound %.8f."%
          (np.linalg.norm(A-np.diag([.5,.5,0]),ord='nuc'),delta))
    print("PASS. Synthetic. Absolute rank cutoff 1e-12 only for the known separated example.")
if __name__=='__main__':run()
