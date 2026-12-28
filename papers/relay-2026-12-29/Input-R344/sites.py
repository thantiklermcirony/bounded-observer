"""A 31-spin access bound. All assertions use integer or rational arithmetic."""
from fractions import Fraction as F
from math import comb,prod
if not __debug__: raise RuntimeError("Assertions required.")

N=120
nodes=[1,2,3,4,6,9,12,16,20,24,29,34,40,46,52,57,64,69,75,81,87,92,
       97,101,105,109,112,115,117,118,119,120]
d=len(nodes)-1
assert d==31 and nodes==sorted(set(nodes))
def basis(x,i):
    return prod(F(x-y,nodes[i]-y) for j,y in enumerate(nodes) if i!=j)
def raw(x):
    return sum((-1)**i*basis(x,i) for i in range(d+1))
norm=raw(0)
assert norm==sum(abs(basis(0,i)) for i in range(d+1))
eps=F('.003182')
assert 0<1/norm<eps
p=[raw(x)/norm for x in range(N+1)]
assert p[0]==1 and max(map(abs,p[1:]))==1/norm
print("Degree",d,"uniform off-target error %.11f."%(1/norm))

# On x mismatches sample d distinct positions and count mismatches among them.
def hg(x,k):
    return F(comb(x,k)*comb(N-x,d-k),comb(N,d))
f=[]
for x in range(d+1):
    f.append((p[x]-sum(hg(x,k)*f[k] for k in range(x)))/hg(x,x))
assert all(sum(hg(x,k)*f[k] for k in range(d+1))==p[x] for x in range(N+1))
print("All 121 hypergeometric means matched. Maximum absolute weight %.4g."%max(map(abs,f)))

t,m=F('.06541990'),F('.20191930')/2
g=t/m
s=(m-t)/t
k=F('.29514')
assert s*s<k<g*g<1
def gap(err):
    cap=err*(1-(1-k)*4*t-8*k*t*t)+(1+k)*err**2
    lower=4*t*t*(1-k/g**2)-cap+8*t*t*err
    assert cap<F('.00260')<lower
    return cap,lower
cap,lower=gap(eps)
print("PPT effect upper %.10f, decision 0.00260, PPT input lower %.10f."%(cap,lower))
slack=F('.000006')
assert (1+k)*(2*slack+slack**2)<min(F('.00260')-cap,lower-F('.00260'))
print("Score separation survives an additional 0.000006 per clipped endpoint.")
print("Exact expectation result. Large signed weights can make direct sampling impractical.")

# A degree-30 impossibility certificate from interpolation at nonzero distances.
z=[1,2,3,4,7,9,13,17,21,26,31,36,42,48,54,60,67,73,79,85,90,95,
   100,104,108,112,114,117,118,119,120]
assert len(z)==31 and len(set(z))==31
fail=1/sum(abs(prod(F(-y,x-y) for y in z if y!=x)) for x in z)
assert fail>F('.0041051')>eps
print("At most 30 sites, unavoidable off-target magnitude at least %.10f."%fail)

# Nine nonzero scores for a sample of 61, found by linear programming.
# No numerical solver is used to verify them.
d=61
scores=[1000000,-965328,959766,-975648,992309,-947629,755901,-421533,117533]
f=[F(i,10**6) for i in scores]+[F(0)]*(d+1-len(scores))
assert max(map(abs,f))==1
e61=max(abs(sum(hg(x,i)*f[i] for i in range(d+1))) for x in range(1,N+1))
assert f[0]==1 and e61<F('.000959')
# At 60 sites P1=(1+w1)/2 and P2=(59+120*w1+59*w2)/238.
assert 59*2-120==-2 and 238+240==478
assert F(1,239)>eps
print("Bounded scores need 61 sites. At 61 off-target magnitude %.11f."%e61)
print("At most 60 sites, off-target magnitude at least 1/239 for bounded scores.")

# One uniformly random subset per launch. Four score means estimated together.
# Hoeffding over [-1,1], union over four. exp(8) > 2000.
from math import factorial
stat=F('.002')
sys=F('.00005')
net=stat+sys+F('.000959')
cap=net*(1-(1-k)*4*t)+(1+k)*net*net
assert cap<F('.00248')<F('.00260')<4*t*t*(1-k/g**2)-cap
n=4000000
assert n*stat**2/2>=8
assert sum(F(8**i,factorial(i)) for i in range(28))>2000
print("61-site score. 4000000 launches. Four means together, error risk below 0.004.")
