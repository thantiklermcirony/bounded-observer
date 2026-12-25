"""IDA, synthetic examples only. All comparisons use exact rational arithmetic."""
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("Run without -O to retain the checks.")

Q = (F(1, 4), F(1, 2), F(3, 4))


def table(q, a, b):
    """Smallest cost vector, or None if rationalization is impossible."""
    n = len(q)
    assert len(a) == len(b) == n and n >= 1
    assert all(0 < x < 1 for x in q) and all(x < y for x, y in zip(q, q[1:]))
    assert all(0 <= x <= 1 for r in (a, b) for x in r)
    loss = [y-x for x, y in zip(a, b)]
    if any(x < y for x, y in zip(loss, loss[1:])):
        return loss, None
    lo = [q[i]*(loss[i]-loss[i+1])+a[i]-a[i+1] for i in range(n-1)]
    hi = [q[i+1]*(loss[i]-loss[i+1])+a[i]-a[i+1] for i in range(n-1)]
    c = [max([0]+[sum(lo[j:i]) for j in range(i)]+
             [-sum(hi[i:j]) for j in range(i+1, n)]) for i in range(n)]
    assert all(lo[i] <= c[i+1]-c[i] <= hi[i] for i in range(n-1))
    assert optimizes(q, a, loss, c)
    return loss, c


def optimizes(q, a, loss, c):
    n = len(q)
    return all(c[i]+a[i]+q[i]*loss[i] <= c[j]+a[j]+q[i]*loss[j]
               for i, j in product(range(n), repeat=2))


def show(tag, timely, late):
    # Illustrative realized counts at each assigned q, with 400 visits per q.
    # The counts are treated as exact probabilities for the algebraic example.
    a, b = [], []
    print(tag)
    for q, x, y, ease in zip(Q, timely, late, (320, 240, 160)):
        nl = int(q*400)
        nt = 400-nl
        a.append(F(x, nt))
        b.append(F(y, nl))
        print(f"  q={q}  on-time errors {x}/{nt}  late errors {y}/{nl}  ease yes {ease}/400")
    loss, c = table(Q, a, b)
    print("  Late-minus-on-time loss:", *loss)
    if c is None:
        rise = max(loss[j]-loss[i] for i in range(3) for j in range(i+1, 3))
        print("  Incompatible. At least one endpoint rate must move by", rise/4, "or more.")
        return loss, None
    total = [c[i]+a[i]+Q[i]*loss[i] for i in range(3)]
    print("  Least nonnegative hidden costs:", *c)
    print("  Least cap on selected plans:", max(c))
    print("  Least cap including an available perfect backup:", max(total))
    print("  Equal hidden costs possible:", optimizes(Q, a, loss, [0]*3))
    return loss, c


loss, c = show("A. Constant on-time accuracy", (0, 0, 0), (80, 100, 60))
assert c == [0, F(3, 40), F(9, 40)]
assert max(x+y*z for x, y, z in zip(c, Q, loss)) == F(3, 8)
# The lower limit on the endpoint path is affine in all six rates.
# Check every corner of the clipped two-percentage-point error box.
eps = F(1, 50)
paths = []
for cells in product(*[(0, eps)]*3, *((x-eps, x+eps) for x in loss)):
    a, b = cells[:3], cells[3:]
    s, fit = table(Q, a, b)
    bound = a[0]+Q[0]*s[0]+(Q[1]-Q[0])*s[1]-a[2]-Q[1]*s[2]
    assert fit is not None and max(fit) >= bound
    paths.append((bound, max(fit)))
assert len(paths) == 64 and min(paths) == (F(19, 100), F(19, 100))
print("  Sharp cap allowing a two-point error in each rate, 64 corners:", min(paths)[0])
loss_b, c_b = show("B. Same slopes, different on-time accuracy", (30, 40, 40), (90, 140, 180))
assert loss_b == loss and c_b == [0, 0, 0]
loss_c, c_c = show("C. Reversal", (30, 20, 10), (80, 60, 150))
assert c_c is None and loss_c[2]-loss_c[1] == F(1, 5)
# At the boundary of the error box the last two slopes can coincide.
a = [F(1, 10), F(1, 20), F(3, 20)]
b = [F(4, 5), F(7, 20), F(9, 20)]
assert table(Q, a, b)[1] is not None

# Same one-visit data from a graded and an all-or-none policy.
# K=10 independent equiprobable labels, perfect external note when on time.
def missed(d):
    return F(10-d, 10)


def price(d):
    return 0 if d <= 2 else F(3, 40) if d <= 5 else F(9, 40) if d <= 8 else F(3, 8)


print("D. Identical one-visit predictions, different two-visit predictions")
types = [(1, F(0)), (3, Q[0]), (3, Q[1]), (2, Q[2])]
for i, (q, d) in enumerate(zip(Q, (2, 5, 8))):
    assert price(d) == c[i]
    assert price(d)+q*missed(d) == min(price(h)+q*missed(h) for h in range(1, 11))
    policy = [(F(n, 9), 10 if q > threshold else 1, threshold*missed(1))
              for n, threshold in types]
    assert all((fee if h == 10 else q*missed(1)) == min(fee, q*missed(1))
               for prob, h, fee in policy)
    assert sum(prob*fee for prob, h, fee in policy if h == 10) == c[i]
    assert sum(prob*missed(h) for prob, h, fee in policy) == missed(d) == loss[i]
    two = sum(prob*missed(h)**2 for prob, h, fee in policy)
    assert two == missed(1)*loss[i]
    print(f"  q={q}  one late error {loss[i]}  both late errors graded {loss[i]**2}  mixture {two}")
assert sum(F(n, 9)*threshold*missed(1) for n, threshold in types) == F(3, 8)

# Exhaust all six endpoint rates on a three-point grid. At this resolution,
# multiplying costs by 8 gives integral adjacent bounds. Any least cost vector
# has a zero entry. Each entry is at most 8 since all endpoint losses are <=1
# and any selected plan must beat the plan with a zero hidden cost.
tested = 0
for cells in product((0, 1, 2), repeat=6):
    a, b = [F(x, 2) for x in cells[:3]], [F(x, 2) for x in cells[3:]]
    slopes, result = table(Q, a, b)
    base = [[int(8*(aj+q*sj)) for aj, sj in zip(a, slopes)] for q in Q]
    valid = []
    for cost in product(range(9), repeat=3):
        if min(cost) == 0 and all(base[i][i]+cost[i] <= base[i][j]+cost[j]
                                  for i in range(3) for j in range(3)):
            valid.append(cost)
    if result is None:
        assert not valid
    else:
        assert tuple(8*x for x in result) in valid
        assert [8*x for x in result] == [min(x) for x in zip(*valid)]
    tested += 1
print("Independent cost-grid checks:", tested)
print("All assertions passed. No human data or statistical inference.")
