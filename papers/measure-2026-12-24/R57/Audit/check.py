"""R57: exact arithmetic on three scalar rods. Standard Python 3 only."""
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled")

I = range(3)
axes = [tuple(Q(i == j) for j in I) for i in I]
zero = (Q(0),)*3
eps = Q(1,4)


def dot(u,v):
    return sum(x*y for x,y in zip(u,v))


def matrix(entry):
    return tuple(tuple(entry(i,j) for j in I) for i in I)


def det(c):
    return sum(c[0][j]*(c[1][(j+1)%3]*c[2][(j+2)%3]
                        - c[1][(j+2)%3]*c[2][(j+1)%3]) for j in I)


def extra(R,v):
    c = matrix(lambda i,j: dot(R[i],R[j])-v[i]*v[j])
    tr = sum(c[i][i] for i in I)
    traceless2 = sum(dot(row,row) for row in c)-tr*tr/3
    return eps*det(c)**2*traceless2/4


def lag(R,v):
    return (dot(v,v)-sum(dot(row,row) for row in R))/2+extra(R,v)


def stencil(f):
    # A rank-one update to the spacetime gradient gives degree <=2 in
    # det C (squared three-volume), and hence degree <=8 in the action.
    y = {j:f(j) for j in range(-4,5)}
    d1 = [0,Q(4,5),Q(-1,5),Q(4,105),Q(-1,280)]
    d2 = [Q(-205,72),Q(8,5),Q(-1,5),Q(8,315),Q(-1,560)]
    return (sum(d1[j]*(y[j]-y[-j]) for j in range(1,5)),
            d2[0]*y[0]+sum(d2[j]*(y[j]+y[-j]) for j in range(1,5)))


for m in range(9):
    assert stencil(lambda x: Q(x)**m) == (int(m==1),2*int(m==2))


def shift(v,u,x):
    return tuple(v[i]+x*u[i] for i in I)


def step(R,z,n,x):
    return matrix(lambda i,j: R[i][j]+x*z[i]*n[j])


def equal(K):
    return matrix(lambda i,j: K*axes[i][j])


def tilted(s,c):
    assert s*s+c*c == 1
    return ((c,s,Q(0)),axes[1],axes[2])


# Uniform bounds valid for all |s| <= delta at unit gradient length.
delta = Q(1,16)
bound = Q(16,15)
assert (1+delta)/(1-delta) < bound**2 and 6 < Q(5,2)**2
low = 4*(1-delta)-32*delta*bound-16*delta**2/(1-delta)
high = Q(16,3)*(1+delta)+32*delta*bound+32*delta**2/(1-delta)
all_grad = 8*(1+delta)+32*Q(5,2)*delta*bound+96*delta**2/(1-delta)
kin = 1-eps*(delta+2*delta**2/(1-delta))
assert low == Q(31,20) and high == Q(119,15)
assert 0 < low < high < 8 and all_grad < 15
assert kin == Q(943,960) and kin-eps*all_grad/4 > 0
print("All-angle bounds at |s| <= 1/16: rank-one bracket",low,"to",high)
print("Full spatial bracket upper",all_grad,"time Hessian lower",kin)

base = Q(2,3)
change = eps*delta**2*(1-delta**2)**2
assert change == Q(65025,67108864)
assert 3*base == (3+1+change)/2-change/2
assert 3*(base-change/6) == Q(3+1,2)-change/2
print("At s = 1/16: increase in q_clock^2 at fixed H =",change)
print("Decrease in H^2 at fixed clock =",change/6)
print("Equal axes K = 1: speed squared T =",1-eps,"L =",1-4*eps/3)

directions = axes + [(Q(3,5),Q(4,5),Q(0)),(Q(-2,3),Q(1,3),Q(2,3))]
count = 0
for K in (Q(1,2),Q(1)):
    R = equal(K)
    assert extra(R,zero) == 0
    for z,n in product(directions,repeat=2):
        assert dot(z,z)==dot(n,n)==1
        q,T = stencil(lambda x: lag(R,shift(zero,z,x)))
        g,negS = stencil(lambda x: lag(step(R,z,n,x),zero))
        assert (q,T,g) == (0,1,-K*dot(z,n))
        assert -negS == 1-eps*K**14*(1+dot(n,z)**2/3)
        count += 1
print(count,"isotropic principal-symbol evaluations by exact interpolation")

count = 0
for m in (32,-32,64):
    # Rational unit vectors with 0 < |s| <= 1/16.
    s,c = Q(2*m,m*m+1),Q(m*m-1,m*m+1)
    R = tilted(s,c)
    assert abs(s) <= delta
    assert extra(R,zero)==eps*s*s*(1-s*s)**2/2
    for z,n in product(directions,repeat=2):
        q,T = stencil(lambda x: lag(R,shift(zero,z,x)))
        g,negS = stencil(lambda x: lag(step(R,z,n,x),zero))
        d = 4*(T+negS)/(eps*(1-s*s)**2)
        assert q==0 and T>=kin and 0 < -negS < T and low <= d <= high
        count += 1
print(count,"tilted causal-speed samples from direct Lagrangian derivatives")

count = 0
for R in [equal(Q(1)),tilted(Q(64,1025),Q(1023,1025))]:
    for v in [zero,(Q(1,7),Q(1,11),Q(-1,13)),(Q(-1,3),Q(1,5),Q(1,9))]:
        q = [stencil(lambda x: lag(R,shift(v,a,x)))[0] for a in axes]
        for n in axes:
            traction = [-stencil(lambda x: lag(step(R,a,n,x),v))[0] for a in axes]
            assert dot(v,traction) == sum(q[i]*dot(R[i],n) for i in I)
            count += 1
print(count,"flux components from exact first variations. All rational checks passed.")
