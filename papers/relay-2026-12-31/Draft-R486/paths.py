"""R486. Reconstruct the path comparison without assuming a representation."""
from itertools import permutations, product
from fractions import Fraction
from math import factorial


def sign(p):
    return (-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:])


def entry(left, right):
    # In the order-two group reversal is identity. A loop has odd
    # parity exactly when its product is g. The group is commutative.
    p, a = left
    q, b = right
    loop = [p.index(q[i]) for i in range(len(p))]
    unused = set(range(len(p)))
    value = 1
    while unused:
        x = min(unused)
        parity = 0
        while x in unused:
            unused.remove(x)
            parity ^= a[x]^b[x]
            x = loop[x]
        value *= -1 if parity else 4
    return value


def gram(k):
    paths = list(product(permutations(range(k)),product((0,1),repeat=k)))
    G = [[entry(a,b) for b in paths] for a in paths]
    assert G == list(map(list,zip(*G)))
    return paths,G


def mv(G,c):
    return [sum(x*y for x,y in zip(row,c)) for row in G]


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def audit(k):
    paths,G = gram(k)
    c = [sign(p) for p,_ in paths]
    value = Fraction(dot(c,mv(G,c)),4**k)
    expected = Fraction(factorial(k))
    for j in range(k):
        expected *= Fraction(3,2)-j
    assert value == expected
    print(k,'travellers',len(paths),'path histories, signed mixture',value)
    if k==2:
        vectors = []
        roots = []
        for parity in (0,1):
            for b in product((0,1),repeat=2):
                x = [sign(p)**parity*(-1)**dot(a,b) for p,a in paths]
                assert all(dot(x,y)==0 for y in vectors)
                assert dot(x,x)==8
                vectors.append(x)
                r = mv(G,x)
                root = r[0]*x[0]
                assert r==[root*z for z in x]
                roots.append(root)
        assert sorted(roots)==[3]+[15]*6+[35]
        print('Full orthogonal eigenbasis, spectrum',*sorted(roots))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    for k in [1,2,3]:
        audit(k)
