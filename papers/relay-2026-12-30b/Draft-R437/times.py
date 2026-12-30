"""R437. Two waits, one persistent hidden register. Python 3.11.9 and NumPy.
Synthetic small matrices. The protocol acts on the active qubit and fresh
Bell reference only. Hidden-space calculations independently audit the model.
"""
import numpy as np
from math import pi,sqrt,cos,sin


I = np.eye(2)
X = np.array([[0.,1.],[1.,0.]])
Z = np.diag([1.,-1.])
Y = 1j*X@Z
TIMES = (1.,sqrt(2))
WEIGHTS = (1/3,2/3)
TOL = 1e-10


def dag(U):
    return U.conj().T


def check(a,b):
    np.testing.assert_allclose(a,b,rtol=TOL,atol=TOL)


def exp_i(H,t):
    w,V = np.linalg.eigh(H)
    return (V*np.exp(1j*t*w))@dag(V)


def fourier(h):
    j = np.arange(h)
    return np.exp((2j*pi/h)*np.outer(j,j))/sqrt(h)


def hidden_trace_coeff(A,d,h):
    return np.trace(A.reshape(d,h,d,h),axis1=0,axis2=2)/d


def generator_sector(H,K):
    """Independent generator calculation. Put R=H-K, L=tau_active(R).
    A hidden vector x belongs exactly when every block of R-I tensor L
    annihilates L^k x for k=0,...,h-1. Cayley-Hamilton makes this kernel
    invariant under Hermitian L. Rescaling leaves the common kernel intact.
    """
    d,h = len(K),len(H)//len(K)
    E = np.eye(h)
    R = H-np.kron(K,E)
    L = hidden_trace_coeff(R,d,h)
    G = (R-np.kron(np.eye(d),L)).reshape(d,h,d,h)
    blocks = G.transpose(0,2,1,3).reshape(-1,h)
    normal = L/max(1.,np.linalg.norm(L,2))
    rows = np.vstack([blocks@np.linalg.matrix_power(normal,k) for k in range(h)])
    _,sv,Vh = np.linalg.svd(rows,full_matrices=False)
    basis = dag(Vh[sv < TOL])
    P = basis@dag(basis)
    lifted = np.kron(np.eye(d),P)
    check(lifted@H,H@lifted)
    check(R@lifted,np.kron(np.eye(d),L@P))
    return P


def quiet(H,K,t):
    d,h = len(K),len(H)//len(K)
    E = np.eye(h)
    actual = exp_i(H,-t)
    correction = exp_i(K,t)
    M = hidden_trace_coeff(np.kron(correction,E)@actual,d,h)
    # Direct circuit in active, hidden, untouched-reference tensor order.
    launch = np.kron(np.eye(d).reshape(-1,1),E)/sqrt(d)
    launch = launch.reshape(d,d,h,h).transpose(0,2,1,3).reshape(d*h*d,h)
    U = np.kron(correction,np.eye(h*d))@np.kron(actual,np.eye(d))
    check(dag(launch)@U@launch,M)
    return M


def defects(filters,weights):
    """Use one hidden register across visits, without a hidden refresh."""
    h = len(filters[0])
    E = np.eye(h)
    check(sum(weights),1.)
    assert min(weights) > 0
    D = np.zeros_like(E)
    state = E/h
    result = []
    for _ in range(h+1):
        prior = D
        D = E-sum(w*dag(M)@(E-prior)@M for M,w in zip(filters,weights))
        state = sum(w*M@state@dag(M) for M,w in zip(filters,weights))
        check(np.trace(D)/h,1-np.trace(state))
        check(dag(D),D)
        assert np.linalg.eigvalsh(D-prior)[0] > -TOL
        result.append(D)
    return result


def kernel(D):
    w,V = np.linalg.eigh(D)
    Q = V[:,w < TOL]
    return Q@dag(Q)


def model(name,H,K,expected):
    d,h = len(K), len(H)//len(K)
    check(generator_sector(H,K),expected)
    M = [quiet(H,K,t) for t in TIMES]
    single = defects(M[:1],[1.])
    both = defects(M,WEIGHTS)
    check(kernel(both[h-1]),expected)
    check(kernel(both[h]),expected)
    for A in M:
        check(A@expected,expected@A)
        check(dag(A)@A@expected,expected)
    def nullity(D):
        return int(round(np.trace(kernel(D)).real))
    print(f"{name:21s} {h:2d}       {nullity(single[h-1])}         "
          f"{nullity(both[0])}         {nullity(both[h-1])}        {int(round(np.trace(expected).real))}")
    return single,both


