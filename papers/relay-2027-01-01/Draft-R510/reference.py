"""R510. Exact examples and controls. No laboratory inputs."""
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise SystemExit("Run without -O.")


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def neutral(n):
    return tuple([Q(1,n)]*n)


def join(x,y):
    return tuple(a*b for a,b in product(x,y))


def minus(x,c):
    p = (1-c*dot(x,x))/2
    assert p>0
    z = tuple(a*(1-c*a)/(2*p) for a in x)
    assert min(z)>0 and sum(z)==1
    return z,p


print('Diagonal three-level example. Conditional minus on independent identical inputs.')
for c in (Q(1),Q(3,4)):
    x = (Q(1,6),Q(1,3),Q(1,2))
    m = len(x)
    unit = (Q(1),Q(0),Q(0))
    w = neutral(m)
    beta = c*dot(w,w)
    top = c*dot(unit,unit)
    assert top/beta==m and c*dot(x,w)==beta
    assert c**2*dot(join(w,w),join(x,unit))==beta**2
    assert c**2*dot(join(unit,unit),join(unit,unit))==top**2
    print('scale',c,'  min',beta,'  max',top,'  ratio',top/beta,'  joint minimum',beta**2)
    print('round  self mean  plus probability   spread    expected copies')
    cost = Q(1)
    for k in range(9):
        g = c*dot(x,x)
        spread = max(x)-min(x)
        print(f'{k:3d}   {float(g):.8f}     {float((1+g)/2):.8f}    {float(spread):.7f}  {float(cost):.3f}')
        assert g-beta==c*dot([a-b for a,b in zip(x,w)],[a-b for a,b in zip(x,w)])
        y,p = minus(x,c)
        # Range contracts for this whole family. Compare extrema.
        assert list(y)==sorted(y)
        assert max(y)-min(y) <= spread*(1-c*min(x))
        cost *= 2/p
        x = y

print('Simple dimension choices passing the square test through rank 400')
checks=0
for m in range(2,401):
    single = {m*(m+1)//2,m**2,m*(2*m-1)}
    if m==2:
        # A dimension larger than 5 has square larger than 28.
        single = {3,4,5,6}
    if m==3:
        single.add(27)
    r = m*m
    allowed = {r*(r+1)//2,r*r,r*(2*r-1)}
    passing = [k for k in single if k*k in allowed]
    assert passing==[m*m]
    checks+=len(single)
    if m<=4:
        print('rank',m,'local',sorted(single),'joint',sorted(allowed),'passing',passing)
print(checks,'possibilities checked. See squareSelection for the general arithmetic.')

# A fully distinguished two-letter example with an indefinite pairing.
a,b = (Q(1),Q(0)),(Q(0),Q(1))
def jj(x,y):
    u,v=x
    r,s=y
    return (u*r/2,(u*s+v*r)/2+v*s/4)


for x,y,z in product([a,b],repeat=3):
    assert jj(x,y)==jj(y,x)
    assert jj(jj(x,y),z)==jj(x,jj(y,z))
    for s in (-1,1):
        assert min((u+v)/2+s*w for u,v,w in zip(x,y,jj(x,y)))>=0
assert sum(jj(a,b))==sum(jj(a,a))==Q(1,2)
assert sum(jj(b,b))==Q(1,4)
assert sum(jj((Q(1),Q(-1)),(Q(1),Q(-1))))==-Q(1,4)
print('Indefinite control: neutral a has mean 1/2 but b self-compares at 1/4.')
