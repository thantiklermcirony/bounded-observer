"""Independent coherent-walk checks for Repair.md. Python and NumPy, no files required."""
from itertools import product
from math import pi
import numpy as np

X = np.array([[0,1],[1,0]], complex)
Y = np.array([[0,-1j],[1j,0]], complex)
Z = np.diag([1.,-1.])
I = np.eye(4,dtype=complex)
A = tuple(np.kron(Z,P) for P in (X,Y,Z))
B = np.kron(X,np.eye(2))
C = np.kron(Z,np.eye(2))


def rot(t,G):
    return np.cos(t)*I - 1j*np.sin(t)*G


def leg(G,k,phi):
    v,w = np.sin(phi),np.cos(phi)
    d = 1-v*v*(1-np.cos(k))
    a = v*np.sin(k)
    b = v*w*(1-np.cos(k))
    return d*I - 1j*(a*G+b*B)


def walk(k,phi,mu):
    U = rot(mu,B)
    for x,G in zip(k,A):
        U = leg(G,x,phi) @ U
    return U


def independent_tick(k,phi,mu):
    S = rot(phi/2,B)
    U = rot(mu,B)
    for x,G in zip(k,A):
        R = (-B + 1j*G)/2
        T = np.exp(-1j*x)*R + np.exp(1j*x)*R.conj().T
        U = S @ rot(phi,T) @ S @ U
    return U


def test_real_bonds():
    # Each layer is a direct sum of commuting two-site gates on disjoint channels.
    L = 7
    shift = np.roll(np.eye(L),1,axis=0)
    Ibig = np.eye(4*L)
    for G in A:
        phi = .39
        R = (-B + 1j*G)/2
        assert np.allclose(R@R,0) and np.allclose(R.conj().T@R+R@R.conj().T,I)
        total = Ibig.copy()
        for j in range(L):
            edge = np.zeros((L,L))
            edge[(j+1)%L,j] = 1
            J = np.kron(edge,R) + np.kron(edge.T,R.conj().T)
            gate = Ibig + (np.cos(phi)-1)*J@J - 1j*np.sin(phi)*J
            assert np.linalg.norm(gate.conj().T@gate-Ibig)<1e-12
            total = gate @ total
        H = np.kron(shift,R) + np.kron(shift.T,R.conj().T)
        assert np.linalg.norm(total-(np.cos(phi)*Ibig-1j*np.sin(phi)*H))<1e-12
        S = np.kron(np.eye(L),rot(phi/2,B))
        for k in 2*pi*np.arange(L)/L:
            plane = np.kron(np.exp(1j*k*np.arange(L))[:,None],I)
            assert np.linalg.norm(S@total@S@plane-plane@leg(G,k,phi))<1e-11


def lower_plus(k,phi,mu):
    v,w = np.sin(phi),np.cos(phi)
    u = 1-np.cos(k)
    a = v*np.sin(k)
    d = 1-v*v*u
    b = v*w*u
    raw = b[0]*d[1]+b[1]*d[0]-abs(a[0]*a[1])+np.sin(mu)*d[2]+np.cos(mu)*b[2]
    coeff = v*(w-v)*(1-2*v*v)
    floor = (coeff*(u[0]+u[1])+(1-u[2]/2)*np.sin(mu)+u[2]/2*np.sin(mu+2*phi))
    assert raw >= floor-1e-14 and floor >= -1e-14
    return raw


def test_single(k,phi,mu):
    v,w = np.sin(phi),np.cos(phi)
    u = 1-np.cos(k)
    U = independent_tick(k,phi,mu)
    assert np.linalg.norm(U-walk(k,phi,mu)) < 1e-12
    assert np.linalg.norm(U.conj().T@U-I) < 1e-12
    a = v*np.sin(k)
    b = v*w*u
    d = 1-v*v*u
    C0 = (np.exp(-1j*mu)*np.prod(d-1j*b)).real
    J = np.cos(mu)*np.prod(a)
    assert abs(U.trace()/4-C0)<1e-12
    assert abs((C@U).trace()/4-J)<1e-12
    sing = lambda M: np.linalg.svd(M,compute_uv=False)
    pole = sing(U-I)[-1]
    pi_pole = sing(U+I)[-1]
    assert pole >= lower_plus(k,phi,mu)-1e-12
    assert pi_pole >= 2*np.cos((6*phi+mu)/2)-1e-12
    E = np.sqrt(mu**2 + v*v*np.dot(k,k))
    H = mu*B + v*sum(x*G for x,G in zip(k,A))
    err = np.linalg.norm(U-I+1j*H,ord=2)
    assert err <= (1/(2*v)+2)*E**2+1e-11
    assert np.max(abs(sing(U-I)-E))<=err+1e-12
    return pole,pi_pole


