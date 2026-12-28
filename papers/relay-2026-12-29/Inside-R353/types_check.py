"""Exact replay for Types.md. Python 3.9+, standard library, no sampling."""
from fractions import Fraction
from itertools import product
from math import comb

if not __debug__:
    raise RuntimeError("Run without -O so that all checks execute.")


def mul(A, B):
    cols = list(zip(*B))
    return [[sum(u*v for u, v in zip(row, col)) for col in cols] for row in A]


def diag(entries):
    return [[x if i == j else 0 for j in range(len(entries))]
            for i, x in enumerate(entries)]


def restrict(A, side):
    return [row if i % 2 == side else [0]*len(row) for i, row in enumerate(A)]


# The actual tick is V/5. Its square is neither I nor -I.
V = [[3, 4, 0, 0, 0, 0],
     [4,-3, 0, 0, 0, 0],
     [0, 0, 0, 0,-4,-3],
     [0, 0, 0, 0,-3, 4],
     [0, 0, 4, 3, 0, 0],
     [0, 0, 3,-4, 0, 0]]
I = diag([1]*6)
X = [9, 9, 16, 16, 16, 16]  # eigenvalues of 25 C


def path(side, word):
    K = restrict(I, side)
    for same in word:
        side ^= 1-same
        K = restrict(mul(V, K), side)
    return K  # scaled by 5**len(word)


def verify_paths(N):
    assert mul(list(zip(*V)), V) == diag([25]*6)
    assert mul(V, V) == diag([25,25,-25,-25,-25,-25])
    P = restrict(I, 0)
    Q25 = mul(list(zip(*V)), mul(P, V))
    A25 = [[Q25[i][j]+25*(P[i][j]-I[i][j]) for j in range(6)]
           for i in range(6)]
    assert mul(A25, A25) == diag([25*x for x in X])
    assert mul(V, diag(X)) == mul(diag(X), V)
    count = 0
    for side in [0, 1]:
        by_type = {}
        for word in product([0, 1], repeat=N):
            K = path(side, word)
            j = sum(word)
            expected = diag([x**j * (25-x)**(N-j) for x in X])
            assert mul(list(zip(*K)), K) == restrict(expected, side)
            inv = sum(sum(word[:i]) for i, bit in enumerate(word) if bit == 0)
            signed = [[(-1)**inv * x for x in row] for row in K]
            assert by_type.setdefault(j, signed) == signed
            count += 1
    return count


def groups8():
    words = list(product([0, 1], repeat=8))
    failed = {z for z in words if all(z[i] == z[i+1] for i in range(0,8,2))}
    addresses = {}
    residues = []
    for j in range(9):
        group = [z for z in words if sum(z) == j and z not in failed]
        assert len(group) == 8*(comb(8,j)//8)
        residues.append(comb(8,j)-len(group))
        for word in group:
            addresses[word] = len(addresses)
    assert len(addresses) == 240
    for word in sorted(failed):
        addresses[word] = len(addresses)
    assert sorted(addresses.values()) == list(range(256))
    for tag in range(30):
        block = [z for z in words if addresses[z]//8 == tag]
        assert {addresses[z]%8 for z in block} == set(range(8))
        assert len(set(map(sum,block))) == 1
    return residues


def fail(N, m, x):
    return sum((comb(N,j) % m)*x**j*(1-x)**(N-j) for j in range(N+1))


def shortfall(B, needed, p):
    a, d = p.numerator, p.denominator
    term = a**B  # numerator for no failures
    total = term
    for i in range(B-needed):
        term, rem = divmod(term*(B-i)*(d-a), (i+1)*a)
        assert rem == 0
        total += term
    return 1-Fraction(total, d**B)


def endpoint(N, k):
    # Exact numerator of F(1/4) over 4**N, via Horner and binomial recurrence.
    mask = (1 << k)-1
    value, c = 0, 1
    for j in range(N+1):
        value = 3*value+(c & mask)
        c = c*(N-j)//(j+1)
    return value


def interval_small(N, k):
    # Homogeneous Bernstein coefficients for x=(1+t)/4, 0 <= t <= 1.
    coeff = [0]*(N+1)
    for j in range(N+1):
        r = comb(N,j) % (1 << k)
        for u in range(j+1):
            for v in range(N-j+1):
                coeff[u+v] += (r * comb(j,u) * comb(N-j,v) *
                               2**(u+v) * 3**(N-j-v))
    assert coeff[0] == endpoint(N,k)
    assert all(c <= comb(N,i)*coeff[0] for i,c in enumerate(coeff))
    return coeff[0]


def certify_limits():
    print("One block, all spectra supported in [1/4,3/4].")
    for k,N in [(23,61), (7200,9141)]:
        previous = endpoint(N-1,k)
        point = endpoint(N,k)
        if k == 23:
            upper = interval_small(N,k)
        else:
            j0 = N//4
            slack = (N-j0)*((1 << k)-1)*3**(N-j0)
            assert slack * (10**50) < 4**N
            upper = point + slack
        assert 1000*previous > 4**(N-1)
        assert 1000*upper <= 4**N
        print(f"{k} bits, {N-1} ticks | failure at 1/4: {previous/4**(N-1):.12g}")
        print(f"{k} bits, {N} ticks | uniform upper bound (rounded): {upper/4**N:.12g}")


def main():
    print("Exact six-dimensional tick, checked effects and signed operators:",
          verify_paths(8), "histories including both initial sides.")
    print("N=8 m=8, unused counts by type:", groups8())
    print("30 complete groups of 8, 16 failures, reversible 256-address permutation.")
    # Equality at nine distinct points verifies this degree-eight identity.
    for i in range(9):
        x = Fraction(i,8)
        assert fail(8,8,x) == (x*x+(1-x)**2)**4
    print("x | optimal failure | optimal success | three or more unlike pairs")
    for x in map(Fraction, ["0","1/10","1/4","1/3","1/2"]):
        f = fail(8,8,x)
        u = 2*x*(1-x)
        print(f"{x} | {f} | {float(1-f):.9f} | {float(4*u**3-3*u**4):.9f}")
    assert all(fail(8,8,x) == fail(8,8,1-x) for x in (Fraction(i,100) for i in range(101)))
    p = 1-fail(8,8,Fraction(1,4))
    assert p == Fraction(3471,4096)
    print("Support in [1/4,3/4], worst single-batch success:", p)
    low, high = 2400, 3000
    target = Fraction(1,1000)
    while high-low > 1:
        mid = (low+high)//2
        if shortfall(mid,2400,p) <= target:
            high = mid
        else:
            low = mid
    assert shortfall(low,2400,p) > target >= shortfall(high,2400,p)
    for B in [low,high,3000]:
        print(f"{B} batches, {8*B} transitions | worst chance of fewer than 2400 labels: "
              f"{float(shortfall(B,2400,p)):.12g}")
    certify_limits()
    # A three-cycle with P projecting onto site zero violates the square condition.
    sites = [0,1,2]
    sides = [s == 0 for s in sites]
    assert [int(x == y) for x, y in zip(sides,sides[1:])] == [0,1]
    print("Three-cycle control: from site 0 the two agreements are 01 with certainty.")


if __name__ == "__main__":
    main()
