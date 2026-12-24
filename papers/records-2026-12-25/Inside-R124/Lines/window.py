"""Finite size comparison. Lower bounds use fractions and integer arithmetic."""
from fractions import Fraction as R
from math import comb,ceil
from decimal import Decimal as D, getcontext
getcontext().prec=60
def floor_bound(M,k):
    eta=R(21704,10**6)
    lower=M/(1+(M-1)*eta**(2*k))
    n=1
    while comb(n+k-1,k)<lower:n+=1
    return n
e=R(15,1000)
alpha=R(3,2)/2**20/R('1.99')
assert 1448*(1-alpha/(1-alpha))>1440
assert R(1449)/(1-alpha)<1450
assert 5/R(1440)+e+R('.001')+2*R(72,10**14)<R('.02')
for T in [25,10000,10**12,10**60]:
    M=T-2
    L=1+ceil(4*1450*(T-4)/e)
    expo=D(16)/(D('.015')**2)
    bound=ceil(expo*D(8*L).ln())
    assert 4*D(L)*(-D(bound)/expo).exp()<=D('.5')
    sizes=[floor_bound(M,k) for k in range(1,7)]
    print('T',T,'  k=1..6',*sizes,'  sufficient',bound)
    if T==10**12:
        print('Sufficient x rounding',float(R(1,1000*1450*(T-3))))
        print('Unsafe x tolerance',float(R(44,7*1440*(T-3))))
print('Optimal uniform time-label guesses using the normalized cosine spectrum')
from math import sin,pi
for n in [2,4,16,4096,10144]:
    print(n,'%.9f'%(2/(n*n*sin(pi/(2*n))**2)))
