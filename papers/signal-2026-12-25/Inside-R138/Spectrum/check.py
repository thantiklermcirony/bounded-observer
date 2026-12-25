"""Mixed derivatives of the evolution at zero amplitude. No free response supplied."""
from math import cos,sin,sqrt,pi
from fractions import Fraction as Q
from itertools import combinations_with_replacement as pairs
g=Q(1,8)
# Negative third derivatives of V at the origin. All permutations are understood.
v3={'arr':-8*g,'hrr':-16*g,'ahr':-8*g}
gap={'r':0,'a':4,'h':8}
def record(t):
    f='r' if t[0] in 'rl' else t[0]
    j=Q(2)**int(t[1:])
    k={'r':j,'l':-1/j,'a':j-1/j,'h':2*j-1/j}[t[0]]
    w={'r':j,'l':1/j,'a':j+1/j,'h':2*j+1/j}[t[0]]
    assert w*w-k*k==gap[f]
    return f,w,k
roster='r0 r1 r2 l0 l1 l2 a0 a1 a2 h0 h1'.split()
name={record(t):t for t in roster}
extra={record(t):t for t in ['h-1','h2']}
inside=set()
outside=set()
for u,v in pairs(roster,2):
    a,w,k=record(u)
    b,x,y=record(v)
    for c in gap:
        key=''.join(sorted(a+b+c))
        if key not in v3:continue
        for sign in (1,-1):
            W,K=w+sign*x,k+sign*y
            if W<0:W,K=-W,-K
            if not W or W*W-K*K!=gap[c]:continue
            z=c,W,K
            if z not in name:
                outside.add((extra[z],u,v))
            else:
                row=tuple(sorted([name[z],u,v],key=lambda t:(-record(t)[1],t)))
                inside.add(row)
assert len(inside)==9 and outside=={('h-1','l0','a0'),('h2','r2','a2')}
print('Nine internal and two additional sum resonances at mixed order')
print('output inputs  frequency  wave number  cosine-source coefficient')
# Select the sum harmonic, including the case of a spatially constant output.
# Difference harmonics have a different spatial wavenumber up to sign, unless
# one input has k=0. In that case temporal orthogonality separates them.
def overlap(u,v,parent):
    c,W,K=record(parent)
    a,w,k=record(u)
    b,x,y=record(v)
    F=v3[''.join(sorted(a+b+c))]
    assert (w+x,k+y)==(W,K)
    # Mean against cos(K x - W t) over the spacetime torus of side 8 pi.
    # The largest frequency or wave number in the product is < 128/4.
    n=128
    arg=[8*pi*j/n for j in range(n)]
    est=sum(cos(k*r-w*t)*cos(y*r-x*t)*cos(K*r-W*t) for r in arg for t in arg)
    assert abs(2*F*est/n**2-F/2)<1e-12
    print(parent,u,v,W,K,F/2)
for parent,u,v in sorted(inside|outside):
    overlap(u,v,parent)
# A third heavy mode from r2+a2. Causal fundamental solution on its sum harmonic.
# Integrate y''+nu^2 y=S cos(Wt), zero initial data.
W,K=record('h2')[1:]
S=-4*g
def response(t,nu2):
    if nu2==W**2:return S*t*sin(W*t)/(2*W)
    return S*(cos(W*t)-cos(sqrt(nu2)*t))/(nu2-W**2)
print('h2 test at t=2 pi, 10 pi and 50 pi. Three-field, both fourth-branch alternatives')
alts=[7+2*K*K,Q(15,8)+Q(3,2)*K*K]
for i in (2,10,50):
    t=i*pi
    r=[response(t,m) for m in [W*W]+alts]
    assert all(abs(a)<=2*abs(S/(m-W**2)) for a,m in zip(r[1:],alts))
    assert abs(r[0]/t-float(S)/(2*float(W)))<1e-12
    print(i,'pi',' '.join('%.8f'%a for a in r))
