"""R468. Exact binomial design for two distinct null classes."""
from fractions import Fraction as Q
from math import comb
from itertools import product
def tail(n,k,p):
    a,b=p.numerator,p.denominator
    return Q(sum(comb(n,j)*a**j*(b-a)**(n-j) for j in range(k,n+1)),b**n)

# Channel fidelity grid. Prove the four parity classes form a connected torus graph.
pts=set(p for p in product(range(8),repeat=3) if tuple(x%2 for x in p) in
        [(0,0,0),(1,0,0),(1,1,0),(1,1,1)])
seen=set()
todo=[(0,0,0)]
while todo:
    a=todo.pop()
    if a in seen:continue
    seen.add(a)
    for j,b in product(range(3),[-1,1]):
        t=list(a)
        t[j]=(t[j]+b)%8
        if tuple(t) in pts:todo.append(tuple(t))
assert seen==pts and len(pts)==256
n=24
k=20
false=tail(n,k,Q(51,100))
power=1-len(pts)*(1-tail(n,k,Q(99,100)))
print("Grid",len(pts),"connected settings,",len(pts)*n,"shots, threshold",k,"of",n,"at each.")
print("Error and detection bounds %.9f %.9f"%(float(false),float(power)))
assert false<Q(1,100) and power>Q(99,100)

# Ordinary one-step Fourier-degree test. Every trial included, no postselection.
assert Q(707,1000)**2<Q(1,2)<Q(3,4)**2
lo=(7+4*4*Q(707,1000)/17)/11
assert lo>Q(6968,10000)
q0=Q(7,11)+Q(1,100)
q1=Q(6968,10000)-Q(1,100)
n=3400
k=2267
false=tail(n,k,q0)
power=tail(n,k,q1)
print("Unconditional flip test",n,"shots, threshold",k)
print("Score bounds with noise %.9f %.9f"%(float(q0),float(q1)))
print("Error and detection bounds %.9f %.9f"%(float(false),float(power)))
assert false<Q(1,100) and power>Q(99,100)
print("Passed rational comparisons. Displayed decimals rounded.")
