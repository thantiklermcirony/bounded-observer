"""A chiral, anomaly-free hypercharge alternative when full permutation symmetry is dropped.
Use q=6Y. The scalar has weak isospin 1/2 and q=3 in both cases.
"""
from itertools import permutations
from collections import Counter
def normalize(vector):return tuple(i-min(vector) for i in vector)
def check(t):
    # A field label, representative bit pattern, and change to q in units of six.
    spec=[('Q','10010',1),('U','11000',-1),('D','11011',-1),
          ('L','11110',-3),('E','00011',3),('N','00000',3)]
    weights=Counter()
    q={}
    electric=Counter()
    for label,s,inc in spec:
        a,b=map(tuple,(map(int,s[:3]),map(int,s[3:])))
        for c in sorted(set(permutations(a))):
            for w in sorted(set(permutations(b))):
                # Add the determinant of the two-slot block with exponent t*inc.
                x=c+tuple(v+t*inc for v in w)
                q[label]=-2*sum(x[:3])+3*sum(x[3:])
                weights[normalize(x)]+=3
                electric[q[label]+3*(x[3]-x[4])]+=1
    assert all(electric[-k]==n for k,n in electric.items())
    assert sum(electric.values())==16
    a,u,d,b,e,n=q.values()
    assert a+u+3==a+d-3==b+e-3==b+n+3==0
    assert 2*a+u+d==3*a+b==0
    for p in (1,3):
        assert 6*a**p+3*u**p+3*d**p+2*b**p+e**p+n**p==0
    def diff(x):return weights[x]-weights[normalize(tuple(-k for k in x))]
    assert max(abs(diff(x)) for x in weights)==3
    symmetric=all(diff(x)==diff(y) for x in weights for y in set(permutations(x)))
    print(t,*q.values(),symmetric,sorted(electric.items()))
    return symmetric
if __name__=='__main__':
    print('shift Q Uc Dc L Ec Nc symmetric pairs_in_6Q')
    for t in (-1,0,1):assert check(t)==(t==0)