def point_checks():
    rng = np.random.default_rng(182732)
    for _ in range(2400):
        phi = rng.uniform(.001,pi/6)
        mu = rng.uniform(0,pi-6*phi)
        test_single(rng.uniform(-pi,pi,3),phi,mu)
    for _ in range(500):
        phi = rng.uniform(.001,pi/6)
        v,w = np.sin(phi),np.cos(phi)
        r0 = .5/(1+4*v)
        gamma = v*(w-v)*(1-2*v*v)
        m0 = min(v*r0,gamma*r0*r0/pi**2,pi-6*phi)
        mu = rng.uniform(-m0,m0)
        k = rng.uniform(-1,1,3)*rng.choice([r0/2,pi])
        pole = np.linalg.svd(independent_tick(k,phi,mu)-I,compute_uv=False)[-1]
        if np.linalg.norm(k)<r0:
            assert pole+1e-12 >= .5*np.sqrt(mu**2+v*v*np.dot(k,k))
        else:
            assert pole+1e-12 >= gamma*r0*r0/pi**2
    print("2400 open-parameter checks and 500 signed-mass cases passed.")


def exact_points():
    phi = np.arcsin(1/3)
    for mu in (0.,.12):
        for k in product((0.,pi,-pi/2,pi/2),repeat=3):
            test_single(np.array(k),phi,mu)
        for k in (np.zeros(3),np.array([pi,0.,0.]),np.full(3,pi/2),np.full(3,pi)):
            U = independent_tick(k,phi,mu)
            phases = np.sort(np.abs(np.angle(np.linalg.eigvals(U))))[::2]
            print(f"m={mu:.2f} k/pi={k/pi} positive phases {phases}")
        assert np.linalg.norm(independent_tick(np.full(3,pi),phi,mu)-rot(6*phi+mu,B))<1e-12
    for phi in np.linspace(.001,pi/6,19):
        assert np.linalg.norm(independent_tick(np.full(3,pi),phi,pi-6*phi)+I)<1e-12
    # Original step is recovered at phi=pi/2, outside the safe interval.
    for mu in (0.,.12):
        U = independent_tick(np.full(3,pi/2),pi/2,mu)
        assert abs(U.trace()) < 1e-12 and np.linalg.norm(U@U-I)<1e-12


def continuum():
    K = np.array([.34,-.51,.72])
    phi = np.arcsin(1/3)
    v = np.sin(phi)
    m = .41
    energy = np.sqrt(m*m + v*v*np.dot(K,K))
    H = m*B + v*sum(x*G for x,G in zip(K,A))
    target = rot(energy,H/energy)
    for n in (8,16,32,64,128):
        U = independent_tick(K/n,phi,m/n)
        err = np.linalg.norm(np.linalg.matrix_power(U,n)-target,ord=2)
        assert err <= (2.5+1/(2*v))*energy**2/n
        print(f"{n:3d} ticks: fixed-time error {err:.9f}")
    t = .37
    mu = .12
    omega = lambda p,m: np.arccos(np.clip(np.cos(m)-v*np.sin(phi+m)*(1-np.cos(p)),-1,1))
    actual = np.linalg.eigvals(independent_tick([t,0,0],phi,mu))
    assert np.max(abs(abs(np.angle(actual))-omega(t,mu)))<1e-12
    dt = (omega(t+1e-6,mu)-omega(t-1e-6,mu))/2e-6
    dm = (omega(t,mu+1e-6)-omega(t,mu-1e-6))/2e-6
    deficit = 1-dm**2-(dt/v)**2
    assert abs(deficit-(v*v-np.sin(phi+mu)**2)*np.sin(t)**2/np.sin(omega(t,mu))**2)<1e-9
    print(f"Axis k=.37 mu=.12, phase {omega(t,mu):.9f}, mass response {dm:.9f}, "
          f"clock residual {deficit:.9f}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    test_real_bonds()
    point_checks()
    exact_points()
    continuum()
