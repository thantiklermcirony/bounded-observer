"""R192. Recover the geometry from synthetic oblique frame comparisons."""
import numpy as np
from components import X,Z,pauli,unitary,check,adj,dot

rng = np.random.default_rng(1925)
def coeff(M,P,Q):
    c = np.linalg.lstsq(np.column_stack([P.ravel(),Q.ravel()]),M.ravel(),rcond=None)[0]
    check(M,c[0]*P+c[1]*Q)
    check(c.imag)
    return c.real

count=0
for copies in [1,2,3]:
    n=4*copies
    I=np.eye(n)
    for trial in range(60):
        R=unitary(n)
        axes=np.array([R@np.kron(np.eye(copies),np.kron(X,s))@adj(R) for s in pauli])
        mass=np.diag(rng.uniform(.1,5.,size=copies))
        B=R@np.kron(mass,np.kron(Z,np.eye(2)))@adj(R)
        # Unlabelled directions with unrelated lengths and oblique angles.
        T=rng.normal(size=(3,3))
        while np.linalg.cond(T)>15:
            T=rng.normal(size=(3,3))
        A=np.array([dot(row,axes) for row in T])
        S=[]
        for i,M in enumerate(A):
            q=np.linalg.norm(T[i])
            t=rng.choice([-1,1])*rng.uniform(.2,1.5)
            U=R@np.kron(np.diag(np.exp(1j*rng.uniform(-3,3,copies))),np.eye(4))@adj(R)
            S.append(U@(np.cosh(t/2)*I+np.sinh(t/2)*M/q))
        # Infer all gains and transverse coefficients using only matrices.
        G=np.empty((3,3))
        for i,(M,F) in enumerate(zip(A,S)):
            a,b=coeff(adj(F)@F,I,M)
            c,d=coeff(adj(F)@M@F,I,M)
            assert a*d-b*c>0 and abs(b)>1e-4
            check(a,d)
            check(a*d-b*c,1)
            q2=c/b
            assert q2>0
            check(adj(F)@B@F,B)
            check(M@B+B@M)
            check(M@M,q2*I)
            Q=adj(F)@M@F-M
            for j,N in enumerate(A):
                W=adj(F)@N@F-N
                l=np.vdot(Q,W).real/np.vdot(Q,Q).real
                check(W,l*Q)
                G[i,j]=q2*l
                check(M@N+N@M,2*G[i,j]*I)
            count+=1
        check(G,T@T.T)
        assert np.linalg.eigvalsh(G)[0]>0
        p=rng.normal(size=3)
        H=B+dot(p,A)
        check(H@H,B@B+(p@G@p)*I)
print(f"{count} synthetic unknown boosts, 180 oblique bases, ranks 4, 8, 12.")
print("Inferred gains, independent transverse comparisons, metric and held-out squared dynamics passed.")

I=np.eye(3)
for i in (0,1):
    A=np.diag(I[i])
    N=np.diag(I[1-i])
    S=I+(np.sqrt(2)-1)*A
    check(S@S,I+A)
    check(S@A@S,2*A)
    check(S@N@S,N)
    check(A@N-N@A)
    assert np.linalg.matrix_rank(A@A)==1
print("Commuting three-channel control passes directional mixing but has no positive Clifford metric.")

from itertools import combinations
points=np.arange(-4,5,dtype=float)
def margin(E,triple):
    i,j,k=triple
    return abs(E[j]-((k-j)*E[i]+(j-i)*E[k])/(k-i))
triples=list(combinations(range(9),3))
shell=np.hypot(1,points)
best=min(margin(shell,t) for t in triples)
assert abs(best-((np.sqrt(5)+np.sqrt(17))/2-np.sqrt(10)))<1e-12 and best>.017
for _ in range(200):
    energies=rng.normal(size=(4,1))+points*rng.normal(size=(4,1))
    observed=energies[rng.integers(0,4,size=9),np.arange(9)]
    assert min(margin(observed,t) for t in triples)<1e-10
print(f"Nine points on E=sqrt(1+p^2), p=-4,...,4. Minimum interpolation gap {best:.9f}.")
print("200 four-channel affine selections had at least one collinear triple.")
