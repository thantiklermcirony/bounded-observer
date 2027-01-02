"""Compare early probabilities with an independent evaluation of the R560 ring."""
from station import np,kron,dag,sq,close,apparatus,unitary,action,direct
from itertools import combinations,product
rng=np.random.default_rng(563)
def herm(q):
    H=rng.normal(size=(q,q))+1j*rng.normal(size=(q,q))
    return (H+dag(H))/2
def run(q):
    d=q**4
    Q,P,J=apparatus(q)
    t=1/12
    for i in range(12):
        U,V,G=(unitary(herm(q),1) for j in range(3))
        pair=kron(U.ravel(),V.ravel())/q
        close(sq(P@pair),sq(U@V-V@U)/(2*q**3))
        B=kron(G,G.conj())
        A=kron(B,B)
        for M in (P,Q,J):close(A@M,M@A)
    print(f"q={q}   12 random projector and basis tests passed")
    for i in range(2):
        doors=[unitary(herm(q),.9) for j in range(5)]
        triples=list(combinations(doors,3))
        S=sum(action(*x) for x in triples)
        w=0.
        for x in triples:
            p=direct(x,7,7)
            close(p[:7],0.)
            close(p[7]*d*q**3/(24*t**7),action(*x),1e-10)
            w+=p[7]
        recovered=w*d*q**3/(24*t**7)
        close(S,recovered)
        L=[u@dag(v) for u,v in product(doors,repeat=2)]
        full=sum(sq(u@v-v@u)/2 for u,v in product(L,repeat=2))
        measured=direct(doors,7,7)[7]*16**7*d*q**3
        close(full,measured,1e-8)
        assert 24*S<=full+1e-10 and full<=120*S+1e-10
        print(f"S={S:.9f} recovered={recovered:.9f}  full/S={full/S:.7f}")
def weak():
    q=3
    K=[herm(q) for i in range(4)]+[np.zeros((q,q))]
    def term(A,B,C):return sq((A-B)@(C-B)-(C-B)@(A-B))/2
    limit=sum(term(*x) for x in combinations(K,3))
    print("q=3 7-step signal with fixed rescaled generators. No equilibrium sampling.")
    print("eps     S/eps^4   limiting P  leakage bound/eps^2   link gap/eps^2")
    for k in [1,2,3,4,5,6,7]:
        eps=2.**(-k)
        U=[unitary(H,eps) for H in K]
        ratio=sum(direct(x)[7] for x in combinations(U,3))*12**7*q**7/24/eps**4
        cost=sum(1-abs(np.trace(u)/q)**2 for u in U)/8/q**4
        D=[kron(u,u.conj())-np.eye(q*q) for u in U]
        lam=np.linalg.eigvalsh(sum(dag(a)@a for a in D))[1]
        print(f"{eps:.6f}  {ratio:.6f}   {limit:.6f}   {cost/eps**2:.7f}  {lam/eps**2:.6f}")
    assert abs(ratio/limit-1)<.02
if __name__=="__main__":
    for q in [2,3]:run(q)
    weak()
