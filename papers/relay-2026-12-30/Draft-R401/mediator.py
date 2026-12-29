"""R401. Full reader and hidden-qubit dynamics, plus independent comparisons."""
import numpy as np
from math import pi, comb
from scipy.linalg import eigh
from inspection import near, unit


def model(a, j):
    x = np.zeros((3, 3))
    x[0, a] = x[a, 0] = 1
    x1 = np.kron(x, np.eye(3))
    x2 = np.kron(np.eye(3), x)
    detune, omega = j*pi, (j+1)*pi
    g = np.sqrt(omega**2-detune**2)/2
    h = detune*np.kron(np.eye(9), np.diag([1, -1]))
    h += g*np.kron(x1+x2, [[0, 1], [1, 0]])
    f = slice(8*a, 8*a+2)
    near(h[f, :2], 0)
    e, v = eigh(h)
    wt = np.ptp(e)
    near(wt, 2*omega)
    read = np.linspace(0, 2, 16*(j+1), endpoint=False)
    amps = np.einsum("ik,tk,lk->til", v[f], np.exp(-1j*np.outer(read, e)), v[:2])
    near(amps[len(read)//2], (-1)**(j+1)*np.eye(2))
    rate = ((np.cos(omega*read)-np.cos(detune*read))**2
            +(detune/omega*np.sin(omega*read)-np.sin(detune*read))**2)/4
    near(amps.conj().transpose(0, 2, 1)@amps, rate[:, None, None]*np.eye(2))
    mean = (abs(amps)**2).sum()/(2*len(read))
    near(mean, (3+(detune/omega)**2)/8)
    near(.5-mean, pi/(2*wt)-pi**2/(2*wt**2))
    assert .5-mean >= max(pi*pi/(2*wt*wt), 1/wt)/4
    return mean, (.5-mean)*wt


def independent():
    checked = 0
    for d in range(1, 7):
        bound = comb(2*d, d)/4**d
        ts = np.arange(512)*(2*pi/512)
        near(np.mean(np.sin(ts)**(2*d)), bound)
        for k in range(36):
            prod = np.ones_like(ts)
            for r in range(d):
                dim = 2+(r+k) % 7
                e = np.arange(dim)**2  # 6*49 < 512, so no false equal sums.
                u = unit(dim)
                c = u[0, :]*u[1, :].conj()
                harmonics = np.exp(-1j*ts[:, None]*e)
                p = abs((c*harmonics).sum(1))**2
                positive = abs((abs(c)*harmonics).sum(1))**2
                near(p[0], 0)
                assert np.mean(p**d) <= np.mean(positive**d)+1e-10
                assert np.mean(positive**d) <= bound+1e-10
                prod *= p
            assert prod.mean() <= bound+1e-10
            checked += 1
    print(checked, "independent examples plus six saturating product families passed.")
    # Two synchronous drives sampled on a biased finite interval starting at zero.
    b = 2*pi/3
    finite = 3/8-np.sin(2*b)/(4*b)+np.sin(4*b)/(32*b)
    assert .49 < finite < .5
    print(f"Independent controls on [0, 2pi/3]: {finite:.6f}, above 3/8.")


if __name__ == "__main__":
    print("j    width*time/pi   success   loss*width*time")
    for j in (0, 1, 2, 4, 9, 19, 49, 99, 199):
        a = model(1, j)
        near(a, model(2, j))
        print(f"{j:3d}       {2*(j+1):4d}     {a[0]:.7f}   {a[1]:.7f}")
    print("Both letters and the full hidden transition matrix verified.")
    independent()
