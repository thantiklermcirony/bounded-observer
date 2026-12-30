"""R438. Finite pure-environment implementation of a quiet CP instrument.
Python 3.11.9 and NumPy. Synthetic matrices, no external files.
Order is (quiet history, port), then (red age, past history, loss index).
The experimenter's external reference is carried in the column dimension.
"""
from math import log2
import numpy as np


def adj(M):
    return M.conj().T


def check(x,y):
    np.testing.assert_allclose(x,y,atol=1e-11,rtol=1e-10)


def rank(M):
    return np.linalg.matrix_rank(M,tol=1e-10) if M.size else 0


def dimension(h,q,r,N):
    return h*q**N+r*sum(q**j for j in range(N))


def construct(K,N):
    h,q = len(K[0]),len(K)
    assert rank(np.stack(K).reshape(q,-1)) == q
    D = np.eye(h)-sum(adj(A)@A for A in K)
    d,V = np.linalg.eigh(D)
    assert min(d) >= -1e-12
    keep = d > 1e-12
    B = np.sqrt(d[keep])[:,None]*adj(V[:,keep])
    check(adj(B)@B,D)
    r = len(B)
    dim = dimension(h,q,r,N)
    start = h*q**N
    slots = []
    for a in range(N):
        slots.append(start)
        start += r*q**(N-1-a)
    assert start == dim
    U = np.zeros((dim,dim),complex)
    fixed = []
    for k in range(q**(N-1)):
        src = slice(k*h,(k+1)*h)
        fixed.extend(range(src.start,src.stop))
        for i,A in enumerate(K):
            dst = (q*k+i)*h
            U[dst:dst+h,src] = A
        dst = slots[0]+k*r
        U[dst:dst+r,src] = B
    # At age a only histories that can advance before the deadline are fixed.
    for a in range(N-1):
        w = r*q**(N-2-a)
        U[slots[a+1]:slots[a+1]+w,slots[a]:slots[a]+w] = np.eye(w)
        fixed.extend(range(slots[a],slots[a]+w))
    check(adj(U[:,fixed])@U[:,fixed],np.eye(len(fixed)))
    free = sorted(set(range(dim))-set(fixed))
    Q,_ = np.linalg.qr(U[:,fixed],mode="complete")
    U[:,free] = Q[:,len(fixed):]
    check(adj(U)@U,np.eye(dim))
    check(U@adj(U),np.eye(dim))
    return U,D,slots,r


def fresh_pairs(U,slots,h,q,r,N):
    """Keep every earlier port and its reference externally. Present a
    fresh Bell pair on each quiet branch. The ranks are Schmidt ranks
    across the indicated cut. Red trajectories are carried to tick N.
    """
    dim = len(U)
    psi = np.eye(dim,h)/np.sqrt(h)
    final_red = []
    for j in range(1,N+1):
        out = U@psi
        quiet = out[:slots[0]].reshape(q**N,-1)
        assert rank(quiet) == q**j
        red = out.copy()
        red[:slots[0]] = 0
        width = r*q**(j-1)
        assert rank(red) == width
        for a in range(N-j+1):
            expected = np.zeros_like(red)
            expected[slots[a]:slots[a]+width] = out[slots[0]:slots[0]+width]
            check(red,expected)
            if a < N-j:
                red = U@red
        final_red.append(red)
        if j < N:
            # Save the old port with the reference and supply a fresh port.
            psi = np.zeros((dim,h*quiet.shape[1]),complex)
            psi[:slots[0]] = np.einsum("ka,bc->kbca",quiet,np.eye(h)/np.sqrt(h)).reshape(slots[0],-1)
    red_span = np.column_stack(final_red)
    total_red = rank(red_span)
    assert total_red == dim-slots[0]
    assert h*rank(quiet)+total_red == dim
    return rank(quiet),total_red


