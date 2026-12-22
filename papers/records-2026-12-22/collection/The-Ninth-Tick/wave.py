"""Wave.md: dense four-spinor and real-space checks. Run python -B wave.py with NumPy."""
from itertools import product
from math import pi, sqrt
import numpy as np

x = np.array([[0,1],[1,0]], complex)
y = np.array([[0,-1j],[1j,0]], complex)
z = np.diag([1,-1])
I = np.eye(4,dtype=complex)
alphas = tuple(np.kron(z,a) for a in (x,y,z))
beta = np.kron(x,np.eye(2))
chirality = np.kron(z,np.eye(2))
J = np.kron(z,1j*y)


def rotation(G,theta):
    return np.cos(theta)*I-1j*np.sin(theta)*G


def tick(k,m):
    u = rotation(beta,m)
    for G,t in zip(alphas,k):
        u = rotation(G,t) @ u
    return u


def invariants(k):
    a,b,c = np.cos(k)
    u,v,w = np.sin(k)
    p = np.array([u*b*c,a*v*c,a*b*w])
    q = np.array([-a*v*w,u*b*w,-u*v*c])
    return a*b*c,u*v*w,p,q


def bands(k,m):
    A,B,_,q = invariants(k)
    R = np.sqrt(B*B + np.sin(m)**2 * (q @ q))
    return np.arccos(np.clip(A*np.cos(m)+np.array([R,-R]),-1.,1.))


def expansion(k,m):
    H = np.dot(k,k)+m*m
    Q = sum(k[i]**2*k[j]**2 for i,j in ((0,1),(1,2),(0,2)))
    R = np.sqrt(k.prod()**2 + m*m*Q)
    return H + 2*R*np.array([-1.,1.]) - (Q+m*m*np.dot(k,k))/3


def spectral_checks():
    rng = np.random.default_rng(519003)
    max_error, max_vel = 0.,0.
    for k0 in rng.uniform(-pi,pi,(2000,4)):
        k,m = k0[:3],k0[3]
        u = tick(k,m)
        assert np.linalg.norm(J@u.conj()-u@J)<1e-12
        assert np.linalg.norm(u.conj().T@u-I)<1e-12
        actual = np.linalg.eigvals(u)
        expected = np.exp(1j*np.r_[bands(k,m),-bands(k,m)])
        error = abs(actual[:,None]-expected[None,:])
        max_error = max(max_error,error.min(axis=0).max(),error.min(axis=1).max())
        assert np.max(abs(np.sort(abs(np.angle(actual)))-np.repeat(bands(k,m),2))) < 1e-11
        A,B,p,q = invariants(k)
        C = A*A+q@q
        for pole in (1,-1):
            lhs = (1-pole*np.cos(m)*A)**2-B*B-np.sin(m)**2*(q@q)
            rhs = (A-pole*np.cos(m)*C)**2 + np.linalg.norm(np.cross(p,q))**2
            assert abs(C*lhs-rhs)<1e-12
        # Central finite differences of the exact band phases.
        vel = np.array([(bands(k+d,m)-bands(k-d,m))/2e-6 for d in np.eye(3)*1e-6])
        cap = 3*(1+abs(np.cos(m)))/(3+abs(np.cos(m)))
        assert np.max(np.sum(vel**2,axis=0)) <= cap + 2e-7
        max_vel = max(max_vel,np.max(np.linalg.norm(vel,axis=0)))
    print(f"2000 spectral cases: maximum eigenvalue error {max_error:.3g}, sampled speed {max_vel:.7f}")
    assert max_error<1e-11


def nodes():
    for m in (0.,.21,.62,1.17,pi/2):
        for point in product((-pi/2,pi/2),repeat=3):
            u = tick(point,m)
            assert np.linalg.norm(u@u-I)<1e-12 and abs(u.trace())<1e-12
            d = np.array([.0003,-.0004,.0002])
            a,b = bands(point+d,m)
            assert max(abs(a-abs(np.cos(m))*np.linalg.norm(d)),
                       abs(pi-b-abs(np.cos(m))*np.linalg.norm(d))) < 1e-6
        for point in product((0.,pi), repeat=3):
            k = np.array([.26,-.2,.79])
            assert np.linalg.norm(tick(k+point,m)-(-1)**point.count(pi)*tick(k,m))<1e-12
    k = np.ones(3)*pi/4
    v = np.array([(bands(k+d,0.)[1]-bands(k-d,0.)[1])/2e-6 for d in np.eye(3)*1e-6])
    assert abs(np.linalg.norm(v)-sqrt(1.5)) < 1e-8
    print("Half-pi and sign-shift identities passed. Massless packet speed",np.linalg.norm(v))


