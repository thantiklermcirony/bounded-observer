"""Exact checks on a finite table of target projectors. Standard Python only."""
import json
from fractions import Fraction as Q
from math import prod
from itertools import combinations
from pathlib import Path
from gates import dot, transpose


def contrast(nodes, values):
    w = [1/prod(x-y for j,y in enumerate(nodes) if j!=i) for i,x in enumerate(nodes)]
    for k in range(len(nodes)-2+1):
        assert sum(v*x**k for v,x in zip(w,nodes)) == 0
    return abs(sum(v*y for v,y in zip(w,values))) / sum(map(abs,w))


def weights(nodes):
    return [1/prod(x-y for y in nodes if x!=y) for x in nodes]


def minimax(xs, ys, degree):
    # Supply independent lower and upper certificates in exact arithmetic.
    def candidate(idx):
        vals = [ys[j] for j in idx]
        w = weights([xs[j] for j in idx])
        gap = sum(v*y for v,y in zip(w,vals))/sum(map(abs,w))
        return abs(gap),idx,gap
    best,index,gap = max(candidate(idx) for idx in combinations(range(len(xs)),degree+2))
    x = [xs[j] for j in index]
    y = [ys[j] for j in index]
    assert contrast(x,y) == best
    target = [a-(gap if v>0 else -gap) for a,v in zip(y,weights(x))]
    w = weights(x[:-1])
    def fit(t):
        return sum(w[i]*target[i]*prod(t-x[j] for j in range(len(w)) if i!=j)
                   for i in range(len(w)))
    assert fit(x[-1]) == target[-1]
    assert max(abs(fit(t)-a) for t,a in zip(xs,ys)) == best
    return best


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    data = json.loads(Path(__file__).with_name("strip.json").read_bytes(), parse_float=Q)
    nodes, bottom, top = [], [], []
    for row in data["modes"]:
        u,z = row["U"],row["Z"]
        nodes.append(1-row["mass"]**2/2)
        bottom.append(z[0][-1])
        top.append(u[0][-1]-dot(dot(u,transpose(z)),u)[0][-1])
        assert abs(top[-1]-row["projector_1_8"]) < Q(1,10**12)
        assert abs(bottom[-1]-row["projector_8_1"]) < Q(1,10**12)
    assert len(set(nodes)) == len(nodes) == 12
    assert all(-1 < x < 1 for x in nodes)
    w = [max(abs(a),abs(b)) for a,b in zip(bottom,top)]
    print("Endpoint range",float(min(w)),float(max(w)))
    assert min(w) > 0
    for depth in range(4,10):
        degree = 2*depth-7
        if degree < len(nodes)-1:
            errors = [minimax(nodes,col,degree) for col in (bottom,top)]
        else:
            errors = [Q(0),Q(0)] # interpolation, with no circuit asserted
        print("depth",depth,"degree",degree,"independent entry errors",*map(float,errors))
    for col in [bottom,top]:
        delta = contrast(nodes,col)
        print("N=12, maximum degree 10, minimum uniform error",float(delta))
        assert delta > 0
        ell = [v*prod(-1-t for t in nodes if t!=x) for x,v in zip(nodes,weights(nodes))]
        assert sum(ell)==1
        target = abs(sum(c*s for c,s in zip(ell,col)))
        total = sum(map(abs,ell))
        print("At wave pi, modulus",float(target),"error amplification",float(total))
        assert target > 10**29 and target > 41**18
        assert target-total*Q(1,10**9) > 39**18
    # An exact nonpolynomial example independent of any optimizer.
    # 1/(3-2x) on 12 rational nodes cannot be a polynomial of degree <=10.
    assert contrast(nodes,[1/(3-2*x) for x in nodes]) > 0
    print("Required depth for the table on the proposed nearest-neighbour grid is at least 9.")
