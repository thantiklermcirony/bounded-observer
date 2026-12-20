"""Finite-label synthetic clock experiment in a static nonorthogonal chart.

Use in this folder with Python and NumPy. Writes radar.csv. All probabilities
are noise-free model values. Neither the physical metric nor the lapse is sent
to the inverse. Coordinates here label preparations, not metric distances.
"""
from pathlib import Path
import csv
import itertools
import math
import numpy as np


BASE = np.zeros(3)
TARGETS = np.array([[0., 0., 0.], [0.22, -0.18, 0.14]])
ANCHORS = np.array([
    [2.0, 0., 0.], [0., 1.8, 0.], [0., 0., 2.2],
    [1.2, 1.4, 0.], [-1.4, 0., 1.3], [0., 1.5, -1.6],
    [-1.0, 1.3, 1.2], [-1.6, -1.2, 0.9],
    [1.4, -1.1, 1.0], [-1.9, 0.4, 0.6], [0.5, 0.7, -1.8],
    [1.1, 1.2, 1.3]])
FIT = 8
BAD_LINK = 10                 # zero-based index, held out
STEP = 2.0e-5
LAG = 0.5                     # positive baseline controllable delay
H0 = np.array([[1.45, .25, -.16], [.25, .95, .18], [-.16, .18, 1.20]])
Q = np.array([1., -.5, .6])
H_MEDIUM = H0 + .35*np.outer(Q, Q)
CASES = ("clear", "biased_bit", "medium")
LABELS = ("A", "B", "joint")
MASK = {
    "A": np.array([[1., 1., 0., 0.], [0., 0., 1., 1.]]),
    "B": np.array([[1., 0., 1., 0.], [0., 1., 0., 1.]]),
    "joint": np.eye(4),
}


def lapse(x):
    return math.exp(float(x @ np.array([.11, -.08, .07])))


def response(t_a, t_b):
    """Independent timing bits, ordered 00,01,10,11."""
    a = 1/(1 + math.exp(-.8*(t_a-4.5)))
    b = 1/(1 + math.exp(-.37*(t_b-2.75)))
    return np.array([(1-a)*(1-b), (1-a)*b, a*(1-b), a*b])


def make_instrument(case):
    """Return only probability tables. Link identity persists under reversal."""
    h = H_MEDIUM if case == "medium" else H0
    assert np.linalg.eigvalsh(h)[0] > 0
    def query(sender, target, link, delay=LAG):
        assert delay >= 0
        dx = target-sender
        # Unit light speed. h is spatial g/N^2 unless a medium distorts travel.
        T = 2*lapse(sender)*math.sqrt(float(dx @ h @ dx))
        bias = 1.08 if (case == "biased_bit" and link == BAD_LINK) else 1.
        return response(T+delay, bias*T+delay)
    return query


def measure_time(query, observer, sender, target, link):
    """Match a return to a co-located, delayed reference by bisection.

    The joint analyst uses the first marginal to set clocks. In the biased
    case the second bit responds incorrectly to travel time at one link.
    """
    K = MASK["A" if observer == "joint" else observer]
    val = (K @ query(sender, target, link))[1]
    def reference(d):
        return (K @ query(sender, sender, link, LAG+d))[1]
    lo, hi = 0., 20.
    assert reference(lo) <= val <= reference(hi)
    for _ in range(60):
        mid = (lo+hi)/2
        if reference(mid) < val:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def relative_lapse(query, observer, sender, link):
    """Gauge N(BASE)=1. A common reciprocal transit length cancels."""
    if np.array_equal(sender, BASE):
        return 1.
    return (measure_time(query, observer, sender, BASE, link) /
            measure_time(query, observer, BASE, sender, link))


def slope(p, X, u):
    """X has three columns of target derivatives, u is a delay derivative."""
    assert p.min() > 0 and abs(p.sum()-1.) < 1.e-12
    C = np.sum(u*u/p)
    assert C > 1.e-6
    B = X.T @ (u/p)
    r = B/C
    residual = X-np.outer(u, r)
    F = X.T @ (X/p[:, None])
    return r, C, np.trace(F), float(np.sum(residual**2/p[:, None]))


def matrix_entries(s):
    a, b, c = s
    return (a*a, b*b, c*c, 2*a*b, 2*a*c, 2*b*c)


