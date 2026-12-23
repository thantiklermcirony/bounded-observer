"""Quantum sign messages in the fixed-background benchmark.
Arb enclosures and exact fractions precede independent floating-point checks.
"""
from fractions import Fraction as R
from math import comb
from itertools import product, combinations
from flint import arb as A, ctx
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec=240
one=A(1)
pi=A.pi()
def fmt(x):
    return x.str(20)
def ball(r):
    return A(r.numerator)/r.denominator
def direct(n):
    return R(9216**2*(4*n*n+1),4*n**3*((4-n*n)*(16-n*n)*(36-n*n))**2)
ab=[(2,R(87,32),R(153,8)),(4,R(609,100),R(117,20)),(6,R(3977,7200),R(29,120))]
def decomposed(n):
    return R(4,n**3)+sum(a*(R(2,n)-R(1,n-d)-R(1,n+d))+
                           b*(R(1,(n-d)**2)-R(1,(n+d)**2)) for d,a,b in ab)
# Common denominator x^3 product_{d=2,4,6}(x^2-d^2)^2 leaves degree at most 14.
assert all(direct(n)==decomposed(n) for n in range(1,30,2))
odd=sum(2*(a/n+b/n**2) for d,a,b in ab for n in range(1,d,2))
even=sum((R(n)+R(1,4*n))*R(w,10)**2 for n,w in ((2,15),(4,6),(6,1)))
assert odd==R(3383,45) and even==R(1513,240)
C=2*pi*(A(3).zeta()*7/2+ball(odd)+pi**2*ball(even))
assert C.rad()<A("1e-60")
# Independent partial sum. For odd n>128 each of the three |d²-n²| > n²/2.
truncated=2*pi*(pi**2*ball(even)+sum(ball(direct(n)) for n in range(1,128,2)))
upper=2*pi*2*(8*9216)**2/(12*128**12)
assert truncated<C<truncated+upper
E=pi**3*R(1512,25).numerator/25
print("240-bit Arb. C =",C.str(53))
print("Odd rational remainder",odd,"even coefficient of pi^2",even)
print("Classical energy per I",fmt(E),"occupation / energy",fmt(C/E))
assert 96*pi<E and C/E<57*one/64

def success(m,N):
    x=(-4*N/m).exp()
    return ((1+(1-x).sqrt())/2)**m
def full_word(target,N):
    lo,hi=0,1
    while success(hi,N)>target:
        lo,hi=hi,2*hi
    while hi-lo>1:
        m=(lo+hi)//2
        if success(m,N)>target: lo=m
        else: hi=m
    assert lo>=1 and success(lo,N)>target>success(hi,N)
    return lo
print("Independent uniform signs. I, target, largest m, success(m), success(m+1)")
for I in (1,2**24):
    N=C*I
    print("Total mean occupation",fmt(N))
    for target in ("0.9","0.99","0.999","0.999999"):
        m=full_word(A(target),N)
        budget=-(m*one/4)*(4*(A(target)**(one/m))*(1-A(target)**(one/m))).log()
        assert budget<N
        print(I,target,m,fmt(success(m,N)),fmt(success(m+1,N)))

beta=one/64*(A(165)/4)**2*5/(8*pi*2**24)
assert 178**2*beta<A('.01')<179**2*beta
print("Conditional local union error bound, m=178",fmt(178**2*beta))
# Poisson staircase for a coded alphabet. Locate strict adjacent tails.
def staircase(N,goal):
    mass=(-N).exp()
    j=0
    Q=one
    while Q-mass>goal:
        Q-=mass
        j+=1
        mass*=N/j
        assert j<2000
    assert Q>goal>Q-mass
    return j,Q,Q-mass
print("Coded alphabet, 99% target. N, k, tail(k), tail(k+1)")
for N in (A(1),A(5),A(10),A(20),C):
    k,top,bottom=staircase(N,A('.99'))
    print(N.str(12),k,fmt(top),fmt(bottom))
# The large N case starts ten standard deviations below N. The omitted
# lower Poisson tail is at most exp(-50) by the exponential moment bound.
N=C*2**24
k=int(float(N-10*N.sqrt()))-1
assert 0<k<N-10*N.sqrt()
mass=(k*N.log()-N-A(k+1).lgamma()).exp()
tail=one
omitted=A(-50).exp()
goal=A('.99')
while tail-mass>goal:
    tail-=mass
    k+=1
    mass*=N/k