def ordinary():
    K = .43*Y-.13*X+.21*Z
    U = fourier(4)
    L = np.diag([.2,-.6,.1,.9])+.3*np.kron(I,Y)
    base = np.kron(K,np.eye(4))+np.kron(I,L)
    model("matched hidden",base,K,np.eye(4))
    # Two dark levels, two coupled levels. Scramble the hidden basis.
    Q = np.diag([0.,0.,1.,1.])
    wrong = base+.81*np.kron(Z,Q)+.28*np.kron(X,Q@np.kron(I,X))
    rot = np.kron(I,U)
    wrong = rot@wrong@dag(rot)
    assert np.linalg.norm(wrong@np.kron(K,np.eye(4))-np.kron(K,np.eye(4))@wrong) > .1
    model("noncommuting mixed",wrong,K,U@(np.eye(4)-Q)@dag(U))
    model("no dark level",base+.76*np.kron(Z,np.eye(4)),K,np.zeros((4,4)))
    model("no hidden factor",K+.32*X,K,np.zeros((1,1)))
    K2 = np.kron(.3*Y,X)+np.kron(I,Z)
    H2 = np.kron(K2,I)+np.kron(np.eye(4),.41*X)+np.kron(np.kron(Z,Y),Z)
    model("two active qubits",H2,K2,np.zeros((2,2)))


def alias():
    # A 2*pi phase on one active eigenstate is invisible at t=1.
    # Other hidden levels are exact spectators at both times.
    K = .37*Z
    mark = np.diag([0.,0.,1.])
    H = (np.kron(K,np.eye(3))+np.kron(I,np.diag([.2,.3,-.7]))
         +2*pi*np.kron((I-Z)/2,mark))
    single,both = model("one-time alias",H,K,np.eye(3)-mark)
    phase_loss = WEIGHTS[1]*sin(pi*sqrt(2))**2
    for j,(one,two) in enumerate(zip(single,both),1):
        check(one,np.zeros_like(mark))
        check(two,(1-(1-phase_loss)**j)*mark)


def depth_two():
    # At wait 1 both conditional hidden evolutions are identity. At sqrt(2)
    # they are U=exp(-i theta Z) and V=exp(-i theta) exp(-i theta R).
    # tr(U*V)=2 exp(-i theta)(cos^2 theta+c sin^2 theta)=1+exp(-2i theta)
    # and det(U*V)=exp(-2i theta). Thus U,V agree on exactly one line.
    # Their common image leaves that line since Z,R have no common eigenstate.
    # A second visit is necessary to eliminate this transient dark vector.
    theta = 4*pi*sqrt(2)
    c = cos(theta)/(1+cos(theta))
    R = c*Z+sqrt(1-c*c)*X
    K = .18*Z
    H = np.kron(K,I)+4*pi*(np.kron((I+Z)/2,Z)+np.kron((I-Z)/2,I+R))
    single,both = model("transient agreement",H,K,np.zeros((2,2)))
    check(single[1],np.zeros_like(I))
    check(np.linalg.eigvalsh(both[0]),[0.,WEIGHTS[1]*sin(theta)**2])
    assert np.linalg.eigvalsh(both[1])[0] > .01
    print(f"Transient example, minimum two-step defect {np.linalg.eigvalsh(both[1])[0]:.7f}")


