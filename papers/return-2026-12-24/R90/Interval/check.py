from decimal import Decimal, localcontext
from math import comb, factorial
import json
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O")

D = 10**48
R = 10**24  # absolute radius R/D in every unknown
I = range(17)
pairs = [(i,j) for i in I for j in (i,i+1) if j<=16]
H = 1000*D**32
Z = D*H

def basis(q, order):
    # Return D^16 times each basis derivative of specified order.
    h=16-order
    a=[comb(h,i)*q**i*(D-q)**(h-i)*D**order for i in range(h+1)]
    for k in range(order):
        a=[(h+k+1)*(x-y) for x,y in zip([0]+a,a+[0])]
    return a

def row(q, left, right):
    # Contrast for deficit in [left,right]. Return value, first and second
    # derivative times H for all 33 supported cells.
    b,c,d=[basis(q,k) for k in range(3)]
    event=range(left,right+1)
    f=1000*sum(b[j] for j in event)-D**16
    g=1000*sum(c[j] for j in event)
    t=1000*sum(d[j] for j in event)
    a=[f-1000*D**16*(j in event) for j in I]
    return ([b[i]*a[j] for i,j in pairs],
            [c[i]*a[j]+b[i]*g for i,j in pairs],
            [d[i]*a[j]+2*c[i]*g+b[i]*t for i,j in pairs], b,a)

def system(x,events,fixed):
    # Leave out (0,1) if the left endpoint is held exact.
    p=32-fixed
    m=len(events)
    n=p+28+m
    w=x[:p]+[D]
    cols=[r for r in range(33) if not (fixed and r==1)]
    F=[0]*n
    J=[[0]*n for _ in range(n)]
    start=m+28
    F[start]=-Z
    if not fixed:
        F[start+1]=-Z
    C=[[0]*17 for _ in I]
    for k, (left,right) in enumerate(events):
        t=k-1+fixed
        q=x[p+t] if t>=0 else 0
        lam=x[p+28+k]
        a,c,d,b,v=row(q,left,right)
        a,c,d=([z[i] for i in cols] for z in (a,c,d))
        F[k]=sum(u*t for u,t in zip(a,w))
        J[k][:p]=[y*D for y in a[:p]]
        if t>=0:
            F[m+t]=J[k][p+t]=sum(u*t for u,t in zip(c,w))
            J[m+t][:p]=[y*D for y in c[:p]]
            J[m+t][p+t]=sum(u*t for u,t in zip(d,w))
        for i in I:
            for j in I:
                C[i][j]+=lam*b[i]*v[j]
        for r in range(p):
            F[start+r]+=lam*a[r]
            J[start+r][p+28+k]=D*a[r]
            if t>=0:
                J[start+r][p+t]=lam*c[r]
    return F,J,C

def approximate_inverse(J,scale):
    # Decimal work proposes an inverse. Only integer tests certify it.
    n=len(J)
    with localcontext() as ctx:
        ctx.prec=65
        A=[[Decimal(t)/Z for t in r] for r in J]
        for i,a in enumerate(A):
            a.extend(Decimal(int(j==i)) for j in range(n))
        for i in range(n):
            p=max(range(i,n),key=lambda r:abs(A[r][i]))
            A[i],A[p]=A[p],A[i]
            a=A[i]
            v=a[i]
            A[i]=a=[x/v for x in a]
            for j in range(n):
                if j!=i and A[j][i]:
                    y=A[j][i]
                    A[j]=[u-y*v for u,v in zip(A[j],a)]
        return [[round(t*scale) for t in r[n:]] for r in A]


