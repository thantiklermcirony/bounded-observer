"""R582 local duration. Ideal matrix checks and finite surveys, no device calls."""
from math import pi, sqrt, sin, cos, floor
import numpy as np


def pulse_count(frames, epsilon):
    # Longest ordered list on the surveyed settings. Chord from projection data.
    best = np.zeros(len(frames), dtype=int)
    for j in range(1, len(frames)):
        # Both binary projections give the same square. Divide by n = 2.
        sq = np.sum(np.abs(frames[:j]-frames[j])**2, axis=(1, 2))
        ok = sq >= epsilon**2
        best[j] = max(best[j-1], 1+best[:j][ok].max() if ok.any() else 0)
    return best[-1]


def survey():
    # A hand makes t^3 full turns. Every pair of integer endpoints agrees.
    grid = np.arange(601)/400
    spin = np.array([np.cos(pi*grid**3), np.sin(pi*grid**3)]).T
    frames = spin[:, :, None]*spin[:, None, :]
    assert np.linalg.norm(frames[0]-frames[400]) < 1e-12
    print('Repeated endpoints, duration ratio = 27/8')
    print('resolution   continuous A/B   grid A/B   ratio from grid')
    for d in (4.1, 8.1, 16.1, 32.1, 64.1, 128.1):
        epsilon = sqrt(2)*sin(pi/d)
        truth = floor(d), floor(d*27/8)
        measured = pulse_count(frames[:401], epsilon), pulse_count(frames, epsilon)
        assert all(a <= b for a, b in zip(measured, truth))
        print('%8.1f      %3d/%3d      %3d/%3d     %.5f' %
              (d, *truth, *measured, measured[1]/measured[0]))
    # The chart t^3 has no preferred orientation. Conjugation by diag(1,-1)
    # reverses the path, then any rotation supplies the translation.
    for h in (-1.07, .0, .8):
        move = np.array([[cos(h/2), sin(h/2)], [sin(h/2), -cos(h/2)]])
        for t in grid[::7]:
            u = np.cbrt(h/(2*pi)-t**3)
            v = np.array([cos(pi*t**3), sin(pi*t**3)])
            w = np.array([cos(pi*u**3), sin(pi*u**3)])
            assert np.linalg.norm(move@v-w) < 2e-12
    print('Orientation reversal with cubic coordinates passed')


def blind():
    # Label 0 initially occupies 0,1,2; rotate between one occupied and one free.
    swaps = [(0, 3), (1, 0), (2, 1), (3, 4), (4, 5)]
    eye = np.eye(6)
    ft = np.exp(2j*pi*np.outer(np.arange(3), np.arange(3))/3)/sqrt(3)
    occupied = {0, 1, 2}
    allp, arcs, fixed = [], [], []
    for i, j in swaps:
        assert i in occupied and j not in occupied
        plus, minus = occupied-{i}, set(range(6))-occupied-{j}
        fixed.append((plus, minus))
        segment = []
        for a in (0, pi/8, pi/4, 3*pi/8, pi/2):
            x = cos(a)*eye[i] + sin(a)*eye[j]
            y = -sin(a)*eye[i] + cos(a)*eye[j]
            up = np.column_stack([*eye[sorted(plus)], x])
            down = np.column_stack([*eye[sorted(minus)], y])
            P = up@up.T
            V = np.column_stack([up@ft, down@ft])
            assert np.linalg.norm(V.conj().T@V-eye) < 1e-12
            segment.append((P, V))
            allp.append(P)
        arcs.append(segment)
        occupied = plus | {j}
    # Adjacent segments share at least one fixed vector in each label.
    # These windows cover all interior points of the parameter interval.
    windows = []
    for i in range(4):
        u, v = (min(fixed[i][j] & fixed[i+1][j]) for j in (0, 1))
        windows.append((eye[u], eye[v], arcs[i]+arcs[i+1]))
    checks = 0
    for u, v, source in windows:
        for r, s, target in windows:
            K = np.outer(r, u) + np.outer(s, v)
            assert np.linalg.matrix_rank(K) == 2
            assert np.linalg.norm(K.T@K@K.T@K-K.T@K) < 1e-12
            for P, V in source:
                assert np.max(np.abs(np.sum(abs(K@V)**2, axis=0)-1/3)) < 1e-12
                for Q, _ in target:
                    assert np.linalg.norm(K@P-Q@K) < 1e-12
                    checks += 1
    comm = np.vstack([np.kron(eye, P)-np.kron(P.T, eye) for P in allp])
    assert np.linalg.matrix_rank(comm) == 35
    print('Global commutant dimension 1, each transfer rank 2 of 6')
    print('Equal acceptance 1/3 on six basis preparations, %d block tests passed' % checks)


if __name__ == '__main__':
    survey()
    blind()
