"""Calibrated paths, optimal axes and weak-contrast limit. No fitted parameters."""
from fractions import Fraction as F
from math import comb,exp,log1p,sqrt,pi,tanh,erfc
from itertools import product
import numpy as np
from scipy.stats import binom

def tree(x,y,k):
    def prob(i,j):
        A,B=x**i*y**j,y**i*x**j
        return F(A+B,2*(x+y)**(i+j)),F(A-B,A+B)
    v=F(2*int(sqrt(x*y)),x+y)
    assert v**2==F(4*x*y,(x+y)**2)
    total=0
    for i in range(k+1):
        j=k-i
        t,z=prob(i,j)
        r,s=prob(i+1,j)
        q,u=prob(i,j+1)
        assert t==r+q and t*z==r*s+q*u and (z-u)/(s-u)==r/t
        assert t*t*(1-z*z)==(v/2)**(2*k)
        total+=t*comb(k,i)
    assert total==1

def mass(n,k,i):
    x,y=(n+1)**2,n**2
    return comb(k,i)*(x**i*y**(k-i)+y**i*x**(k-i))

for n in range(2,16):
    N=n*(n+1)
    for k in range(19):tree((n+1)**2,n**2,k)
    for k in range(2,2*N+1,2):
        mid=mass(n,k,k//2)
        right=mass(n,k,k//2+1)
        assert (right>mid)==(k>=N)
        if k==N:assert F(right-mid,mid)==F(1,2*N*(N+2))
print('Exact path weights, martingale inversion and squared residual identity through 18 signs')
print('Exact even onset and relative excess through n=15 for all even k<=2*n*(n+1)')

def adaptive(n,k):
    x,y=(n+1)**2,n**2
    v,d=2*n*(n+1)/(x+y),(x-y)/(x+y)
    a,b=sqrt((1+v)/2),sqrt((1-v)/2)
    states=np.array([[a,b],[a,-b]])
    total=correct=residual=0.
    for word in product((1,-1),repeat=k):
        weights=np.array([.5,.5])
        z=0.
        for s in word:
            h=np.hypot(d,z*v)
            axis=np.array([[z*v,d],[d,-z*v]])/h
            effect=(np.eye(2)+s*axis)/2
            weights*=np.diag(states@effect@states.T)
            z=(weights[0]-weights[1])/weights.sum()
            assert abs(z-s*h)<1e-12
        total+=weights.sum()
        correct+=weights.max()
        residual+=2*sqrt(weights.prod())
    assert abs(total-1)<1e-12 and abs(residual-v**k)<1e-12
    assert abs(correct-(1+sqrt(1-v**(2*k)))/2)<1e-12

for n in (2,3,6):
    for k in range(1,9):adaptive(n,k)
print('Adaptive projective axes checked on every path, n=2,3,6 through k=8')
print('n        N      A(N)       v^N       N*D      fixed error  adaptive error')
for n in (2,3,4,10,50,200,1000):
    k=n*(n+1)
    q=(n+1)**2/(2*k+1)
    ell=log1p(1/n)
    t=exp(-k*log1p(1/(2*k)))
    err=binom.cdf(k//2-1,k,q)+.5*binom.pmf(k//2,k,q)
    print(f'{n:4d} {k:8d}  {k*ell**2:.7f}  {t:.7f}  {k/(4*k+2):.7f}  {err:.7f}    {(1-sqrt(1-t*t))/2:.7f}')
print(f'limit           1.0000000  {exp(-.5):.7f}  0.2500000  {erfc(1/sqrt(2))/2:.7f}    {(1-sqrt(1-exp(-1)))/2:.7f}')
print('Density at A near 0.5, 1, 2. Max absolute error within |M|<=3')
for n in (3,10,30,100,300):
    errors=[]
    for goal in (.5,1,2):
        ell=log1p(1/n)
        k=round(goal/ell**2)
        A=k*ell**2
        p=(1+tanh(ell))/2
        j=np.arange(max(0,int(k*(1-3*ell)/2)),min(k,int(k*(1+3*ell)/2))+1)
        M=(2*j-k)/(k*ell)
        gauss=np.sqrt(A/(2*pi))*np.exp(-A*(M*M+1)/2)*np.cosh(A*M)
        dens=(binom.pmf(j,k,p)+binom.pmf(j,k,1-p))*k*ell/4
        errors.append(np.max(abs(dens-gauss)[abs(M)<=3]))
    print(f'n={n:3d}',*(f'{v:.7f}' for v in errors))
    if n==300:assert max(errors)<1e-5

# Concealed intervention. Distinguish a reversal from a sham.
def adv(p,r):
    return sum((1 if 2*j>r else -1 if 2*j<r else 0)*comb(r,j)
               *p**j*(1-p)**(r-j) for j in range(r+1))

def path_tv(p,k,j):
    def word(u,v):
        return p**u*(1-p)**(v-u)
    def weight(u,v,rev):
        return (word(u,j)*word(k-j-v if rev else v,k-j)
              +word(j-u,j)*word(v if rev else k-j-v,k-j))/2
    return sum(comb(j,u)*comb(k-j,v)*abs(weight(u,v,0)-weight(u,v,1))
               for u in range(j+1) for v in range(k-j+1))/2

def near_odd(k):
    return (k//2 if k%4 else k//2-1) if k%2==0 else k//2
p=F(16,25)
v=F(24,25)
a=[adv(p,j) for j in range(31)]
for k in range(2,31):
    j=near_odd(k)
    assert a[j]*a[k-j]==max(a[t]*a[k-t] for t in range(1,k))
    assert max((1-v**(2*t))*(1-v**(2*(k-t))) for t in range(1,k))==(
        1-v**(2*(k//2)))*(1-v**(2*(k-k//2)))
print('Concealed swap or sham, 3 vs 4 and 12 fresh ready signs')
for j in range(1,7):
    dist=path_tv(p,12,j)
    assert dist==a[j]*a[12-j]
    quantum=sqrt((1-v**(2*j))*(1-v**(24-2*j)))
    print(f'{j:2d} + {12-j:2d}  label {float((1+dist)/2):.8f}  coherent {float((1+quantum)/2):.8f}')
dist=a[5]*a[7]
print('Exact best fixed-label success',(1+dist)/2)
print('Exact best coherent success',1-v**12/2)
print('One-shot model success for feedback always following sham',float(F(1,2)+dist/4))
from scipy.stats import binomtest
for j in (5,6):
    expected=float((1+a[j]*a[12-j])/2)
    for L in range(1,501):
        critical=int(binom.isf(.05,L,.5))+1
        size=binom.sf(critical-1,L,.5)
        power=binom.sf(critical-1,L,expected)
        if power>=.90:
            assert size<=.05000001
            assert abs(size-binomtest(critical,L,.5,alternative='greater').pvalue)<1e-12
            print(f'{j}+{12-j}: {L} blocks, reject at {critical} wins, size={size:.6f}, power={power:.6f}')
            break
