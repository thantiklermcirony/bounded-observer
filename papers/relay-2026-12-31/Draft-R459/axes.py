"""R459. All compatible commuting contacts in two dimensions, exact arithmetic."""
from itertools import combinations, product
from math import gcd
from fractions import Fraction as F
from collections import defaultdict


def sums(W):
    points={(0,0)}
    for a,b in W:
        points={(x+t*a,y+t*b) for x,y in points for t in (-1,1)}
    return points


def primitive(dx,dy):
    if dx<0 or (dx==0 and dy<0):
        dx,dy=-dx,-dy
    k=gcd(dx,dy)
    return dx//k,dy//k


def classify(D):
    # D contains zero and all distinct subset sums, no multiplicities.
    out=[]
    def visit(current,weights):
        if current==D:
            out.append(weights)
            return
        for w in sorted(D-{0}):
            if weights and w<weights[-1]:continue
            larger=current | {x+w for x in current}
            if larger<=D:visit(larger,weights+(w,))
    visit({F(0)},())
    return tuple(out)


def reconstruct(S):
    directions={primitive(x-X,y-Y) for (x,y),(X,Y) in combinations(S,2)}
    groups={}
    for a,b in sorted(directions):
        c=max(a*y-b*x for x,y in S)
        face={a*x+b*y for x,y in S if a*y-b*x==c}
        if len(face)<2:continue
        # Coefficients measured in units of the primitive integer vector.
        D={F(z-min(face),2*(a*a+b*b)) for z in face}
        groups[a,b]=classify(D)
        assert groups[a,b]
    return groups


def all_lists(G):
    for lengths in product(*G.values()):
        yield tuple(sorted((a*v,b*v) for (a,b),W in zip(G,lengths) for v in W))


def face_check():
    models=[
        [(1,0),(2,0),(0,1),(0,2),(1,1)],
        [(1,0),(2,0),(4,0),(0,1),(1,-1)],
        [(1,0),(1,0),(1,1),(3,3),(2,-1),(2,-1)],
        [(1,1),(2,2)],
        [(3,0),(4,0),(5,0),(1,2),(1,-2)]
    ]
    for W in models:
        S=sums(W)
        G=reconstruct(S)
        options=list(all_lists(G))
        assert tuple(sorted(W)) in options
        assert all(sums(L)==S for L in options)
        print(f"points {len(S):3}    directions {len(G)}    lists {len(options):3}",
              "possible active counts",sorted({len(v) for v in options}))
    print("First example, columns recovered from distinct points alone")
    for v in all_lists(reconstruct(sums(models[0]))):
        print("  ",*(tuple(map(int,c)) for c in v))


def sign_lift(W):
    groups=defaultdict(list)
    for signs in product((-1,1),repeat=len(W)):
        key=tuple(sum(s*w[j] for s,w in zip(signs,W)) for j in range(2))
        groups[key].append(signs)
    return groups

def lift_check():
    A=[(1,0),(2,0),(0,1),(0,2),(1,1)]
    S=sums(A)
    P={s:1+i for i,s in enumerate(sorted(S))}
    n=sum(P.values())
    P={s:F(w,n) for s,w in P.items()}
    for W in all_lists(reconstruct(S)):
        mult=sign_lift(W)
        physical={z:P[k]/len(states) for k,states in mult.items() for z in states}
        assert min(physical.values())>0 and sum(physical.values())==1
        assert {k:sum(physical[z] for z in states) for k,states in mult.items()}==P
    print("Every lift gives the same asymmetric positive law, exactly.")


if __name__=="__main__":
    face_check()
    lift_check()
