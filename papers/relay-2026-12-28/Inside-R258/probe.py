"""Static transfer and bounded steps of integer charge. Run python -B probe.py."""
from itertools import combinations, product
from math import pi, sqrt

import numpy as np

from graph import DS, residue, star
from transfer import exterior


LINK = 1/256
DA = 1/4096
ERROR = 0.0006
CUT = 0.0018
TOL = 2e-10


def two_particle(h, link, repulsion):
    """Last orbital is a zero-energy reference. Host chemical term counts host only."""
    a = np.zeros((17, 17), dtype=complex)
    a[:-1, :-1] = h
    a[0, -1] = a[-1, 0] = link
    H = exterior(a)
    pairs = list(combinations(range(17), 2))
    if repulsion:
        for index, (i, j) in enumerate(pairs):
            H[index, index] += int((i, j) == (0, 1)) - int(j != 16)/64

    # Independent direct CAR construction in the 136-state occupation basis.
    states = [(1 << i) | (1 << j) for i, j in pairs]
    row = {x: i for i, x in enumerate(states)}
    direct = np.zeros_like(H)
    for k, x in enumerate(states):
        if repulsion:
            host = x & 65535
            direct[k, k] += int((host & 3) == 3) - (host.bit_count()-1)/64
        for src in pairs[k]:
            mid = x ^ (1 << src)
            first = (x & ((1 << src)-1)).bit_count()
            for dest in np.flatnonzero(a[:, src]):
                dest = int(dest)
                if mid & (1 << dest):
                    continue
                second = (mid & ((1 << dest)-1)).bit_count()
                y = mid | (1 << dest)
                direct[row[y], k] += (-1)**(first+second)*a[dest, src]
    assert np.max(abs(H-direct)) < TOL and np.max(abs(H-H.conj().T)) < TOL
    E = np.linalg.eigvalsh(H)[0]
    if not repulsion:
        assert abs(E-sum(np.linalg.eigvalsh(a)[:2])) < TOL
    if link == 0:
        inside = np.array([j == 16 for i, j in pairs])
        lo = [np.linalg.eigvalsh(H[np.ix_(flag, flag)])[0]
              for flag in (~inside, inside)]
        return E, lo[1]-lo[0]
    return E, None


def static():
    w = residue()
    assert 0.44 < w < 0.45
    assert (1+sqrt(sum((d+1)/(16*(d-1)) for d in DS)))**2 < 3
    assert 1-sqrt(1-w*w)-1/64 > 1/64
    low = sqrt(w)*(LINK-DA)
    high = 64*(LINK+DA)**2
    assert high+ERROR < CUT < low-ERROR
    print("Port weight %.9f, link 1/256, total logical occupation 2." % w)
    print("Corner     pole drop       zero drop       repulsive drop")
    for corner in product((0, 1), repeat=3):
        angles = np.pi*np.array(corner)
        h1, h0 = star(angles, True), star(angles, False)
        e, V = np.linalg.eigh(h1)
        assert max(abs(e[:2])) < TOL and e[2] > 1-TOL
        assert np.max(abs(V[:2, :2] @ V[:2, :2].conj().T-w*np.eye(2))) < TOL
        f = np.linalg.eigvalsh(h0)
        assert f[1] < -1/3 and f[2] > 1/3
        drops = []
        for model, (h, rep) in enumerate(((h1, False), (h0, False), (h1, True))):
            E, offset = two_particle(h, 0, rep)
            if model == 0:
                assert abs(offset) < TOL
            elif model == 1:
                assert offset > 1/3
            else:
                assert offset < -1/64
            for link in (LINK-DA, LINK, LINK+DA):
                drop = E-two_particle(h, link, rep)[0]
                if model == 0:
                    assert drop >= sqrt(w)*link-TOL and drop-ERROR > CUT
                else:
                    gap = abs(offset)
                    assert -TOL < drop <= 2*link**2/(sqrt(gap**2+4*link**2)+gap)+TOL
                    assert drop+ERROR < CUT
                if link == LINK:
                    drops.append(drop)
        print("".join(map(str, corner)), "   ", "   ".join(f"{s:.12f}" for s in drops))
    print(f"Nominal bounds (rounded). Pole lower {sqrt(w)*LINK:.12f}, rival upper {64*LINK**2:.12f}.")
    print(f"Link error <= 1/4096. Rounded pole lower {low:.12f}, rival upper {high:.12f}.")
    print(f"Drop error <= {ERROR:.4f}. Threshold {CUT:.4f} separates the three examples into two classes.")


def unit_steps():
    # Two sites with charges (x, 3-x), x=0,...,3. The link strength is 1.
    off = np.sqrt([3., 4., 3.])
    H = np.diag(off, 1) + np.diag(off, -1)
    M = np.diag([0., 0., 1., 1.])
    D = np.diag([0., 1., 1., 0.])
    current = 1j*(H @ M-M @ H)
    assert np.array_equal(current, D @ current @ D)
    assert abs(np.linalg.norm(current, 2)-2) < TOL
    assert abs(np.linalg.norm(H, 2)-3) < TOL
    e, V = np.linalg.eigh(H)
    times = np.linspace(0, pi/2, 257)
    psi = V @ (np.exp(-1j*e[:, None]*times) * V[0, :, None])
    expectation = lambda A: np.sum(psi.conj()*(A @ psi), axis=0).real
    x = np.sin(times)**2
    defects = expectation(D)
    assert np.max(abs(defects-3*x*(1-x))) < TOL
    assert np.max(abs(expectation(M)-(3*x**2-2*x**3))) < TOL
    assert np.max(abs(expectation(current))-2*defects) < TOL
    assert abs(expectation(current)[128]-2*defects[128]) < TOL
    # Equal spacing over a full period of 1-cos(4t), omit duplicate endpoint.
    action = (pi/2)*np.mean(defects[:-1])
    assert abs(action-3*pi/16) < TOL
    assert abs(abs(psi[-1, -1])-1) < TOL
    print(f"Unit-step transfer 1. Integrated defect {action:.9f}, current bound {2*action:.9f}.")
    print("Instantaneous bound attained at pi/4. Both endpoints have zero defect.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    static()
    unit_steps()