def sharp_depth(h):
    """Exact h-step obstruction in any hidden dimension h >= 2.

    Choose q with z=exp(-2*pi*i*q*sqrt(2)) having argument in (0,pi/h).
    Existence follows from density. Use an interior band for conditioning.
    The desired second-wait spectra x_j=z^(2j), y_j=z^(2j+1) interlace.
    Write Xpol,Ypol for their monic polynomials, c=z^h. Set

        w_j = -Ypol(x_j)/((c-1)*x_j*Xpol'(x_j)).

    These are positive. Writing each root difference as twice i times
    the midpoint phase times the sine of the half difference cancels the
    phases since sum(arg y)-sum(arg x)=arg c. Interlacing gives one more
    negative sine upstairs than downstairs. Partial fractions now give
    Ypol/Xpol=1-(c-1)*sum_j w_j*x_j/(t-x_j). At t=0 this gives sum w=1.
    With v_j=sqrt(w_j), U=diag(x), V=U(I+(c-1)vv*) has spectrum y by
    the rank-one determinant identity. Its columns of eigenvectors are
    proportional to (y_j I-U)^(-1)Uv. Both U,V are obtained with integer
    multiples of 2*pi as energies, so the first wait gives identity.

    On a perfect second-wait input Ux=Vx exactly when v*x=0. The hidden
    state then advances by U. Hence ker D_n is the intersection of kernels
    of v* U^k for 0 <= k < n. The Vandermonde rows lose one dimension per
    visit through n=h, since all x_j are distinct and no v_j is zero.
    """
    q = next(j for j in range(1,10000) if .4/h < (-j*sqrt(2)) % 1 < .475/h)
    z = np.exp(2j*pi*((-q*sqrt(2)) % 1))
    c = z**h
    t = 2*np.arange(h)
    x,y = z**t,z**(t+1)
    w = np.array([-np.prod(a-y)/((c-1)*a*np.prod(a-np.delete(x,j)))
                  for j,a in enumerate(x)])
    check(w.imag,np.zeros(h))
    check(w.sum(),1.)
    assert w.real.min() > 0
    v = np.sqrt(w.real)
    E = np.eye(h)
    U,V = np.diag(x),np.diag(x)@(E+(c-1)*np.outer(v,v))
    S = (x*v)[:,None]/(y[None,:]-x[:,None])
    S /= np.linalg.norm(S,axis=0)
    check(dag(S)@S,E)
    check(V@S,S*y)
    A,B = 2*pi*q*np.diag(t),2*pi*q*(S*(t+1))@dag(S)
    K = .37*Z
    H = np.kron(K,E)+np.kron((I+Z)/2,A)+np.kron((I-Z)/2,B)
    M = [quiet(H,K,time) for time in TIMES]
    check(M[0],E)
    check(M[1],(U+V)/2)
    check(generator_sector(H,K),np.zeros_like(E))
    dims = [round(np.trace(kernel(D)).real) for D in defects(M,WEIGHTS)]
    assert dims == list(range(h-1,-1,-1))+[0]
    print("Sharp depth h =",h,"integer q =",q,"kernel dimensions",[h]+dims)


def approximate_aliases():
    # Odd Pell denominators v have u^2-2v^2=-1. The energy shift 2*pi*v
    # has exact half-time sign reversal while its two-visit-setting
    # one-step loss is (2/3) sin^2(pi/(u+sqrt(2)*v)) -> 0.
    K = .37*Z
    print("Odd Pell v   predicted D1    matrix D1       free X error at 1/2")
    prev = 1.
    u,v = 1,1
    for _ in range(7):
        assert u*u-2*v*v == -1 and v % 2 == 1
        H = K+2*pi*v*(I-Z)/2
        expected = WEIGHTS[1]*sin(pi/(u+v*sqrt(2)))**2
        Ms = [quiet(H,K,t) for t in TIMES]
        check(abs(Ms[0][0,0]),1.)
        loss = defects(Ms,WEIGHTS)[0][0,0].real
        # Verify tiny losses relatively, independently of kernel thresholds.
        assert 0 < loss < prev and abs(loss/expected-1) < 2e-5
        check(generator_sector(H,K),np.zeros((1,1)))
        A,B = exp_i(H,.5),exp_i(K,.5)
        err = np.linalg.norm(A@X@dag(A)-B@X@dag(B))/sqrt(2)
        check(err,2.)
        print(f"{v:8d}      {expected:.5e}     {loss:.5e}        {err:.1f}")
        prev = loss
        u,v = 3*u+4*v,2*u+3*v


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    print("Synthetic waits 1 and sqrt(2), probabilities 1/3 and 2/3.")
    print("Hidden kernel dimensions. Single uses only wait 1, both use fresh choices.")
    print("model                  h   single Dh   both D1   both Dh   generator")
    ordinary()
    alias()
    depth_two()
    for h in (3,4,5,6):
        sharp_depth(h)
    approximate_aliases()
    print("Bell projections, persistent hidden updates and generator sectors passed.")


if __name__ == "__main__":
    main()
