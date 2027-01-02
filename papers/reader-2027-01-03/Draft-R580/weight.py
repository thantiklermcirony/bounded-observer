"""Independent integer-polynomial spin calculation. Standard Python only."""
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import comb, factorial, prod

D = 29
# Reference fingerprints from square() and supports() in finite.py.
REF_EDGES = "0b3d38c71411593ecdbb34a793b8ee6396623b9ace765cd5b72b1f7746a84ab8"
REF_SUPPORTS = "ca021e2883c058cd686bb7d80a6dba1eb808578bb41f7c9dc42b9e55e5455cca"

def digest(text):
    return sha256(text.encode("ascii")).hexdigest()

def enumerate_subsets(labels, first, left, chosen):
    # Count all label sets within budget, even disconnected ones.
    yield chosen
    for p in range(first, len(labels)):
        c, x = labels[p]
        if c > left:
            break
        yield from enumerate_subsets(labels, p+1, left-c, chosen+(x,))

def connected(S):
    if len(S) < 2 or len({(x+y)%2 for x,y in S}) > 1:
        return False
    seen = {S[0]}
    todo = [S[0]]
    while todo:
        m,n = todo.pop()
        for u,v in S:
            if abs(u-m) == abs(v-n) == 1 and (u,v) not in seen:
                seen.add((u,v))
                todo.append((u,v))
    return len(seen) == len(S)

# Monomials use unnormalised creation-operator powers a0, a1, b0, b1.
def highest(m,n,k):
    l = (m+n-k)//2
    assert k == m+n-2*l and 0 <= l <= min(m,n)
    # (a1*b0 - a0*b1)^l a0^(m-l) b0^(n-l)
    return {(m-i,i,n-l+i,l-i): (-1)**(l-i)*comb(l,i)
            for i in range(l+1)}

def weight(poly):
    return sum(c*c*prod(factorial(j) for j in key) for key,c in poly.items())

def apply(poly, terms):
    out = {}
    for key,val in poly.items():
        for sign,create,remove in terms:
            powers = list(key)
            coeff = sign*val
            for index in remove:
                coeff *= powers[index]
                powers[index] -= 1
            if not coeff:
                continue
            for index in create:
                powers[index] += 1
            k = tuple(powers)
            out[k] = out.get(k,0)+coeff
    return {k:v for k,v in out.items() if v}

ops = {
    (1,1): [(1,(1,2),()),(-1,(0,3),())],
    (-1,-1): [(-1,(),(1,2)),(1,(),(0,3))],
    (1,-1): [(1,(0,),(2,)),(1,(1,),(3,))],
    (-1,1): [(1,(2,),(0,)),(1,(3,),(1,))],
}

def evaluate(m,n,i,j,k):
    l=(m+n-k)//2
    numerator = {
        (1,1): (l+1)*(m+n-l+2),
        (-1,-1): l*(m+n-l+1),
        (1,-1): (m+1-l)*(n-l),
        (-1,1): (m-l)*(n+1-l)
    }[i,j]
    denominator = 4*(m+1)*(n+1+j)
    v = highest(m,n,k)
    w = apply(v,ops[i,j])
    assert weight(w) == numerator*weight(v)
    if w:
        t = highest(m+i,n+j,k)
        index = next(iter(t))
        assert set(w)==set(t) and all(w[a]*t[index]==t[a]*w[index] for a in t)
    return Fraction(numerator,denominator)

def main():
    labels = sorted(((m+1)*(n+1),(m,n)) for m,n in product(range(D),repeat=2)
                    if (m+1)*(n+1) <= D)
    count=0
    found=[]
    for S in enumerate_subsets(labels,0,D,()):
        count+=1
        if connected(S):
            found.append(tuple(sorted(S)))
    data=''.join(' '.join(str(v) for x in S for v in x)+'\n' for S in sorted(found))
    assert len(found)==195 and digest(data)==REF_SUPPORTS
    print(count,"label subsets within budget including empty and disconnected")
    print(len(found),"connected nonsingleton supports match the reference")
    lines=[]
    zero=0
    for m,n in product(range(D),repeat=2):
        for i,j in product((-1,1),repeat=2):
            if min(m+i,n+j)<0 or (m+1)*(n+1)+(m+i+1)*(n+j+1)>D:
                continue
            for k in range(abs(m-n),m+n+1,2):
                w=evaluate(m,n,i,j,k)
                zero+=int(w==0)
                lines.append(f'{m} {n} {i} {j} {k} {w.numerator} {w.denominator}\n')
    assert len(lines)==183 and digest(''.join(lines))==REF_EDGES
    print(len(lines),"exact squared weights agree with both the formula and the reference")
    print(zero,"zero weights, including spins absent from the destination")

if __name__=='__main__':
    main()
