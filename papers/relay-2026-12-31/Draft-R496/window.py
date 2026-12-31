"""Direct density-matrix checks of the finite-time counterexample."""
import numpy as np

plus = np.ones((2, 2), dtype=complex)/2
for T in (1, 100, 10000):
    for p in (1, 3, 5, 7):
        h = 10**(-p)/T
        for t in [*np.linspace(-T, T, 101), np.pi/h]:
            U = np.diag([1, np.exp(-1j*h*t)])
            diff = U @ plus @ U.conj().T - plus
            defect = np.abs(np.linalg.eigvalsh(diff)).sum()/2
            assert abs(defect-abs(np.sin(h*t/2))) < 1e-13
            if abs(t) <= T:
                assert defect <= h*T/2 + 1e-13
            else:
                assert abs(defect-1) < 1e-13
        assert abs(plus[0, 1]) == 0.5
print("1212 in-window and 12 late-time comparisons passed at absolute tolerance 1e-13.")
print("Forbidden coherence stayed at 0.5 even when the window defect was at most 5e-8.")
