"""Exact Jacobian checks for the finite-bank indistinguishability proof."""
from fractions import Fraction as F
from clocks import mul,power,exp_cf
assert __debug__

def deriv(m,n):
    inv = tuple(x/(m+1) for x in exp_cf(F(m+1),F(1)))
    return mul((F(0),F(m*2**n)),power(inv,n+1))

def gaussian(mat):
    a=[row[:] for row in mat]
    k=0
    pivots=[]
    for j in range(len(a[0])):
        row=next((i for i in range(k,len(a)) if a[i][j]),None)
        if row is None: continue
        a[k],a[row]=a[row],a[k]
        pivot=a[k][j]
        a[k]=[x/pivot for x in a[k]]
        for i in range(len(a)):
            if i!=k:
                scale=a[i][j]
                a[i]=[x-scale*y for x,y in zip(a[i],a[k])]
        k+=1
        pivots.append(j)
    return a,pivots

def check(M):
    N=2*M+2
    # The residual component waits N rate-two stages followed by Exp(1).
    assert sum(F(1,2**k) for k in range(1,N+1))+F(1,2**N)==1
    # Laplace identity for the unperturbed clock.
    for s in [F(1,3),F(1),F(5)]:
        z=1/(2+s)
        assert sum(z**k for k in range(1,N+1))+z**N/(1+s)==1/(1+s)
    J=[[deriv(m,n)[i] for n in range(1,N)] for m in range(1,M+2) for i in range(2)]
    reduced,pivots=gaussian(J[:-2])
    assert pivots==list(range(2*M))
    tangent=[-row[-1] for row in reduced]+[F(1)]
    result=[sum(x*y for x,y in zip(row,tangent)) for row in J]
    assert all(t==0 for t in result[:-2]) and any(t!=0 for t in result[-2:])
    a,b=exp_cf(F(M+1),F(1))
    assert result[-2] or 2*(a*result[-2]-b*result[-1])
    # Independent check of the null polynomial at conjugate nodes by real coefficients.
    from clocks import polyprod
    poly=[F(1)]
    for m in range(1,M+1):
        x,y=exp_cf(F(m+1),F(1))
        x,y=2*x/(m+1),2*y/(m+1)
        poly=polyprod(poly,[x*x+y*y,-2*x,F(1)])
    assert poly==tangent
    print('M',M,'rank',len(pivots),'variables',N-1,
          'next race derivative',*[format(float(x),'.5g') for x in result[-2:]])
if __name__=='__main__':
    for M in [1,2,3,4,5,6,8,10,12,16]:
        check(M)
