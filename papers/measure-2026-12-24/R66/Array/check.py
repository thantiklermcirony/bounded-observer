"""Signal and preparation cost cross-checks. No gravitational claim about other sensors."""
from math import sqrt,pi,sin,cos,exp,log1p
from itertools import product
import cmath
import random
rng=random.Random(8837)

def route(n):
    shape=(n,n,n)
    seed=(0,0,0)
    nodes=set(product(range(n),repeat=3))
    layers=[]
    for i in range(3):
        for r in range(n-1):
            layer=[(p,tuple(x+int(l==i) for l,x in enumerate(p))) for p in nodes
                   if p[i]==r and sum(p[i+1:])==0]
            assert len(set(v for uv in layer for v in uv))==2*len(layer)
            layers.append(layer)
    for j in (-1,0,1):
        q={v:0 for v in nodes}
        q[seed]=j
        for layer in layers:
            for a,b in layer:
                assert q[b]==0 and q[a]==j and sum(abs(x-y) for x,y in zip(a,b))==1
                q[b]=q[a]
        assert len(q)==n**3 and set(q.values())=={j}
        for layer in layers[::-1]:
            for a,b in layer:
                assert q[b]==q[a]
                q[b]=(q[b]-q[a])%3
        assert q[seed]==j and sum(abs(v) for v in q.values())==abs(j)
    assert len(layers)==3*(n-1)
for n in range(1,14): route(n)
print('Three coherent labels, disjoint edges, nearest neighbors, exact uncompute for side 1 through 13.')

# Overlapping dependency cones: Yi = sign of sum of three adjacent independent signs.
def char(n,t):
    prob=1/2**(n+2)
    return sum(cmath.exp(1j*t*sum(1 if sum(inputs[i:i+3])>0 else -1 for i in range(n)))
               for inputs in product((-1,1),repeat=n+2))*prob
for n in range(1,13):
    B=min(n,5)
    t=.01/B
    assert abs(char(n,t))>=exp(-20*n*B*t*t)
print('12 overlapping-cone examples obey the small-phase overlap bound.')
# Classical blocks and the coherent threshold
for N in (1,8,125,512,4096):
    t=2*pi/(3*N)
    for l in (1,2):
        assert abs((1+2*cos(N*t*l))/3)<1e-14
    x=[cos((2*rng.random()-1)*N*.9*t) for _ in range(200)]
    a=cos(.9*N*t)
    assert all(z*z<=(1+a)*z-a+1e-14 for z in x)
print('Threshold equality and 1000 subcritical moment inequalities passed.')
# Quantify three preparation regimes for the specified e, lambda and fixed coupling.
e=2**-12
lam=2**-60
N=512**3
t=2*pi/(3*N)
print('One finite array. Side per block   number of blocks    local pre-layers   ideal adjacent overlap')
for n in (1,4,16,64,128,256,512):
    m=n**3
    blocks=N//m
    # Independent copies of equally weighted logical three-state probes.
    f=(1+2*cos(m*t))/3
    if n<512:
        overlap=exp(blocks*log1p(-4*sin(m*t/2)**2/3))
    else: overlap=abs(f)
    print('%4d %28d %20d         %.12f'%(n,blocks,3*(n-1),overlap))
print('Ideal independent-overlap upper bound on advantage via sd(J): %.8g'%(t*sqrt(2*N/3)))
for sd,what in [(sqrt(2*N/3),'Equal-weight independent'),(sqrt(N),'All product')]:
    p=1/3+(2/3)*(1+52000*e**2)*t*sd
    print('%s success bound including phase error: %.12f'%(what,p))
    assert p<.333455
for s in [0,.25,.5,.75,1]:
    alpha=8/(3+s)
    assert abs(8-alpha*(3+s))<1e-14
    if s<1: assert 4-alpha*(1+s)>0
print('Power-counting checks passed. Ideal packet timing and the actual phase bound are checked separately.')
