"""Arithmetic for an exact non-erasing transmission and local readout."""
from fractions import Fraction as F
from math import prod, comb, sqrt
d=F(2,147)
J=65536
M=4*J
c=prod(F(2*n,2*n+1) for n in range(74,81))
p,q=c.as_integer_ratio()
assert (p,q)==(6505915187200,6807669190977)
assert 1736332454410*p-1659368481087*q==1
assert 2*(J-1)**2<q
def cost(x):return d*x*(1-x/2)
def imbalance(j,a,b,transfer=c):
    f,u,v=[F(k,M) for k in (j,a,b)]
    t=d*f*transfer
    return cost(u)-cost(v)-cost(f)+t*(u+v-f)/2
def poly(x):return x*(2*M-x)
def num(j,a,b):
    return q*(poly(a)-poly(b)-poly(j))+p*j*(a+b-j)
unit=d/(2*M*M*q)
print("c =",c," denominator exceeds product bound by factor",round(q/(2*(J-1)**2),3))
print("smallest certified nonzero gap %.12g, lost one count >=%.12g"%(unit,3*d/(4*M)))
for j in (0,1,2,31763,J-2,J-1):
    for a in (0,1,j,J-1):
        for b in (0,1,j,J-1):
            z=imbalance(j,a,b)
            assert z==unit*num(j,a,b)
            assert (z==0)==((j==0 and a==b) or (a==j and b==0))
            if a<=j: assert z<=-3*d*(j-a+b)/(4*M)
for j in [37679,34494,31763,29398]:
    print("j=%d  erase price mismatch %.10f"%(j,float(-imbalance(j,0,0))))
# Adjust just the last time ratio. This produces a different allowed expansion.
c2=F(1092570607,1143245659)
last=2*(c2/c)*F(160,161)-1
assert 0<last<1 and (1+last)/2*prod(F(2*n,2*n+1) for n in range(74,80))==c2
j,a,b=31763,49815,17941
assert imbalance(j,a,b,c2)==0 and a>j and b>0
# l=0, s=-e, r=-t. Choose the original outgoing step, which is still smaller.
e=F(2,159)*last
out=F(2,163)
t=d*c2*F(j,M)
n=(out*(2-t/e+F(j-a-b,M))-t)/2
assert 0<out<e and 0<n<n+t
assert (e*e)/(2*e)+n*n/(2*out)+cost(F(a,M))==(
    (e-t)**2/(2*e)+cost(F(j,M))+(n+t)**2/(2*out)+cost(F(b,M)))
assert F(4,10**9)<c-c2<F(5,10**9)
assert abs(imbalance(j,a,b))<F(1,10**12)
print("retuned exact branch",j,"->",a,b,"delta c %.10g nominal price mismatch %.10g"%(c2-c,imbalance(j,a,b)))
print("m   ready numerator   paths crossing   projected source rms in central units")
for m in (18,32,64,96):
    D=comb(2*m,m)
    n=sum(comb(m,k)**2 for k in range(18,m+1))
    boundary=comb(m-1,17)**2
    assert boundary<=min(n,D-n)
    print(m,n,boundary,"%.12g"%sqrt(2*boundary/n))
    if m==96:
        assert F(2*boundary,n)<F(2,10**10)**2
        assert 1-F(n,D)*(1-F(2,10**18))<F(203,10**20)
# Direct coherent and projective constraints on a small chain for all thresholds.
from itertools import combinations
for m in (2,3,4,5):
    for threshold in range(1,m+1):
        boundary=0
        for word in map(set,combinations(range(2*m),m)):
            k=len([i for i in word if i<m])
            if k==threshold-1 and m in word and m-1 not in word: boundary+=1
        assert boundary==comb(m-1,threshold-1)**2
print("Small clock boundary counts and both number-theoretic controls passed.")
