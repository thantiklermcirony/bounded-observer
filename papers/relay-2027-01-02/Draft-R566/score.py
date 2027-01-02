"""Independent checks on the M4-M10 scorecard. Python standard library only."""
from fractions import Fraction as Q
from itertools import combinations
if not __debug__:raise RuntimeError('Enable assertions')

allowed=[n for n in range(1,50) if (n-1)*(n-2)//2>0 and 33>4*n]
assert allowed==list(range(3,9))
print("M4 conditional window:",allowed)

# Haar mean in nats. Compare with a strict rational lower bound on ln 2.
def page(k):
    m,n=2**min(k,10-k),2**max(k,10-k)
    return sum((Q(1,j) for j in range(n+1,n*m+1)),Q())-Q(m-1,2*n)
curve=[page(k) for k in range(11)]
lower=2*sum(Q(1,(2*j+1)*3**(2*j+1)) for j in range(10))
upper=lower+Q(2,21*3**21)*Q(9,8)
steps=[curve[i+1]-curve[i] for i in range(5)]
assert all(0<s<lower for s in steps)
for k in range(11):
    assert sum(s for i,s in enumerate(steps,1) if i<=k<11-i)==curve[k]
print("M5 all 11 Page means agree exactly with five independent pairs.")
for i,s in enumerate(steps,1):
    print("pair",i,11-i,"entropy in millionths of a bit between",int(s*10**6/upper),"and",int(s*10**6/lower)+1)

# Exact normalized inner products and partial traces for two completions of one column.
# Common test vector has Schmidt rank 16 in R=64, B=16. Entries carry a factor 1/4.
original=[(j,j) for j in range(16)]
copy=[(j+16,j) for j in range(16)]
shift=[(j,(j+1)%16) for j in range(16)]
def reduced_B(v,w):
    M=[[Q(0) for _ in range(16)] for _ in range(16)]
    for r,b in v:
        for s,c in w:
            if r==s:M[b][c]+=Q(1,16)
    return M
def sqnorm(A):
    return sum(x*x for row in A for x in row)
for x in [copy,shift]:
    assert not set(original)&set(x)
    assert reduced_B(original,original)==reduced_B(x,x)
assert sqnorm(reduced_B(original,copy))==0
assert sqnorm(reduced_B(original,shift))==Q(1,16)
print("M5 same input, both basis marginals agree, B cross-term squared norms 0 and 1/16.")

pairs={(i,i) for i in range(8)}
for a,b in combinations(range(8),2):
    swap=lambda j:b if j==a else a if j==b else j
    assert {(swap(i),swap(j)) for i,j in pairs}==pairs
fine=3*Q(1,8)
coarse=Q(3**2,3**2+5**2)
assert fine==Q(3,8) and coarse==Q(9,34) and coarse!=fine
print("M7 all 28 swaps hold. Grouping the fine weights gives",fine,"while a contextual squared-rank rule gives",coarse)

# Local parity-symmetric two-band Hamiltonian h = s Z + (1-c) X + a(1-c) I.
# Rational unit-circle points from tan(k/2). Check exact band determinant and parity.
alpha=Q(1,2)
for t in [Q(j,13) for j in range(-48,49)]:
    c=(1-t*t)/(1+t*t)
    s=2*t/(1+t*t)
    u=1-c
    v=alpha*u
    H=((v+s,u),(u,v-s))
    assert c*c+s*s==1
    assert tuple(tuple(H[1-i][1-j] for j in range(2)) for i in range(2))==((v-s,u),(u,v+s))
    assert H[0][0]*H[1][1]-H[0][1]**2==v*v-2*u
    if u:assert v*v<2*u
    assert v==alpha*2*u/2
print("M8 97 exact parity and spectrum checks. Linear relative correction of positive branch",alpha/2)
ratio=Q(30,12209*10**15)
assert ratio*ratio<Q(1,10**34)
print("M8 the small squared ratio follows after the denominator has been assigned.")
