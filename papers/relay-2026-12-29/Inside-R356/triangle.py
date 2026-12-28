"""One-launch test for the three-address case. Standard library only."""
from fractions import Fraction as F
from itertools import product
from math import exp
from witness import inverse, mv


def delay(X,Y,k):
    # H is the all-ones matrix less identity. P is the projector onto
    # its symmetric eigenvector, with energy gap 3 at rate 48.
    a,b=F(1),F(0)
    for _ in range(k):a,b=(256*a+16*b)/257,(256*b-16*a)/257
    a-=1
    def parts(U):
        # Real array for P U (I-P) and (I-P) U P.
        v=[sum(row)/3 for row in U]
        u=[sum(col)/3 for col in zip(*U)]
        m=sum(u)/3
        return [z-m for z in u],[z-m for z in v]
    u,v=parts(X)
    r,s=parts(Y)
    A=[[X[i][j]+a*(u[j]+v[i])-b*(r[j]-s[i]) for j in range(3)]
       for i in range(3)]
    B=[[Y[i][j]+a*(r[j]+s[i])+b*(u[j]-v[i]) for j in range(3)]
       for i in range(3)]
    return A,B


def state(menu):
    A=[[F(i==j==0) for j in range(3)] for i in range(3)]
    B=[[F(0)]*3 for i in range(3)]
    if not menu:return A,B
    A,B=delay(A,B,menu[0])
    if len(menu)==1:return A,B
    _,k,t=menu
    for i,j in product(range(3),repeat=2):
        if (i==k)!=(j==k):
            A[i][j]*=-1
            B[i][j]*=-1
    return delay(A,B,t)


def reading(hist,follow):
    # Reverse the follow-up menu. Its effect is the complex conjugate
    # of the corresponding state, since H and the switch are real symmetric.
    A,B=hist
    C,D=follow
    return sum(A[i][j]*C[i][j]-B[i][j]*D[i][j] for i,j in product(range(3),repeat=2))


if __name__=='__main__':
    menu=[(),(16,0,47),(33,2,43),(63,2,54),(51,0,34),(39,1,41),(65,)]
    v=list(map(state,menu))
    M=[[reading(p,s) for p in v] for s in v]
    for row in M:
        assert all(0<=x<=1 for x in row)
        print(' '.join('%.6f'%float(a) for a in row))
    N=inverse(M)
    rho=1/max(sum(map(abs,mv(N,r))) for r in product((-1,1),repeat=7))
    assert F(7173,100000)<rho<F(7174,100000)
    print('Distance from singularity %.9f'%float(rho))
    samples=3200
    eps=F(35,1000)
    assert 2*eps<rho
    print('Two-sided union bound %.8f'%(98*exp(-2*samples*float(eps)**2)))
    print('Total trials',49*samples,'events',
          14*sum(sum(p[::2]) for p in menu)*samples)
