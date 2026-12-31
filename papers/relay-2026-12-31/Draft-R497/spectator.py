"""The same pinched reader for all extensions of one marginal."""
import numpy as np
rng = np.random.default_rng(497)
def cm(n,m):
    return rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))

def dag(A):
    return A.conj().T

def norm(A):
    return np.linalg.svd(A,compute_uv=False).sum()

def close(x,y):
    assert np.linalg.norm(x-y)<1e-10

def check(d,aux):
    # A random full-support mean, with two coherent cells.
    cell = np.arange(d)%2
    mask = cell[:,None]==cell[None,:]
    B = cm(d,d)*mask
    H = B/np.linalg.norm(B)
    rho = H@dag(H)
    W = np.linalg.qr(cm(d+3,d))[0]
    effects = [np.outer(row.conj(),row) for row in W]
    close(sum(effects),np.eye(d))
    # Purification with factor H may use any cell-respecting factorization.
    xi = [(dag(H)@F@H).T for F in effects]
    delta = [x*(~mask) for x in xi]
    budget = sum(norm(x) for x in delta)
    # Arbitrary extension via a spectator isometry followed by a partial trace.
    J = np.linalg.qr(cm(d*aux,d))[0].reshape(d,aux,d)
    psi = np.einsum('si,abi->sab',H,J)
    eta = np.einsum('sab,tcb->satc',psi,psi.conj())
    close(np.einsum('sata->st',eta),rho)
    change = 0
    for F,D in zip(effects,delta):
        X = np.einsum('ts,satc->ac',F*(~mask),eta)
        close(X,np.einsum('abi,ij,cbj->ac',J,D,J.conj()))
        change += norm(X)
    assert change <= budget+1e-10
    # Independent preparation of an ensemble with the chosen mean.
    Q = np.linalg.qr(cm(d+2,d))[0]
    signals = [np.outer(H@v,(H@v).conj()) for v in Q]
    close(sum(signals),rho)
    tv = sum(abs(np.trace(F@(s*(~mask)))) for s in signals for F in effects)/2
    via = sum(abs(np.vdot(v.conj(),x@v.conj())) for v in Q for x in delta)/2
    close(tv,via)
    assert tv <= budget/2+1e-10

for d in (3,4,5,6):
    for aux in (1,2,4):
        for _ in range(8):
            check(d,aux)
print("96 extension checks and 96 ensembles, signal dimension 3 through 6.")
print("Purified output differences, partial traces, weighted TV and contraction passed within 1e-10.")
# Direct probabilities for the two rare inputs with the four joint basis states ordered 00,01,10,11.
sym = np.array([0.,1,1,0])/np.sqrt(2)
effect = np.outer(sym,sym)+np.diag([.5,0.,0.,.5])
probs = [np.array([1,1,h,h])@effect@np.array([1,1,h,h])/4 for h in (1,-1)]
close(np.array(probs),np.array([.75,.25]))
print("Rare rows give 0.75 and 0.25 against the same pinched probability 0.50.")