def adaptive(K,U,D,h,q,N,rng):
    """Two-outcome interventions on the live port AND a reference qubit.
    A fresh random instrument is chosen for each observed history.
    Compare every branch against ideal density updates including the
    conditional reference state after a first red, with no private reset.
    """
    dim, end, ref = len(U),h*q**N,2
    L = [np.kron(A,np.eye(ref)) for A in K]
    x = rng.normal(size=(h,ref))+1j*rng.normal(size=(h,ref))
    x /= np.linalg.norm(x)
    assert rank(x) == ref
    psi = np.zeros((dim,ref),complex)
    psi[:h] = x
    tree = [(psi,np.outer(x.ravel(),x.ravel().conj()))]
    lost, visits = 0.,0
    for j in range(1,N+1):
        nxt = []
        for psi,rho in tree:
            visits += 1
            out = U@psi
            quiet = out[:end].reshape(q**N,-1)
            check(quiet[q**j:],0.)
            ideal = sum(A@rho@adj(A) for A in L)
            check(quiet.T@quiet.conj(),ideal)
            red = out[end:]
            red_ref = np.einsum("ba,aibj->ij",D,rho.reshape(h,ref,h,ref))
            check(red.T@red.conj(),red_ref)
            lost += np.trace(red_ref).real
            if j == N:
                nxt.append((None,ideal))
                continue
            size = h*ref
            R = rng.normal(size=(2*size,size))+1j*rng.normal(size=(2*size,size))
            instrument = np.linalg.qr(R)[0].reshape(2,size,size)
            check(sum(adj(A)@A for A in instrument),np.eye(size))
            for A in instrument:
                child = np.zeros_like(psi)
                child[:end] = (quiet@A.T).reshape(end,ref)
                nxt.append((child,A@ideal@adj(A)))
        tree = nxt
        check(lost+sum(np.trace(rho).real for _,rho in tree),1.)
    return visits


def peak(h):
    # Algebraic channel from the uniform clock redraw. At odd h the
    # particular even-h midpoint sign cancellation need not hold.
    Q = np.ones((h,h))/h
    P = np.eye(h)-Q
    K = [np.outer(P[:,j],P[:,j])+np.outer(Q[:,j],Q[:,j]) for j in range(h)]
    check(sum(adj(A)@A for A in K),(1-1/h)*P+Q/h)
    return K


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    rng = np.random.default_rng(4381)
    I = np.eye(2)
    X = np.array([[0.,1.],[1.,0.]])
    Y = np.array([[0.,-1j],[1j,0.]])
    A = np.diag([1.,.6])
    B = np.diag([.85,.64])
    cases = [
        ("one Kraus", [X@A], 5),
        ("two, singular D",[np.sqrt(.3)*A,np.sqrt(.7)*Y@A],4),
        ("two, full D",[np.sqrt(.55)*B,np.sqrt(.45)*Y@B],3),
        ("lossless",[.6*I,.8*Y],3),
        ("Peak family",peak(3),3),
    ]
    print("Ranks with fresh Bell pairs and dimensions of the completed unitary")
    print("case             h  q  r  N   quiet memory   red span    total")
    visits = 0
    for name,K,N in cases:
        h,q = len(K[0]),len(K)
        U,D,slots,r = construct(K,N)
        memory,reds = fresh_pairs(U,slots,h,q,r,N)
        visits += adaptive(K,U,D,h,q,N,rng)
        print(f"{name:16s} {h}  {q}  {r}  {N}        {memory:3d}           {reds:3d}       {len(U):3d}")
    print(visits,"adaptive visits passed quiet-state and red-reference checks.")
    print("Peak h=q=r=100, exact dimension counts only. No large dilations allocated.")
    for N in (100,299):
        size = dimension(100,100,100,N)
        print(f"N={N}   decimal digits {len(str(size))}   log2 dimension {log2(size):.6f}")
    print("All unitary, history-rank and persistent red shifts passed.")


if __name__ == "__main__":
    main()
