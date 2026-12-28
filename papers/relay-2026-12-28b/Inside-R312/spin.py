"""R312. Verify continuity as local Pauli operators, then sum the vacuum transitions.
Python 3.12 standard library. Binary fractions in the operator check are exact.
"""
from collections import defaultdict
from itertools import product
from math import pi, sin, isclose
from cmath import exp
from fractions import Fraction as F
from random import Random

ZERO = (0,0,0)
AXES = range(3)

def step(r, i, a=1):
    return tuple(x + (a if j == i else 0) for j, x in enumerate(r))

def spin(r, i, p):
    return {((r+(i,),p),):1}

def combine(*args):
    total = defaultdict(complex)
    for coef, op in args:
        for word, v in op.items():
            total[word] += coef*v
    return {w:v for w,v in total.items() if v}

def times(a,b):
    tmp = defaultdict(complex)
    for u,x in a.items():
        for v,y in b.items():
            z = x*y
            chars = dict(u)
            for key,j in v:
                i = chars.get(key)
                if not i:
                    chars[key] = j
                elif i==j:
                    del chars[key]
                else:
                    z *= 1j if i+j in ('XY','YZ','ZX') else -1j
                    chars[key] = next(a for a in 'XYZ' if a not in (i,j))
            tmp[tuple(sorted(chars.items()))] += z
    return {w:v for w,v in tmp.items() if v}

def move(op, i, a):
    return {tuple((step(r[:3],i,a)+(r[3],),p) for r,p in w):v for w,v in op.items()}

def diff(op,i,side=1):
    return combine((side,move(op,i,side)),(-side,op))

def lap(op,axis=None):
    return combine(*[(-1,diff(diff(op,i),i,-1)) for i in (AXES if axis is None else (axis,))])

def add(ops):
    return combine(*[(1,op) for op in ops])

def unit(i,a,b):
    def site(j,s):
        return spin(step(ZERO,i,j),i,s)
    if a==b:
        return combine((0.5,{():1}),(-0.5,site(a,'Z')))
    op = combine((0.5,site(a,'X')),(-0.5j,site(a,'Y')))
    for j in range(min(a,b)+1,max(a,b)):
        op = times(op,site(j,'Z'))
    return times(op,combine((0.5,site(b,'X')),(0.5j,site(b,'Y'))))

