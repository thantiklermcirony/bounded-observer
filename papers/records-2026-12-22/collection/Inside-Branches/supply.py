"""Supply clock. Python 3.9+ standard library, exact rational checks."""
from fractions import Fraction as Q
from itertools import product
from math import comb


# A degree N row r means sum_h r[h] * a**(N-h) * b**h, a=1-b.
# Its Bernstein coefficients (probabilities given h ones) divide by C(N,h).
def mul(*factors):
    out = [1]
    for row in factors:
        new = [0]*(len(out)+len(row)-1)
        for i,x in enumerate(out):
            for j,y in enumerate(row):
                new[i+j] += x*y
        out = new
    return out


def bern(row):
    return [Q(c,comb(len(row)-1,h)) for h,c in enumerate(row)]


def show(row):
    return " ".join(map(str,row))


one, s2, s3 = [1,1], [1,0,1], [1,0,0,1]
base = mul(s2,s3)
assert mul(one,[1,-1,1]) == s3
# Homogeneous degree five for b*s2*s3 on the line a+b=1.
minor5 = mul([0,1],s2,[1,-1,1])
assert mul(minor5,one) == mul(base,[0,1])


def obstruction():
    print("Raw homogeneous counts, indices from h=0 to N.")
    print("N=5  s2*s3       ",show(base))
    print("N=5  b*s2*s3     ",show(minor5))
    print("N=5  Bernstein    ",show(bern(minor5)))
    assert minor5[2] == minor5[4] == -1
    # Every affine factor is u*a+w*b. These columns test all real u,w.
    left,right = mul(minor5,[1,0]),mul(minor5,[0,1])
    print("N=6  u column     ",show(left))
    print("N=6  w column     ",show(right))
    assert (left[2],right[2]) == (-1,1)
    assert (left[5],right[5]) == (1,-1)
    assert [x+y for x,y in zip(left,right)] == mul(base,[0,1])
    print("N=6  h=2 requires w>=u; h=5 requires u>=w. Endpoints give u=w<=1.")


def direct6(x,neighbors,bath,coin):
    accepted = bath[0] == bath[1] and bath[2] == bath[3] == bath[4]
    if not accepted:
        return x,bath,False
    # change = increase in target defects upon reversing the centre.
    change = sum(1 if z==x else -1 for z in neighbors)
    if change == 0:
        return x^coin,bath,True
    start = {1:5,2:0,3:2}[abs(change)]
    end = start+abs(change)
    donor = int(change>0)
    if bath[start] != donor:
        return x,bath,True
    assert all(z==donor for z in bath[start:end])
    return x^1,bath[:start]+(1-donor,)*abs(change)+bath[end:],True


def tables(N,factor):
    # j = absolute excess of one neighbour sign. The minority output has
    # probability b**j/(a**j+b**j) conditional on an accepted redraw.
    accept = mul(base,factor)
    assert len(accept) == N+1
    assert all(0<=z<=1 for z in bern(accept))
    minor = [[Q(c,2) for c in accept],
             mul(minor5,factor),mul([0,0,1],s3,factor),mul([0,0,0,1],s2,factor)]
    for j,row in enumerate(minor):
        assert all(z>=0 for z in row)
        assert [x+y for x,y in zip(row,row[::-1])] == accept
        # Polynomial identity: minority * (a^j+b^j) = acceptance * b^j.
        assert mul(row,([2],one,s2,s3)[j]) == [0]*j+accept
    print(f"N={N}  accept counts ",show(accept))
    for j,row in enumerate(minor):
        print(f"N={N}  j={j} minority ",show(row))
    return accept,minor


def exhaust(N,rule,accept,minor):
    words = list(product(range(2),repeat=N))
    for degree in range(4):
        checked = hits = flips = 0
        for neighbors in product(range(2),repeat=degree):
            imbalance = degree-2*sum(neighbors)
            j = abs(imbalance)
            # For ties choose 1 as the reported alternative.
            minority_bit = int(imbalance>=0)
            for x in range(2):
                rows = [[0]*(N+1) for _ in range(3)]  # reject, output 0, output 1
                for bath,coin in product(words,range(2)):
                    y,after,ok = rule(x,neighbors,bath,coin)
                    assert rule(y,neighbors,after,coin) == (x,bath,ok)
                    assert ok or (x,bath)==(y,after)
                    before_d = sum(z!=x for z in neighbors)
                    after_d = sum(z!=y for z in neighbors)
                    assert sum(bath)+before_d == sum(after)+after_d
                    rows[1+y if ok else 0][sum(bath)] += Q(1,2)
                    checked += 1
                    hits += ok
                    flips += x!=y
                # All Hamming sectors agree for each old sign separately.
                assert rows[0] == [comb(N,h)-accept[h] for h in range(N+1)]
                assert rows[1+minority_bit] == minor[j]
                assert rows[2-minority_bit] == minor[j][::-1]
        print(f"N={N}  degree={degree}  cases={checked:4}  accepted={hits:3}  flips={flips:3}")


def lookup7(accept,minor):
    # Optional extension. Sort the seven-bit words at each weight once.
    # The accept set is independent of the target, neighbours and coin.
    groups = [[] for _ in range(8)]
    for w in product(range(2),repeat=7):
        groups[sum(w)].append(w)
    good = [g[:n] for g,n in zip(groups,accept)]
    accepted = {word for g in good for word in g}
    move = {}
    for j in [1,2,3]:
        # Aligned inputs flip on the first R words. Anti-aligned inputs
        # flip on the remaining S words. Pair them across the energy gap.
        R = [g[:n] for g,n in zip(good,minor[j])]
        S = [g[n:] for g,n in zip(good,minor[j])]
        assert not any(R[:j]) and not any(S[8-j:])
        for h in range(j,8):
            assert len(R[h]) == len(S[h-j])
            for source,dest in zip(R[h],S[h-j]):
                move[j,source] = dest
                move[-j,dest] = source

    def rule(x,neighbors,bath,coin):
        if bath not in accepted:
            return x,bath,False
        change = sum(1 if z==x else -1 for z in neighbors)
        if change == 0:
            return x^coin,bath,True
        if (change,bath) in move:
            return x^1,move[change,bath],True
        return x,bath,True
    return rule


if __name__ == "__main__":
    obstruction()
    print("Six-bit direct reversible contact. Acceptance s2*s3.")
    accept,minor = tables(6,one)
    exhaust(6,direct6,accept,minor)
    print("Optional seven-bit reversible lookup. Acceptance s2*s3*(1+a*b).")
    cols = [mul(minor5,row) for row in ([1,0,0],[0,1,0],[0,0,1])]
    assert [col[3] for col in cols] == [2,-1,1]
    assert [col[5] for col in cols] == [1,-1,2]
    print("N=7  factor u*a^2+w*a*b+z*b^2: w<=2u+z, w<=u+2z, u,z<=1.")
    accept,minor = tables(7,[1,3,1])
    exhaust(7,lookup7(accept,minor),accept,minor)
    print("All checks passed. Case counts enumerate inputs, not biased probabilities.")
