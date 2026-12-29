"""R374. Integer Taylor certificate for the static 16-position relay.

Python standard library only. No files, external parameters or random draws.
All assertions and interval endpoints use integers or exact rationals.
"""
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial

N, ORDER, GRID = 15, 120, 400
M, R = (N+1)//4, 3*(N+1)//4
DEN = (3*GRID)**ORDER * factorial(ORDER)
TAIL = F(11*23,10)**(ORDER+1) / factorial(ORDER+1)
# Operator norms of the two last-edge commutators are at most 5.
PAD = F(5,2*GRID) + TAIL*(2+TAIL)
assert 4*R*(N+1-R) <= 9*25
assert TAIL < F(1,10**20)
assert PAD < F(6251,10**6)
assert (N,M,R) == (15,4,12)


def check_matter():
    gamma = ('ZI','YZ','YX','XI')
    for p,q in combinations(gamma,2):
        assert sum('I' not in (a,b) and a != b for a,b in zip(p,q))%2 == 1

    def fields(s):
        return (int(1 in s)-int(2 in s), int(3 in s)-int(4 in s))

    assert [fields(s) for s in ((1,),(2,),(3,5),(4,5),())] == [
        (1,0),(-1,0),(0,1),(0,-1),(0,0)]
    # Each count 1 or 2 uses an anticommuting pair in either model.
    for k in (1,2):
        assert max(sum(x*x for x in fields(s))
                   for s in combinations(range(1,6),k)) == k
    print('Pauli quartet ZI YZ YX XI and occupied configurations checked.')
    print('Ideal signed score at equal pi/4 waits: orthogonal 0, folded -1.')


def powers():
    # At position j divide out sqrt(binomial(N,j)). Six integer channels
    # hold the coefficients of I,Z,X,ZX for orthogonal (++), then the
    # folded scalar amplitudes for (++) and (+-) on the Z=+1 eigenspace.
    v = [[0]*6 for j in range(N+1)]
    v[0] = [1,0,0,0,1,1]
    out = []
    scale = DEN
    for p in range(ORDER+1):
        # Multiply by 3*Hamiltonian in scaled coordinates. Horner will
        # restore (-i t/3)^p / p! on the grid t=h/GRID.
        out.append([[x*scale*(1 if p%4 < 2 else -1) for x in row]
                    for row in v[R:]])
        if p == ORDER:
            break
        scale,rem = divmod(scale,3*GRID*(p+1))
        assert not rem
        w = []
        for j,(a,b,c,d,f,g) in enumerate(v):
            if j < M:
                diag = [b,a,d,c,f,g]           # left Z, folded +1
            elif j < R:
                diag = [c,-d,a,-b,-f,g]        # left X, folded -1 or +1
            else:
                diag = [0]*6
            w.append([3*x + 2*j*v[j-1][k] + 2*(N-j)*v[(j+1)%(N+1)][k]
                      for k,x in enumerate(diag)])
        v = w
    assert scale == 1
    return out


def evaluate(coeff,h):
    orth = folded = signed = 0
    for j in range(R,N+1):
        rr = [0]*6
        ii = [0]*6
        h2 = h*h
        for p in range(ORDER,-1,-1):
            arr = rr if p%2 == 0 else ii
            for k,x in enumerate(coeff[p][j-R]):
                arr[k] = arr[k]*h2 + x
        ii = [-h*x for x in ii]
        # A,D have path parity j, B,C opposite parity. This certifies
        # exact cancellation of the orthogonal signed operator.
        for k in range(4):
            assert (ii if (j+(k in (1,2)))%2 == 0 else rr)[k] == 0
        c = comb(N,j)
        orth += c*sum(rr[k]**2 + ii[k]**2 for k in range(4))
        folded += c*sum(rr[k]**2 + ii[k]**2 for k in (4,5))
        signed += c*(-1)**j*((rr[5]**2-ii[5]**2)-(rr[4]**2-ii[4]**2))
    return F(orth,DEN**2), F(folded,2*DEN**2), F(signed,2*DEN**2)


def endpoint(x,lower):
    # Round outward, including negative signed results.
    u = (x.numerator * 10**6) // x.denominator if lower else (
        -((-x.numerator * 10**6)//x.denominator))
    return ('-' if u<0 else '') + '%d.%06d'%divmod(abs(u),10**6)


def certify():
    coeff = powers()
    rows = [evaluate(coeff,h) for h in range(2*GRID,23*GRID//10+1)]
    print('16 positions, thresholds 4 and 12. All times in [2, 23/10].')
    print('Taylor order 120, vector tail < 1e-20, %d grid points.'%len(rows))
    print('Uniform padding including grid gaps < 0.006251.')
    for k,label in enumerate(('orthogonal completion','folded completion',
                              'folded raw score')):
        vals = [row[k] for row in rows]
        lo,hi = min(vals)-PAD,max(vals)+PAD
        assert (lo > F(96,100) and hi < 1) if k<2 else (
            lo > -1 and hi < F(-9,10))
        print('%s in [%s, %s]'%(label,endpoint(lo,True),endpoint(hi,False)))
    print('Orthogonal raw score = 0 for every time, by path parity.')
    print('All statements hold for any initial hidden state in this pair.')
    # Hoeffding one-sided error exp(-46*(9/20)^2/2) < 1/100
    x = F(46,2)*F(9,20)**2
    assert sum(x**k/factorial(k) for k in range(25)) > 100
    print('46 valid launches, threshold -0.45: either one-sided error < 0.01.')


if __name__ == '__main__':
    check_matter()
    certify()
