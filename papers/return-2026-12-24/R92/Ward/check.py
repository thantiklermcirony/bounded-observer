"""Exact finite differences of a family of Lorentz-invariant polynomial actions."""
from fractions import Fraction as Q
from itertools import product
def inv(M):
    return [[sum(a[k]*b[k]*(1 if k else -1) for k in range(4)) for b in M] for a in M]

def check(y,b,pars):
    A,B,C,D,E,F,H=pars
    src=[[Q(0)]*4 for _ in range(4)]
    for i in range(4):src[i][i]=b if i else y
    def term(v):
        c=inv(v)
        X=-c[0][0]
        T=sum(c[i][i] for i in range(1,4))
        U=sum(c[i][j]**2 for i,j in product(range(1,4),repeat=2))
        Y=sum(c[0][i]**2 for i in range(1,4))
        return A*X+B*T+C*X**2+D*X*T+E*T**2+F*U+H*Y
    def ev(n,i,j=None):
        v=[w[:] for w in src]
        for ix in [i,j]:
            if ix is not None:
                v[ix//4][ix%4]+=n
        return term(v)
    def coeff(i,j=None):
        # exact degree-four centered stencil
        a=ev(1,i,j)
        c=ev(-1,i,j)
        p=ev(2,i,j)
        q=ev(-2,i,j)
        return (8*(a-c)-(p-q))/12,(16*(a+c)-p-q-30*term(src))/12
    def h(i,j):
        return (coeff(i,j)[1]-coeff(i)[1]-coeff(j)[1])/2
    J,K=coeff(0)
    P,negL=coeff(5)
    G,R=-coeff(1)[1],coeff(4)[1]
    T=-coeff(6)[1]
    U,S,V=h(0,5),h(1,4),h(5,10)
    L=-negL
    M=U+S
    assert J+b*S==y*G and P+y*S==-b*R
    assert b*V==-b*L+2*b*T+P
    assert y*J-b*P==y*y*G+b*b*R
    if K:
        d=(J-b*U)/(y*K)
        assert b*M==y*(G-d*K)
        dp=3*d*y*(J-b*U)+2*b*P+b*b*(L-2*V)
        assert dp==3*d*d*y*y*K+b*b*(3*L-4*T)
        return d
params=[(1,-1,0,0,0,0,0),(0,0,1,0,0,0,0),
        (2,-3,5,-1,2,-3,1),(1,-1,0,2,0,1,-1)]
for pars,y,b in product(params,[Q(1,3),Q(1),Q(2)],[Q(1,2),Q(1),Q(3)]):
    d=check(y,b,pars)
    if pars==params[0]:assert d==1
    if pars==params[1]:assert d==Q(1,3)
print('36 exact polynomial Hessian checks from full spacetime derivatives')
print('Free quadratic clock: drift -2. Pure fourth power: drift 0.')
