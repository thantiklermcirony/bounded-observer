"""Model discrimination designs. No physical data."""
from math import exp, log2, log, sqrt, comb, fsum
from fractions import Fraction
from shares import center, share
from ports import h2

x = [1,9,81]
p = share(x)
d = center(x)
q = share([1,9,d])
print('old', *(round(t,9) for t in p))
print('new reading %.10f'%d,' new',*(round(t,9) for t in q))
a,b = p[1]*q[0], p[0]*q[1]
print('contrast %.9f  informative %.9f  A fraction %.9f'%(a-b,a+b,a/(a+b)))

def residual(t):
    return [p[i]*(sum(1/(1-p[j]+t) for j in range(3) if i!=j)-1) for i in range(3)]
lo,hi = 0.,3.
for _ in range(60):
    t = (lo+hi)/2
    if max(residual(t))+min(residual(t))>0:
        lo = t
    else:
        hi = t
print('best geometric t %.9f  max residual %.9f'%(t,max(residual(t))))
assert max(residual(1.19778))>.0323 and min(residual(1.19780))<-.0323

# Exact null probability and conservative bound on alternative via binomial tails.
m,k,N = 240,141,3000
null = Fraction(sum(comb(m,i) for i in range(k,m+1)),2**m)
power = fsum(comb(m,i)*(a/(a+b))**i*(b/(a+b))**(m-i) for i in range(k,m+1))
capfail = fsum(exp(log(comb(N,i))+i*log(a+b)+(N-i)*log(1-a-b)) for i in range(m))
print('paired design m %d k %d N %d'%(m,k,N))
print('null %.9f  conditional power %.9f  cap miss %.4g  power %.9f'%(
    float(null),power,capfail,power*(1-capfail)))
assert null<Fraction(1,200) and power*(1-capfail)>.99

def minerr(T,bits):
    # Hamming bound on an intervention protocol with a full visible twirl.
    rem = 2**T
    loss = 0
    for k in range(T+1):
        take = min(rem,(2**bits)*comb(T,k))
        loss += take*k
        rem -= take
    assert rem==0
    return Fraction(loss,T*2**T)


for bits in (8,12,16,20,22,23,24):
    e = minerr(24,bits)
    assert 24*(1-h2(float(e)))<=bits+1e-9
    print('twirled T=24, log2 h',bits,'lower error',str(e),'= %.8f'%float(e))
n=500
eps=sqrt(log(100)/(2*n))
lower=float(minerr(24,12))
print('at %d trials 99 percent one-sided Hoeffding width %.7f reject at fewer than %.6f errors'%(
      n,eps,n*(lower-eps)))