def certify(x,events,w,fixed):
    p=32-fixed
    n=89-2*fixed
    assert len(x)==n and len(events)==29-fixed
    assert all(type(v) is int and R<v<5*D-R for v in x)
    assert all(type(a) is type(b) is int and 0<=a<=b<=16 for a,b in events)
    assert all(2*R<v-u for u,v in zip([0]+x[p:p+28],x[p:p+28]+[D]))
    assert all(w[i]+w[i+1]+2*R<2*D for i in range(0,32,2))
    assert all(w[i]+w[i+1]-2*R>D//2 for i in range(0,32,2))
    F,J,C=system(x,events,fixed)
    assert max(map(abs,F))*10**40 < Z
    # Infinity norm bounds on the inverse candidate and inverse residual.
    scale=10**14
    B=approximate_inverse(J,scale)
    assert max(sum(map(abs,r)) for r in B)<10**6*scale
    for i,row in enumerate(B):
        err=sum(abs(sum(u*v for u,v in zip(row,col))-(i==j)*scale*Z)
                for j,col in enumerate(zip(*J)))
        assert 10*err < scale*Z
    assert 10**6*10**11*R*10**5<D
    assert 10**6*D*10 < R*10**40
    print("PASS",n,"equations, residual below 1e-40, inverse bound and contraction on radius 1e-24")
    for i in I:
        for j in I:
            if (i,j) not in pairs and not (i==0 and fixed):
                # Include the price w0 of the last row capacity.
                slack=C[i][j]-(i==0)*Z+(i==16)*(w[0]+w[1])*H
                assert slack*10>4*Z
    assert 10**5*R*10<D
    print("PASS",len(events),"positive multipliers and",256-16*fixed,"off-support inequalities")

def poly(x):
    # Columns 0..16 represent P_j-M*b_j. Column 17 represents M.
    # Intervals share one positive denominator, initially 32! D.
    row=[[0]*17 for _ in I]
    for (i,j),v in zip(pairs,x[:32]+[D]):
        row[i][j]=v
    total=list(map(sum,row))
    lo=[[0]*18 for _ in range(33)]
    hi=[[0]*18 for _ in range(33)]
    for i in I:
        for r in I:
            scale=comb(16,i)*comb(16,r)*(factorial(32)//comb(32,i+r))
            for j in range(18):
                value=total[i] if j==17 else row[i][j]-(j==r)*total[i]
                count=0 if i==16 else (
                    2 if j==17 else sum(abs((j==v)-(j==r)) for v in (i,i+1)))
                lo[i+r][j]+=scale*(value-count*R)
                hi[i+r][j]+=scale*(value+count*R)
    return lo,hi

def split(rows):
    left=[]
    right=[]
    for k in reversed(range(33)):
        left.append([v<<k for v in rows[0]])
        right.append([v<<k for v in rows[-1]])
        rows=[[v+w for v,w in zip(a,b)] for a,b in zip(rows,rows[1:])]
    return left, right[::-1]

def verify_curve(w, loc, events):
    touches=[]
    depths=[]
    def recur(lo,hi,index,depth):
        assert depth<=24, (depth,index)
        if all(1000*sum(max(-u,v) for u,v in zip(a[:17],b[:17]))<=2*a[17]
               for a,b in zip(lo,hi)):
            depths.append(depth)
            return
        for k,q in enumerate(loc):
            if not (D*index <= max(0,q-R)<<depth and
                    (q+R)<<depth <= D*(index+1)):
                continue
            l,r=events[k]
            if not all(all((b[j]<=0 if l<=j<=r else a[j]>=0) for j in I)
                       for a,b in zip(lo,hi)):
                continue
            low=[-1000*sum(a[l:r+1])-a[17] for a in hi]
            high=[-1000*sum(a[l:r+1])-a[17] for a in lo]
            # At zero use the first derivative, elsewhere the second.
            if q==0:
                ok=all(high[j+1]<low[j] for j in range(32))
            else:
                ok=all(high[j]+high[j+2]<2*low[j+1] for j in range(31))
            if ok:
                touches.append(k)
                depths.append(depth)
                return
        for bit,(a,b) in enumerate(zip(split(lo),split(hi))):
            recur(a,b,index*2+bit,depth+1)
    recur(*poly(w),0,0)
    assert touches==list(range(len(events)))
    print("PASS all times by",len(depths),"Bernstein subintervals, max depth",max(depths))
    print("PASS",int(loc[0]==0),"boundary slope and 28 interior strict concavity tests")

def main():
    data=json.loads(Path(__file__).with_name("certificate.json").read_text(encoding="utf8"))
    assert data["denominator"]==D
    for mode,lower in (("tolerant",10751889521979276964288),("fixed",10735770031395065640421)):
        fixed=(mode=="fixed")
        item=data[mode]
        assert len(item["w"])==32-fixed and len(item["q"])==28
        x=item["w"]+item["q"]+item["lambda"]
        w=list(item["w"])
        loc=list(item["q"])
        if fixed:
            w.insert(1,0)
        else:
            loc.insert(0,0)
        print("Left endpoint",mode)
        certify(x,item["events"],w,fixed)
        verify_curve(w,loc,item["events"])
        price=w[0]+w[1]
        unit=10**22
        assert lower*D < (price-2*R)*unit and (price+2*R)*unit < (lower+1)*D
        print(f"PASS 1.{lower-unit:022d} < 4^16 * optimum < 1.{lower+1-unit:022d}")
    print("Unique optimal count-only channels. Accepted output equals input or input + 1.")

if __name__=="__main__":
    main()
