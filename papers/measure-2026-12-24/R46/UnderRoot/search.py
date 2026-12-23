"""Optional discovery search. Only certify.py establishes strict positivity.

The search prints proposals. It does not rewrite the supplied support.
"""
import numpy as np
from scipy.optimize import linprog
from certify import K, TURNS, differences, support


def search():
    i = np.arange(1, 1101)
    levels = (i/50)**2
    waves = np.sqrt(np.asarray(K)[:, None]+levels[None, :])
    angles = np.asarray(differences())@waves*(TURNS*np.pi)
    diff = np.array([.4, -.875, .6, -.125])@waves
    a_mean = np.array([.4, 0, .6, 0])@waves
    data = np.vstack([np.ones_like(levels), np.cos(angles), np.sin(angles),
                      diff/max(abs(diff)), (levels-136)/136, (a_mean-13)/13])
    target = np.eye(len(data))[0]
    proposal = linprog(np.zeros(len(i)), A_eq=data, b_eq=target,
                       method="highs-ipm", options={"presolve": False})
    if not proposal.success:
        raise RuntimeError(proposal.message)
    indices = i[proposal.x > 0].tolist()
    print("Candidate support size", len(indices))
    print("Matches the supplied support:", indices == support())
    print(" ".join(map(str, indices)))


if __name__ == "__main__":
    search()
