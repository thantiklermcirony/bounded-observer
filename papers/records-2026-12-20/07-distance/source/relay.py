"""A single binary receiver. All arithmetic below is exact."""
from fractions import Fraction as F
import csv
import itertools

def step(n,shortcut):
    # Move one label down, except from 0, where a shortcut competes
    # with a step to 1. Positive chance of moving along every path edge.
    p=[[F() for _ in range(n)] for _ in range(n)]
    for i in range(n):
        p[i][i]+=F(1,4)
        if i==0:
            p[i][1]+=F(1,2)
            p[i][n-2+shortcut]+=F(1,4)
        elif i==n-1:
            p[i][i-1]+=F(3,4)
        else:
            p[i][i-1]+=F(1,2)
            p[i][i+1]+=F(1,4)
    return p

def signal(p,k,lo,hi):
    n=len(p)
    f=[[hi]+[lo]*(n-1)]
    for _ in range(k):
        f.append([sum(a*b for a,b in zip(row,f[-1])) for row in p])
    return list(zip(*f))

def costs(f,m):
    def d(x,y):return sum((a-b)**2 for a,b in zip(x,y))
    a=[x[:m] for x in f]
    b=[x[1:m+1] for x in f]
    return [[d(x,y) for y in a] for x in a],[[d(x,y) for y in a] for x in b]

def invert(A):
    n=len(A)
    X=[row+[F(i==j) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        r=next((i for i in range(j,n) if X[i][j]),None)
        if r is None:return None
        X[j],X[r]=X[r],X[j]
        X[j]=[a/X[j][j] for a in X[j]]
        for i in range(n):
            if i!=j:
                X[i]=[a-X[i][j]*b for a,b in zip(X[i],X[j])]
    return [r[n:] for r in X]

def recover(D,E):
    n=len(D)
    A=[[F(1)]*n]+[[d[j]-d[0] for d in D] for j in range(1,n)]
    inverse=invert(A)
    if inverse is None:return None
    def solve(e):
        b=[F(1)]+[x-e[0] for x in e[1:]]
        return [sum(u*v for u,v in zip(r,b)) for r in inverse]
    return [solve(e) for e in E]

def hop(p):
    n=len(p)
    d=[[0 if i==j else 1 if p[i][j] else 999 for j in range(n)] for i in range(n)]
    for k,i,j in itertools.product(range(n),repeat=3):
        d[i][j]=min(d[i][j],d[i][k]+d[k][j])
    return d

def run():
    sample=[]
    pairs=0
    for n in range(4,17):
        models=[step(n,s) for s in (0,1)]
        for who,(lo,hi) in enumerate([(F(0),F(1)),(F(1,3),F(1,6))]):
            records=[signal(p,n-1,lo,hi) for p in models]
            assert [x[:-1] for x in records[0]]==[x[:-1] for x in records[1]]
            assert records[0][-1][-1]==records[1][-1][-1]
            assert records[0]!=records[1]
            assert recover(*costs(records[0],n-2)) is None
            for s,(p,f) in enumerate(zip(models,records)):
                d,e=costs(f,n-1)
                q=recover(d,e)
                assert p==q
                dis=hop(q)
                assert dis[0][-1]==2-s
                if n==6:
                    for i,j in itertools.product(range(n),repeat=2):
                        sample.append([who,s,i,j,d[i][j],e[i][j],q[i][j],dis[i][j]])
                pairs+=1
        print("states",n,"first distinguishing tick",n-1,"0 to final: 2 vs 1")
    with open("relay.csv","w",newline="") as f:
        w=csv.writer(f)
        w.writerow(["observer","shortcut","source","comparison","within","shifted","recovered","hops"])
        w.writerows(sample)
    print("PASS",pairs,"exact inversions. No probability signs or site coordinates given to recover.")
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    run()
