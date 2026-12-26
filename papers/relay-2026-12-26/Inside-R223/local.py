"""Numerical checks for Local.md. Python 3 and NumPy. No file writes."""
import numpy as np


def fourier_clock(t, omega, s):
    m = int(np.ceil(4*t*omega/(2*np.pi)))
    u = np.arange(1, m)/m
    weights = np.exp(-1/(u*(1-u)))
    weights /= np.sum(weights)
    levels = np.arange(1, m)*np.pi/(2*t)
    return np.exp(-1j*np.outer(s, levels)) @ weights


def clock_test():
    for t in (32, 64, 128):
        s = np.linspace(0, t, 1025)
        value = fourier_clock(t, 4, s)
        assert abs(value[0]-1) < 1e-13
        assert max(abs(value)) <= 1+1e-13
        assert np.max(abs(value[800:])) < 1e-4
        print(f"clock T={t:3d} max late tail {np.max(abs(value[800:])):.3g}")


def inverse(v, extra):
    # E(p)=sqrt(1+|p|^2)+extra*sqrt(4+p_1^2), two dimensions.
    p = np.array([1., 0.])
    for _ in range(12):
        g = np.sqrt(1+p @ p)
        a = np.sqrt(4+p[0]**2)
        vel = p/g + np.array([extra*p[0]/a, 0])
        jac = np.eye(2)/g - np.outer(p, p)/g**3
        jac[0, 0] += extra*4/a**3
        p -= np.linalg.solve(jac, vel-v)
    assert np.linalg.norm(vel-v) < 1e-12
    return p


def angular(extra):
    v = np.array([1/np.sqrt(2)+extra/np.sqrt(5), 0])
    a11 = 2**(-1.5) + extra*4*5**(-1.5)
    a22 = 2**(-0.5)
    c111 = -3*2**(-2.5)-extra*12*5**(-2.5)
    c122 = -2**(-1.5)
    expected = -0.75*(c111/a11**1.5 - 3*c122/(np.sqrt(a11)*a22))
    h = 1e-4
    b = np.column_stack([(inverse(v+h*x, extra)-inverse(v-h*x, extra))/(2*h)
                         for x in np.eye(2)])
    assert np.linalg.norm(b @ np.diag([a11, a22])-np.eye(2)) < 1e-6
    rays = np.array([[1, 0], [-0.5, np.sqrt(3)/2], [-0.5, -np.sqrt(3)/2]])
    total = 0.0
    for u in rays @ np.linalg.inv(np.linalg.cholesky(b)):
        total += u @ (inverse(v+h*u, extra) + inverse(v-h*u, extra)
                      - 2*inverse(v, extra))/h**2
    assert abs(total-expected) < 2e-6
    print(f"dual triple extra={extra}, observed={total:.7f}, expected={expected:.7f}")


def receiver(t, dt, n=192, dx=0.5):
    # Periodic two-dimensional illustration of (5), midpoint kicks.
    # The clock projection and free return kernel reduce the full dynamics
    # to a history of injections on the nine active detector sites.
    freq = np.fft.fftfreq(n, d=dx)*2*np.pi
    px, py = np.meshgrid(freq, freq, indexing="ij")
    x, y = np.meshgrid(dx*np.arange(-n//2, n//2), dx*np.arange(-n//2, n//2),
                       indexing="ij")
    energy = np.sqrt(1+px**2+py**2)
    source = np.exp(-(x*x+y*y)/4)
    f = np.fft.fft2(np.fft.ifftshift(source))
    f /= np.sqrt(np.sum((1+px**2+py**2)*abs(f)**2))/n
    # Only components 0 and 1 enter these settings.
    p = np.stack([f, px*f])
    a = np.arange(-1, 2)
    cells = np.array(np.meshgrid(a, a)).reshape(2, -1).T
    sites = cells + np.array([round(0.5*t/dx), 0])
    rel = cells[:, None, :]-cells[None, :, :]
    g = np.exp(-np.sum(cells**2, axis=1)*dx**2)
    delta = np.expm1(-1j*0.5*dt*g)
    ns = round(t/dt)
    when = dt*(np.arange(ns)+0.5)
    cin = fourier_clock(t, 3, when-t)
    corr = fourier_clock(t, 3, dt*np.arange(ns))
    step = np.exp(-1j*dt*energy)
    prop = np.ones_like(step)
    p *= np.exp(-0.5j*dt*energy)
    shape = (ns, len(cells), 2)
    kicks = np.zeros(shape, dtype=complex)
    kernel = np.empty((ns, len(cells), len(cells)), dtype=complex)
    gram = np.zeros((2, 2), dtype=complex)
    for j in range(ns):
        free = np.fft.ifft2(p)[:, sites[:, 0], sites[:, 1]].T
        kernel[j] = corr[j]*np.fft.ifft2(prop)[rel[..., 0], rel[..., 1]]
        past = np.einsum('txy,tya->xa', kernel[j:0:-1], kicks[:j])
        d = kicks[j] = delta[:, None]*(cin[j]*free + past)
        cross = d.conj().T @ past
        gram += d.conj().T @ d + cross + cross.conj().T
        prop *= step
        p *= step
    # G=|-><-|. The clicked amplitude is minus half the accumulated difference.
    gram *= 0.25
    assert np.min(np.linalg.eigvalsh(gram)) > -1e-14
    base = gram[0, 0].real
    assert 0 < base < 1
    return base, gram[0, 1].real/base


def separate_launch_test():
    # Polarization and phase increments despite an absolute phase winding.
    a = np.array([[12., 1.], [-1., 9.]])
    p = np.array([1., 0.5])
    dp = np.array([0.012, -0.017])
    wave = np.array([1., 2j, -1.])/10
    def phase_record(momentum):
        outcomes = []
        for shift in a:
            shifted = wave*np.exp(-1j*(shift @ momentum))
            def prob(angle):
                return 0.5*np.linalg.norm(wave + np.exp(1j*angle)*shifted)**2
            cross = prob(0)-prob(np.pi)+1j*(prob(-np.pi/2)-prob(np.pi/2))
            outcomes.append(cross/(2*np.linalg.norm(wave)**2))
        return np.array(outcomes)
    inc = -np.angle(phase_record(p+dp)*np.conj(phase_record(p)))
    assert np.linalg.norm(np.linalg.solve(a, inc)-dp) < 1e-14
    print("Scalar launches recover the momentum increment after phase winding.")


if __name__ == "__main__":
    clock_test()
    angular(0)
    angular(1)
    separate_launch_test()
    errors = []
    for t in (12, 24, 48):
        ratios = []
        for dt in (0.5, 0.25):
            base, ratio = receiver(t, dt)
            assert 0.04 < base*t*t < 0.08
            ratios.append(ratio)
            print(f"receiver T={t:2d} step={dt:.2f} T^2 P0={base*t*t:.7f} "
                  f"ratio={ratio:.7f} limit={1/np.sqrt(3):.7f}")
        assert abs(ratios[1]-ratios[0]) < 0.002
        errors.append(abs(ratios[1]-1/np.sqrt(3)))
    assert errors[0] > errors[1] > errors[2] and errors[2] < 0.03
    print("Local checks passed.")
