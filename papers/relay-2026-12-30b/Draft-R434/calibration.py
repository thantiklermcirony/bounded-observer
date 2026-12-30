"""Independent synthetic R434 calibration checks, Python 3.11.9 and NumPy."""
from functools import reduce
import numpy as np

I = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
Z = np.diag([1., -1.])
z0, z1 = (I+Z)/2, (I-Z)/2
xp, xm = (I+X)/2, (I-X)/2


def kron(*terms):
    return reduce(np.kron, terms)


def U(H, t):
    w, V = np.linalg.eigh(H)
    return (V*np.exp(-1j*t*w)) @ V.conj().T


def evolution(rho, H, t):
    V = U(H, t)
    return V @ rho @ V.conj().T


def prob(F, rho):
    return np.trace(F @ rho).real


def width(M):
    lam = np.linalg.eigvalsh(M)
    return (lam[-1]-lam[0])/2


def trace_distance(rho, sigma):
    return np.abs(np.linalg.eigvalsh(rho-sigma)).sum()/2


def launch(A, J, interaction=1., bias=1.):
    # Sign, data (including any copy), detector. Units g=1.
    d = len(A)
    B = np.eye(d)
    G = kron(I, A, I)+interaction*kron(I, J, Z)-bias*kron(Z, B, Z)
    rho = (kron(z0, (B+J)/2, xp)+kron(z1, (B-J)/2, xp))/d
    return G, rho, kron(I, B, xm)


def mismatch():
    W = np.eye(4)[[0, 2, 1, 3]]
    H = np.sqrt(5)/2 * Z
    G, rho, red = launch(kron(H, I), W)
    V = U(H, np.pi/np.sqrt(5))
    assert np.allclose(V.conj().T @ X @ V, -X, atol=1e-13)
    print("n   relative rate error   red       nominal green   actual green")
    for n in (1, 10, 100, 1000, 10000):
        t = 2*np.pi*n
        delta = 1/(8*n)
        p = prob(red, evolution(rho, G, t))

        def green(rate):
            Gq = 2*rate*(kron(X,I)+kron(I,X))
            return prob(kron(z1,z1), evolution(kron(z0,z0), Gq, t))

        r, wrong = green(1), green(1+delta)
        assert abs(p) < 1e-12 and abs(r) < 1e-12 and abs(wrong-1) < 1e-12
        print(f"{n:5d}    {delta:.7f}         0            0              1")
        # Matched law, wrong sign compensation.
        Gb, rhob, Fb = launch(np.zeros((4,4)), W, bias=1+delta)
        false_red = prob(Fb, evolution(rhob, Gb, np.pi/(2*delta)))
        assert abs(false_red - 1) < 1e-12
    print("Free X error 2. Sign compensation mismatch also reaches full false red.")


def budget_tests():
    rng = np.random.default_rng(4340)
    ir, iq = np.eye(8), np.eye(4)
    Gq, sigma, green = 2*(kron(X,I)+kron(I,X)), kron(z0,z0), kron(z1,z1)
    F = (kron(kron(I,I,xm),iq), kron(ir,green))

    def herm(d, scale):
        M = rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        return scale*(M+M.conj().T)/np.sqrt(d)

    for _ in range(120):
        t = rng.uniform(.01, 3.)
        Gr, rho, _ = launch(herm(2, 1), Z)
        ideal = kron(Gr, iq)+kron(ir, Gq)
        ref = evolution(kron(rho,sigma), ideal, t)

        # Imperfect joint launch with possible correlations.
        psi = rng.normal(size=32)+1j*rng.normal(size=32)
        psi /= np.linalg.norm(psi)
        q = rng.uniform(0., .05)
        mixed = (1-q)*kron(rho,sigma)+q*np.outer(psi,psi.conj())
        tensor = mixed.reshape(8,4,8,4)
        a = [trace_distance(np.trace(tensor,axis1=1,axis2=3),rho),
             trace_distance(np.trace(tensor,axis1=0,axis2=2),sigma)]
        R = kron(herm(8,.01),iq)
        Q = kron(ir,herm(4,.02))
        C = herm(32,.004)
        d = [t*width(R+C), t*width(Q+C)]
        out = evolution(mixed,ideal+R+Q+C,t)

        # A common imperfect final basis preserves joint measurability.
        B = U(herm(32,.003), 1.)
        for i, effect in enumerate(F):
            actual = B.conj().T @ effect @ B
            b = np.abs(np.linalg.eigvalsh(actual-effect)).max()
            target, observed = prob(effect,ref), prob(actual,out)
            assert abs(observed-target) <= a[i]+b+d[i]+1e-12
            low = max(0, np.sqrt(max(0,observed-b))-d[i])**2-a[i]
            high = (np.sqrt(min(1,observed+b))+d[i])**2+a[i]
            assert low-1e-12 <= target <= high+1e-12
    print("120 joint perturbations, 240 separate additive and amplitude budgets passed.")

    theta, a, b = rng.uniform(-20,20,size=(3,10000))
    r = np.sin(theta)**4
    drift = np.sin(theta+a)**2*np.sin(theta+b)**2
    assert np.all(abs(drift-r) <= abs(np.sin(a))+abs(np.sin(b))+1e-12)
    diff = abs(np.sin(theta+a)**4-r)
    assert np.all(diff <= 3*np.sqrt(3)/4*abs(a-np.pi*np.rint(a/np.pi))+1e-12)
    print("10000 phase pairs passed independent and common reference bounds.")


if __name__ == "__main__":
    mismatch()
    budget_tests()
