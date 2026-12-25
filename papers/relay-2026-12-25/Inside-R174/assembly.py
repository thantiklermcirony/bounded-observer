"""R174. Finite reassembly, reference comparisons and controls in rational arithmetic."""
from fractions import Fraction as Q
from itertools import product
from random import Random

rng = Random(174)
def plus(x,y):
    return tuple(a+b for a,b in zip(x,y,strict=True))
def scale(t,x):
    return tuple(t*a for a in x)
def sub(x,y):
    return plus(x,scale(-1,y))
def dot(p,x):
    return sum(a*b for a,b in zip(p,x,strict=True))
def mid(x,y):
    return scale(Q(1,2),plus(x,y))
def total(xs):
    acc=scale(0,xs[0])
    for x in xs:
        acc=plus(acc,x)
    return acc

def gather(points):
    x=points[0]
    a=scale(Q(1,len(points)),total(points))
    route=[]
    for y in points[1:]:
        z=sub(plus(x,y),a)
        assert mid(x,y)==mid(z,a)
        route.append((x,y,z))
        x=z
    assert x==a
    for p,q,z in reversed(route):
        assert x==z and mid(p,q)==mid(x,a)
        x=p
    assert x==points[0]
    return a,len(route)

moves=0
for dim,n in product((1,2,3,7),range(1,65)):
    xs=[tuple(Q(rng.randrange(-13,14),rng.randrange(1,6)) for j in range(dim)) for i in range(n)]
    a,m=gather(xs)
    moves+=m
    rng.shuffle(xs)
    assert gather(xs)==(a,n-1)
print(f'256 racks, dimensions 1/2/3/7, sizes 1 to 64. {moves} paired moves, reversed and permuted.')

# Example of a separated fixed-momentum family, with quadratic energy and oblique K.
K=lambda p:(2*p[0]+p[1],p[0]+3*p[1])
zero=(Q(0),Q(0))
a=(Q(4,7),Q(-2,3))
def draw():
    return tuple(Q(rng.randint(-8,8),rng.randint(1,5)) for _ in range(2))
def square(p,mu):
    return dot(p,K(p))+mu
def leg(p,q):
    return 2*dot(q,K(p))+dot(q,K(q))
for j in range(250):
    p,q=draw(),draw()
    s,t=Q(j,249),Q(j+1,249)
    h=K(scale(-1,plus(a,scale(t,p))))
    for v,w in ((scale(s,p),plus(a,scale(t-s,p))),(scale(t,p),a)):
        assert plus(plus(K(v),K(w)),h)==zero
    b=draw()
    assert leg(b,p)+leg(plus(b,p),q)==leg(b,q)+leg(plus(b,q),p)
    for mu in (0,Q(5,7),11):
        assert square(plus(p,q),mu)-square(p,mu)==leg(p,q)
print('500 transfers, 250 oblique rectangles and 750 squared-energy legs matched.')
# Add an antisymmetric part to the candidate K and evaluate both integrations.
skew=lambda p:(K(p)[0]+p[1],K(p)[1]-p[0])
def cost(p,q):
    return 2*dot(q,skew(p))+dot(q,skew(q))
p,q=(1,0),(0,1)
gap=cost(a,p)+cost(plus(a,p),q)-cost(a,q)-cost(plus(a,q),p)
assert gap==-4
print('Skew perturbation, path gap =',gap)

# Opposing rays. Initial sites 0 and 8. Rest support at 4.
def read(c,w,m):
    return (1-c*c*w)/(1+c*w+m)
for i in range(1,41):
    c=Q(i,10)
    for m in (0,2,8):
        xs=[(Q(0),)]*10+[(Q(8),)]*i+[(Q(4),)]*(10*m)
        ys=[(Q(1),)]*10+[(8-c,)]*i+[(Q(4),)]*(10*m)
        assert gather(ys)[0][0]-gather(xs)[0][0]==read(c,1,m)
        assert read(c,1/(c*c),m)==0
print('120 energy rack comparisons. A species-dependent weight hides every speed mismatch.')
print('At speed 2, energy / adjusted / energy with 12 support units:',
      *(read(Q(2),w,m) for w,m in [(1,0),(Q(1,4),0),(1,12)]))
print('PASS')
