"""R438. Reversible finite-duration flags for one quiet contraction.
Python 3.11.9 and NumPy. Synthetic examples, no external files.

The small fixtures build the complete unitary. The h=100 application
works only with hidden matrices, scalars and slot counts. It matches
survival probabilities and does not implement the original quiet channel.
"""
import numpy as np
from math import ceil, log, log1p


def dag(A):
    return A.conj().T


def check(x,y):
    np.testing.assert_allclose(x,y,atol=1e-10,rtol=1e-10)


def unitary(n,rng):
    A = rng.standard_normal((n,n))+1j*rng.standard_normal((n,n))
    Q,R = np.linalg.qr(A)
    return Q*(np.diag(R)/abs(np.diag(R)))


def construct(M,N):
    """Explicit completion of [M; B] followed by red delay slots.
    Singular values are separated from one in the fixtures. The threshold
    used here is not a general numerical rank guarantee.
    """
    h = len(M)
    assert N >= 1
    L,s,R = np.linalg.svd(M)
    assert max(s) <= 1+1e-12
    active = 1-s*s > 1e-12
    r = int(sum(active))
    z = np.sqrt(1-s[active]**2)
    B = z[:,None]*R[active,:]
    C = L[:,active]*z
    E = -np.diag(s[active])
    check(dag(B)@B,np.eye(h)-dag(M)@M)
    check(C@dag(C),np.eye(h)-M@dag(M))
    completion = np.block([[M,C],[B,E]])
    check(dag(completion)@completion,np.eye(h+r))
    dim = h+N*r
    U = np.zeros((dim,dim),complex)
    U[:h+r,:h] = completion[:,:h]
    U[:h+r,dim-r:] = completion[:,h:]
    U[h+r:,h:dim-r] = np.eye((N-1)*r)
    check(dag(U)@U,np.eye(dim))
    check(U@dag(U),np.eye(dim))
    return U,B,C


def test(label,M,N):
    h = len(M)
    U,B,C = construct(M,N)
    r = len(B)
    dim = len(U)
    assert dim == h+N*r
    launch = np.eye(dim,h)
    fresh_red = np.eye(dim)[:,h:h+r]
    # The whole newly red space stays red for the remaining N-1 shifts.
    # No inversion of M is used. This tests r-dimensional slots even when
    # a particular initial vector can never reach a late first detection.
    red_copies = []
    current = fresh_red
    for j in range(N):
        check(dag(launch)@current,np.zeros((h,r)))
        check(current,np.eye(dim)[:,h+j*r:h+(j+1)*r])
        red_copies.append(current)
        current = U@current
    spread = np.hstack(red_copies)
    check(dag(spread)@spread,np.eye(N*r))
    check(spread@dag(spread),np.eye(dim)-launch@dag(launch))

    actual = launch
    quiet = np.eye(h)
    first_red = []
    cumulative = np.zeros((h,h),complex)
    for j in range(1,N+1):
        first_red.append(B@quiet)
        cumulative += dag(first_red[-1])@first_red[-1]
        quiet = M@quiet
        actual = U@actual
        check(actual[:h],quiet)
        check(cumulative,np.eye(h)-dag(quiet)@quiet)
        check(dag(actual[h:])@actual[h:],cumulative)
        for k in range(j):
            # A first detection at tick k+1 is still present at tick j.
            block = red_copies[j-1-k]@first_red[k]
            start = h+(j-1-k)*r
            check(actual[start:start+r],first_red[k])
            check(block[:h],np.zeros((h,h)))
            check(dag(block)@block,dag(first_red[k])@first_red[k])

    # At N+1, the first loss returns via the top of the last completion
    # column block. C has full column rank and B full row rank. Thus
    # C B has rank r even for singular M. Probabilities can also fail.
    returned = (U@actual)[:h]
    wanted = M@quiet
    check(returned-wanted,C@B)
    assert np.linalg.matrix_rank(C@B,tol=1e-10) == r
    error_effect = dag(returned)@returned-dag(wanted)@wanted
    worst = max(abs(np.linalg.eigvalsh(error_effect)))
    if not np.any(M):
        check(worst,1.)
    if not r:
        check(worst,0.)
    print(f"{label:20s} {h:2d}  {r:2d}  {N:2d}   {dim:3d}       {worst:.7f}")
    return worst