assert tail-omitted>goal>tail-mass
print("I=2^24, k",k,"tail(k) >",fmt(tail-omitted),"tail(k+1) <=",fmt(tail-mass))
# Finite coded bound, using a shell cutoff and a random code without replacement.
def brackets(m,M,N,k):
    p=(1-(-2*N/m).exp())/2
    pm=(1-p)**m
    low=A(0)
    for j in range(k):
        low+=pm
        pm*=p*(m-j)/((1-p)*(j+1))
    # For m-J < k the binomial tail is at most 2^m p^(m-k+1).
    tiny=2**m*p**(m-k+1)
    lower=(1-low-tiny)*(1-(M-1)*one/comb(m,k))
    upper=( (A(sum(comb(m,j) for j in range(k)))/M).sqrt()+(1-low).sqrt())**2
    return lower,upper
L,H=brackets(10000,100,A(5),1)
assert L>A('.98') and H>L
print("m=10000, 100 coded labels, N=5. Sufficient success above",fmt(L))
print("Hadamard decoding reaches 99% uniformly in alphabet size if I exceeds",fmt(A(100).log()/C))

# Independent quadrature in the real cosine convention.
x=np.linspace(-np.pi/2,np.pi/2,16385)
F=64*np.pi/5*np.cos(x)**6
coeff=np.array([np.dot(F,np.cos(n*(x+np.pi)))/(2*(len(x)-1)) for n in range(65)])
modes=np.arange(1,65)
assert abs(coeff[0]-2*np.pi)<1.e-11
assert abs(2*np.pi*np.dot(modes+.25/modes,coeff[1:]**2)-float(C))<1.e-9
assert abs(2*np.pi*np.dot(modes**2,coeff[1:]**2)-float(E))<1.e-9
print("Independent cosine quadrature and launch energy check passed.")
# Equal-strength experiment. The character transform routes a normalized
# row into a coordinate unit vector for any of the sixteen messages.
B=np.array([[(-1)**(i&j).bit_count() for j in range(16)] for i in range(16)])
assert np.array_equal(B@B.T,16*np.eye(16))
a=A(5)
suc=one-A(-5).exp()*15/16
rho=(-a*16/15).exp()
cap=(((1+15*rho).sqrt()+15*(1-rho).sqrt())/16)**2
assert success(16,a)<A('.3')<suc<cap
print("N=5, m=16, raw word optimum",fmt(success(16,a)))
print("16 coded labels, routing success",fmt(suc),"all-m upper bound",fmt(cap))
def root(G):
    val,V=np.linalg.eigh(G)
    assert np.min(val)>-1e-12
    return (V*np.sqrt(np.maximum(val,0)))@V.T
def square_root_pass(G):
    return np.mean(np.diag(root(G))**2)
def gram(words,N):
    X=words.astype(float)
    return np.exp(-N*(1-(X@X.T)/X.shape[1]))
def close(x,y):
    assert np.max(np.abs(np.asarray(x)-np.asarray(y)))<1e-10
# Full word Gram calculation and product dual checks (small problems only).
for m in range(1,6):
    words=np.array(list(product([-1,1],repeat=m)))
    N=.63*m
    G=gram(words,N)
    Rg=root(G)
    close(np.diag(Rg),np.full(len(words),Rg[0,0]))
    close(square_root_pass(G),float(success(m,A(str(N)))))
    Y=Rg[0,0]*Rg/len(G)
    for r in Rg:
        assert np.min(np.linalg.eigvalsh(Y-np.outer(r,r)/len(G)))>-1e-12
    close(np.trace(Y),square_root_pass(G))
print("Numerical Gram measurements and dual feasibility for 1 through 5 signs passed.")
# Balanced columns hit the parity-sensitive simplex bound.
for n in range(2,10):
    columns=[list(s) for s in combinations(range(n),n//2)]
    X=-np.ones((n,len(columns)))
    for j,s in enumerate(columns):
        X[s,j]=1
    N=1.71
    G=gram(X,N)
    rho=np.exp(-N*(n*n-n%2)/(n*(n-1)))
    close(G,(1-rho)*np.eye(n)+rho*np.ones((n,n)))
    target=((np.sqrt(1+(n-1)*rho)+(n-1)*np.sqrt(1-rho))/n)**2
    close(square_root_pass(G),target)
print("Optimal balanced sign alphabets for 2 through 9 labels passed.")
# Shell vectors. Check the finite mean-square overlap including the
# distinct-word correction by exhausting a small cube.
m=6
words=np.array(list(product([-1,1],repeat=m)))
for j in range(m+1):
    S=np.array([np.prod(words[:,idx],axis=1) for idx in combinations(range(m),j)]).T
    d=comb(m,j)
    G=S@S.T/d
    close((np.sum(G**2)-2**m)/(2**m*(2**m-1)),(2**m/d-1)/(2**m-1))
    sample=G[:8,:8]
    sq=square_root_pass(sample)
    assert 1-sq<=np.linalg.norm(sample-np.eye(8))**2/8+1e-12
print("Every six-sign parity sector and square-root error estimate passed.")
