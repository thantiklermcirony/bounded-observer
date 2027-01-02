"""Bounded polynomial energy means from pair.py. Run python crosscheck.py."""
import numpy as np
from pair import Ring, require


def means(ring, make, width):
    """Rows n=0,...,49. Columns are adjacent starts at sizes 35 and 36."""
    h = ring.hamiltonian("linear", 0., hop=1., make=make, price=0.)
    scaled = h / width
    starts = np.column_stack([ring.start(v).real for v in (35, 36)])
    old, new = starts, scaled @ starts
    result = [np.ones(2)]
    for n in range(1, 50):
        result.append((starts * new).sum(axis=0))
        old, new = new, 2 * (scaled @ new) - old
    return np.array(result)


if __name__ == "__main__":
    ring, larger = Ring(60), Ring(75)
    print("U=0 h=1 cap=60, adjacent starts")
    print("  W    m   n          mean35          mean36      mean35-mean36")
    for width, make, degrees in [(5., .5, (33, 46)),
                                 (5.1, .45, (48,)),
                                 (5.1, .5, (48,)),
                                 (5.1, .55, (48,))]:
        values = means(ring, make, width)
        require(np.max(np.abs(values - means(larger, make, width))) < 1e-13,
                "cap change")
        contrast = values[:, 0] - values[:, 1]
        require(np.max(np.abs(contrast[:33])) < 1e-13, "early contrast")
        require(np.max(np.abs(values)) <= 1., "range")
        for n in degrees:
            a, b = values[n]
            print(f"{width:3.1f} {make:4.2f} {n:3d} {a:16.12f} {b:16.12f} "
                  f"{contrast[n]:18.12f}")
        if width == 5.:
            nmax = np.argmax(abs(contrast))
            print(f"max absolute contrast over n=0,...,49: "
                  f"{abs(contrast[nmax]):.12f} at n={nmax}")
    print("Checked cap 75 and contrast zero through n=32 within 1e-13.")
