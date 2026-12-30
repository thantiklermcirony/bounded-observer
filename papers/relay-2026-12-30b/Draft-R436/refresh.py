"""R436. Sequential Bell acceptance through one persistent hidden register.
Synthetic, deterministic. Python 3.11.9 and NumPy. No sibling imports.
"""
import os
for variable in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[variable] = "1"
import numpy as np

TOL = 2e-10
N = 8


def check(x, y):
    np.testing.assert_allclose(x, y, rtol=TOL, atol=TOL)


def dag(A):
    return A.conj().T


def norm(A):
    return np.linalg.norm(A, 2)


def random_unitary(h, rng):
    A = rng.normal(size=(h,h))+1j*rng.normal(size=(h,h))
    Q, R = np.linalg.qr(A)
    return Q*(np.diag(R)/abs(np.diag(R)))


def channel(h, terms, retain):
    """With weight retain apply a mixture of unitaries, else replace by I/h."""
    E = np.eye(h)
    check(sum(p for p,U in terms), 1.)
    assert all(p >= 0 for p,U in terms) and 0 <= retain <= 1
    for _, U in terms:
        check(dag(U)@U, E)

    def phi(A):
        spun = sum(p*(U@A@dag(U)) for p,U in terms)
        return retain*spun+(1-retain)*np.trace(A)*E/h

    # Column vectorization with an orthonormal basis for traceless matrices.
    v = E.ravel(order="F")/np.sqrt(h)
    Q = np.linalg.qr(v[:,None],mode="complete")[0][:,1:]
    check(dag(Q)@v, np.zeros(h*h-1))
    S = retain*sum(p*np.kron(U.conj(),U) for p,U in terms)+(1-retain)*np.outer(v,v)
    check(S@v, v)
    check(dag(S)@v, v)
    lam = norm(dag(Q)@S@Q)
    assert lam <= retain+TOL
    return phi, S, min(1., lam)


def run(U, h, terms, retain):
    """Track unnormalized hidden density along the path of unchanged labels."""
    d = len(U)//h
    check(dag(U)@U, np.eye(d*h))
    E = np.eye(h)
    phi, S, lam = channel(h, terms, retain)
    # Active then hidden then independent reference. Launch and test the
    # maximally entangled vector again on each turn, leaving hidden in place.
    launch = np.kron(np.eye(d).reshape(-1,1)/np.sqrt(d),E)
    launch = launch.reshape(d,d,h,h).transpose(0,2,1,3).reshape(d*h*d,h)
    evolve = np.kron(U,np.eye(d))
    M = np.trace(U.reshape(d,h,d,h),axis1=0,axis2=2)/d
    check(dag(launch)@evolve@launch, M)
    assert norm(M) <= 1+TOL
    q = np.trace(dag(M)@M).real/h
    rate = lam+(1-lam)*q

    # SVD M=L diag(s) R. Check the intervening weighted transfer norm.
    L,s,R = np.linalg.svd(M)
    root = np.sqrt(np.kron(s,s))
    middle = np.kron(R.conj(),R)@S@np.kron(L.conj(),L)
    weighted = root[:,None]*middle*root[None,:]
    assert norm(weighted) <= rate+TOL

    state = E/h
    probs = []
    for k in range(N):
        if k:
            before = state
            state = phi(before)
            check(S@before.ravel(order="F"),state.ravel(order="F"))
        joint = launch@state@dag(launch)
        survived = dag(launch)@evolve@joint@dag(evolve)@launch
        state = M@state@dag(M)
        np.testing.assert_allclose(survived, state, atol=TOL*np.linalg.norm(joint), rtol=TOL)
        assert np.linalg.eigvalsh(state)[0] >= -TOL
        p = np.trace(state).real
        assert -TOL <= p <= q*rate**k+TOL
        probs.append(p)
    return q, lam, np.array(probs)


def main():
    assert __debug__, "Run with assertions enabled"
    print("One persistent hidden register. Survival through eight Bell tests.")
    print("Projection flags  q    lambda    actual         upper          fresh q^8")
    for h, n in ((2,1), (5,2), (5,4), (3,0), (3,3)):
        # Marked hidden levels apply Z, so the unchanged-label M is a projection.
        E = np.eye(h)
        P = np.diag([1.]*n+[0.]*(h-n))
        U = np.kron(np.eye(2),P)+np.kron(np.diag([1.,-1.]),E-P)
        for retain in (0., .125, .4, .75, 1.):
            q, lam, y = run(U,h,[(1.,E)],retain)
            check(lam,retain)
            check(q,n/h)
            envelope = q*(retain+(1-retain)*q)**np.arange(N)
            check(y,envelope)
            if h == 2:
                print(f"                  {q:.2f}   {lam:.3f}     {y[-1]:.9f}    "
                      f"{envelope[-1]:.9f}    {q**N:.9f}")
                if retain == 1:
                    check(y,np.full(N,.5))
                    check(y[-1]/q**N,128.)
    print("25 projection models attained the bound at every tested length.")
    print("Unrefreshed shared flag accepts 1/2 vs 1/256 for fresh hidden draws.")

    rng = np.random.default_rng(4361)
    print("Noncommuting mixtures with replacement. Lambda from traceless singular values.")
    print("d  h    retain    lambda     q          actual         upper")
    for d,h,retain in ((2,2,.7),(2,3,.9),(4,2,.6),(4,3,1.)):
        U = random_unitary(d*h,rng)
        terms = [(p,random_unitary(h,rng)) for p in (.2,.35,.45)]
        A,B = terms[0][1],terms[1][1]
        assert norm(A@B-B@A) > .01
        M = np.trace(U.reshape(d,h,d,h),axis1=0,axis2=2)/d
        assert norm(M@dag(M)-dag(M)@M) > .001
        phi,_,_ = channel(h,terms,retain)
        assert norm(phi(M@dag(M))-M@phi(np.eye(h))@dag(M)) > .001
        q,lam,y = run(U,h,terms,retain)
        assert lam < retain-1e-5
        bound = q*(lam+(1-lam)*q)**(N-1)
        print(f"{d}  {h}    {retain:.2f}      {lam:.6f}   {q:.6f}   {y[-1]:.6e}   {bound:.6e}")
    print("All explicit joint updates, restricted norm and survival checks passed.")


if __name__ == "__main__":
    main()
