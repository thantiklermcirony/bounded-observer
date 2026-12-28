"""Finite.md. Exact triangle probabilities, rank margins and decision rule.

Standard library only. No sampling. Floating point is used for display.
"""
from fractions import Fraction as F
from itertools import product
from math import exp, log

if not __debug__:
    raise RuntimeError("Assertions required.")

MENU = ("", "22221", "-1-11", "---0-", "--00-", "02-2-", "-20-2")
N = len(MENU)
D = 5
DEN = 109
SIGMA = F(488,1000)
CUTOFF = F(7,10)
KEEP = 92
TRIALS = 49*144


def tick(v, active, adjoint=False):
    """Apply 109 U, 109 U* or 109 I to Gaussian-integer amplitudes."""
    if not active:
        return [(DEN*x,DEN*y) for x,y in v]
    a = sum(x for x,y in v)
    b = sum(y for x,y in v)
    imag = 20 if adjoint else -20
    return [(DEN*x-6*a-imag*b,DEN*y-6*b+imag*a) for x,y in v]


def sign(v, label):
    return [(-x,-y) if str(i)==label else (x,y)
            for i,(x,y) in enumerate(v)]


def half(v, word, flags, suffix=False, undo=False):
    """Two synchronous slots per flag. Suffix reverses instruction order
    but keeps positive waits. Undo inverts the controlled unitary instead.
    """
    assert len(flags) == D and len(word) in (0,D)
    labels = (word[::-1] if suffix else word) or "-"*D
    ops = []
    for label,flag in zip(labels,flags):
        switch = ("sign",label)
        waits = [("tick",bool(word)),("tick",bool(word) and flag)]
        ops.extend([switch]+waits if suffix else waits+[switch])
    for kind,value in (reversed(ops) if undo else ops):
        v = sign(v,value) if kind=="sign" else tick(v,value,undo)
    return v


def branches():
    choices = list(product((0,1),repeat=D))
    weights = [3**(D-sum(t)) for t in choices]
    assert sum(weights) == 4**D
    basis = [[(int(i==j),0) for i in range(3)] for j in range(3)]
    prefix = []
    for word in MENU:
        packets = []
        for t in choices:
            for suffix in (False,True):
                for v in basis:
                    y = half(v,word,t,suffix)
                    assert sum(a*a+b*b for a,b in y) == DEN**(4*D)
                    z = half(y,word,t,suffix,True)
                    assert z == [(a*DEN**(4*D),b*DEN**(4*D)) for a,b in v]
            packets.append(half(basis[0],word,t))
        prefix.append(packets)
    # Actual suffix circuit, not its complex inverse. Every timing path
    # contributes without selection. All trials use the same denominator.
    denominator = 4**(2*D)*DEN**(8*D)
    table = []
    for suffix in MENU:
        row = []
        for packets in prefix:
            total = 0
            for p,v in zip(weights,packets):
                for q,t in zip(weights,choices):
                    a,b = half(v,suffix,t,True)[0]
                    total += p*q*(a*a+b*b)
            row.append(F(total,denominator))
        table.append(row)
    # Independent contraction by transposition: all real signs and U
    # are symmetric. Average the pure states for each prefix separately.
    def entry(packets,i,j):
        a = b = 0
        for w,v in zip(weights,packets):
            x,y = v[i]
            r,s = v[j]
            a += w*(x*r+y*s)
            b += w*(y*r-x*s)
        return a,b
    rows = [[entry(v,i,j) for i,j in product(range(3),repeat=2)]
            for v in prefix]
    for i,j in product(range(N),repeat=2):
        num = sum(a*c-b*d for (a,b),(c,d) in zip(rows[i],rows[j]))
        assert 0 <= table[i][j] == F(num,denominator) <= 1
    return table


def mv(A,x):
    return [sum(t*v for t,v in zip(row,x)) for row in A]


def inverse(M):
    a = [row+[F(i==j) for j in range(N)] for i,row in enumerate(M)]
    for i in range(N):
        j = next(j for j in range(i,N) if a[j][i])
        a[i],a[j] = a[j],a[i]
        a[i] = [x/a[i][i] for x in a[i]]
        for j in range(N):
            if i != j:
                a[j] = [x-a[j][i]*y for x,y in zip(a[j],a[i])]
    return [row[N:] for row in a]


