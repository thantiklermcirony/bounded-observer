"""First finite check on operators, including a non-pair generator."""
from itertools import combinations
import numpy as np

def run(n,rep):
    E=list(combinations(range(n),2))
    if rep=='spins':
        d=2**n
        matrices=[np.eye(d).reshape((2,)*(2*n)).swapaxes(i,j).reshape(d,d)
                  for i,j in E]
    elif rep=='sites':
        d=n
        matrices=[]
        for i,j in E:
            S=np.eye(n)
            S[[i,j]]=S[[j,i]]
            matrices.append(S)
    else:
        # S4 permutes its three pair partitions. Restrict to the zero-sum plane.
        assert n==4
        parts=[{frozenset((0,x)),frozenset(set(range(n))-{0,x})} for x in range(1,4)]
        Q=np.array([[1,1],[-1,1],[0,-2]])/np.sqrt([2,6])
        d=2
        matrices=[]
        for i,j in E:
            p={i:j,j:i}
            P=np.eye(3)[:,[parts.index({frozenset(p.get(k,k) for k in a) for a in part}) for part in parts]]
            matrices.append(Q.T@P@Q)
    def S(i,j):
        return matrices[E.index(tuple(sorted((i,j))))]
    def tr(A):
        return np.trace(A).real/d
    x=tr(S(0,1)@S(1,2))
    y=tr(S(0,1)@S(2,3))
    alpha=2*(1-2*x+y)
    beta=2*(1+(n-4)*x-(n-3)*y)
    def comm(A,B):
        return 1j*(A@B-B@A)
    for i,j in E:
        C=np.array([comm(S(i,k),S(i,j)) for k in range(n) if k not in (i,j)])
        G=C.reshape(len(C),-1)
        assert np.allclose(G.conj()@G.T/d,alpha*np.eye(n-2)+2*(x-y))
    def data(H):
        return np.array([comm(H,A) for A in matrices]).reshape(-1)/np.sqrt(d)
    L=np.column_stack([data(H) for H in matrices])
    M=(L.conj().T@L).real
    B=np.array([[float(k in edge) for edge in E] for k in range(n)])
    P=np.ones_like(M)/len(E)
    Q=B.T@(np.eye(n)-np.ones((n,n))/n)@B/(n-2)
    assert np.allclose(M,n*beta*Q+2*(n-1)*alpha*(np.eye(len(E))-P-Q))
    fit=np.linalg.pinv(M,rcond=1e-9)
    coeff=np.sin(np.arange(len(E))+.21)
    ok=L@coeff
    recovered=fit@(L.T.conj()@ok).real
    assert np.allclose(L@recovered,ok)
    perturb=data(comm(S(0,1),S(1,2)))
    alt=ok+perturb
    pred=fit@(L.T.conj()@alt).real
    assert np.allclose(pred,recovered)
    res=np.linalg.norm(alt-L@pred)**2
    assert abs(res-np.linalg.norm(perturb)**2)<1e-7 and res>1e-6
    print('%6s n=%d a=%.5g b=%.5g rank=%d/%d hidden-curvature=%.6g'%
          (rep,n,alpha,beta,np.linalg.matrix_rank(M,tol=1e-7),len(E),res))

for n in (4,5,6):
    for rep in ['sites','spins']:
        run(n,rep)
run(4,'plane')