def infer(query, x, observer):
    K = MASK[observer]
    n = relative_lapse(query, observer, x, -1)
    rows = []
    design = []
    for i, a in enumerate(ANCHORS):
        ni = relative_lapse(query, observer, a, i)
        forward = measure_time(query, observer, a, x, i)
        reverse = measure_time(query, observer, x, a, i)
        assert abs(forward/reverse - ni/n) < 1.e-12
        p = K @ query(a, x, i)
        u = K @ (query(a, x, i, LAG+STEP)-query(a, x, i, LAG-STEP))/(2*STEP)
        X = np.column_stack([K @ (query(a, x+d, i)-query(a, x-d, i))/(2*STEP)
                             for d in STEP*np.eye(3)])
        r, C, raw, loss = slope(p, X, u)
        s = r/(2*ni)
        design.append(matrix_entries(s))
        rows.append(dict(observer=observer, anchor=i, role="fit" if i<FIT else "check",
                         ax=a[0], ay=a[1], az=a[2], N_anchor=ni, N_target=n,
                         forward=forward, reverse=reverse, delay_info=C,
                         raw_Fisher_trace=raw, residual_trace=loss,
                         sx=s[0], sy=s[1], sz=s[2]))
    # One overdetermined fit per target and observer. Rows 8..11 never enter.
    design = np.array(design)
    coef, _, rank, sv = np.linalg.lstsq(design[:FIT], np.ones(FIT), rcond=None)
    assert rank == 6
    a, b, c, d, e, f = coef
    inv_optical = np.array([[a, d, e], [d, b, f], [e, f, c]])
    assert np.linalg.eigvalsh(inv_optical)[0] > 0
    inferred_g = n*n*np.linalg.inv(inv_optical)
    for row, mismatch in zip(rows, design @ coef-1):
        row.update(condition=sv[0]/sv[-1], eikonal_error=mismatch)
        for k,l in itertools.combinations_with_replacement(range(3),2):
            row[f"g{k+1}{l+1}"] = inferred_g[k,l]
    return n, inferred_g, rows


def run():
    records=[]
    for case in CASES:
        query=make_instrument(case)
        group=[]
        for j,x in enumerate(TARGETS):
            ref=lapse(x)**2*H0
            propagation=lapse(x)**2*(H_MEDIUM if case == "medium" else H0)
            for observer in LABELS:
                n,g,rows=infer(query,x,observer)
                err=np.linalg.norm(g-ref)/np.linalg.norm(ref)
                signal=np.linalg.norm(g-propagation)/np.linalg.norm(propagation)
                assert abs(n-lapse(x)) < 1.e-12 and signal < 1.e-8
                if case=="medium":
                    assert err > .1
                for row in rows:
                    test=abs(row["eikonal_error"])
                    residual=row["residual_trace"]
                    if case=="biased_bit" and row["anchor"]==BAD_LINK:
                        if observer=="B":
                            assert abs(row["eikonal_error"]-(1.08**2-1)) < 1.e-8
                            assert residual < 1.e-16
                        elif observer=="joint":
                            assert test > 1.e-4 and residual > 1.e-6
                        else:
                            assert test < 1.e-8
                    else:
                        assert test < 1.e-8 and residual < 1.e-16
                    group.append(dict(case=case,target=j,x=x[0],y=x[1],z=x[2],
                                      **row,relative_error_g=err,
                                      relative_error_propagation=signal))
        records.extend(group)
        print(case,"max relative spatial error %.4g" % max(q["relative_error_g"] for q in group),
              "max relative propagation error %.4g" % max(q["relative_error_propagation"] for q in group))
        for kind in LABELS:
            subset=[q for q in group if q["observer"]==kind and q["role"]=="check"]
            print(" ",kind,"max |held-out defect| %.4g" % max(abs(q["eikonal_error"]) for q in subset),
                  "max residual trace %.4g" % max(q["residual_trace"] for q in subset))
    a,b=records[0],records[len(ANCHORS)]
    assert abs(a["raw_Fisher_trace"]-b["raw_Fisher_trace"]) > .01
    print("clear N=1, anchor 0: raw Fisher traces A %.8f, B %.8f" %
          (a["raw_Fisher_trace"],b["raw_Fisher_trace"]))
    with Path("radar.csv").open("w",newline="",encoding="utf-8") as out:
        writer=csv.DictWriter(out,fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)
    print("PASS  %d synthetic rows. Clock gains fixed. No sampling noise." % len(records))


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    run()
