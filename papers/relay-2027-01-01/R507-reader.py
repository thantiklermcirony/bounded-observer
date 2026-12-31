"""Exact branch calculations. Keep the adjacent Draft-R507 directory intact."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent/'Draft-R507'))
from Mixed import seeds, trace, jordan
from Occupied import pad, infer, oracle


def scale(x,k):
    return tuple(tuple((a*k,b*k) for a,b in row) for row in x)


def densities(xs):
    return [scale(x,F(1,trace(x))) for x in xs]


def branch(x,y,eta,r):
    t,w = trace(y),trace(x)
    j = jordan(x,y)
    return tuple(tuple(tuple((t*a+w*b+r*eta*c)/4 for a,b,c in zip(X,Y,J))
                       for X,Y,J in zip(A,B,C)) for A,B,C in zip(x,y,j))


def duplicate(x,q):
    return scale(pad([x],0,q)[0],F(1,q))


xs = seeds(3)
def leaves(w):
    return 1 if type(w)==int else leaves(w[0])+leaves(w[1])


exact = oracle(xs)
assert infer(2,exact)[:3]==(3,9,True)
for q in [2,3]:
    noisy = lambda w: exact(w)*F(1,q)**(leaves(w)-1)
    large = oracle(pad(xs,0,q))
    a = infer(2,noisy)
    b = infer(2,large)
    assert a==b and a[:3]==(3*q,9,False) and F(a[0],q)==3
    print(f"q={q}: same apparent k={a[0]}, r={a[1]}, corrected small k=3")
    X,Y = densities(xs)
    count = 0
    for eta in [F(1,q),F(1,2*q)]:
        for path in product([-1,1],repeat=4):
            x,xq = X,duplicate(X,q)
            previous = 1
            for r in path:
                # Next state depends on the previous sign.
                y = Y if previous==1 else X
                x = branch(x,y,eta,r)
                xq = branch(xq,duplicate(y,q),q*eta,r)
                assert xq==duplicate(x,q) and trace(x)==trace(xq)
                previous = r
                count += 1
    print(count,"exact reported-branch comparisons passed")


def moments(u,v,p):
    return [p*u**k+(1-p)*v**k for k in range(5)]


def recover(ms):
    _,a,b,c,d = ms
    s = (c-a*b)/(b-a*a)
    t = s*a-b
    assert d==s*c-t*b
    return s,t


u,v = F(4,5),-F(3,5)
A,B = [moments(u,v,p) for p in [F(2,3),F(3,4)]]
assert recover(A)==recover(B)==(u+v,u*v)
slope = (A[2]-B[2])/(A[1]-B[1])
assert slope==u+v and slope*A[1]-A[2]==u*v
a=moments(F(1,2),-F(1,2),F(1,2))
b=moments(F(1,4),-F(1),F(4,5))
assert a[:3]==b[:3] and a[3]==0 and b[3]==-F(3,16)
for p in [F(1,2),F(5,9),F(1)]:
    for eta in [F(1,2),F(1)]:
        assert moments(eta,-eta,p)[2]==eta**2
print("Repeat products 1/4 vs 1. Bias calibration and fourth-moment test passed.")
risk=F(5,8)**7
assert risk<F(38,1000)
print("Chance of seven agreements under the smaller noisy model:",risk)
