"""R396. List size, angle allocation and deterministic block-table checks.
Synthetic calculations. Python 3 and NumPy. All information is in nats.
"""
from itertools import combinations, product
from math import log, pi, sin, tan, tanh
import numpy as np


def I(x):
    if abs(x) == 1:
        return log(2)
    return ((1+x)*log(1+x) + (1-x)*log(1-x))/2


def threshold():
    a, p = 0.5, tanh(1)
    lo, hi = pi/4, pi/2
    for _ in range(60):
        mid = (lo+hi)/2
        if tan(mid) < 2*mid:
            lo = mid
        else:
            hi = mid
    star = (lo+hi)/2
    f, v = a/star, p*sin(star)**2
    q = f*v
    h = f*I(v)-I(q)
    full = -f*log(f) - (1-f)*log(1-f)
    assert 0 < h < full and p*sin(a)**2 < q < p
    print("G = 1, p = tanh(1), exposure = 0.5")
    print(f"theta* {star:.9f}  active fraction {f:.9f}  sign {q:.9f}")
    print(f"all subsets {full:.9f}  sharp list threshold {h:.9f}")
    print("List rate and optimized price, 100001 angles including endpoints")
    angles = np.linspace(a, star, 100001)
    w = p*np.sin(angles)**2
    weight = a/angles
    mean = weight*w
    loss = lambda x: ((1+x)*np.log1p(x)+(1-x)*np.log1p(-x))/2
    prices = []
    for rate in (0., h/4, h/2, 3*h/4, h, full):
        values = mean-np.maximum(loss(mean), weight*loss(w)-rate)
        j = np.argmax(values)
        prices.append(values[j])
        print(f"rate {rate:.9f}  angle {angles[j]:.6f}  price {values[j]:.9f}")
    assert all(x < y for x, y in zip(prices[:4], prices[1:5]))
    assert abs(prices[-1] - (q-I(q))) < 1e-12 and prices[-1] == prices[-2]
    # Test the tangent inequality of section 2 away from its singular ends.
    x = np.linspace(0, p, 4097)
    for angle in np.linspace(a, star-1e-3, 41):
        v = p*sin(angle)**2
        lam = (v*np.arctanh(v)-I(v))/(angle-v/(2*np.sqrt(v*(p-v))))
        gap = loss(x)+lam*np.arcsin(np.sqrt(x/p))-x*(I(v)+lam*angle)/v
        assert lam > 0 and np.min(gap) > -1e-10
    print("41 supporting lines x 4097 values passed")


def table():
    # b = 6, k = 3, h = log(4)/6, p = 1, full exchange.
    b, k, M = 6, 3, 4
    labels = list(combinations(range(b), k))
    signs = np.array(list(product((-1, 1), repeat=b)))
    active = signs[:, np.array(labels)].transpose(1, 0, 2)
    W = np.array([np.prod(1 + (j/(j+1))*active, axis=2)
                  for j in range(1, b+1)])   # density relative to uniform
    avg = W.mean(axis=1)
    assert np.max(abs(W.mean(axis=2)-1)) < 1e-12
    s = 1/np.arange(1, b+1)[:, None]
    r = np.arange(1, b+1)/np.arange(2, b+2)
    a = lambda v: ((1+v)**(1+s)+(1-v)**(1+s))/2
    # Use the tighter exact initial moment in the telescoping bound.
    start = (avg[None, :, :]**(1+s[:, :, None])).mean(axis=2)
    stated = (b+1)**(1+s)*a(k*r/b)**b + 4*M**(-s)*a(r)**k
    scale = start + 4*M**(-s)*a(r)**k
    assert np.all(scale <= stated + 1e-12)
    base, code = np.zeros_like(avg), []
    previous = (start/scale).sum()
    allowance = ((scale-start)/(M*scale)).sum()
    for ell in range(M):
        trial = (base[:, None, :]+W+(M-ell-1)*avg[:, None, :])/M
        moments = (trial[None, ...]**(1+s[:, :, None, None])).mean(axis=-1)
        potential = (moments/scale[:, :, None]).sum(axis=(0, 1))
        assert potential.mean() <= previous + allowance + 1e-10
        c = int(np.flatnonzero(potential < potential.min()+1e-11)[0])
        code.append(c)
        previous = potential[c]
        base += W[:, c, :]
    assert previous <= b*b + 1e-10 and np.all(moments[:, :, c] <= b*b*stated)
    print("b = 6, k = 3, p = 1, 4 entries, full exchange")
    print("active positions (zero based)", [labels[c] for c in code])
    print(f"36 moment checks passed, normalized sum {previous:.7f} <= {b*b}")
    # Actual p = 1 and its mixed source entropy deficit. Handle zero mass.
    real = np.prod(1+active, axis=2)
    for name, a0 in (("one", real[0]), ("table", real[code].mean(axis=0)),
                     ("all", real.mean(axis=0))):
        nonzero = a0[a0 > 0]
        cost = (nonzero*np.log(nonzero)).sum()/len(a0)
        assert abs(a0.mean()-1) < 1e-12 and cost >= b*I(k/b)-1e-10
        print(f"{name:5s}  source entropy deficit per site {cost/b:.7f}")
    # The saturated q = p/2 bound requires a larger block than this example.
    print(f"product lower bound {I(k/b):.7f}")


if __name__ == "__main__":
    threshold()
    table()
