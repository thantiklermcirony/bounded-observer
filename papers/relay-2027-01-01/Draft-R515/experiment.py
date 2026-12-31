"""R515. Sign histories, a control and a finite 12-preparation test. Synthetic."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import comb, exp, log, sqrt
if not __debug__:
    raise RuntimeError("Enable assertions.")


# Real two-level record (t,x,z) denotes (t I + x X + z Z)/2.
def J(a, b):
    t,x,z=a
    u,y,w=b
    return ((t*u+x*y+z*w)/2,(t*y+x*u)/2,(t*w+z*u)/2)


def fork(a,b,s):
    return tuple(((a[0]*y+b[0]*x)/2+s*z)/2 for x,y,z in zip(a,b,J(a,b)))


def history(a,b,c,d):
    table = {}
    for i,j,k in product((-1,1), repeat=3):
        table[i,j,k] = fork(fork(a,b,i),fork(c,d,j),k)[0]
    assert min(table.values()) >= 0 and sum(table.values()) == 1
    m = sum(i*j*k*p for (i,j,k),p in table.items())
    assert m == J(J(a,b),J(c,d))[0]
    return m, (1+m)/2


x,z = tuple(map(Q,(1,1,0))),tuple(map(Q,(1,0,1)))
assert history(x,x,z,z) == (Q(1,2),Q(3,4))
assert history(x,z,x,z) == (Q(3,8),Q(11,16))
print("Four qubit inputs. All 16 histories summed exactly.")
for u in (history(x,x,z,z),history(x,z,x,z)):
    print("Parity mean",u[0],"plus probability",u[1])


# A finite classical rival passing reuse and failing rebracketing.
def fake(x,y):
    a,b=x
    c,d=y
    shift=(a*d+b*c)/4
    return (a*c+shift,b*d+shift)


a,b=(Q(1),Q(0)),(Q(0),Q(1))
for u,v in product((a,b),repeat=2):
    for s in (-1,1):
        assert min((p+q)/2+s*z for p,q,z in zip(u,v,fake(u,v))) >= 0
x1,x2=sum(fake(fake(a,a),b)),sum(fake(a,fake(a,b)))
u1,u2=sum(fake(fake(a,a),fake(b,b))),sum(fake(fake(a,b),fake(a,b)))
assert (x1,x2,u1,u2)==(Q(1,2),Q(3,8),Q(1,2),Q(3,16))
print("Classical two-letter rival: triple means",x1,x2,"four-input means",u1,u2)

s=Q(1,2)
for n in range(1,51):
    assert s==Q(1,n+1) and s*s>0
    s=(s-s*s)/(1-s*s)
print("After 50 identical-input minus steps, remaining bright fraction:",s)

# Twelve points at the vertices of a regular icosahedron.
phi=(1+sqrt(5))/2
points=[]
for r,t in product((-1,1),repeat=2):
    v=(0,r,t*phi)
    for _ in range(3):
        points.append(tuple(x/sqrt(1+phi*phi) for x in v))
        v=v[1:]+v[:1]
ps=[(1-sum(a*b for a,b in zip(x,y)))/4 for x,y in combinations(points,2)]
pmin=(1-1/sqrt(5))/4
assert len(ps)==66 and abs(min(ps)-pmin)<1e-14
assert comb(5,2)==10 < len(points)
tau,err=Q(1,100),Q(1,2000)
assert 5*tau+err/tau==Q(1,10)


def kl(a,b):
    return a*log(a/b)+(1-a)*log((1-a)/(1-b))


m=6000
bad_self=(1-float(err))**m
bad_cross=exp(-2*m*(0.116-0.10)**2)
ideal_miss=66*exp(-m*kl(0.116,pmin))
assert max(bad_self,bad_cross)<.05 and ideal_miss<.001
print("12 probes. Smallest cross-minus rate %.9f." % min(ps))
print("Screen: 0 of 6000 self and >=696 of 6000 cross. Total trials",78*m)
print("A single offending setting bounds false exclusion: self %.8f, cross %.8f."%(bad_self,bad_cross))
print("Ideal failure bound %.10f."%ideal_miss)
print("Synthetic checks passed.")
