"""Self-contained matrix, power-series and finite-ring checks. All data synthetic."""
import math
from fractions import Fraction as F
from itertools import combinations
import numpy as np

if not __debug__:
    raise RuntimeError("Run without -O")
rng = np.random.default_rng(10124)
I, X, Y, Z = np.array([np.eye(2), [[0, 1], [1, 0]], [[0, -1j], [1j, 0]],
                        [[1, 0], [0, -1]]], complex)
P = [X, Y, Z]
kron = np.kron
norm = np.linalg.norm
pi = math.pi


def adj(a):
    return a.conj().T


def tau(a):
    return np.trace(a)/len(a)


def center(a):
    return a-np.eye(len(a))*tau(a)


def comm(a, b):
    return a@b-b@a


def ac(a, b):
    return a@b+b@a


def check(x, y, tol=3e-10):
    if not np.allclose(x, y, rtol=tol, atol=tol):
        raise AssertionError((x, y))


def rand(n):
    x = rng.normal(size=(n, n))+1j*rng.normal(size=(n, n))
    return (x+adj(x))/(3*math.sqrt(n))


def unit(h, t):
    v, q = np.linalg.eigh(h)
    return (q*np.exp(-1j*v*t))@adj(q)


def echo(a, b):
    v = adj(a)@b
    k = (a-b)/2
    f = adj(k)@k
    r, s = tau(v).real, tau(v@v).real
    check(tau(f).real, (1-r)/2)
    check(tau(center(f)@center(f)).real, (1+s-2*r*r)/8)
    return f, r, s


def test_echo():
    for n in [2, 3, 4, 7, 12]:
        for _ in range(24):
            h, a = rand(n), rand(n)
            t = rng.uniform(.01, .4)
            up, um = unit(h+a, t), unit(h-a, t)
            f, r, s = echo(up, um)
            p, v = np.linalg.eigh(f)
            u, w = v[:, 0], v[:, -1]
            rho = np.outer(u, w.conj())+np.outer(w, u.conj())
            final = 0
            for k in [(up+um)/2, (up-um)/2]:
                final += np.abs(np.linalg.eigvalsh(k@rho@adj(k))).sum()
            success = .5 + final/4
            check(success, (1+math.sqrt(p[0]*p[-1])+math.sqrt((1-p[0])*(1-p[-1])))/2)
            assert 1-success+1e-12 >= (p[-1]-p[0])**2/4 >= (1+s-2*r*r)/8-1e-12
            # The symmetric time shift eliminates the quadratic term in the amplitude.
            omega = max(norm(h+a, 2), norm(h-a, 2))
            u = unit(h, -t/2)
            assert norm(adj(u)@f@u/t**2-a@a, 2) <= 8*omega**4*t*t/3+1e-12
    print("120 random meters: return variance, decision loss and finite-time bound passed.")
    # Resolve both ports of a general two-path unitary on a biased input.
    for _ in range(30):
        h, a = rand(4), center(rand(4))
        theta, alpha = rng.uniform(.1,1.4,size=2)
        for phi in [0.,.75]:
            z = math.cos(theta)*math.sin(theta)*np.exp(1j*phi)
            aa, bb = math.cos(alpha)*math.cos(theta), math.sin(alpha)*math.sin(theta)*np.exp(1j*phi)
            up, um = unit(h+a,.23),unit(h-a,.23)
            dark = echo(up,um)[0]
            arm = aa*up+bb*um
            other = -math.sin(alpha)*math.cos(theta)*up+math.cos(alpha)*math.sin(theta)*np.exp(1j*phi)*um
            check(adj(arm)@arm+adj(other)@other,np.eye(4))
            if not phi:
                check(center(adj(arm)@arm),-4*aa*bb*center(dark))
            dt = 1e-5
            def effect(t):
                k = aa*unit(h+a,t)+bb*unit(h-a,t)
                return adj(k)@k
            check(center((effect(dt)-effect(-dt))/(2*dt)), -4*math.sin(alpha)*math.cos(alpha)*z.imag*a,2e-9)
    print("60 unbalanced analyzers: normalization, real contrast and phase obstruction passed.")


