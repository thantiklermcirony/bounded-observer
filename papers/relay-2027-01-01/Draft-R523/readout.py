"""Finite examples for Readout.md. Standard library, no device data."""
from cmath import exp
from itertools import combinations, permutations, product
from math import asin, ceil, cos, log, log2, pi, sin

def q(angles):
    return 1 - abs(sum(exp(1j*a) for a in angles)/4)**2

def gap(angles):
    return max(abs(sin((a-b)/2)) for a, b in combinations(angles, 2))

def check_constants():
    D = 1/20
    eta = .001
    coarse_error = (1-3/16+eta)**16
    close_error = 16*(.02**2+eta)+.025+.0025
    assert coarse_error < .05 and close_error < .05
    assert 2*pi/3+4*asin(D) < 3*pi/4
    high = min(1-((1+cos(23*pi/72))/2)**2, sin(5*pi/24)**2) - eta
    low = (sin(pi/9)+D/1200)**2 + eta
    assert low < .12 and high > .36
    assert 2*sin(D) > 5*D/3
    print(f"Recorded q floors/ceilings at wrong/close step {high:.6f} {low:.6f}")
    print(f"Endpoint false acceptance bound {coarse_error:.6f}")
    print(f"Close-device total false rejection bound {close_error:.6f}")

def check_projection():
    # Contract the four-slot alternating vector before and after a common
    # Fourier matrix, single-slot noncommuting word and slot permutation.
    indices = range(4)
    def fourier(a,b):
        return (1j)**(a*b)/2
    def word(a,b):
        return fourier(a,b) * exp(1j*b*.6)
    def combined(a,b):
        return sum(fourier(a,c)*word(c,b) for c in indices)
    def sign(p):
        return (-1)**sum(a>b for a,b in combinations(p,2))
    terms = [(p,sign(p)) for p in permutations(indices)]
    value = 0j
    for a,sa in terms:
        for b,sb in terms:
            value += (sa*sb * combined(a[1],b[0]) * fourier(a[0],b[1])
                      * fourier(a[2],b[2]) * fourier(a[3],b[3]))/24
    tr = sum(word(j,j) for j in indices)
    assert abs(abs(value)**2 - abs(tr/4)**2) < 1e-12
    print(f"Permuted and collectively transformed line return {abs(value)**2:.6f}")

def check_aliases():
    # Fix the first root digit to zero by the common phase freedom.
    count = 0
    minimum = 1.
    for J in range(1,4):
        N = 3**J
        for digits in product(range(N), repeat=3):
            offsets = (0,)+digits
            g = [(p*pi/3+2*pi*m)/N for p,m in zip((-1,-1,1,1),offsets)]
            endpoint = [N*a-b*pi/3 for a,b in zip(g,(-1,-1,1,1))]
            assert q(endpoint) < 1e-12
            found = False
            for j in range(1,J+1):
                level = [a*(N//3**j) for a in g]
                if gap(level) >= .5-1e-12:
                    assert q(level) >= sin(2*pi/9)**2 - 1e-12
                    minimum = min(minimum,q(level))
                    found = True
                    count += 1
                    break
                if not any(digits):
                    assert q(level)<.12
            assert found == any(digits)
    assert abs(minimum - sin(2*pi/9)**2) < 1e-12
    print(f"Nontrivial exact aliases detected {count}, lowest first-wrap q {minimum:.6f}")

def check_split():
    count = 0
    for errors in product((-1,0,1),repeat=4):
        theta = [a*pi/3 + b*pi/24 for a,b in zip((-1,-1,1,1),errors)]
        for j in (1,2,6):
            for other in product(range(3),repeat=3):
                if not any(other):
                    continue
                digits = (0,)+other
                angles = [a/3**j + 2*pi*b/3 for a,b in zip(theta,digits)]
                splitting = digits[0]!=digits[1] or digits[2]!=digits[3]
                assert q(angles) > (.409 if splitting else .370)
                count += 1
    print(f"Cluster perturbation and wrong-digit checks {count}")

def check_endpoint():
    delta = .05
    K = 2**ceil(log2(4/delta))
    assert 4/delta <= K < 8/delta
    tested = 0
    for a,b,c in product((0,.05,.11,.25,1,2,3,4,5,6),repeat=3):
        phases = [0,a,b,c]
        if gap(phases) < delta:
            continue
        avg = sum(q([k*t for t in phases]) for k in range(1,K+1))/K
        assert avg >= 3/16
        tested += 1
    print(f"Residual examples exceeding diameter threshold {tested}")

def count_calls():
    print("J N delta K trials source_cap fine_calls coarse_calls lower_bound")
    for J,delta in [(1,.05),(3,.05),(6,.05),(6,.01),(12,.01)]:
        N = 3**J
        K = 2**ceil(log2(4/delta))
        r = [ceil(log(40*2**j)/(2*.12**2)) for j in range(1,J+1)]
        B = sum(r)+16
        M = ceil(256*log(400*B))
        assert B*(255/256)**M < .0025
        assert sum(exp(-2*n*.12**2).real for n in r)<.025
        fine = 16*K*N+sum(n*(N//3**j) for j,n in enumerate(r,1))
        lower = ceil(.15*N/delta-1e-8)
        print(J,N,delta,K,B,M,fine,32*K,lower)

if __name__ == "__main__":
    check_constants()
    check_projection()
    check_aliases()
    check_split()
    check_endpoint()
    count_calls()
