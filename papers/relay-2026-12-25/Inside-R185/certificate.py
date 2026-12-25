"""R185. Rational enclosures for Return, Forget, and the proposed test."""
from fractions import Fraction as F
from math import comb, factorial, isqrt

# A pair of ordered rational endpoints. No platform math functions used for phases.
def plus(x,y):
    return x[0]+y[0],x[1]+y[1]

def scale(x,a):
    return tuple(sorted([x[0]*a,x[1]*a]))

def const(x):
    return x,x

def minus(x,y):
    return plus(x,scale(y,-1))

def show(x,n=10):
    def fmt(y):
        assert type(y) is int
        return ('-' if y<0 else '')+str(abs(y)//10**n)+'.'+str(abs(y)%10**n).zfill(n)
    return '['+fmt(x[0]*10**n//1)+', '+fmt(-(-x[1]*10**n//1))+']'

def atan(q):
    z=sum(F((-1)**k,(2*k+1)*q**(2*k+1)) for k in range(22))
    return z,z+F(1,45*q**45)
pi=minus(scale(atan(5),16),scale(atan(239),4))
assert F(314159,100000)<pi[0]<pi[1]<F(314160,100000)

assert 1+12**3==9**3+10**3==1729
B=[]
for q,b in enumerate([1,3,2],1):
    r=F(3+q,3)
    s=(1+F(3,q))/2
    assert r==2*s/(2*s-1) and 3*(r-1)==q
    h=1+12**(q+3)
    l=9**(q+3)+10**(q+3)
    B.append(F(b*l,h-l))
assert B==[F(16561,4176),F(159049,29928),F(1531441,727272)]
print("Matter baseline terms",*B)
def Q(a,l):
    return 2*B[0]+l+(2*B[1]+6-3*l)/a+(2*B[2]+2*l)/a**2
for l in range(3):
    assert 0<2*B[1]+6-3*l<17 and 0<2*B[2]+2*l<9
    for a in [F(1),F(2)]:
        assert Q(a,l)==Q(a,0)
assert Q(F(9,4),0)>16

# Bounds on derivatives of h=sqrt(q), then 1/h, and d/(2h).
H=[F(6)]
R=[F(1,4)]
for m in range(1,5):
    q=factorial(m)*(17+9*(m+1))
    H.append((F(q)+sum(comb(m,i)*H[i]*H[m-i] for i in range(1,m)))/8)
    R.append(sum(comb(m,i)*H[i]*R[m-i] for i in range(1,m+1))/4)
D=[1]+[factorial(m)*(3+2*(m+1)) for m in range(1,5)]
bound=sum(comb(4,i)*D[i]*R[4-i] for i in range(5))/2
assert H[4]<1000 and Q(F(1),0)<36
N=2048
unit=10**20
lam=165325
def root(q):
    return isqrt(q.numerator*unit**2//q.denominator)

# Integer outward rounding in units 10^(-20).
def ratio(q,d):
    k=root(q)
    v=d*unit**2/2
    assert v<=0
    return v//k,-((-v)//(k+1))

sums=[[0,0] for _ in range(5)]
for i in range(N+1):
    a=1+F(i,N)
    d=(a-1)*(a-2)/a**2
    assert abs(d)<=1
    f=[root(Q(a,l)) for l in range(3)]
    vals=[(x,x+1) for x in f]+[ratio(Q(a,p),d) for p in [F(1,4),F(3,4)]]
    w=1 if i in [0,N] else 2 if i%2==0 else 4
    for pair,x in zip(sums,vals):
        for j in [0,1]:
            pair[j]+=w*x[j]
def integral(i):
    err=lam*(H[4] if i<3 else bound)/(45*N**4)
    return plus(scale(sums[i],F(lam,3*N*unit)),(-err,err))

P0,P1,P2,A,Beta=map(integral,range(5))
assert all(isinstance(x,F) for z in (P0,P1,P2,A,Beta) for x in z)
turns=scale(pi,448)
L=plus(minus(P1,P0),turns)
delta=minus(minus(scale(P1,2),P0),P2)
err=minus(delta,pi)
print("L + 448 pi",show(L))
print("Delta - pi",show(err))
assert F('0.2817')<L[0]<L[1]<F('0.2818')
assert max(map(abs,err))<F('0.00001')
# c_X = (cos(L)+cos(L-(Delta-pi)))/2.
# Both arguments have magnitude <0.282 and cos x >=1-x^2/2.
assert 1-F('0.282')**2/2>F('0.96')
print("Predicted win probability > 0.98")

A=plus(A,turns)
Beta=plus(Beta,turns)
print("Quarter and three-quarter phases modulo 448 pi",show(A),show(Beta))
assert F('1.064')<A[0]<A[1]<F('1.065')
assert F('-0.501')<Beta[0]<Beta[1]<F('-0.500')
def sin_lower(x):
    assert 0<x<pi[0]/2
    return x-x**3/6+x**5/120-x**7/5040
assert F('1.732')**2<3
dt=F('1.732')*sin_lower(F('0.782'))/4
dy=F('1.732')*(sin_lower(F('1.064'))+sin_lower(F('0.500')))/4
assert dt>F('0.30') and dy>F('0.58')
print("Trace distance > 0.30 and absolute Y change > 0.58")
def score(p):
    return sum(comb(40,k)*p**k*(1-p)**(40-k) for k in range(36,41))
false,power=score(F('0.76')),score(F('0.97'))
assert false<F('0.0225') and power>F('0.993')
print("At least 36 of 40. Null bound",show(const(false)),"power bound",show(const(power)))
print("PASS")