def series(h, a, n):
    # Coefficient of time^n in the dark effect, arbitrary finite arm strength.
    z = np.zeros_like(h)
    for i in range(1, n):
        j = n-i
        l = np.linalg.matrix_power(h+a, i)-np.linalg.matrix_power(h-a, i)
        r = np.linalg.matrix_power(h+a, j)-np.linalg.matrix_power(h-a, j)
        z += ((1j)**i*(-1j)**j/(4*math.factorial(i)*math.factorial(j)))*(l@r)
    return z


def weak(h, a, n):
    # Lagrange interpolation at squared contrasts 1,4,9 to get contrast^2 term.
    return sum(w*series(h, x*a, n) for w,x in [(1.5, 1), (-.15, 2), (1/90, 3)])


def test_series():
    for _ in range(25):
        h, a = rand(6), rand(6)
        # Weak-arm integral without centering the time origin.
        blocks, d = [], a
        for j in range(5):
            blocks.append((1j)**j*d/math.factorial(j+1))
            d = comm(h, d)
        for n in [2, 3, 4, 5, 6]:
            q = sum(blocks[k]@blocks[n-2-k] for k in range(n-1))
            check(weak(h, a, n), q)
        # Conjugate weak series to remove odd powers of time.
        integrals = [unit(h, -x/50)@a@unit(h, x/50) for x in np.polynomial.legendre.leggauss(8)[0]]
        midpoint = sum(x*w/2 for x,w in zip(integrals, np.polynomial.legendre.leggauss(8)[1]))
        d2 = comm(h, comm(h, a))
        d4 = comm(h, comm(h, d2))
        check(midpoint, a-.04**2*d2/24+.04**4*d4/1920)
    for _ in range(40):
        r = rng.normal(size=3)
        a = kron(P[2], Z)
        c = kron(I, rand(2))
        c = (c+kron(I,Z)@c@kron(I,Z))/2
        m = rng.uniform(.15, 1.1)*kron(I, X)
        h = c+m+sum(r[i]*kron(g, Z) for i,g in enumerate(P))
        l = m+sum(r[i]*kron(P[i], Z) for i in [0,1])
        d = comm(c,m)
        d2 = comm(h,comm(h,a))
        d4 = comm(h,comm(h,d2))
        check(d2, 2*d@a+4*tau(l@l)*a-4*r[2]*l)
        check(ac(a,d4), 2*d2@d2)
        check(weak(h,a,4), -ac(a,d2)/24)
        check(weak(h,a,6), d2@d2/360)
        e = comm(h+a,comm(h+a,a))
        check(center(e@e-d2@d2), -16*d@a@l)
    print("Power series: 25 general sixth-order interpolations, 40 commutator tests passed.")


def calibration(A, B, step, n):
    d = len(A)
    e = np.eye(d)
    dirs = list(e)+[x+y for x,y in combinations(e, 2)]
    passed = True
    for r in [np.zeros(d)]+list(e):
        h = B+sum(x*g for x,g in zip(r, A))
        for v in dirs:
            a = sum(x*g for x,g in zip(v, A))
            for l in (1, 2, 3):
                assert max(norm(h+l*a,2), norm(h-l*a,2))*step < pi/2
                p, q = unit(h+l*a, step), unit(h-l*a, step)
                u, w = np.eye(n), np.eye(n)
                for j in range(1, 2*n*n):
                    u, w = u@p, w@q
                    z = adj(u)@w
                    res = 1+tau(z@z).real-2*tau(z).real**2
                    if abs(res)>1e-8:
                        passed = False
    return passed