def base(m,i,power):
    # exp(i*l*u+i*j*d/2) with u=(p'+p)/2, d=p'-p.
    terms = [(0,0,m+2)] + [(l,j,-0.5) for l,j in product((-1,1),repeat=2)]
    for _ in range(power):
        terms = [(l+r,j,v*(-1j*r)) for l,j,v in terms for r in (-1,1)]
    arg = []
    for l,j,v in terms:
        r = power%2-j
        assert (r-l)%2 == 0
        arg.append((v,unit(i,(r-l)//2,(r+l)//2)))
    return combine(*arg)

def full(m,c,g=1):
    # Independent definition from the nearest-neighbour spin Hamiltonian.
    onsite = [combine((m+2,unit(i,0,0)),(-1,unit(i,0,1)),(-1,unit(i,1,0))) for i in AXES]
    def relocated(r):
        op=onsite[r[3]]
        for i in AXES:
            if r[i]:
                op=move(op,i,r[i])
        return op
    def dot(op):
        sites = {r for w in op for r,p in w}
        relevant = sites | {step(r,r[3],-1) for r in sites}
        h = add(relocated(r) for r in relevant)
        return combine((1j,times(h,op)),(-1j,times(op,h)))
    x = add(spin(ZERO,i,'X') for i in AXES)
    dx = dot(x)
    ddx = dot(dx)
    rho = combine((1,add(base(m,i,0) for i in AXES)),(g,lap(x)))
    flow = [combine((1,base(m,i,1)),(g,diff(dx,i))) for i in AXES]
    stress = {}
    for i,j in product(AXES,repeat=2):
        if i==j:
            stress[i,i] = combine((1,base(m,i,2)),(-g,ddx),(-c,lap(x)),(c,lap(x,i)))
        else:
            stress[i,j] = combine((-c,diff(diff(x,i),j)))
    assert all(stress[i,j]==stress[j,i] for i,j in stress)
    assert all(not v.imag for o in [rho,*flow,*stress.values()] for v in o.values())
    assert not add([dot(rho)]+[diff(flow[i],i,-1) for i in AXES])
    for i in AXES:
        assert not add([dot(flow[i])]+[diff(stress[i,j],j,1 if i==j else -1) for j in AXES])
    return rho,flow,stress

def projected(op,k,half=()):
    # On the all-up vacuum retain all patterns. Discard the vacuum offset.
    out = defaultdict(complex)
    for word,v in op.items():
        flipped = tuple(r for r,p in word if p!='Z')
        out[flipped] += v * (1j)**sum(p=='Y' for r,p in word)
    amp = [0j]*3
    for state,v in out.items():
        if not state or not v:
            continue
        assert len(state)==1
        r, = state
        ph = sum(k[i]/2 for i in half)-sum(k[i]*r[i] for i in AXES)
        amp[r[3]] += v*exp(1j*ph)
    return amp

def check(operators,m,c,g,k):
    rho,flow,stress = operators
    q = [2*sin(z/2) for z in k]
    t = sum(p*p for p in q)
    assert t>0
    energy = [m+p*p for p in q]
    r = projected(rho,k)
    j = [projected(flow[i],k,(i,)) for i in AXES]
    s = {(a,b):projected(stress[a,b],k,() if a==b else (a,b)) for a,b in stress}
    cost=0
    for i,E in enumerate(energy):
        assert abs(r[i]-g*t)<1e-10
        assert abs(E*r[i]-sum(q[a]*j[a][i] for a in AXES))<1e-10
        for a in AXES:
            assert abs(E*j[a][i]-sum(q[b]*s[a,b][i] for b in AXES))<1e-10
        trace = sum(s[a,a][i] for a in AXES)
        assert abs(trace-(3*g*E**2-2*c*t))<1e-10
        cost -= 2*(r[i]*trace.conjugate()).real/(t*E)
    predicted = -6*g*g*(3*m+t)+4*g*c*t*sum(1/E for E in energy)
    assert isclose(cost,predicted,rel_tol=2e-11,abs_tol=1e-10)
    return cost

rng = Random(312)
for m,c,g in [(1,0,1),(1,3,1),(0.25,0.5,1),(0.125,-3,0.25)]:
    operators = full(m,c,g)
    for _ in range(48):
        k = [rng.randrange(-11,12)*2*pi/24 for i in AXES]
        check(operators,m,c,g,k)
    cost = [check(operators,m,c,g,step(ZERO,i,pi/3)) for i in AXES]
    print('m,c,g',m,c,g,'full operator continuity OK. 48 pitches and three axes. C', *(f'{x:.6f}' for x in cost))
    if m==1:
        assert all(abs(x-(-24+10*c))<1e-10 for x in cost)

def slopes(t,m,c):
    # Homogeneous response removed. Coefficients of PP, PQ, QQ per t.
    energies = (m+t,m,m)
    pp = -sum(t/E for E in energies)
    mixed = -2*sum((3*E*E-2*c*t)/E for E in energies)
    qq = -sum((3*E*E-2*c*t)**2/E for E in energies)/t+27*m**3/t
    return pp,mixed,qq

print("Axial fundamental, m=t, c=1/2. Homogeneous term subtracted.")
print("side          PP          PQ          QQ")
for N in [12,24,48,96,192,384,768]:
    t = 4*sin(pi/N)**2
    pp,pq,qq = slopes(t,t,0.5)
    print(f"{N:4d} {pp:11.7f} {pq:11.7f} {qq:11.7f}")
    assert abs(pp+2.5)<1e-12 and abs(pq-5+24*t)<1e-12
    assert abs(qq+2.5-24*t+63*t*t)<1e-12

for i in range(1,221):
    m,t,c = [F(rng.randint(1,50),rng.randint(1,50)) for _ in range(3)]
    a,b,d = slopes(t,m,c)
    _,b0,_ = slopes(t,m,0)
    assert b-b0 == -4*c*a
    assert b*b <= 4*a*(d-27*m**3/t)
    # c needed to counterfeit an arbitrary finite mixed observation
    target = F(i-110,11)
    fit = (b0-target)/(4*a)
    assert slopes(t,m,fit)[1] == target
print("220 rational cases. Exact clock-square diagnostic and arbitrary mixed fits passed.")
