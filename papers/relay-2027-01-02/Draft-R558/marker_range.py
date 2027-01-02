"""Optional numerical interpolation in the ring make strength, R558.

The interpolation remainder is analytic. The sampled values use floating point.
"""
import os

if __name__ == "__main__":
    for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
                 "BLIS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
        os.environ[name] = "1"

from math import factorial
import numpy as np
from marker import Marker, readings, require


def envelopes(make):
    q, activity = readings(Marker(68, 4., 1.5), make)
    result = []
    for length, direction in ((35, 1), (36, -1)):
        p = [q[length, t][1, 1] for t in (15, 20, 25)]
        result.extend((p[i] + p[i+1] + direction * activity[length][i])/2
                      for i in range(2))
    return result


def main():
    n = 15
    theta = np.pi * (np.arange(n) + .5) / n
    grid = .5 + .05 * np.cos(theta)
    values = []
    print("15 Chebyshev nodes. Upper pair for 35, lower pair for 36.")
    print("m             35[15,20]  35[20,25]  36[15,20]  36[20,25]")
    for m in grid:
        v = envelopes(m)
        values.append(v)
        print(f"{m:.10f}", *(f"{x:.8f}" for x in v))
    basis = np.cos(np.outer(np.arange(n), theta))
    coefs = (2 / n) * (basis @ values)
    coefs[0] *= .5
    require(np.max(abs(basis.T @ coefs - values)) < 1.e-12, "interpolation")
    variation = np.abs(coefs[1:]).sum(axis=0)
    remainder = 11 * 2.5**n / factorial(n)
    allowance = (2*n-1) * 1.e-6
    radius = variation + remainder + allowance
    upper = max((coefs[0] + radius)[:2])
    lower = min((coefs[0] - radius)[2:])
    print(f"Interpolation remainder bound {remainder:.8g}")
    print(f"Allowance at 1e-6 assumed node error {allowance:.8g}")
    print(f"Estimated upper for 35 {upper:.8f}, lower for 36 {lower:.8f}")
    require(upper < .20 and lower > .30, "insufficient margins")
    print("Floating-point node errors have not been certified.")


if __name__ == "__main__":
    main()
