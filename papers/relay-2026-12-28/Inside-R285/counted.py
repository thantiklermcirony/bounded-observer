"""Finite horizon coupled counting in R285. All comparisons are rational."""
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
from math import comb
from band import step

inc = (-1,0,0,1)

def counts(m,n):
    v=[[1]*(m+1)]
    for _ in range(n):
        v.append(step(v[-1]))
    return v

def moves(C,t,i):
    return [F(C[t-1][i+j],C[t][i]) if 0<=i+j<len(C[t]) else F(0) for j in inc]

def joint(p,q):
    assert sum(p)==sum(q)==1
    def cell(i,j):
        a,b=sum(p[:i]),sum(q[:j])
        return max(F(0),min(a+p[i],b+q[j])-max(a,b))
    c=[[cell(i,j) for j in range(4)] for i in range(4)]
    assert list(map(sum,c))==p and list(map(sum,zip(*c)))==q
    return c

class Kernel:
    def __init__(self,m,w,n):
        self.A,self.B=counts(m,n),counts(m+w,n)
        self.m,self.w,self.n=m,w,n

    @lru_cache(maxsize=None)
    def routing(self,t,y,s):
        # Condition on x letter at the wider walk, emit the narrow letter.
        assert 1<=t<=self.n and 0<=y<=self.m and 0<=s<=self.w
        p,q=moves(self.B,t,y+s),moves(self.A,t,y)
        c=joint(p,q)
        ans=[]
        for i in range(4):
            row=[f/p[i] for f in c[i]] if p[i] else [F(i==j) for j in range(4)]
            assert sum(row)==1
            for j,b in enumerate(row):
                if b:
                    u=s+inc[i]-inc[j]
                    assert 0<=u<=self.w
                    assert bool(p[i])==(0<=y+inc[j]<=self.m)
                    ans.append((i,j,u,b))
        return ans

    def push(self,t,y,R):
        # Unit weights per input letter. Each output vector is unnormalized.
        out=[[F(0)]*(self.w+1) for _ in inc]
        for s,v in enumerate(R):
            if v:
                for i,j,u,b in self.routing(t,y,s):
                    out[j][u]+=b*v
        assert sum(map(sum,out))==4*sum(R)
        return out

    def exhaustive(self,a):
        def visit(t,y,R):
            assert sum(v*self.B[t][y+s] for s,v in enumerate(R))*self.A[self.n][a]==self.A[t][y]*self.B[self.n][a]
            if t==0:
                return 1
            return sum(visit(t-1,y+j,V) for j,V in zip(inc,self.push(t,y,R)) if 0<=y+j<=self.m)
        total=visit(self.n,a,[F(1)]+[F(0)]*self.w)
        assert total==self.A[self.n][a]
        return total

def clear(R,M,z):
    # Given a suffix prefix with z zeros, return weights for zero and one.
    if z>M: return R[:],R[:]
    b=[r*F(i,M-z+i) if i else 0 for i,r in enumerate(R)]
    return [r-u for r,u in zip(R,b)],[r+u for r,u in zip(R,b[1:]+[0])]

def pascal(d,w,n):
    M=n+d
    for k in range(w+1):
        def visit(y,z,R):
            for j,v in enumerate(R):
                a=comb(y,k-j)*F(comb(M-z+j,j),comb(M+k,k)) if j<=k else 0
                assert v==a
            if y+z==2*n:
                assert R[0]>=F(comb(n-d,w),comb(M+w,w))
                return 1
            a,b=clear(R,M,z)
            assert all(a[j+1]+b[j]==R[j+1]+R[j] for j in range(w))
            return visit(y+1,z,b)+(visit(y,z+1,a) if z<M else 0)
        yield visit(0,0,[F(i==k) for i in range(w+1)])

if __name__=='__main__':
    tables=words=0
    for m in range(1,10):
        for w in range(1,min(m,5)+1):
            C=Kernel(m,w,20)
            for t,y,s in product(range(1,21),range(m+1),range(w+1)):
                C.routing(t,y,s)
                tables+=1
            C.routing.cache_clear()
            if m<=5:
                C=Kernel(m,w,5)
                words+=sum(C.exhaustive(a) for a in range(m+1))
                C.routing.cache_clear()
    print("Exact causal coupling tables",tables)
    print("Exact count-ratio checks at terminal words",words)
    print("Exact Pascal terminal checks",sum(sum(pascal(d,w,d+w)) for d,w in ((1,1),(1,2),(2,2),(2,3),(3,3))))
