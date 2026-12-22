"""Exact integer renewal budget, tied to the ideal design in calibrate.py.
Python 3 standard library only. One round asks B then A, stopping at A=yes.
No simulation, post hoc trial replacement or conditioning the decision on speed.
"""
from fractions import Fraction as F
from math import log2

N, L = 442, 1120
low, high = 36, 63


def weights(m, p):
    # Integer Bin(m,p) masses with common denominator b**m.
    a, b = p.numerator, p.denominator
    row = [(b-a)**m]
    for j in range(m):
        val, rem = divmod(row[-1]*(m-j)*a, (j+1)*(b-a))
        assert rem == 0
        row.append(val)
    assert sum(row) == b**m
    return row


def overtime(r, cap):
    # Presample two independent streams. First failures F need F successes
    # in the retry stream. Conditional on F=f the added time is a sum of f
    # geometric(r) waits. It exceeds cap-N iff Bin(cap-N,r) < f.
    first = weights(N, r)
    retries = weights(cap-N, r)
    below = total = 0
    for f, mass in enumerate(first):
        total += mass*below
        if f < len(retries):
            below += retries[f]
    return F(total, r.denominator**cap)


def h2(p):
    return -float(p)*log2(p)-float(1-p)*log2(1-p)


print(f"Fixed plan N={N}, L={L} B-then-A rounds, at most {2*L} measurements.")
print(f"At full restoration: n=2 if yes >= {high}, n=4 if yes <= {low}, else n=3.")
print("Overtime counts as failure. The bound adds dependent error events.")
for n in (2, 3, 4):
    p = F(1, n*n)
    r = 2*p*(1-p)
    yes = 1+(1-p)/r
    no = 1+p/r
    assert p*yes+(1-p)*no == 2
    row = weights(N, p)
    good = {2: row[high:], 3: row[low+1:high], 4: row[:low+1]}[n]
    count_error = 1-F(sum(good), sum(row))
    late = overtime(r, L)
    assert count_error+late < F(1, 20)

    # If completed batches alone are kept, Y_1 is biased. Let D be the
    # number of first failures in the other N-1 trials, R retry successes.
    # At D=R the first trial only fits if its initial A restoration succeeds.
    # That success has probability p given Y_1=yes, versus 1-r marginally.
    rest = weights(N-1, r)
    retries = weights(L-N, r)
    tie = F(sum(u*v for u, v in zip(rest, retries)), r.denominator**(L-1))
    above, slack = sum(retries), 0
    for u, v in zip(rest, retries):
        above -= v
        slack += u*above
    slack = F(slack, r.denominator**(L-1))
    assert slack+(1-r)*tie == 1-late
    retained_p = p*(slack+p*tie)/(1-late)
    assert retained_p < p
    print(f"n={n} p={p} r={r}  rounds given first B yes/no={yes}, {no}")
    print(f"  wrong={float(count_error):.12f} overtime={float(late):.12f}"
          f" bound={float(count_error+late):.12f}")
    print(f"  p first yes among completed batches only={float(retained_p):.12f}"
          f" shift={float(retained_p-p):+.12f}")
    # Every binary measurement reached has conditional entropy h2(p).
    # Mean 2 rounds of 2 questions. Uncapped, ideal, both records retained.
    print(f"  entropy bits/trial: first={h2(p):.8f} full={4*h2(p):.8f}")
print("PASS: exact count and renewal tails, unconditional bound < 1/20, censoring bias.")

# Without restarting, adjacent agreement bits are iid(p). After N even
# questions, being outside the original subspace means odd hit count.
# Budget m extra rounds, count any failure to restore as an error.
print('Uninterrupted agreement test, same thresholds, N=442.')
def exact_budget(n,m):
    p=F(1,n*n)
    r=2*p*(1-p)
    row=weights(N,p)
    target={2:range(high,N+1),3:range(low+1,high),4:range(0,low+1)}[n]
    good=sum(row[i] for i in target)
    oddgood=sum(row[i] for i in target if i%2)
    prob=1-F(good,p.denominator**N)
    timeout=F(oddgood,p.denominator**N)*(1-r)**m
    return prob,timeout,prob+timeout
for m in range(100):
    if max(exact_budget(n,m)[2] for n in (2,3,4))<F(1,20):break
print('first sufficient extra rounds for fixed thresholds',m,'questions',N+2*m)
for n in (2,3,4):
    err,extra,total=exact_budget(n,m)
    assert total<F(1,20)
    print('n=%d error %.12f + %.12f = %.12f   one fewer round %.12f'%
          (n,float(err),float(extra),float(total),float(exact_budget(n,m-1)[2])))
assert max(exact_budget(n,m-1)[2] for n in (2,3,4))>=F(1,20)
