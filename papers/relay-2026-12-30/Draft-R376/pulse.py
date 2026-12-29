"""R376. Coupled detector, continuous event clock, and two-source tests.

Run python -B pulse.py with assertions enabled. Only NumPy is required.
The two model implementations use different coordinates and time directions.
"""
from fractions import Fraction as F
from math import comb
import numpy as np

assert __debug__
rng = np.random.default_rng(5376411)
TOL = 3e-10
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]], complex)
Z = np.diag([1., -1.]).astype(complex)
PAULI = np.stack([X, Y, Z])
SIGN = np.array([0., 0., 1.])


def close(x, y):
    assert np.max(np.abs(x-y)) < TOL


def blocks(matrices):
    size = matrices[0].shape[0]
    a = np.zeros((size*len(matrices),)*2, dtype=matrices[0].dtype)
    for i, m in enumerate(matrices):
        s = slice(i*size, (i+1)*size)
        a[s, s] = m
    return a


def channel(h, axis, dephase, depolarize):
    # On density matrices, vectorized in row-major order.
    H = .5*np.einsum('i,ijk->jk', h, PAULI)
    p = np.einsum('i,ijk->jk', axis, PAULI)
    eye = np.eye(2)
    L = -1j*(np.kron(H, eye)-np.kron(eye, H.T))
    L += dephase*.5*(np.kron(p, p.T)-np.eye(4))
    for s in PAULI:
        L += depolarize*.25*(np.kron(s, s.T)-np.eye(4))
    return L


def bloch(h, axis, dephase, depolarize):
    # On real coefficients of traceless Hermitian observables.
    x, y, z = h
    D = np.array([[0., z, -y], [-z, 0., x], [y, -x, 0.]])
    D -= dephase*(np.eye(3)-np.outer(axis, axis))
    D -= depolarize*np.eye(3)
    return D


def direct(pi, Q, J, params, steps):
    # Start immediately after a typical marked event, in I/2 on the qubit.
    k = J.sum(1)
    post = pi*k/(pi@k)
    proj = np.array([(np.eye(2)+Z)/2, (np.eye(2)-Z)/2])
    weights = np.kron(post[:, None], proj.reshape(2,4).T/2)
    effect = np.tile(proj.transpose(0,2,1).reshape(2,4), (1,len(pi)))
    loss = np.kron(np.diag(k)-Q.T, np.eye(4))-blocks([channel(*p) for p in params])
    gain = np.kron(J.T, np.eye(4))
    out = []
    for _ in range(steps):
        weights = gain @ np.linalg.solve(loss, weights)
        joint = effect @ weights
        close(joint.imag, 0.)
        joint = joint.real
        close(joint.sum(0), .5)
        close(joint.sum(1), .5)
        assert joint.min() >= -TOL
        out.append(2*np.trace(joint)-1)
    return np.array(out)


def check_certificate(U, V, u, c):
    v, w = U@u, U.T@u
    p, q = V@v, V.T@w
    P, R = p+q, u+q+U@(u+p)
    S = 8*c[2]+2
    loss = (u+p)@(u+p) - (U@(u+p))@(U@(u+p))
    assert loss >= -TOL
    close(S, .5*(P@P+R@R)+2-p@p-q@q+.5*loss)
    close(u@P, 4*c[0]-2)
    close(u@R, 4*c[1])
    assert c[2]+.25+TOL >= (c[0]-.5)**2 + c[1]**2
    delta = 2+4*(c[1]-c[0])
    close(delta, 1+w@p)
    assert delta >= -TOL and delta**2 <= 4*S+TOL
    # A second, less economical certificate from four rings.
    x = (v+w)/2
    # 2 HVH u = (v-w)/2 + H(p+w) + (u-Uw)/2
    # Its orthogonal dilation obeys the bound, hence so does its projection x.
    assert x@x <= 1+4*c[3]+2*np.sqrt(2*max(delta,0.))+2*delta+TOL


