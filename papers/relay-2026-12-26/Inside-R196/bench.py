"""A plotted-data check from Sundaresan et al. arXiv:1801.10167, Fig. S2.
Optional --pdf verifies the three saved peak markers against a local original.
The default replay is offline. No raw lab records are used.
"""
import argparse
from hashlib import sha256
from pathlib import Path
import re
import zlib
import numpy as np


# Figure S2 PDF object 893. Each saved x is the marker's right edge.
# (panel, color, e/GHz, horizontal axis origin, right edge x, display y).
PEAKS = [
    ("b", "red", 7.941, 155.145, 173.832, 105.985),
    ("a", "blue", 7.9875, 25.145, 48.582, 107.497),
    ("b", "blue", 8.038, 155.145, 183.422, 105.892),
]
PDF_DIGEST = "17b18f243c0a3bda7e580384c3c1b04f51a49580c08a9445ad867a6314a51cd1"


def freq(origin, right):
    # Radius 0.5 in PDF form units, 43.2 units per 200 MHz.
    return 7.5 + (right - 0.5 - origin) / 216


def check_markers(pdf):
    if sha256(pdf).hexdigest() != PDF_DIGEST:
        raise ValueError("Expected the specific arXiv PDF identified in Bench.md")
    stream = pdf.split(b"\n893 0 obj", 1)[1].split(b"stream\n", 1)[1]
    form = zlib.decompress(stream)
    # Byte ranges of red or blue data markers, outside of theoretical curves.
    groups = [(327856, 611736), (27911, 298464), (626806, 911393)]
    for (_, color, _, origin, x, y), (start, end) in zip(PEAKS, groups):
        tag = b"1 0 0 rg" if color == "red" else b"0 0 1 rg"
        assert tag in form[start-12:start+4]
        points = re.findall(rb"([\d.]+) ([\d.]+) m f", form[start:end])
        candidates = [(float(py), float(px)) for px, py in points
                      if 7.54 <= freq(origin, float(px)) <= 7.68]
        assert len(candidates) >= 340
        assert max(candidates) == (y, x)


def model(e, detuned=True):
    # Order: swept qubit, sites 1 to 16, then the optional detuned qubit.
    n = 17 + int(detuned)
    h = np.zeros((n, n))
    h[0, 0] = e
    hopping = np.array([9.3272, .7288, -.0344, .0178, -.0034, .0014] + [0]*10)
    j = np.arange(16)
    h[1:17, 1:17] = hopping[np.abs(j[:, None] - j)]
    h[0, 9] = h[9, 0] = .55
    if detuned:
        h[17, 17] = 4.5
        h[17, 8] = h[8, 17] = .505
    return h


def pole(e, detuned=True):
    h = model(e, detuned)
    energies, states = np.linalg.eigh(h)
    candidates = np.flatnonzero((energies > 7.4) & (energies < 7.75))
    assert len(candidates) == 1
    j = candidates[0]
    return energies[j], abs(states[0, j])**2


def transmission_peak(h, energy):
    # Weak drive Eqs. (S6)-(S8). Widths are halfwidths, with extra end loss.
    decay = np.array([.0005] + [.004]*16 + [.0005])
    decay[[1, 16]] += 1.0

    def amplitude(f):
        return abs(np.linalg.inv(np.diag(f + 1j*decay) - h)[16, 1])

    lo, hi = energy - .008, energy + .008
    for _ in range(55):
        a, b = (2*lo+hi)/3, (lo+2*hi)/3
        if amplitude(a) < amplitude(b):
            lo = a
        else:
            hi = b
    peak = (lo + hi) / 2
    assert abs(peak-energy) < .002
    assert amplitude(peak) > max(amplitude(peak-.0001), amplitude(peak+.0001))
    return peak


def run():
    h = model(0.)
    x, u = np.linalg.eigh(h[1:, 1:])
    weights = abs(u.T @ h[1:, 0])**2
    assert abs(sum(weights)-.55**2) < 1e-12
    rows = []
    print("e / GHz   Fig.S2 / GHz   pole / GHz   Z         open peak / GHz  pole without Q1 / GHz")
    for _, _, e, origin, right, _ in PEAKS:
        observed = freq(origin, right)
        E, Z = pole(e)
        peak = transmission_peak(model(e), E)
        single = pole(e, False)[0]
        assert abs(E - e - np.sum(weights / (E - x))) < 1e-12
        assert abs(1 / Z - 1 - np.sum(weights / (E-x)**2)) < 1e-11
        step = 1e-5
        derivative = (pole(e+step)[0] - pole(e-step)[0]) / (2*step)
        assert abs(derivative-Z) < 1e-8
        assert abs(observed-E) < .0007 and abs(observed-peak) < .0006
        assert .006 < E-single < .008
        print(f"{e:.4f}    {observed:.6f}       {E:.6f}     {Z:.6f}  {peak:.6f}         {single:.6f}")
        rows.append((e, observed, E, Z, peak))

    a, b = rows[0], rows[-1]
    plotted, closed, opened = [(b[i]-a[i])/(b[0]-a[0]) for i in [1, 2, 4]]
    nodes, factors = np.polynomial.legendre.leggauss(24)
    mean = sum(w*pole((a[0]+b[0]+(b[0]-a[0])*t)/2)[1] for t, w in zip(nodes, factors))/2
    assert abs(mean - closed) < 1e-11
    print(f"Endpoint secants: plotted {plotted:.6f}, closed {closed:.6f}, open {opened:.6f}.")
    print(f"Mean model weight {mean:.6f}. Closed residue, eigenvalue slope and bath formula agree.")
    print(f"Panel b caption color order would give {-plotted:.6f}.")

    # Synthetic, uniform mathematical smoothing of the closed port resolvent.
    for E in [rows[1][2], x[1]]:
        eta = .002
        z = E + 1j*eta
        best = E - np.sum(weights/(z-x)).real
        bound = 1/(1 + np.sum(weights/((E-x)**2 + eta**2)))
        for de in [0, -.05, .05]:
            tilted = model(best + de)
            response = -eta*np.linalg.inv(z*np.eye(len(h)) - tilted)[0, 0].imag
            if de == 0:
                assert abs(response-bound) < 1e-10
            else:
                assert 0 < response < bound
        print(f"Uniform 2 MHz smoothing, E {E:.6f} GHz: optimal bare {best:.6f} GHz, maximum {bound:.8f}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--pdf", type=Path)
    args = parser.parse_args()
    if args.pdf:
        check_markers(args.pdf.read_bytes())
    run()
