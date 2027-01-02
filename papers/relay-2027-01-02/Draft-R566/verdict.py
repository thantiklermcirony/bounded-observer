"""Exact arithmetic for the M1, M2 and M3 audit. Standard library only."""
from fractions import Fraction as F
from itertools import product
if not __debug__:raise RuntimeError("Enable assertions")

# Unit spacing, length six. Entries are integer multiples of pi/3.
four_sin2_half=(0,1,3,4,3,1)
u,v=(3,0,0),(2,2,1)
assert sum(i*i for i in u)==sum(i*i for i in v)==9
omega2=lambda n:sum(four_sin2_half[i] for i in n)
assert (omega2(u),omega2(v))==(4,7)
print("M1  |k|=pi, axis vs (2,2,1): squared frequencies 4 and 7.")
print("M1  Leading relative errors divided by (a|k|)^2: axis -1/24, body diagonal -1/72.")
assert sum(F(1,3)**2 for _ in range(3))/24==F(1,72)

# Conventional all-left-handed hypercharges in units 1/6.
# name, multiplicity, 6Y, 3(B-L), SU3^3, SU3 index times two incl. spectators,
# SU2 index times two incl. spectators.
sm=[("Q",6,1,1,2,2,3),("u^c",3,-4,-1,-1,1,0),("d^c",3,2,-1,-1,1,0),
    ("L",2,-3,-3,0,0,1),("e^c",1,6,3,0,0,0)]
singlet=("n^c",1,0,3,0,0,0)
triplet=("T",3,0,3,0,0,4)
for fields in [sm,sm+[singlet],3*sm,3*sm+3*[singlet],3*sm+[triplet]]:
    N=sum(f[1] for f in fields)
    anomalies=[0]*5
    W=0
    mixed=0
    for name,m,y,l,A,T3,T2 in fields:
        anomalies=[a+d for a,d in zip(anomalies,[A,y*T3,y*T2,m*y,m*y**3])]
        W+=T2
        X=F(5*l-2*y,3)
        assert X.denominator==1 and X%4==1
        mixed+=T2*X
    assert anomalies==[0]*5 and W%2==0 and mixed%4==0
    print(f"M2  Weyl={N} sterile={sum(f[0]=='n^c' for f in fields)} triplets={sum(f[0]=='T' for f in fields)} local={anomalies} Witten={W%2} extra mod16={N%16}")
assert (3*15+3)%16==0 and (15%16)!=0
assert sorted((-1)**sum(p) for p in product([0,1],repeat=3))==[-1]*4+[1]*4
print("M2  Naive continuous Brillouin torus: 4 positive, 4 negative.")
for L in (5,6):
    allowed=[p for p in product([0,1],repeat=3) if all((k*L)%2==0 for k in p)]
    assert len(allowed)==(1 if L%2 else 8)
    print("M2  Periodic side",L,"exact sampled corners",len(allowed))

def parts(q,r=1):
    if not q:yield ()
    for i in range(r,q+1):
        for v in parts(q-i,i):yield (i,)+v
def E(part,N):
    q=sum(part)
    k=len(part)
    s=sum(x*x for x in part)
    return F(3,2)*(q*q-s)+(s-k)+2*N*(F(s-k,4)+k-1)
def g(n,N):
    return F(N-1,2)*n+F(3*N-2,2*n)
def optimum(q,N):
    scores={p:E(p,N) for p in parts(q)}
    return {p for p,e in scores.items() if e==min(scores.values())}
all6=list(parts(6))
assert len(all6)==11
for N in range(2,101):
    assert E((3,2,1),N)==44+F(19*N,2)
    assert E((2,2,2),N)==45+F(17*N,2)
    assert E((3,2,1),N)-E((2,2,2),N)==N-1
    assert optimum(6,N)=={(2,2,2)}
    assert g(3,N)-g(2,N)==F(3*N-4,12)
    for p in all6:
        assert E(p,N)==54-2*N+sum(x*g(x,N) for x in p)
    for n in range(1,31):
        assert g(n,N)-g(2,N)==F((n-2)*(2*n*(N-1)-3*N+2),4*n)
assert optimum(5,2)=={(1,2,2),(2,3)}
print("M3  q=6, all 11 partitions at N=2..100. Unique minimum (2,2,2), gap to (1,2,3) N-1.")
print("M3  q=5, N=2. Tied exponents for (1,2,2) and (2,3).")
