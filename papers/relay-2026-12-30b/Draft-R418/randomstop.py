"""No width or support cap is supplied to stop(). Exact rational demonstration."""
from math import prod,comb
from fractions import Fraction as F
from static import observed,solve

def annihilator(y,k):
    # Given 2k+1 moments return the first monic vanishing polynomial,
    # or None if the moment matrix is positive definite.
    rows=[list(y[j:j+k+1]) for j in range(k+1)]
    for j in range(k+1):
        if rows[j][j]==0:
            assert not any(rows[j][j:])
            return [-rows[i][j] for i in range(j)]+[F(1)]
        assert rows[j][j]>0
        rows[j]=[v/rows[j][j] for v in rows[j]]
        for i in range(k+1):
            if i!=j:
                rows[i]=[a-rows[i][j]*b for a,b in zip(rows[i],rows[j])]
    return None

def oracle(E,p,g):
    # Synthetic laboratory. Only this side knows the candidate size.
    n=comb(len(E),2)
    mean=sum(t*w for t,w in zip(E,p))
    C=observed([t-mean for t in E],p,g,2*n+1)
    y=[C[2*i] for i in range(1,2*n+2)]
    q=annihilator(y,n)
    assert q
    def f(x):
        a,b=q[-1],F(0)
        for j in range(len(q)-2,-1,-1):
            b+=a*y[j]
            a=q[j]-x*a
        return -b/a
    return f,C

def stop(f):
    # Query successively at known positive squared exponential rates.
    X=[]
    v=[]
    k=0
    while True:
        while len(X)<2*k+1:
            X.append(F(len(X)+1))
            v.append(f(X[-1]))
        wt=[b/prod(z-x for z in X if z!=x) for x,b in zip(X,v)]
        y=[sum(w*(-x)**j for w,x in zip(wt,X)) for j in range(2*k+1)]
        q=annihilator(y,k)
        if q is not None:
            assert len(q)==k+1
            break
        k+=1
    # Extend the tilted moments via q, then multiply the measure by D.
    D=[F(1)]
    for x in X:
        D=[a*x+b for a,b in zip(D+[F(0)],[F(0)]+D)]
    def output(r):
        while len(y)<len(D)+r-1:
            y.append(-sum(q[j]*y[len(y)-k+j] for j in range(k)))
        return {2*i:sum(b*y[j+i-1] for j,b in enumerate(D)) for i in range(1,r+1)}
    return k,output

def test(E,p,g,show=False):
    f,A=oracle(E,p,F(0))
    h,B=oracle(E,p,g)
    a,u=stop(f)
    b,v=stop(h)
    M=a+1
    if a==0:
        assert b==0 and len(E)==1
        return
    A1,B1=u(M),v(M)
    assert all(A[k]==t for k,t in A1.items()) and all(B[k]==t for k,t in B1.items())
    ans=solve(A1,B1,g,M)
    mean=sum(w*t for w,t in zip(p,E))
    assert ans==[sum(w*(t-mean)**i for w,t in zip(p,E)) for i in range(2*M+1)]
    if show:print('levels',len(E),'positive gaps',a,b,'total stop laws',2*(a+b+1),'mu3',ans[3])

if __name__=='__main__':
    test([1],[F(1)],F(1))
    for m in range(2,7):
        test(list(range(m)),[F(1,m)]*m,F(2),True)
        test([i*i for i in range(m)],[F(2*i+1,m*m) for i in range(m)],F(-1,2),True)
    for E in ([0,1,4,10,12,17],[0,1,8,11,13,17]):
        test(E,[F(1,6)]*6,F(7),True)
    print('13 end-to-end exact reconstructions, including a single visible atom.')