def test_classification():
    A = [kron(s,Z) for s in P]
    M = kron(I,X)
    C = .7*kron(I,Z)
    # A non-orthogonal spatial coordinate change and a momentum shift.
    R = np.array([[1.,.23,.13],[0.,.81,-.09],[.02,.51,1.05]])
    G = [sum(q*u for q,u in zip(r,A)) for r in R]
    B = M+.5*A[1]-.8*A[0]+.15*np.eye(4)
    check(np.array([[tau(g@h) for g in G] for h in G]), R@R.T)
    assert calibration(G, B, .09, 4)
    assert not calibration(A, C+M, .09, 4)
    print("Full calibration, 72 center/direction/contrast triples x 31 times per model.")
    print("Skew coordinates and common mass passed. Axial offset plus mass failed.")
    for _ in range(15):
        v = rng.normal(size=3)
        a = sum(x*g for x,g in zip(v,A))
        # This non-Dirac offset passes every zero-centered arm.
        for time in (.14,1.,2.8):
            check(center(echo(unit(M+C+a,time),unit(M+C-a,time))[0]),0)
    a = A[2]
    h = M+C+A[2]
    for n in [2,3,4,5]:
        check(center(series(h,a,n)),0)
    # For this offset, coefficient of t^6 is the first nonzero traceless term.
    assert norm(center(series(h,a,6)))>1e-3
    print("Axial model: 45 zero-centered checks pass. First shifted split at order 6.")
    a = kron(A[2],I)
    b = kron(M,np.diag([1.,2.]))
    check(center(series(b,a,2)),0)
    check(center(series(b,a,4)),center(-b@b/3))
    print("Two masses have the same cone and a split at order 4.")
    # A finite tick can pass both-port recovery exactly while breaking isotropy.
    def step(x,y):
        return unit(X,x)@unit(Y,y)
    for _ in range(100):
        check(center(echo(step(*rng.normal(size=2)),step(*rng.normal(size=2)))[0]),0)
    assert abs(tau(step(pi/2,0))-tau(step(pi/math.sqrt(8),pi/math.sqrt(8))))>.1
    print("100 discrete two-component walks: scalar return effect with non-radial phase.")


def test_front():
    t, g = pi/3, math.sqrt(.5)
    h = g*kron(I,X)
    a = kron(Z,np.diag([1.,.5]))
    ref = .75*kron(Z,I)
    f,r,s = echo(unit(h+a,t),unit(h-a,t))
    swap = np.eye(16).reshape(4,4,4,4).transpose(1,0,2,3).reshape(16,16)
    p,q = unit(h+a,t),unit(h-a,t)
    check(tau(adj(kron(p,p))@swap@kron(q,q)).real,s/4)
    print("Forward-only controlled exchange contrast equals the second return divided by four.")
    check(r,0)
    check(s,-47/81)
    check((1+s-2*r*r)/8,17/324)
    check(np.ptp(np.linalg.eigvalsh(f)),math.sqrt(17)/9)
    check(f[:2,:2],f[2:,2:])
    check(f[:2,2:],0)
    check(echo(unit(h+ref,t),unit(h-ref,t))[1:],[0,-1])
    # Uniform spin and flavor mixing cannot leave an invariant block.
    ident = np.eye(4)
    ops = [kron(p,np.diag([1.,.5])) for p in P]+[h]
    matrix = np.concatenate([kron(op,ident)-kron(ident,op.T) for op in ops])
    assert np.linalg.matrix_rank(matrix)==15
    print("Coupled speeds 1 and 1/2, joint commutant dimension 1.")
    print("At t=pi/3 both first returns = 0. Second returns -47/81 vs -1.")
    print("Mixed-speed variance 17/324. Optimal phase-bit success 17/18.")
    x,w = np.polynomial.legendre.leggauss(64)
    u=x*t/2+t/2
    # Densities in the time spent on the fast path. Delta at u=0 kept separately.
    fs = sum((-1j*g)**(2*j+1)*(u*(t-u))**j/math.factorial(j)**2 for j in range(10))
    ss = sum((-1j*g)**(2*j)*u**(j-1)*(t-u)**j/(math.factorial(j-1)*math.factorial(j))
             for j in range(1,11))
    for p in range(-12,13):
        phase = np.exp(-1j*p*(.5*t+.5*u))
        col = [np.dot(phase*w*t/2,fs), np.dot(phase*w*t/2,ss)+np.exp(-1j*p*.5*t)]
        check(col,unit(h+p*a,t)[:2,1])
    print("25 Fourier checks of slow-to-fast and slow-to-slow fronts passed.")
    # Full finite ring. Propagate all four input vectors. Site shifts are integers.
    def ring(n, speeds, momentum):
        L = 24*n
        plane = np.exp(2j*pi*momentum*np.arange(L)/L)/math.sqrt(L)
        psi = plane[:,None,None]*np.eye(4)[None,:,:]
        mix = unit(h,t/n)
        shifts = [speeds[0],speeds[1],-speeds[0],-speeds[1]]
        for _ in range(n):
            shifted = np.stack([np.roll(psi[:,j,:],v,axis=0) for j,v in enumerate(shifts)],axis=1)
            psi = mix@shifted
        out = np.einsum('j,jab->ab',plane.conj(),psi)
        check(psi,plane[:,None,None]*out)
        return out
    for n in [4,8,16,32]:
        up,um = [ring(n,[4,2],b) for b in (1,-1)]
        err = t*t*g/(4*n)
        assert norm(up-unit(h+a,t),2)<=err+1e-11
        fn, rn, sn = echo(up,um)
        assert abs(sn-s)<=4*err
        check(echo(*[ring(n,[3,3],b) for b in (1,-1)])[1:],[0,-1])
        print("Ring %3d sites   first %+.8f   second %+.8f   bound %.7f"%
              (n*24,0 if abs(rn)<1e-12 else rn,sn,4*err))
    eps = math.sqrt(2*math.log(400)/8192)
    floor = (1+s-eps-2*eps**2)/8
    print("8192 per arm, ideal means, 99 percent lower bound %.7f"%floor)
    assert F(1,2)*(1+F(8,9))==F(17,18)


