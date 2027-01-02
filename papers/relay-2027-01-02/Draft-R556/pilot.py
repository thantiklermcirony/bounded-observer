"""Synthetic test with fresh spectral draws. Threshold and degree set by later.py."""
import numpy as np
from scipy.linalg import eigh
from pair import Ring


def score(energy):
    x = np.clip(energy / 5.1, -1., 1.)
    a,b = np.ones_like(x),x
    for _ in range(2,49):
        a,b = b,2*x*b-a
    return b


def simulate():
    seed, batches, n = 556, 20000, 43
    rng = np.random.default_rng(seed)
    ring = Ring(60)
    print("Synthetic only. 20000 batches of 43 energy readings per row. Seed 556.")
    print("m  start  score mean  classification errors  errors from same threshold at n=1")
    for m in [.453,.489,.541]:
        H = ring.hamiltonian("linear",0.,hop=1.,make=m,price=0.)
        E,V = eigh(H.toarray(),driver="evd")
        assert np.max(np.abs(E)) < 5.1+1e-10
        Y = score(E)
        for L in (35,36):
            state = ring.start(L).real
            prob = np.abs(V.T@state)**2
            assert abs(prob.sum()-1) < 1e-10
            prob /= prob.sum()
            mu = prob@Y
            assert (mu > .025 if L==35 else mu < -.725)
            samples = rng.choice(Y,size=(batches,n),p=prob)
            def errors(means):
                return int(np.count_nonzero((means >= -.35) != (L==35)))
            misses = errors(samples.mean(axis=1))
            print(f"{m:.3f}  {L}  {mu:.8f}  {misses}  {errors(samples[:,0])}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    simulate()