def positive_definite(M,s):
    """Sylvester test via exact Schur complements of M^T M - s^2 I."""
    A = [[sum(row[i]*row[j] for row in M)-s*s*(i==j)
          for j in range(N)] for i in range(N)]
    while A:
        if A[0][0] <= 0:
            return False
        A = [[x-row[0]*y/A[0][0] for x,y in zip(row[1:],A[0][1:])]
             for row in A[1:]]
    return True


def rank_checks(M,B):
    signs = list(product((-1,1),repeat=N))
    length = lambda v: sum(abs(x) for x in v)
    u = max(signs,key=lambda u:length(mv(B,u)))
    x = mv(B,u)
    assert mv(M,x) == list(u)
    rho = 1/length(x)
    assert F(8707959,10**8) < rho < F(8707960,10**8)
    # |z-1|^2=36/109. Changing q by at most .03 preserves rank.
    assert (D*F(3,100))**2*F(36,109) < rho**2
    assert positive_definite(M,SIGMA)
    assert positive_definite(M,F(488306,10**6))
    assert not positive_definite(M,F(488307,10**6))
    hs = 4*SIGMA**2*sum(x*x for row in B for x in row)
    assert hs < 19
    print(f"Entrywise distance to singularity {float(rho):.9f}")
    print("Smallest singular value in (0.488306, 0.488307].")
    print(f"Squared sum of map singular values {float(hs):.7f} < 19.")


def score_squared(M,B,estimated):
    diff = [[a-b for a,b in zip(row,target)] for row,target in zip(estimated,M)]
    EB = [mv(list(zip(*B)),row) for row in diff]
    return sum(((EB[i][j]+EB[j][i])/2)**2 for i,j in product(range(N),repeat=2))


def passes(M,B,records):
    """Records in acquisition order, (prefix index, suffix index, yes bit).
    Use the first KEEP per cell, never inspect a response to choose inclusion.
    """
    count = [[0]*N for _ in range(N)]
    yes = [[0]*N for _ in range(N)]
    total = 0
    for j,i,y in records:
        if not (0 <= j < N and 0 <= i < N and y in (0,1)):
            raise ValueError("Invalid trial")
        total += 1
        if count[i][j] < KEEP:
            count[i][j] += 1
            yes[i][j] += y
    if total != TRIALS:
        raise ValueError("Wrong number of trials")
    if min(map(min,count)) < KEEP:
        return False
    estimate = [[F(y,KEEP) for y in row] for row in yes]
    return score_squared(M,B,estimate) <= CUTOFF**2


def exp_lower(x):
    assert x > 0
    total = term = F(1)
    for k in range(1,90):
        term *= x/k
        total += term
    return total


def risk():
    # Certify upper bounds by rational lower bounds on the denominators.
    mu = F(TRIALS,N*N)
    c = (mu-KEEP)**2/(2*mu)
    a = 4*KEEP*SIGMA**2*CUTOFF**2
    f = 2*KEEP*SIGMA**2*(1-CUTOFF)**2
    assert a > 19
    assert 49/exp_lower(c) < F(41,10000)
    assert (a/19)**19/exp_lower(a-19) < F(147,10000)**2
    assert 1/exp_lower(f) < F(194,10000)
    shortage = 49*exp(-float(c))
    miss = exp((19-float(a)+19*log(float(a/19)))/2)
    print(f"Under target: shortage <= {shortage:.7f}, conditional miss <= {miss:.7f}.")
    print(f"Under any fixed singular table: false pass <= {exp(-float(f)):.7f}.")
    print(f"{TRIALS} trials. Keep first {KEEP} per cell. At most {20*TRIALS} active ticks.")


if __name__ == "__main__":
    M = branches()
    B = inverse(M)
    print("Checked 1344 half-circuit inversions and 50176 complete timing branches.")
    print("Suffix rows and prefix columns, in menu order. Rounded for display.")
    for row in M:
        print(" ".join(f"{float(x):.7f}" for x in row))
    rank_checks(M,B)
    risk()
    # Deterministic software fixtures, not measurements or random samples.
    def fixture(mode):
        for j,i in product(range(N),repeat=2):
            for k in range(144):
                yield (j,0 if mode=="short" else i,
                       int(mode=="target" and k < round(KEEP*M[i][j])))
    assert passes(M,B,fixture("target"))
    assert not passes(M,B,fixture("zero"))
    assert not passes(M,B,fixture("short"))
