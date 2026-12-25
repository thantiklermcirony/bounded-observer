"""R141. Offline arithmetic on approximate Fig. 2a(iii) bar heights."""

from math import acos, asin, comb, isclose, pi, sqrt

# Roy et al., arXiv:2405.19408v2, p. 4, Fig. 2, 2102 x 930 raster.
# Centre columns x=110 and x=301. Row numbers increase downward from zero.
base, top = 297, 217
near_y, far_y = 290, 242
tau_ns = 640
L = 5


def inspect(label, bar_margin, span_margin):
    span = base - top + span_margin
    near = (base - near_y - bar_margin) / span
    far = (base - far_y - bar_margin) / span
    # Relative to the nearest transfer peak. Site-independent attenuation
    # can only tighten each bound on the fixed rotation angle.
    scale = 2 * tau_ns / pi
    min_offset = scale * asin(near ** (1 / (2 * L)))
    max_offset = scale * acos(far ** (1 / (2 * L)))
    bound = (1 - far ** (1 / L)) ** L
    roots = near ** (1 / L) + far ** (1 / L)
    print(label)
    print(f"  near={near:.6f} far={far:.6f} sum of fifth roots={roots:.6f}")
    print(f"  near ceiling from far={bound:.8f}")
    print(f"  near requires |offset| >= {min_offset:.2f} ns")
    print(f"  far requires  |offset| <= {max_offset:.2f} ns")
    assert roots > 1 and min_offset > max_offset and near > bound


if __name__ == "__main__":
    for i in range(101):
        p = i / 100
        probs = [comb(L, j) * p**j * (1 - p)**(L - j) for j in range(L + 1)]
        assert isclose(sum(probs), 1.0, abs_tol=1e-14)
        assert isclose(probs[0] ** (1 / L) + probs[-1] ** (1 / L), 1.0)
    targets = [sqrt(n * (L + 1 - n)) * 1000 / (4 * tau_ns) for n in range(1, L + 1)]
    print("Target coupling frequencies (MHz):", " ".join(f"{v:.4f}" for v in targets))
    inspect("Nominal figure readings", 0, 0)
    inspect("Sensitivity only: lower both bars by 3 px, extend scale by 2 px", 3, 2)
