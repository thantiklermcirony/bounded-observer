"""Check load crossings, a finite mesh bound and the published clock scales."""
from fractions import Fraction as F
from math import ceil
from itertools import product

# Quadratic model r(t) = 3/2 + s*t + j*t^2/2. Exact difference at the matched load.
for n in [2,4,12,70]:
    for s,j in product([F(-3,7),F(0),F(1,13)], [F(-1,4),F(1,5)]):
        def phase(t):
            # The arbitrary common clock factor pays for both groups.
            mass=F(3,2)+s*t+j*t*t/2
            dur=lambda x,y:x+t*y
            return -(n*mass-3*n//2)*(dur(1,3)+dur(1,-2)-dur(F(5,2),7))
        def centered(h):
            return (phase(h)-phase(-h))/(2*h)
        h=F(1,37)
        assert (4*centered(h/2)-centered(h))/3==n*s/2
print('24 mass-ratio responses with varied geometry recover N times the slope over two.')

# Exact verification of the two cases of the bound, including zero acceleration.
seen=[0,0]
for M,e,g,L,s in product([F(0),F(1,5),F(3)],[F(0),F(1,1000),F(1,4)],
                         [F(1,100),F(1,2)],[F(1,3),F(1),F(3)],[F(i,10) for i in range(1,40)]):
    if s*s<=e*e+2*M*g or s<=g/L+M*L/2:
        continue
    first=M>0 and (s-e)<=M*L
    t=(s-e)/M if first else L
    assert 0<t<=L and s*t-M*t**2/2>g and s-M*t>=e
    seen[int(first)]+=1
assert min(seen)>0
print('Mesh bound, full interval and slope threshold cases:',*seen)
M,e,g,L=F(1,5),F(1,1000),F(1,100),F(1,3)
limit=g/L+M*L/2
assert limit==F(19,300) and limit**2>e*e+2*M*g
print('Illustrative slope limit',limit)

# Lange et al., arXiv:2010.06620, Table II and annual potential amplitude on page 4.
amp=F(165,10**12)
central,err=[amp*F(i,10**8) for i in (7,45)]
assert (central*10**17,err*10**17)==(F(1155,1000),F(7425,1000))
n=ceil(1/(2*1800*err))
assert 2*1800*(n-1)*err<1<=2*1800*n*err
print('Rescaled seasonal amplitude in 1e-17:',float(central*10**17),'+/-',float(err*10**17))
print('Uniform mesh coverage at illustrative ratio 1800, one quoted error:',n,1800*n)
print('Published sensitivities only. No new data or demonstrated conversion.')
