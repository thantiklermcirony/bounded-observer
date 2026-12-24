"""Rational envelope and energy error budget for the explicit six pairs."""
from fractions import Fraction as F
from pathlib import Path
s=(Path(__file__).resolve().parents[1]/'Leak/results.txt').read_text(encoding='utf8')
assert 'Number test band' in s and s.strip().endswith('PASS')
q,K,N=2**120,2**64,4095
t=F(9,4)
assert (2**40)**3==q and (2**40*91)%512==0
print("Wave vector axial index",2**40*91//512)
print("Finite dimension",16*(2*K+1)*(N+1)**6)
M=10**8
for j,B in enumerate([610,10**5,21*10**9]):
    f=1 if not j else 126**j
    if j==0: assert (2*B+6*F(6,5)*(2*(N+1)+1)*B) < M
    assert 200*f + 2*B+6*F(6,5)*(2*N+1)*B < [M,10**11,10**16][j]
pmin=q-K
pmax=q+K+200
rho=F(M,pmin)*F(q,pmin)  # replace cube root by the larger argument
z=F(K+200,q)
dist=z/(6*(1-z)**2)
assert rho<F(1,10**26)
root=t*(2*pmax*rho**2+M*(2+dist)*dist/2)
d1=1100+t*10**11
d2=1100**2+t*(2*10**11*d1+10**16)
band=(2+t*M)*d2/(K+1)**2
# e^(-4096/68) < (3/8)^60 because e>8/3.
shell=(1+t*M)*3*F(3,8)**60
for key,value in zip(['Positive root','Scalar band','Pair cutoff'],[root,band,shell]):
    print(key,'error budget',f"{float(value):.7g}")
assert root+band+shell<F(1,10**6)
print("Total vector error < 1e-6")
# At h=log 2 < .7, S_a>.57 for a=2/3, S_a=9/8 for a=1.
# exp(.01+(a+.01)w+.006a) < 1.08. Bound 2(cosh(.007)-1)
# by (.007)^2/(1-.007^2) and use 2^-a <= .63.
x=F(7,1000)
phase=F(108,100)*F(63,100)*x*x/((1-x*x)*F(57,100))
assert phase<F(6,100000)
assert F(1,10**6)+2*(phase*F(11,7))**2<F(1,100000)
print("Control: pair of memory bits correct with probability > 0.99999")
print("PASS")
