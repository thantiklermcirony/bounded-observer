"""Ordered trivalent redraws. Exact checks with the Python 3 standard library."""
from fractions import Fraction as F
from itertools import product
from math import prod

SIGNS = (1, -1)


def parameters(n):
    v = 1 - F(1, 2*n*(n+1)+1)
    return v, (1-v*v)/(1+3*v*v)


def mixture(nodes):
    assert sorted(set(nodes)) == nodes and nodes[0] == 0
    theta = [F(a, nodes[-1]) for a in nodes]
    raw = [F(1, prod(b-a for b in nodes if b != a)) for a in nodes]
    weights = [w/sum(map(abs, raw)) for w in raw]
    assert weights[0] > 0 and sum(map(abs, weights)) == 1
    for j in range(len(nodes)):
        moment = sum(w*(2*t-1)**j for t,w in zip(theta, weights))
        assert (moment == 0) == (j <= len(nodes)-2)
    return list(zip(theta, weights))


def response(d, v, rho, law):
    return sum(w*(v*(1-t+rho*t))**d for t,w in law)


def decimal(x, digits=12):
    """Round a nonnegative Fraction without converting to floating point."""
    scale = 10**digits
    p,q = divmod(round(x*scale), scale)
    return f"{p}.{q:0{digits}d}"


def walsh(row):
    # Lexicographic +,- strings. Each mask denotes the product on those sites.
    y = list(row)
    step = 1
    while step < len(y):
        for start in range(0,len(y),2*step):
            for i in range(start,start+step):
                y[i],y[i+step] = y[i]+y[i+step], y[i]-y[i+step]
        step *= 2
    return y


def histories(d, v):
    # Compute the Gibbs probability from actual numbers of agreeing neighbours.
    # No cubic expansion or transfer recursion is used here.
    a,b = (1+v)/2, (1-v)/2
    wt = [a**i*b**(3-i) for i in range(4)]
    redraw = [wt[i]/(wt[i]+wt[3-i]) for i in range(4)]
    means = {}
    for state in product(SIGNS,repeat=2*d+2):
        # x0,...,xd, right endpoint, y1,...,yd
        boundary, y = state[d+1], state[d+2:]
        total = mean = F(0)
        for output in product(SIGNS,repeat=d):
            # output is indexed left to right but generated right to left.
            right = boundary
            mass = F(1)
            for i in reversed(range(d)):
                z = output[i]
                agree = (state[i] == z)+(y[i] == z)+(right == z)
                mass *= redraw[agree]
                right = z
            total += mass
            mean += mass*output[0]
        assert total == 1
        means[state] = mean
    return means


def initial(state, d, law, H):
    boundary, y = state[d+1], state[d+2:]
    align = sum(state[i] == y[i] for i in range(d))
    # Includes an independent fair initial xd.
    return sum(abs(w)*t**align*(1-t)**(d-align) for t,w in law
               if boundary*H*w > 0) / 2**(d+1)


def determinant(matrix):
    a = [row[:] for row in matrix]
    det = F(1)
    for i in range(len(a)):
        j = next(j for j in range(i,len(a)) if a[j][i])
        if j != i:
            det = -det
            a[i],a[j] = a[j],a[i]
        det *= a[i][i]
        for j in range(i+1,len(a)):
            scale = a[j][i]/a[i][i]
            a[j] = [x-scale*y for x,y in zip(a[j],a[i])]
    return det


def questions(d, v, rho, means):
    b = (1-v)/2
    c = v*(1-b+rho*b)
    cell = [[v, v*rho],[c, c]]
    x = tuple((-1)**i for i in range(d+1))
    words = list(product((0,1), repeat=d))
    matrix = []
    for q in words:
        row = []
        changed = [i for i in range(d) if q[i]]
        for bits in words:
            y = [x[i] if bit else -x[i] for i,bit in enumerate(bits)]
            contrast = total = F(0)
            # Sum every possible outcome of the specified pendant redraws.
            for fresh in product(SIGNS, repeat=len(changed)):
                mass = F(1)
                for i,z in zip(changed,fresh):
                    mass *= (1+z*x[i+1]*v)/2
                    y[i] = z
                left = means[x+(1,)+tuple(y)]
                right = means[x+(-1,)+tuple(y)]
                contrast += mass*(left-right)/2
                total += mass
            assert total == 1
            assert contrast == prod(cell[ask][bit] for ask,bit in zip(q,bits))
            row.append(contrast)
        matrix.append(row)
    det = determinant(matrix)
    assert det == (c*v*(1-rho))**(d*2**(d-1)) and det > 0
    return c


def small(d,n,nodes):
    v,rho = parameters(n)
    law = mixture(nodes)
    S = response(d,v,rho,law)
    r = len(nodes)-2
    means = histories(d,v)
    # Fourier coefficients of the output on all initial strings.
    coeff = walsh(means.values())
    xd_bit = 1 << (d+1)
    top = (len(means)-1)^xd_bit
    beta = -2*v**3/(1+3*v*v)
    assert coeff[top]/len(means) == beta**d
    assert all(not value for h,value in enumerate(coeff) if h & xd_bit)
    moments = []
    for H in SIGNS:
        masses = [initial(state,d,law,H) for state in means]
        assert sum(masses) == 1
        assert sum(p*m for p,m in zip(masses,means.values())) == H*S
        moments.append(walsh(masses))
    unmatched = [bin(h).count('1') for h,(p,m) in enumerate(zip(*moments)) if p != m]
    assert min(unmatched) == 2*r+3
    c = questions(d,v,rho,means)
    print(f"d={d} n={n} r={r} strings={len(means)} histories={len(means)*2**d} "
          f"matched_through={2*r+2} first_difference={min(unmatched)}")
    print(f"  S={decimal(S)}  beta^d={beta**d}  c={c}  "
          f"entries={4**d} rank={2**d}")


if __name__ == "__main__":
    print("Direct Gibbs histories, initial Walsh moments, parity and query matrix")
    small(2,2,[0,1,4])
    small(3,2,[0,1,4])
    small(4,3,[0,1,4,8])
    print("Exact barycentric sums. S is the half contrast of the two x1 means.")
    print("p+ and p- are Pr(x1=+1 | H=+1) and Pr(x1=+1 | H=-1).")
    for d,n,nodes,expected in [
        (8,3,[0,1,4],"0.616178107268"),
        (16,4,[0,1,4,8],"0.582339706639"),
        (256,16,[0,1,10,32,54,64],"0.619939553039"),
        (1024,32,[0,1,11,38,80,129,177,219,246,256],"0.618413267752"),
    ]:
        v,rho = parameters(n)
        r = len(nodes)-2
        law = mixture(nodes)
        S = response(d,v,rho,law)
        plus,minus = (1+S)/2,(1-S)/2
        assert 0 < S < 1 and plus+minus == 1
        assert abs(plus-F(expected)) < F(1,2*10**12)
        print(f"d={d} n={n} v={v} r={r} matched_through={2*r+2} nodes={nodes}")
        print(f"  S={decimal(S)}  p+={decimal(plus)}  p-={decimal(minus)}  "
              f"mean_separation={decimal(2*S)}")
    print("All exact checks passed. Displayed decimals rounded to 12 places.")
