"""Reanalyse Maxwell's Cambridge matches using only Python 3's standard library.

Source: J. C. Maxwell (1855), Experiments on Colour, as Perceived by the Eye,
with Remarks on Colour-Blindness, pp. 285-287 and p. 293, Note II.
https://wucj.lab.westlake.edu.cn/Others/Maxwell_1855_OCRtext.pdf
Related project: https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/patterns/leaps.py

Historical, exploratory holdouts. The measured fractions were known before
this analysis. Calibration and evaluation are disjoint. No individual
trials, sampling uncertainty or independent replication are available here.
"""
from fractions import Fraction as F
from itertools import permutations
from statistics import mean, median

# Signed coefficients of R G B Y W in thousandths of a disc. Any unfilled
# part of a side is black. Use black as reference, without making it zero light.
labels = "RGBYW"
ordinary = ((449, 299, 252, 0, -224), (696, 304, -181, -327, 0))  # Note II (1,2)
N = (1000, -190, -50, 0, 0)  # (4), linked to N by text on p.286
# X alone. Do not mix with the observations labelled N & X together.
# (7) has two separate observations [.84 R, .31 G] and [.90 R, .27 G].
# Average the pair for one weight per match. Y = 1-R here.
# For each triple A B C, report the two free fractions in a A + (1-a) B = c C.
# For (8) alone the form is a A + b B = C.
X = (
    ("5", "RBW", (93, 10)),
    ("6", "GBW", (58, 32)),
    ("7", "RYG", (87, 29)),
    ("8", "BYR", (11, 13)),
    ("9", "YBG", (70, 83)),
    ("W", "YBW", (44, 33)),
)
X_by = ((-100, 0, 11, 13, 0), (0, -83, 30, 70, 0), (0, 0, 56, 44, -33))


def predict(calibration, task):
    """Eliminate the two unused colours, then normalize by the full disc."""
    name, abc, _ = task
    j, k = [i for i, x in enumerate(labels) if x not in abc]
    r = calibration
    weights = [r[u][j]*r[v][k] - r[u][k]*r[v][j]
               for u,v in [(1,2), (2,0), (0,1)]]
    a,b,c = [sum(w*row[labels.index(x)] for w,row in zip(weights, r))
             for x in abc]
    if name == "8":
        return F(-a,c), F(-b,c)
    return F(a,a+b), F(-c,a+b)


def scores(calibration, tasks, show=False):
    errors = []
    feasible = True
    for task in tasks:
        est = predict(calibration, task)
        truth = [F(y,100) for y in task[2]]
        feasible &= all(0 <= v <= 1 for v in est)
        if task[0] == "8":
            feasible &= sum(est) <= 1
        errors.extend(100*abs(y-v) for y,v in zip(truth,est))
        if show:
            print(f"{task[0]:>2} {task[1]}  predicted {float(est[0]):.5f} "
                  f"{float(est[1]):.5f}  observed {float(truth[0]):.2f} "
                  f"{float(truth[1]):.2f}")
    return mean(errors), median(errors), max(errors), feasible


def white_gap(e):
    # Eqs (9), (W) give coordinates of green and white in the independent
    # blue-yellow basis. Add their two coordinates. For eq (6), the minimum
    # possible predicted white uses less G and more B since 1/.83 > 1.
    g, w = F(83,100)+e, F(33,100)-e
    a, c = F(58,100)-e, F(32,100)+e
    return w * (a/g + 1-a) - c


def substitution(e):
    # Mix both sides of X's (6) half-and-half with black. On the left there
    # is enough black to substitute (9) for green, on the right enough to
    # substitute W for white. No extrapolation or distance is needed.
    # This requires transitive matches that survive mixing with another disc.
    # The two entries are componentwise bounds, not necessarily attained
    # together. For example, raising green lowers the blue on the left.
    a, g = F(58,100), F(83,100)
    w_ratio = (F(32,100)+e) / (F(33,100)-e)
    left = (((a+e)*(F(30,100)-e)/(g+e) + 1-a-e)/2,
            (a-e)*(F(70,100)-e)/(g+e)/2)
    right = (w_ratio*(F(56,100)+e)/2, w_ratio*(F(44,100)+e)/2)
    return left,right


def main():
    print("Direct substitution of matches (6), (9), W. Remainders are black.")
    for s,row in zip(("L","R"),substitution(0)):
        print(f"{s}   blue {float(row[0]):.6f}   yellow {float(row[1]):.6f}")
    low,high = substitution(F(1,200))
    assert all(a>b for a,b in zip(low,high))
    print("Guaranteed excess of blue and yellow, allowing half-division "
          "rounding, in percentage points:",
          *(round(float(100*(a-b)),5) for a,b in zip(low,high)))
    print("A. Within X, use (8), (9) and W to predict (5)-(7)")
    scores(X_by, X[:3], True)
    print("White fraction required when the observed green share is fixed:",
          float(white_gap(0) + F(32,100)))
    print("Minimum unresolved gap at half a division of rounding:",
          float(white_gap(F(1,200))))
    lo,hi = F(0), F(1,10)
    for _ in range(60):
        m = (lo+hi)/2
        if white_gap(m) > 0:
            lo = m
        else:
            hi = m
    print("Necessary maximum change to at least one fraction >=", float(lo))
    assert white_gap(F(2,100)) > 0

    print("\nB. Transfer from ordinary observers and N to X")
    actual = scores((*ordinary, N), X, True)
    print("Mean / median / largest error in percentage points:",
          *(round(float(q),5) for q in actual[:3]))
    # Change the correspondence of the 5 ordinary-observer colours to N and X
    # while retaining the entire calibration table. This is a label control,
    # not a null model for a comparison with conventional vision science.
    rivals=[]
    for p in permutations(range(5)):
        rows = [tuple(r[j] for j in p) for r in ordinary]
        result = scores((*rows,N), X)
        rivals.append((*result, ''.join(labels[j] for j in p)))
    feasible = sorted(row for row in rivals if row[3])
    for group in (sorted(rivals), feasible):
        print(f"Of {len(group)} assignments, best two by mean absolute error",
              [(v[-1], round(float(v[0]),5)) for v in group[:2]])
    assert actual[-1] and len(rivals)==120


if __name__ == "__main__":
    main()
