"""Fixed sources. Physical branch amplitudes, an incompatible assignment and a feasible control."""
from bell import *
def check(X,P):
    d=X.shape[1]
    L=np.eye(d)
    close(dag(X)@X,L)
    Y=np.hstack([p@X for p in P])
    F=[dag(X)@p@X for p in P]
    close(sum(F),L)
    K=dag(Y)@X@dag(X)@Y
    close(K,np.block([[a@b for b in F] for a in F]))
    H=np.array([[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])
    Z=np.vstack([np.hstack([h*X/4 for h in row]) for row in H])
    close(dag(Z)@Z,np.eye(4*d)/4)
    gap=norm(dag(Z)@Z-dag(Y)@Y,2)
    close(gap,max(norm(a-L/4,2) for a in F))
    # maximally entangled input with inaccessible reference
    G=np.vstack([(p@X).ravel() for p in P])/sqrt(d)
    D=G.reshape(4,len(X),d).transpose(0,2,1).reshape(4*d,len(X))
    close(D@(X@dag(X)).T@dag(D),K.T/d)
    return gap
rng=np.random.default_rng(27808)
P=[np.kron(outer(phi(a)),np.eye(4)) for a in s]
X=np.vstack([np.eye(4)/2 for _ in range(4)])
# Put equal amplitude into each orthogonal Bell sector.
X=np.kron(basis(I),np.eye(4))@X
close(check(X,P),0.)
for _ in range(50):
    V=rng.normal(size=(16,4))+1j*rng.normal(size=(16,4))
    X=np.linalg.qr(V)[0]
    assert check(X,P)>.01
print('51 encodings. Joint effects, coherent reference, one compatible and 50 incompatible assignments passed.')