def continuum():
    direction = np.array([.34,-.51,.72])
    mass = .41
    energy = np.linalg.norm(np.r_[direction,mass])
    H = sum(u*G for u,G in zip(direction,alphas)) + mass*beta
    target = rotation(H/energy,energy)
    errors = []
    print("n   fixed-time operator error   n^5 * fourth-order squared-phase residual")
    for n in (4,8,16,32,64):
        k,m = direction/n,mass/n
        err = np.linalg.norm(np.linalg.matrix_power(tick(k,m),n)-target,ord=2)
        residual = np.max(abs(bands(k,m)**2-expansion(k,m)))*n**5
        assert err <= sum(abs(a*b) for i,a in enumerate(np.r_[k,m]) for b in np.r_[k,m][i+1:])*n
        print(f"{n:2d}   {err:.9f}                {residual:.9f}")
        errors.append(err)
    assert .48<errors[-1]/errors[-2]<.52


def fronts():
    for m in (0.,.26,pi/4,1.2,pi/2):
        A = rotation(beta,m)
        for signs in product((-1,1),repeat=3):
            L = A
            for a,G in zip(signs,alphas):
                L = ((I+a*G)/2) @ L
            c,s = np.cos(m),np.sin(m)
            eigs = np.linalg.eigvals(L)
            assert abs(eigs.sum()-c/2)<1e-12
            assert np.max(abs(eigs*(eigs**2-(c/2)*eigs+np.cos(2*m)/8)))<1e-12
            for t in range(1,12):
                probability = np.linalg.norm(np.linalg.matrix_power(L,t),ord=2)**2
                assert 0 < probability <= .25*((abs(c)+abs(s))**2/8)**(t-1)*(1+1e-10)
                if m==0.:
                    assert abs(probability/2**(1-3*t)-1)<1e-10
    # Independent position update from one site. Sum amplitudes before squaring.
    for m in (0.,.4):
        grids = {(0,0,0):I}
        for n in range(1,7):
            grids = {v:rotation(beta,m)@amp for v,amp in grids.items()}
            for j,G in enumerate(alphas):
                new = {}
                for point,amp in grids.items():
                    for sign in (-1,1):
                        q = list(point)
                        q[j] += sign
                        q = tuple(q)
                        new[q] = new.get(q,0) + .5*(I+sign*G)@amp
                grids = new
            assert np.linalg.norm(sum(a.conj().T@a for a in grids.values())-I)<1e-11
            assert all(max(map(abs,v))<=n and all((j-n)%2==0 for j in v) for v in grids)
            k = np.array([.23,.45,-.67])
            assert np.linalg.norm(sum(np.exp(-1j*np.dot(v,k))*a for v,a in grids.items())
                                  -np.linalg.matrix_power(tick(k,m),n))<1e-11
    print("All eight corner channels and real-space sums passed.")


def residuals():
    # Synthetic protocol declared in the note: off-axis wavevectors unused in calibration.
    u = pi/16
    m = pi/12
    c0 = tick(np.zeros(3),m).trace().real/4
    for direction in ((3,0,0),(1,2,2),(-1,2,2)):
        k = u*np.array(direction)
        U = tick(k,m)
        c1 = U.trace().real/4
        c2 = (U@U).trace().real/4
        split = (1+c2)/2-c1*c1
        C = (chirality@U).trace().real/4
        A,B,_,q = invariants(k)
        assert np.allclose([c1,split,C],[c0*A,B*B+(1-c0*c0)*(q@q),c0*B],atol=1e-14,rtol=0.)
        print(direction, "cosine mean, variance, handed trace, phases",
              np.round([c1,split,C,*bands(k,m)],9))
    t = 3*u
    val = np.sin(m)**2*np.sin(t)**2/(1-c0*c0*np.cos(t)**2)
    f = lambda a,b: np.arccos(np.cos(a)*np.cos(b))
    deriv = lambda a,b: (f(a+1e-6,b)-f(a-1e-6,b))/2e-6
    assert abs(val+deriv(t,m)**2+deriv(m,t)**2-1)<1e-9
    print("Axis clock quadratic deficit",val)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    spectral_checks()
    nodes()
    continuum()
    fronts()
    residuals()