def transformed(pi, Q, J, params, steps):
    k = J.sum(1)
    s = np.sqrt(pi)
    K = np.diag(k)-Q
    T = s[:, None]/s[None, :]
    close(K*T, (K*T).T)
    d, P = np.linalg.eigh(K*T)
    assert d.min() > 0
    half = (P*np.sqrt(d))@P.T
    inverse = (P/np.sqrt(d))@P.T
    u = np.kron(half@s, SIGN)/np.sqrt(pi@k)
    V = np.kron(inverse@(J*T)@inverse, np.eye(3))
    L = np.kron(inverse, np.eye(3))
    G = L@blocks([bloch(*p) for p in params])@L
    eye = np.eye(len(u))
    H = np.linalg.solve(eye-G, eye)
    U = 2*H-eye
    close(V@u, u)
    close(V.T@u, u)
    close(u@u, 1.)
    for W in (U, V):
        assert np.linalg.norm(W, 2) <= 1+TOL
    out = []
    y = u
    for _ in range(steps):
        r = H@y
        out.append(u@r)
        y = V@r
    check_certificate(U, V, u, out)
    return np.array(out)


def two_sources(pi, Q, J):
    # At an event of source A, source B is in ordinary stationarity.
    k = J.sum(1)
    b = pi@k
    K = np.diag(k)-Q
    eye = np.eye(len(k))
    post = pi*k/b
    F0 = np.kron(K, eye)+np.kron(eye, K)
    same = np.kron(post, pi)@np.linalg.solve(F0, np.kron(k, np.ones(len(k))))
    root = np.sqrt(pi)
    lam, P = np.linalg.eigh(K*root[:, None]/root[None, :])
    w = (P.T@root)**2
    low = lam[:,None]-lam
    high = lam[:,None]+lam
    d = np.sum(np.outer(w,w)*low**2/high)/(4*b)
    close(same, .5+d)
    close(w@lam, b)
    variance = pi@((k-b)**2)
    close(variance, w@((lam-b)**2))
    assert variance <= 4*b*lam.max()*d+TOL
    t = np.linspace(0, 10/b, 101)
    expo = np.exp(-np.outer(lam,t))
    S, G = w@expo, (w*lam/b)@expo
    assert np.min(S-G) >= -TOL
    assert np.max(S-G) <= np.sqrt(2*d)+TOL
    assert np.max(np.abs(G-np.exp(-b*t))) <= np.sqrt(2*d)+TOL
    return same


def check(pi, Q, J, params, steps=8):
    close(pi@J, pi*J.sum(1))
    close(Q.sum(1), 0.)
    close(pi@Q, 0.)
    direct_result = direct(pi, Q, J, params, steps)
    close(direct_result, transformed(pi, Q, J, params, steps))
    return direct_result, two_sources(pi, Q, J)


def solve_pair(rhs):
    # Exact inverse of the no-event loss K tensor I + I tensor K.
    k = [0, 1, 2, 4]
    row = []
    for i in range(4):
        for j in range(4):
            line = [F(0)]*17
            line[4*i+j] = F(k[i]+k[j]+2)
            for a in range(4):
                line[4*a+j] -= F(1,4)
                line[4*i+a] -= F(1,4)
            row.append(line[:-1]+[F(rhs[4*i+j])])
    for j in range(16):
        pivot = row[j][j]
        row[j] = [x/pivot for x in row[j]]
        for i in range(16):
            if i != j:
                f = row[i][j]
                row[i] = [x-f*y for x,y in zip(row[i],row[j])]
    return [r[-1] for r in row]


def uninterrupted():
    # Keep the last source first in the ordered pair of hidden states.
    # Search for this vector used power iteration. Verification is rational.
    weights = [110940,118120,118115,117965,107772,123347,127900,131508,
               103669,122016,128802,134582,100000,119242,127355,134927]
    mark = [[0,0,0,0],[0,0,1,0],[0,0,1,1],[0,1,0,3]]
    z, r = F(81,100), F(88313,100000)
    rhs = [sum(z*mark[i][l]*weights[4*l+j]+mark[j][l]*weights[4*l+i]
               for l in range(4)) for i in range(4) for j in range(4)]
    image = solve_pair(rhs)
    assert all(0 < x <= r*y for x,y in zip(image,weights))
    assert F(max(weights),min(weights)) < F(135,100)
    # Uniform bound over the initial hidden states. No independence of pairs.
    n,t = 700,386
    errors = (F(sum(comb(n,i) for i in range(t,n+1)),2**n),
              F(135,100)*r**n/z**(t-1))
    assert max(errors)<F(4,1000)
    print('701 consecutive source labels, threshold 386 repeats, error bounds',
          *[format(float(x),'.10f') for x in errors])


