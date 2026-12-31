"""Discrete encoding, analytic sector and numerical transport checks for Transfer.md."""
from itertools import product
from math import sqrt, pi
from cmath import exp


def trace_overlap(x,y):
    return sum(a.conjugate()*b for a,b in zip(x,y))


def swap(v,q):
    return [v[j*q+i] for i,j in product(range(q),repeat=2)]


def lifted(u,v,q):
    # Same unitary u on the two transmitted carriers.
    a=[[sum(u[i][j]*v[j*q+k] for j in range(q)) for k in range(q)] for i in range(q)]
    return [sum(a[i][j]*u[k][j] for j in range(q)) for i,k in product(range(q),repeat=2)]


def check(q):
    M = 3*q
    labels = list(range(1,M,3))
    reps = [h for h in labels if h < pow(h,-1,M)]
    index = {h:i for i,h in enumerate(labels)}
    code = {h:[int(a*h%M==b)/sqrt(q) for a,b in product(labels,repeat=2)] for h in labels}
    signs = [(code[1],1)]
    for h in reps:
        r = pow(h,-1,M)
        for sign in (1,-1):
            signs.append(([(x+sign*y)/sqrt(2) for x,y in zip(code[h],code[r])],sign))
    assert len(signs)==q
    for i,(x,s) in enumerate(signs):
        assert swap(x,q)==[s*t for t in x]
        for j,(y,t) in enumerate(signs):
            assert abs(trace_overlap(x,y)-int(i==j))<1e-10
    sector=[]
    for h,v in code.items():
        assert swap(v,q)==code[pow(h,-1,M)]
        for g in labels:
            assert all(v[index[a]*q+index[b]]==v[index[g*a%M]*q+index[g*b%M]] for a,b in product(labels,repeat=2))
        for i,j in product(range(q),repeat=2):
            assert abs(sum(v[i*q+k]*v[j*q+k] for k in range(q))-int(i==j)/q)<1e-12
        x=trace_overlap(v,swap(v,q))
        sector.append(((1+x)/2,(1-x)/2))
    assert abs(sum(max(z) for z in zip(*sector))-1.5)<1e-12
    # A nontrivial common rotation. General invariance is proved separately.
    u = [[exp(2j*pi*(i*j/q+j*j/(q+1)))/sqrt(q) for j in range(q)] for i in range(q)]
    for v,s in signs:
        z=lifted(u,v,q)
        assert abs(trace_overlap(z,swap(z,q))-s)<1e-11
    print(q,len(reps)+1,len(signs),f"{1.5/q:.6f}",f"{1/q:.6f}")


if __name__=="__main__":
    print("q unordered_displayed unordered_coherent common_average independent_average")
    for q in [3,9,27]:
        check(q)
    print("Common translation, swap, local marginal, coherent code and sector checks passed.")
