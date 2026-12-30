"""Only exact fractions. Input to the decoder consists of dephased copy moments."""
from fractions import Fraction as F
from math import prod
from itertools import combinations
from random import Random

def mm(A,B):
    return [[sum(a*b for a,b in zip(r,c)) for c in zip(*B)] for r in A]

def determinant(A):
    A=[r[:] for r in A]
    a=F(1)
    for i in range(len(A)):
        j=next((j for j in range(i,len(A)) if A[j][i]),None)
        if j is None:
            return F(0)
        if j!=i:
            A[i],A[j]=A[j],A[i]
            a=-a
        a*=A[i][i]
        for j in range(i+1,len(A)):
            t=A[j][i]/A[i][i]
            A[j]=[b-t*c for b,c in zip(A[j],A[i])]
    return a

def mul(p,q,n):
    a=[F(0)]*(n+1)
    for i,x in enumerate(p[:n+1]):
        if x:
            for j,y in enumerate(q[:n+1-i]):
                a[i+j]+=x*y
    return a

def interpolate(x,y):
    n=len(y)-1
    a=[F(0)]*(n+1)
    for i,b in zip(x,y):
        v=[b]
        for j in x:
            if j!=i:
                v=mul(v,[-j/(i-j),F(1)/(i-j)],n)
        for k,r in enumerate(v):
            a[k]+=r
    return a

def laboratory(E,p,g):
    # In the weighted function basis the probe is 1, its projector is 1 p^T.
    m=len(E)
    H=[[F(E[i]*(i==j))+g*p[j] for j in range(m)] for i in range(m)]
    M=[[F(i==j) for i in range(m)] for j in range(m)]
    T,W=[],[]
    for k in range(2*m-1):
        T.append(sum(M[i][i] for i in range(m)))
        W.append(sum(a*sum(r) for a,r in zip(p,M)))
        M=mm(M,H)
    # Vandermonde cancels in the generalized characteristic polynomial.
    def det(s):
        return determinant([[s*T[i+j]-W[i+j] for j in range(m)] for i in range(m)])
    grid=list(map(F,range(m+1)))
    c=interpolate(grid,[det(s) for s in grid])
    c=[z/c[m] for z in c]
    # Replace coefficients with the actual observables tr(rho^k) by Newton sums.
    r=[F(m)]
    for k in range(1,m+1):
        r.append(-k*c[m-k]-sum(c[m-j]*r[k-j] for j in range(1,k)))
    assert r[1]==1
    return r[1:]

def decode(data):
    m=len(next(iter(data.values())))
    D,N=2*m-2,2*m-1
    assert len(data)==D+1
    grid,polys=[],[]
    for g,obs in data.items():
        e=[F(1)]
        for j in range(1,m+1):
            e.append(-sum(e[j-k]*obs[k-1] for k in range(1,j+1))/j)
        grid.append(1/g)
        polys.append([v/e[-1]/g**D for v in reversed(e)])
    coeff=[interpolate(grid,c) for c in zip(*polys)]
    # H(x,s) = x^D prod_i (1-s/w_i(1/x))
    slope=sum(j*c[0] for j,c in enumerate(coeff))
    assert slope and not sum(c[0] for c in coeff)
    assert all(c[0]==0 for c in coeff[:m-1])
    bright=[F(1)]
    for n in range(1,N+1):
        y=[F(0)]
        for c in reversed(coeff):
            y=mul(y,bright,n)
            for k,v in enumerate(c[:n+1]):
                y[k]+=v
        bright.append(-y[n]/slope)
    assert not bright[1]
    # A=x lambda(1/x) with the unobservable mean set to zero.
    A=[F(1),F(0)]+[-bright[i]/(i-1) for i in range(2,N+1)]
    z=[F(0),F(1)]
    for j in range(2,N+1):
        z.append(-sum(A[k]*z[j-k] for k in range(1,j+1)))
    # A=sum_i mu_i z^i
    residual=A[:]
    ans=[]
    power=[F(1)]+[F(0)]*N
    for j in range(N+1):
        v=residual[j]
        ans.append(v)
        residual=[a-v*b for a,b in zip(residual,power)]
        power=mul(power,z,N)
    assert not any(residual)
    return ans

def test(E,weights):
    m=len(E)
    p=[F(w,sum(weights)) for w in weights]
    mean=sum(x*y for x,y in zip(E,p))
    oracle=[sum(w*(x-mean)**k for x,w in zip(E,p)) for k in range(2*m)]
    data={F(g):laboratory(E,p,F(g)) for g in range(1,2*m)}
    ans=decode(data)
    assert ans==oracle,(E,p,ans,oracle)
    return ans,data

if __name__=='__main__':
    for E in [[0,1,4,10,12,17],[0,1,8,11,13,17]]:
        for y in [E,[17-i for i in E]]:
            a,d=test(y,[1]*6)
            print(y,'mu2, mu3 =',a[2],a[3], 'purity(g=3) %.9f'%float(d[3][1]))
    rng=Random(418)
    for m in range(1,7):
        for t in range(5):
            a,d=test(rng.sample(range(-20,21),m),[rng.randint(1,8) for _ in range(m)])
    print('34 spectra, 1 through 6 atoms. All centered moments up to 2m-1 exact.')