def exact_counter():
    k = [0, 1, 2, 4]
    prob = solve_pair([a for a in k for _ in range(4)])
    same = sum(F(k[i],28)*prob[4*i+j] for i in range(4) for j in range(4))
    assert same == F(2869245,4546528) and same > F(63,100)
    s = sum(F(1,4*(1+a)) for a in k)
    cv2 = 2*F(7,4)*s/(1-s)-1
    assert cv2 == F(309,118)
    print('Exact coupled clock. Mean wait 4/7, squared CV',cv2,'same source',same)
    def tail(p,low,high):
        a,b=p.numerator,p.denominator
        return F(sum(comb(400,i)*a**i*(b-a)**(400-i)
                     for i in range(low,high+1)), b**400)
    errors = (tail(F(1,2),227,400), tail(F(63,100),0,226))
    assert max(errors)<F(45,10000)
    print('400 independent stationary pairs, threshold 227, error bounds',
          *[format(float(x),'.10f') for x in errors])
    return same


def models():
    same = exact_counter()
    uninterrupted()
    pi = np.full(4,.25)
    Q = np.ones((4,4))/4-np.eye(4)
    J = np.array([[0,0,0,0],[0,0,1,0],[0,0,1,1],[0,1,0,3]], float)
    k = J.sum(1)
    def drive(speed):
        return [(np.array([r,0.,0.]),SIGN,0.,0.) for r in speed]
    ideal = np.array([((1+1j)/2)**j for j in range(1,13)]).real
    reference, p0 = check(pi,Q,np.eye(4)*1.75,drive([1.75]*4),12)
    coupled, p1 = check(pi,Q,J,drive(k),12)
    close(reference,ideal)
    close(coupled,ideal)
    close(p0,.5)
    close(p1,float(same))
    print('Reference and coupled signed means at 1..12 rings',*[str(x+0.) for x in ideal])
    print('Two-source probabilities',format(p0,'.9f'),format(p1,'.9f'))
    changed = drive(k)
    changed[0] = (np.array([0.,2.,0.]),SIGN,0.,0.)
    drift, _ = check(pi,Q,J,changed)
    assert drift[2] > -.25+1e-4
    print('Drive during silent state. Signed means at 1..4 rings',
          *[format(x,'.8f') for x in drift[:4]])
    print('Three-ring match probabilities, locked / changed',
          format((1+coupled[2])/2,'.8f'),format((1+drift[2])/2,'.8f'))


def random_suite():
    for n in [4,5,7]:
        for directed in [False,True]:
            for dissipative in [False,True]:
                for trial in range(40):
                    pi = rng.uniform(.3,1.5,n)
                    pi /= pi.sum()
                    f = rng.uniform(0.,.1,(n,n))
                    Q = .5*(f+f.T)/pi[:,None]
                    Q -= np.diag(Q.sum(1))
                    j = rng.uniform(0.,.15,(n,n))
                    j = .5*(j+j.T)
                    first = trial % 2
                    if first:
                        j[0,:] = j[:,0] = 0.
                    if directed:
                        nodes = np.arange(first,n)
                        j[nodes,np.roll(nodes,-1)] += rng.uniform(.01,.4)
                    J = j/pi[:,None]
                    params = []
                    for _ in range(n):
                        h = rng.normal(size=3)*rng.uniform(.1,8.)
                        axis = rng.normal(size=3)
                        axis /= np.linalg.norm(axis)
                        rates = rng.uniform(.01,1.,2) if dissipative else [0.,0.]
                        params.append((h,axis,*rates))
                    check(pi,Q,J,params)
    print('480 seeded coupled clocks, eight event counts each. All comparisons passed.')
    print('240 directional, 240 dissipative, 240 with one silent state. Overlap allowed.')


if __name__=='__main__':
    models()
    random_suite()
