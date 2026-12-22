"""Check reduced four-dimensional wave identities against coordinate Ricci via rational jets."""
from fractions import Fraction as Q
from random import Random
import itertools
I=range(4)
pairs=list(itertools.product(I,repeat=2))
def ar(n,f):
    return [ar(n-1,lambda *v:f(i,*v)) for i in I] if n else f()
def inv(q):
    a=[[Q(x) for x in row]+[Q(i==j) for j in I] for i,row in enumerate(q)]
    for j in I:
        d=a[j][j]
        assert d<0 if j==0 else d>0
        a[j]=[v/d for v in a[j]]
        for k in I:
            if j!=k:a[k]=[v-a[k][j]*w for v,w in zip(a[k],a[j])]
    return [r[4:] for r in a]
def ricci(q,d,z):
    p=inv(q)
    dp=ar(3,lambda i,a,b:-sum(p[a][l]*p[k][b]*d[i][l][k] for l,k in pairs))
    L=ar(3,lambda r,i,j:(d[i][r][j]+d[j][r][i]-d[r][i][j])/2)
    C=ar(3,lambda a,i,j:sum(p[a][k]*L[k][i][j] for k in I))
    dc=ar(4,lambda t,a,i,j:sum(dp[t][a][k]*L[k][i][j]+p[a][k]*
          (z[t][i][k][j]+z[t][j][k][i]-z[t][k][i][j])/2 for k in I))
    G=ar(1,lambda a:sum(p[i][j]*C[a][i][j] for i,j in pairs))
    dG=ar(2,lambda t,a:sum(dp[t][i][j]*C[a][i][j]+p[i][j]*dc[t][a][i][j] for i,j in pairs))
    R=ar(2,lambda i,j:sum(dc[a][a][i][j]-dc[j][a][i][a] for a in I)
         +sum(C[a][a][b]*C[b][i][j]-C[a][j][b]*C[b][a][i] for a,b in pairs))
    return p,dp,G,dG,R
def sym(q,der,i,j):
    return sum(q[k][j]*der[i][k]+q[k][i]*der[j][k] for k in I)/2
def check(seed):
    rand=Random(seed)
    def r():return Q(rand.randint(-4,4),100)
    m=ar(2,lambda i,j:Q((i==j)*(-1 if i==0 else 1)))
    q=ar(2,lambda i,j:m[i][j]+r())
    d=ar(3,lambda *idx:r())
    z=ar(4,lambda *idx:r())
    for i,j in pairs:
        q[i][j]=q[min(i,j)][max(i,j)]
        for k in I:
            d[k][i][j]=d[k][min(i,j)][max(i,j)]
        for a,b in pairs:
            z[a][b][i][j]=z[min(a,b)][max(a,b)][min(i,j)][max(i,j)]
    h=Q(seed+1,50)
    p,dp,G,dG,R=ricci(q,d,z)
    _,_,_,dG0,R0=ricci(q,d,ar(4,lambda *idx:Q(0)))
    # physical metric equals q at this event. Differentiate the exponential factor.
    dg=ar(3,lambda k,i,j:d[k][i][j]+2*h*(k==0)*q[i][j])
    zg=ar(4,lambda k,l,i,j:z[k][l][i][j]+2*h*((k==0)*d[l][i][j]+(l==0)*d[k][i][j])
            +4*h*h*(k==l==0)*q[i][j])
    _,_,phys,_,Rg=ricci(q,dg,zg)
    D=ar(1,lambda a:G[a]-2*h*(p[0][a]+(a==0)))
    dD=ar(2,lambda k,a:dG[k][a]-2*h*dp[k][0][a])
    for j in I:assert phys[j]==D[j]+2*h*(j==0)
    for i,j in pairs:
        quad=R0[i][j]-sym(q,dG0,i,j)
        pp=-sum(p[a][b]*z[a][b][i][j] for a,b in pairs)/2
        assert R[i][j]==pp+sym(q,dG,i,j)+quad
        left=Rg[i][j]-2*h*h*(i==j and i!=0)
        right=pp+quad-h*sum(p[0][a]*d[a][i][j] for a in I)+2*h*h*(q[i][j]-m[i][j])
        assert left-right==sym(q,dD,i,j)+h*q[i][j]*D[0]
    return len(pairs)
if __name__=='__main__':
    count=sum(check(k) for k in range(10))
    print('Ricci, inverse derivative, gauge residual and rod cancellation')
    print(count,'component tests at 10 rational non-diagonal metric jets, all exact')
    print('40 contracted coordinate identities including the temporal gauge')
