"""R190. Rational cross-ratio witness, fixture cancellation and sharp envelope checks."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import sqrt, exp
if not __debug__:
    raise RuntimeError("Assertions required")

def J(z):
    a,b,c,d=z
    return 3*(b-a)*(d-c)/((d-a)*(c-b))

def read(energies,weights):
    return [sum(Q(w)/(x-s) for x,w in zip(energies,weights)) for s in (4,6,8,10)]

f=read([Q(5,4),5],[1,Q(1,16)])
assert f==[Q(-53,176),Q(-83,304),Q(-73,432),Q(-71,560)]
assert J(f)==Q(14993,76433)
print("Latent readings:",*[str(x) for x in f])
print("J =",J(f),"= %.8f"%float(J(f)))
count=0
for a,b,c,d in product(range(-3,4),repeat=4):
    if a*d==b*c or any(c*t+d==0 for t in f):
        continue
    assert J([(a*t+b)/(c*t+d) for t in f])==J(f)
    count+=1
print(count,"invertible fixture cancellations checked.")
z=[10*(t+Q(1,5)) for t in f]
def chord2(i,j):
    return 4*(z[i]-z[j])**2/((1+z[i]**2)*(1+z[j]**2))
assert chord2(0,1)<Q(32,100)**2 and chord2(2,3)<Q(66,100)**2
assert chord2(0,3)>Q(197,100)**2 and chord2(1,2)>Q(160,100)**2
upper=Q(3*52*86,177*140)
assert upper<1 and 16*exp(-4096*.065**2/2)<.003
print("Perturbed |J| at radius .1 bounded above by",upper)

cases=0
for trip in combinations([Q(t,4) for t in range(-20,16,3)]+[11,12,15,21],3):
    for weights in [(1,1,1),(3,1,5),(1,4,7)]:
        q=J(read(trip,weights))
        assert q>1
        if max(trip)<4:
            assert float(q) < ((sqrt(17)+.6)/(1+.6*sqrt(17)))**2
        cases+=1
for x in range(-20,4):
    assert J(read([x],[1]))==1
print(cases,"multilevel gap cases and 24 one-level saturations checked.")
