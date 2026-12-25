"""Two wave directions on each background. Exact modular rank certificates."""
from itertools import combinations_with_replacement as comb
from math import prod

cols=[t for t in comb(range(6),4) if sum(i>=3 for i in t)%2==0]
P=1000003
def d2(t,i,j,x):
    return sum(prod(x[k] for l,k in enumerate(t) if l!=m and l!=n)
               for m,u in enumerate(t) for n,v in enumerate(t) if m!=n and u==i and v==j)
def test(x):
    for i,j in comb(range(3),2):
        yield [d2(t,i,j,x)+d2(t,i+3,j+3,x) for t in cols]
        yield [d2(t,i,j+3,x)+d2(t,i+3,j,x) for t in cols]

def rank(xs):
    piv={}
    for x in xs:
        for row in test(x):
            for i in range(len(cols)):
                if not row[i]%P:continue
                if i not in piv:
                    inv=pow(row[i],-1,P)
                    piv[i]=[a*inv%P for a in row]
                    break
                row=[(a-row[i]*b)%P for a,b in zip(row,piv[i])]
    return len(piv)

xs=[(-1,1,-1,1,1,0),(0,1,-1,-1,1,0),(1,1,-1,0,1,1),
    (-1,0,-1,0,-1,1),(0,1,1,-1,-1,-1),(-1,0,1,-1,0,0)]
assert all(P%k for k in range(2,1001))
assert rank(xs)==len(cols)==66
print('rows',12*len(xs),'columns',len(cols),'rank mod',P,rank(xs))
for i,x in enumerate(xs):
    print(x,'after dropping this point, modular rank',rank(xs[:i]+xs[i+1:]))

# Exact left inverse via Gauss-Jordan on the Gram matrix. No floating point.
from fractions import Fraction as F
A=[row for x in xs for row in test(x)]
AT=list(zip(*A))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
B=[list(map(F,[dot(a,b) for b in AT]+list(a))) for a in AT]
n=len(B)
for j in range(n):
    piv=B[j][j]
    assert piv
    B[j]=[t/piv for t in B[j]]
    for i in range(n):
        f=B[i][j]
        if i!=j and f:
            B[i]=[x-f*y for x,y in zip(B[i],B[j])]
L=[row[n:] for row in B]
assert all(dot(l,t)==(i==j) for i,l in enumerate(L) for j,t in enumerate(AT))
worst=max(sum(map(abs,row)) for row in L)
print('exact max row sum of the left inverse',worst)
print('safe common factor on uniform absolute residuals',-(-1000*worst//1)/1000)
# The even higher power u^4*(u^2-1)^4 has a zero 2-jet at every sampled slope.
def pdd(u):return 132*u**10-360*u**8+336*u**6-120*u**4+12*u**2
assert all(pdd(x[-1])==0 for x in xs)
print('twelfth degree spatial alternative, second derivative at 1/2',pdd(F(1,2)))
assert pdd(F(1,2))
