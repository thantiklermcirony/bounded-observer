"""Recover centered moments with just the high cycle score and a size bound."""
from fractions import Fraction as F
from blind import laboratory,mul
from math import comb

def solve(A):
    # Solve even in the presence of common factors. Tail column is right-hand side.
    from math import gcd,lcm
    n=len(A[0])-1
    def integers(row):
        scale=lcm(*(v.denominator for v in row))
        return [v.numerator*(scale//v.denominator) for v in row]
    A=[integers(row) for row in A]
    cols=[]
    for k in range(n):
        j=len(cols)
        i=next((i for i in range(j,len(A)) if A[i][k]),None)
        if i is None:
            continue
        cols.append(k)
        A[i],A[j]=A[j],A[i]
        for i in range(j+1,len(A)):
            a,b=A[i][k],A[j][k]
            if not a:
                continue
            t=gcd(a,b)
            a,b=a//t,b//t
            row=[b*y-a*x for x,y in zip(A[j],A[i])]
            z=gcd(*row) or 1
            A[i]=[v//z for v in row]
    assert all(not r[-1] for r in A[len(cols):])
    result=[F(0)]*n
    for j in reversed(range(len(cols))):
        k=cols[j]
        result[k]=(F(A[j][-1])-sum(A[j][i]*result[i] for i in range(k+1,n)))/A[j][k]
    return result

def recover(M,data):
    N=2*M-1
    d=(2*M-2)*(M//2)
    assert len(data)==2*d-1
    mat=[]
    for g,val in data.items():
        x=1/g
        y=(val-1)/x**2
        mat.append([x**i for i in range(d-1)]+[-y*x**i for i in range(1,d+1)]+[y])
    z=solve(mat)
    p=z[:d-1]
    q=[F(1)]+z[d-1:]
    r=[]
    for i in range(N-1):
        r.append((p[i] if i<len(p) else F(0))-sum(q[j]*r[i-j] for j in range(1,min(i,d)+1)))
    score=[F(1),F(0)]+r
    bright=[F(1)]
    for i in range(1,N+1):
        t=[F(1)]
        for _ in range(M):
            t=mul(t,bright,i)
        bright.append((score[i]-t[i])/M)
    A=[F(1),F(0)]+[-bright[i]/(i-1) for i in range(2,N+1)]
    t=[F(0),F(1)]
    for j in range(2,N+1):
        t.append(-sum(A[k]*t[j-k] for k in range(1,j+1)))
    power=[F(1)]+[F(0)]*N
    ans=[]
    for i in range(N+1):
        v=A[i]
        ans.append(v)
        A=[a-v*b for a,b in zip(A,power)]
        power=mul(power,t,N)
    return ans

def probe(M,E,p,g):
    # Newton beyond the actual support if only the upper bound is given.
    v=laboratory(E,p,g)
    e=[F(1)]
    for j in range(1,len(E)+1):
        e.append(-sum(e[j-k]*v[k-1] for k in range(1,j+1))/j)
    for j in range(len(v)+1,M+1):
        v.append(-sum(e[k]*v[j-k-1] for k in range(1,len(e))))
    return v[M-1]

def test(M,E,p):
    d=(2*M-2)*(M//2)
    data={F(g):probe(M,E,p,F(g)) for g in range(1,2*d)}
    ans=recover(M,data)
    mean=sum(w*x for w,x in zip(p,E))
    assert ans==[sum(w*(x-mean)**k for w,x in zip(p,E)) for k in range(2*M)]
    print('cap',M,'actual',len(E),'biases',len(data),'moments',len(ans),'ok')

if __name__=='__main__':
    for M in range(2,6):
        for m in sorted({1,M-1,M}):
            test(M,[j**2+1 for j in range(m)],[F(2*j+1,m**2) for j in range(m)])
    for E in ([0,1,4,10,12,17],[0,1,8,11,13,17]):
        test(6,E,[F(1,6)]*6)