def peak():
    """R437 Peak with a fresh uniform wait on each visit.
    The h equally spaced Fourier times integrate U(t) A U(t)* exactly
    because distinct integer mode differences have magnitude below h.
    """
    h = 100
    v = np.ones(h)/np.sqrt(h)
    x = (-1.)**np.arange(h)/np.sqrt(h)
    Q = np.outer(v,v)
    P = np.eye(h)-Q
    check(Q@x,0.)
    D = P/h+(1-1/h)*Q
    M = np.sqrt(1-1/h)*P+np.sqrt(1/h)*Q
    check(dag(M)@M,np.eye(h)-D)
    assert np.linalg.matrix_rank(D) == h

    j = np.arange(h)
    phases = np.exp(-2j*np.pi*np.outer(j,j)/h)
    # Columns are the true quiet output amplitudes for the special input.
    trials = P@(phases*x[:,None])
    quiet = trials@dag(trials)/h
    check(quiet,P/h)
    check(np.linalg.norm(trials[:,h//2]),0.)
    original_pure = np.outer(x,x)
    surrogate = M@original_pure@dag(M)
    check(surrogate,(1-1/h)*original_pure)
    check(np.trace(quiet),np.trace(surrogate))

    def purity(A):
        return (np.trace(A@A)/np.trace(A)**2).real

    check(purity(quiet),1/(h-1))
    check(purity(surrogate),1.)
    # For arbitrary hidden input, the adjoint of the true mean quiet map
    # acts diagonally on P and Q. Test repeated probability effects.
    def dephase(A):
        return np.diag(np.diag(A))

    def mean_dual(A):
        return sum(R@dephase(R@A@S)@S for R in (P,Q) for S in (P,Q))

    check(mean_dual(P),(1-1/h)*P)
    check(mean_dual(Q),Q/h)
    print("Peak h=100, r=100. No full delay space allocated.")
    print("N      total dimension    survival x     uniform hidden survival")
    cutoff = ceil(log(.05)/log1p(-1/h))
    assert (1-1/h)**cutoff <= .05 < (1-1/h)**(cutoff-1)
    for N in (1,100,cutoff,1000):
        actual_effect = (1-1/h)**N*P+(1/h)**N*Q
        quiet_amp = np.linalg.matrix_power(M,N)
        check(dag(quiet_amp)@quiet_amp,actual_effect)
        sx = x@actual_effect@x
        unif = np.trace(actual_effect)/h
        check(sx,(1-1/h)**N)
        check(unif,(1-1/h)**(N+1)+(1/h)**(N+1))
        print(f"{N:4d}        {h*(N+1):6d}         {sx:.8f}           {unif:.8f}")
    print("Only survival is reproduced. First quiet conditional purity on x")
    print(f"Original redraw {purity(quiet):.8f}, single contraction {purity(surrogate):.8f}.")


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    rng = np.random.default_rng(438)
    print("Quiet amplitudes and all first-red records checked through tick N.")
    print("Last column is the worst absolute quiet probability error at N+1.")
    print("case                  h   r   N   dim       next error")
    tests = [("zero",np.zeros((3,3)),5),
             ("unitary",unitary(3,rng),4),
             ("nilpotent shift",np.diag(np.ones(3),1),7),
             ("scalar attenuation",np.array([[.7j]]),1)]
    for tag,sv,N in (("complex partial",[1.,1.,.64,.23,0.],6),
                     ("complex full",[.87,.6,.16],4),
                     ("complex singular",[1.,1.,0.,0.],3)):
        h = len(sv)
        M = (unitary(h,rng)*sv)@unitary(h,rng)
        assert np.linalg.norm(M@dag(M)-dag(M)@M) > .01
        tests.append((tag,M,N))
    losses = [test(*args) for args in tests]
    assert sum(v > .01 for v in losses) >= 4
    print("Unitary completion, orthogonal slot spans and return ranks passed.")
    peak()


if __name__ == "__main__":
    main()
