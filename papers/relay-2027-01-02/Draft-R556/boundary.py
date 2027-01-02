"""R556. Exact orbit walks, contact spectra and inversion. Standard library only."""
from collections import defaultdict
from fractions import Fraction as Q
from random import Random


def folded(L, N, a, m, U, cap=None, price=0):
    """Directed orbit counts. Diagonal powers equal the normalized ones."""
    v, seq = {(1,L-1): 1}, [1]
    for _ in range(N):
        w = defaultdict(int)
        for (x,y), z in v.items():
            if not z:
                continue
            w[x,y] += z*(U(x)+price*(x+y))
            for gap, other in ((x,y),(y,x)):
                if gap > 1:
                    w[tuple(sorted((gap-1,other+1)))] += a*z
                if gap == 1 and (cap is None or x+y < cap):
                    w[tuple(sorted((2,other)))] += m*z
                if gap == 2:
                    w[tuple(sorted((1,other)))] += m*z
        v = w
        seq.append(v.get((1,L-1),0))
    return seq


def ordered(L, N, a, m, U, ring=True):
    """Independent recurrence on ordered sites or on the translation invariant end."""
    start = (1,L-1)
    v = {start: 1}
    direct, exchange = [1], [0]
    for _ in range(N):
        w = defaultdict(int)
        for (x,y), z in v.items():
            if not z:
                continue
            w[x,y] += z*U(min(x,y) if ring else x)
            if y > 1 or not ring:
                w[x+1,y-1] += a*z
            if x > 1:
                w[x-1,y+1] += a*z
            if x in (1,2):
                w[3-x,y] += m*z
            if ring and y in (1,2):
                w[x,3-y] += m*z
        v = w
        direct.append(v.get(start,0))
        exchange.append(v.get(start[::-1],0))
    return direct, exchange


def endpoint(N, a, m, U, sign):
    """Jacobi return at zero or pi. The first link may vanish."""
    v, seq = {1: 1}, [1]
    for _ in range(N):
        w = defaultdict(int)
        for x,z in v.items():
            w[x] += U(x)*z
            w[x+1] += (a+sign*m if x == 1 else a)*z
            if x > 1:
                w[x-1] += (a+sign*m if x == 2 else a)*z
        v = w
        seq.append(v[1])
    return seq


def reciprocal(seq):
    assert seq[0] == 1
    u = [1]
    for j in range(1,len(seq)):
        u.append(-sum(seq[i]*u[j-i] for i in range(1,j+1)))
    return u


def baseline(plus, minus):
    """Recover the return from just the two lists via Laurent polynomials."""
    A, B = reciprocal(plus), reciprocal(minus)
    assert len(A) == len(B)
    moments = [{0: 1}]
    for j in range(1,len(A)):
        w = defaultdict(int)
        for i in range(1,j+1):
            c, e = Q(A[i]+B[i],2), Q(A[i]-B[i],4)
            for k,z in moments[j-i].items():
                w[k] -= c*z
                w[k-1] -= e*z
                w[k+1] -= e*z
        moments.append(w)
    return [v[0] for v in moments]


def infer_U(history, a, m):
    """Recover the visible diagonal from the larger ring through first split."""
    u = {1: history[1]}
    for d in range(2,len(history)//2+1):
        n = 2*d-1
        old = ordered(3,n,a,m,lambda x: u.get(x,0),False)[0][n]
        u[d] = Q(history[n]-old,(a*a+m*m)*a**(2*d-4))
    return u


def test():
    rng = Random(556)
    N = 15
    fields = [lambda d: 0, lambda d: 3*d, lambda d: -Q(14,1+d),
              lambda d: d*d-3*d+5]
    for _ in range(3):
        row = [rng.randint(-8,7) for d in range(N+2)]
        fields.append(lambda d, row=row: row[d])
    total = depth = recovered = spectra = 0
    for U in fields:
        for a,m in [(1,0),(1,1),(2,1),(3,2),(Q(3,2),Q(1,3))]:
            B = baseline(endpoint(N,a,m,U,1),endpoint(N,a,m,U,-1))
            assert B == ordered(5,N,a,m,U,False)[0]
            spectra += 1
            for L in range(3,16):
                k = L-2
                small, large = folded(L,N,a,m,U), folded(L+3,N,a,m,U)
                direct, swapped = ordered(L,N,a,m,U)
                assert small == [x+y for x,y in zip(direct,swapped)]
                assert direct[:k+1] == B[:k+1] == large[:k+1]
                assert swapped[:k+1] == [0]*k + [a**k]
                assert next(j for j in range(N+1) if small[j]!=large[j]) == k
                assert small[k]-large[k] == a**k
                assert small == folded(L,N,a,m,U,L+N//2)
                assert large == folded(L+3,N,a,m,U,L+3+N//2)
                if k >= 2:
                    assert large[2]-large[1]**2-a**2 == m**2
                    u = infer_U(large[:k+1],a,m)
                    assert all(v==U(i) for i,v in u.items())
                    recovered += 1
                    depth += len(u)
                total += 1
    print(spectra,"pairs of endpoint spectra reconstructed the cylinder through order",N)
    print(total,"first differences, ordered and folded traces, and",2*total,"cap checks passed")
    print(recovered,"inverse tests of the making magnitude and",depth,"diagonal entries passed")
    U = lambda d: 3*d
    print("Example a=2 m=1 U(d)=3d")
    print("n  L7  L10  difference")
    for j,(x,y) in enumerate(zip(folded(7,6,2,1,U),folded(10,6,2,1,U))):
        print(j,x,y,x-y)
    for L in range(4,16):
        assert folded(L,2,2,3,U)[2]-folded(L,2,2,3,U,L)[2] == 9
        assert folded(L,1,2,3,U,price=1)[1]-folded(L+3,1,2,3,U,price=1)[1] == -3
        assert folded(L,N,0,3,U) == folded(L+3,N,0,3,U)
    print("12 each of early cap, nonzero size price and zero-hop controls passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    test()