def test_marker():
    # Starting from one ray, use only generators at momenta 0 and the axes.
    for speeds in [False, True]:
        a = [kron(p,np.diag([1.,.5]) if speeds else Z) for p in P]
        b = kron(I,X)*(math.sqrt(.5) if speeds else 1.)
        controls = [unit(h,.52) for h in [b]+[b+w for w in a]]
        seed = np.array([1.,0.,0.,0.])
        states=[seed]
        mu=1.
        while len(states)<4:
            u = np.stack(states, axis=1)
            q,_ = np.linalg.qr(u)
            opts = []
            for v in states:
                for op in controls:
                    w=op@v
                    opts.append((norm(w-q@adj(q)@w),abs(v.conj()@w),w))
            r,j,w = max(opts,key=lambda z:z[0])
            assert r>.01 and j>.25
            states.append(w)
            mu=min(mu,j)
        k = np.linalg.svd(np.stack(states,axis=1),compute_uv=False)[-1]
        up, um = unit(b+a[2],pi/3), unit(b-a[2],pi/3)
        e = echo(up,um)[0]
        def loss(phase):
            worst=0
            for v in states:
                rho=np.outer(v,v.conj())
                delta=rho-(np.eye(4)-rho)/3
                y=0.
                for sign in [1,-1]:
                    g=(up+sign*phase*um)/2
                    y+=abs(np.linalg.eigvalsh(g@delta@adj(g))).sum()
                worst=max(worst,.5-y/4)
            return worst
        err=loss(1)
        if speeds:
            assert err>.001
            floor = k*k*tau(center(e)@center(e)).real/(8*(1+math.sqrt(3))**2*(1+6/mu)**2)
            assert err+1e-12>=floor>0
        else:
            assert err<1e-12
            assert loss(1j)>.01
        print("One marker, 4 connected rays, smallest singular value %.6f, worst bit error %.6f"%
              (k,0 if err<1e-12 else err))
    print("Moving the recombiner phase by pi/2 breaks the common-mass bit test.")


if __name__=="__main__":
    test_echo()
    test_marker()
    test_series()
    test_classification()
    test_front()
