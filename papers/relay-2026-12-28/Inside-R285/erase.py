"""End a comparison between a neutral anchor and an offset charge branch.
The boundary test is a coherent projective compression of prefix histories.
"""
from fractions import Fraction as F
from itertools import product
from math import ceil,log
import numpy as np
from router import steps, length

def step(row):
    return [2*x+(row[i-1] if i else 0)+(row[i+1] if i+1<len(row) else 0)
            for i,x in enumerate(row)]

def clocks(d,w):
    return (2*d+w-1)//w, (4*w)**2

def counts(w):
    h=2*w
    t=(4*w)**2
    base=[int(i==h-1) for i in range(2*h-1)]
    rows=[base]
    for z in range(1,w+1):
        rows.append([int(i==h-1+z) for i in range(2*h-1)])
    for j in range(t):
        assert all(r[0]<=rows[0][0] for r in rows)
        rows=[step(r) for r in rows]
    assert all(x<=2*y for r in rows for x,y in zip(r,rows[0]))
    return max(F(x,y) for r in rows for x,y in zip(r,rows[0]))

def terminal(w,n):
    # For each new charge, a single row across old charges and letters.
    # Both incoming labels at displacement zero must participate.
    h=2*w
    init=[0]+list(range(w+1))
    v=np.sqrt(np.array([1.]+[1/(128*(w+1))]*(w+1)))
    # (start id, current charge, amplitude after projecting every live prefix)
    trails=[(i,q,1.) for i,q in enumerate(init)]
    levels=init
    for tick in range(1,n+1):
        targets=list(range(-h,h+1))
        B=np.zeros((len(targets),len(levels)*4))
        paths=[[] for _ in targets]
        for a,x in enumerate(levels):
            for l,s in enumerate(steps):
                z=x+s
                B[z+h,4*a+l]=v[a]
        new=np.linalg.norm(B,axis=1)
        B=np.divide(B,new[:,None],out=np.zeros_like(B),where=new[:,None]>0)
        assert np.max(abs(B@B.T-np.diag((new>0).astype(float))))<1e-11
        rem=[]
        for i,x,amp in trails:
            a=i if tick==1 else x+h-1
            for l,s in enumerate(steps):
                y=x+s
                c=amp*B[y+h,4*a+l]
                paths[y+h].append((i,c))
                if tick<n and abs(y)<h:rem.append((i,y,c))
        for j,path in enumerate(paths):
            if not path:continue
            assert abs(sum(c*c for _,c in path)-1)<1e-10
            for i,c in path:
                u=1 if i==0 else 1/(128*(w+1))
                assert abs(c*c*new[j]**2-u)<1e-11
            if j==0:assert sum(c*c for i,c in path if i>0)<=1/128+1e-12
        levels=targets[1:-1]
        trails=rem
        v=new[1:-1]

def chunks(w,d,m,t):
    # Short toy timeouts, exhaust all legal step choices. The combinatorial
    # count of good starts is independent of the timeout.
    seen=0
    for path in product((-1,0,1),repeat=m*t):
        p=[0]
        for s in path:p.append(p[-1]+s)
        if max(p)-min(p)>d:continue
        seen+=1
        for delta in range(w+1):
            start=0
            good=0
            for _ in range(m):
                v=np.cumsum(path[start:start+t])
                j=next((r for r,x in enumerate(v) if x in (-3*w,w)),t-1)
                if v[j]!=w:
                    good+=1
                    first=next((x+delta for x in v if abs(x+delta)==2*w),None)
                    assert first!=2*w
                    if v[j]==-3*w:assert first==-2*w
                start+=j+1
            assert 4*w*good>=m*w-d
    return seen

def costs(d,u):
    assert u>=1 and d>=1
    if u<4:
        n=length(d,1)
        return n,4*d
    w=min(u//4,d)
    m,t=clocks(d,w)
    return length(d,w),m*t

if __name__=='__main__':
    for w in [1,2,3,4,6,8]:
        print('w',w,'worst timeout ratio',round(float(counts(w)),7))
    for w in [1,2,3]:terminal(w,6)
    for w,d,m,t in [(1,1,3,3),(1,2,4,2),(2,2,3,3)]:
        print('Toy chunk enumeration',w,d,m,t,chunks(w,d,m,t))
    reps=ceil(log(.05)/log(63/64))
    assert F(63,64)**reps<=F(1,20)<F(63,64)**(reps-1)
    print('Repeats for at most 5 percent miss',reps)
    for d in [1,2,4,8,16,32,64]:
        for u in sorted(set([1,d,4*d])):
            n,m=costs(d,u)
            print('widths',d,u,'routed',n,'tail',m,'contacts',(n+m)*reps)
