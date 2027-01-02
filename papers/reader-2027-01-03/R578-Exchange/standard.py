"""Energy-preserving permutations. Probabilities in quarters, gap h=1 and m=2."""
from fractions import Fraction as F

states = [(a,b) for a in range(3) for b in range(2)]

def swaps(s):
    if s == 0:
        return [((2,0),(1,0)), ((0,1),(1,1))]
    k = int(s < 0)
    return [((0,1-k),(1,k)), ((1,1-k),(2,k))]

cov = {}
for s in [-1,0,1]:
    def energy(x):
        j,k = x
        return 2 + s*(j-1) + k
    U = {x:x for x in states}
    for i,j in swaps(s):
        U[i],U[j] = j,i
    assert set(U.values()) == set(states)
    assert all(energy(x) == energy(U[x]) for x in states)
    src = [(i,j) for i,j in states if i != 1]
    out = sorted(U[x] for x in src)
    assert [sum(i == a for i,j in out) for a in range(3)] == [1,2,1]
    assert sum(j for i,j in out) == 2
    def moment(dist):
        return F(sum((2+s*(i-1))**2 for i,j in dist),4)
    cov[s] = F(sum(s*(i-1)*j for i,j in out),4)
    assert moment(src)-moment(out) == 2*cov[s]
    print("s",s,"output labels each 1/4",out,"energy covariance",cov[s])
assert cov[-1]-2*cov[0]+cov[1] == F(1,2)
print("Both marginals matched at all three settings. Exact squared speed difference 1/2.")
