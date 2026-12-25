"""Exact R149 checks. All input is synthetic. No dependencies beyond Python."""
from fractions import Fraction as F
from itertools import permutations, product, combinations


# Integers Z = 4 z and D = 32 d, where d = z - (7 l + u) / 8.
OPTIONS = list(permutations((-6,-3,3,6),3))
TERMS = [(z,8*z-7*l-u) for l,z,u in OPTIONS]
assert len(set(TERMS)) == 24


def certificate(t):
    best = F(10**6)
    for assignment in product(TERMS,repeat=3):
        z,d = zip(*assignment)
        y = [t[i]*d[i] for i in range(3)]
        w = [z[1]-z[2],z[2]-z[0],z[0]-z[1]]
        lower = F(0)
        if any(w):
            lower = F(abs(sum(wi*yi for wi,yi in zip(w,y))),
                      32*sum(abs(wi)*ti for wi,ti in zip(w,t)))
        # E_m >= -1 since E_parent >= 0 on the unit row.
        # For Z_i >= Z_j, q_i-q_j is minimized at this boundary.
        for i,j in permutations(range(3),2):
            if z[i]>=z[j]:
                lower = max(lower,F(y[i]-y[j]-8*(z[i]-z[j]),32*(t[i]+t[j])))
        best = min(best,lower)
    return best


def score(t,labels,mu,nu):
    errs=[]
    for ti,label in zip(t,labels):
        z,d = TERMS[OPTIONS.index(label)]
        assert ti+mu>0
        errs.append(abs(nu-F(z,4)*mu-ti*F(d,32))/ti)
    return max(errs)


for a,b in combinations(range(1,16),2):
    assert score((a,b), ((6,3,-6),(-6,-3,6)), F(a+b,4), F(3*(b-a),16))==0
print('Two scales | 105 exact evasions at ratio 7')
for t,labels,mu,nu,answer in [
  ((1,2,3),[(-3,6,3),(3,6,-6),(-6,3,-3)],F(47,8),F(87,8),F(0)),
  ((1,5,15),[(-6,-3,3),(6,3,-3),(6,3,-6)],F(155,64),F(-345,256),F(21,128))]:
    bound=certificate(t)
    assert bound==answer==score(t,labels,mu,nu)
    print(t,'|',len(TERMS)**3,'assignments | lower bound = achieved error =',bound)
for g1,g2 in product(range(1,9),repeat=2):
    L,R=F(3),F(1)
    a,b=F(g1,3),F(g2,7)
    assert ((g1*L+a-a)/(g2*R+b-b))*((g2*L+b-b)/(g1*R+a-a))==(L/R)**2
print('64 affine-gain swap checks, using matched source and blank subtraction')
