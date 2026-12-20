"""Exact interpolation and nearest-neighbour routing tests for Table.md."""
import json
from pathlib import Path
from fractions import Fraction as Q
from waves import weights


def polynomial(xs, ys):
    # Laurent expansion of the Lagrange interpolant at x=(z+1/z)/2.
    L = len(xs)-1
    result = [Q(0)]*(2*L+1)
    for base, v, y in zip(xs, weights(xs), ys):
        f = [v*y]
        for x in xs:
            if x==base:
                continue
            out = [Q(0)]*(len(f)+2)
            for j,c in enumerate(f):
                out[j] += c/2
                out[j+1] -= c*x
                out[j+2] += c/2
            f = out
        result = [a+b for a,b in zip(result,f)]
    assert result==result[::-1]
    for x,y in zip(xs,ys):
        t = [1,x]
        for _ in range(2,L+1):
            t.append(2*x*t[-1]-t[-2])
        assert sum(c*t[abs(j-L)] for j,c in enumerate(result)) == y
    return result


def countershift(c, aux, direction):
    n = len(c)
    for start in (0,1):
        for i in range(start,n,2):
            j = (i+direction)%n
            c[i],aux[j] = aux[j],c[i]
    c[:],aux[:] = aux[:],c[:]


def test(coeff,n):
    # Each item is [q,p]. Check a full scalar shear including the lane swap.
    l = len(coeff)//2
    assert n%2==0 and n>2*l
    target = [[Q(i+2),Q(-i*i)] for i in range(n)]
    control = [[Q(i*i*i),Q(i-9)] for i in range(n)]
    aux = [[Q(1-3*i),Q(i+4)] for i in range(n)]
    a,b,h = [list(map(list,source)) for source in (target,control,aux)]
    seen,at,cost = set(),0,0
    for stop in (-l,l,0):
        while at!=stop:
            direction = 1 if at<stop else -1
            countershift(b,h,direction)
            cost += 3
            at += direction
            if at in seen or (at==0 and stop!=0):
                continue
            seen.add(at)
            for t,c in zip(a,b):
                t[0] += coeff[at+l]*c[0]
                c[1] -= coeff[at+l]*t[1]
            cost += 1
    # Fold this transverse pair swap into the last shear.
    a,b = b,a
    assert h == aux and seen==set(range(-l,l+1))
    for i in range(n):
        assert b[i][1] == target[i][1] and a[i][0] == control[i][0]
        assert b[i][0] == target[i][0]+sum(c*control[(i-j+l)%n][0] for j,c in enumerate(coeff))
        assert a[i][1] == control[i][1]-sum(c*target[(i+j-l)%n][1] for j,c in enumerate(coeff))
    assert cost == 14*l+1
    return cost


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    data = json.loads(Path(__file__).with_name("strip.json").read_bytes(), parse_float=Q)
    modes = data["modes"]
    nodes = [1-m["mass"]**2/2 for m in modes]
    filters = [polynomial(nodes,[row[key][i][j] for row in modes])
               for key in ("U","Z") for i in range(4) for j in range(4)]
    assert len(filters)==32
    for f in filters:
        cost = test(f,24)
    test(filters[0],48)
    print("All 32 filters match all 12 samples exactly. Both ring controls passed.")
    print(cost, "layers per meeting,", 2*(8-1)*cost, "layers for both passes.")
