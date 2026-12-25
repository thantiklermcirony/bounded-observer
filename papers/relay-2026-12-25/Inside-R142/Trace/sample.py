"""Exact preselected dimension-independent times. Display tiny numbers as log scales."""
from fractions import Fraction as F
from math import factorial,comb,log10
def inverse_bound(n):
    # Column j of inverse via Lagrange polynomial at j/n divided by (j/n)^4
    rows=[F(0)]*n
    for j in range(1,n+1):
        c=[F(n,j)**4]
        for a in range(1,n+1):
            if a==j:continue
            c=[(x*n-y*a)/(j-a) for x,y in zip([F(0)]+c,c+[F(0)])]
        for i,v in enumerate(c):rows[i]+=abs(v)
        for i in range(1,n+1):
            assert sum(a*F(i,n)**(4+k) for k,a in enumerate(c))==int(i==j)
    return max(rows)

def schedule(r,b):
    L=2*r+2
    C={2:F(0)}
    for k in range(4,L+1,2):
        C[k]=F(factorial(k),2)+2*sum(comb(k,i)*C[i] for i in range(2,k-1))
        C[k-1]=C[k]/b
    eta=b**L/C[L]
    inv=inverse_bound(L-3)
    h=eta/(90*inv)
    floor=h**L*eta/(2*inv)
    assert 0<h<1 and floor==h**L*eta/inv-45*h**(L+1)
    return h,floor

def lg(x):return log10(x.numerator)-log10(x.denominator)
print('Odd cycles with root at zero and other sites at one. Unit hopping. B=3.')
print(' R   N   log10(h)   log10(guaranteed gap / kappa)')
for r in [1,2,3,4,5,8,10]:
    h,floor=schedule(r,F(1,3))
    print('%2d  %2d   %8.3f   %12.3f'%(r,2*r-1,lg(h),lg(floor)))
    if r==1:
        assert h==F(1,87480)
        # Triangle has d4=4/81. Normalized derivative is 8/81.
        assert (F(8,81*24)-45*h)*h**4>floor
