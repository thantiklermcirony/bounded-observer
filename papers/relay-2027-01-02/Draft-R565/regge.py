"""Interior-edge test for Euclidean length Regge calculus. NumPy.
Angles from independent facet normals. Vary only the interior edge.
Use the full boundary term in the action. Angles in radians.
"""
from itertools import combinations as comb
from collections import Counter,defaultdict
from math import acos,pi,sqrt,fsum
from fractions import Fraction as F
import numpy as np

if not __debug__:raise RuntimeError('Enable assertions')

def interior(cells,k):
    counts=Counter(t for s in cells for t in comb(s,4))
    assert max(counts.values())<=2
    boundary={f for t,v in counts.items() if v==1 for f in comb(t,k)}
    return {f for s in cells for f in comb(s,k)}-boundary

two=[(0,1,2,3,4),(0,1,2,3,5)]
assert all(not interior(two,k) for k in [2,3])
print("Original two-simplex patch: 0 interior edges, 0 interior triangles.")
cells=[(0,1)+s for s in comb(range(2,6),3)]
edges=interior(cells,2)
hinges=interior(cells,3)
assert edges=={(0,1)} and hinges=={(0,1,i) for i in range(2,6)}
print("Interior edge:",sorted(edges)," interior hinges:",sorted(hinges))

def action(r,L):
    def sq(i,j):
        if i==j:return 0.
        if i>j:i,j=j,i
        if j==1:return L*L
        if i<2:return 1.+r[j]**2
        return r[i]**2+r[j]**2
    angles=defaultdict(list)
    for s in cells:
        gram=np.array([[(sq(0,i)+sq(0,j)-sq(i,j))/2 for j in s[1:]] for i in s[1:]])
        M=np.linalg.cholesky(gram)
        coords=np.vstack((np.zeros(4),M))
        affine=np.column_stack((np.ones(5),coords))
        # Each row gives a barycentric coordinate gradient.
        normal=np.linalg.inv(affine)[1:,:].T
        normal=normal/np.linalg.norm(normal,axis=1)[:,None]
        for a,b in comb(range(5),2):
            t=tuple(s[j] for j in range(5) if j not in (a,b))
            angles[t].append(acos(-normal[a]@normal[b]))
    eps={t:(2*pi if t in hinges else pi)-fsum(vals) for t,vals in angles.items()}
    def area(t):
        a,b,c=[sq(i,j) for i,j in comb(t,2)]
        return sqrt(2*(a*b+b*c+c*a)-(a*a+b*b+c*c))/4
    return fsum(area(t)*x for t,x in eps.items()),[eps[t] for t in sorted(hinges)]

def test(rr):
    deriv=[(x-1/x)/2 for x in rr]
    r={i:float(x) for i,x in enumerate(rr,2)}
    _,eps=action(r,2.)
    assert max(abs(x-pi/2) for x in eps)<1e-12
    h=0.0001
    def s(k):return action(r,2.+k*h)[0]
    fd=(s(-2)-8*s(-1)+8*s(1)-s(2))/(12*h)
    exact=pi/2*float(sum(deriv))
    assert abs(fd-exact)<2e-8
    print("radii",list(map(str,rr)),"A' sum",sum(deriv),
          "all four deficits pi/2, action slope",f"{(0.0 if abs(fd)<2e-8 else fd):.7f}")
    return sum(deriv)

assert test([F(2),F(2),F(1,2),F(1,2)])==0
assert test([F(3),F(1,3),F(4,3),F(3,4)])==0
assert test([F(2)]*4)==3
print("Two stationary tests and a nonstationary control passed.")
