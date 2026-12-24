"""Exact coherent filter checks. Python 3.10+, standard library."""
from math import comb, factorial

if not __debug__:
    raise RuntimeError("Run without -O")

I=range(17)
B=[comb(16,j) for j in I]

def mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for k,y in enumerate(b):
            out[i+k]+=x*y
    return out

def matrix(both):
    R=2**16 if both else 2**25*9**18
    Q=128*R if both else 4*R
    # U_n is 10^n times the homogenized T_n at angle coordinate
    # (9/10)*(1-t)/sqrt(1+t^2).
    a,b=[1],[9,-9]
    for n in range(2,19):
        a,b=b,[x-y for x,y in zip(mul([18,-18],b),mul([100,0,100],a))]
    even=mul([18,18],a)
    odd=[-v for v in b]
    L=[]
    for j in I:
        # Divide 2*t^j - r_j by 1+t^2 after clearing R.
        if both:
            r=[comb(18,k)*(1,0,-1,0)[(j-k)%4] for k in range(19)]
        else:
            r=[(-1)**(j//2)*v for v in (odd if j%2 else even)]
        z=[2*R*(k==j)-r[k] for k in range(19)]
        for k in I:
            z[k+2]-=z[k]
        assert z[-2:]==[0,0]
        z[0]+=r[0]
        z[16]+=r[18]
        if both:
            row=[65*z[k]+126*R*(k==j) for k in I]
            assert row[0]==2*Q*(j==0) and row[16]==(63*Q//64)*(j==16)
            assert all(row[k]==0 for k in I if (k-j)%2)
        else:
            row=[63*z[k]+2*R*(k==j) for k in I]
            assert row[0]==32*Q*(j==0) and row[16]==(Q//2)*(j==16)
        L.append(row)
    return L,Q

def check_effect(L,Q):
    # Positive definiteness of diag(B) - D L^t diag(B) L D, clearing Q
    # and all powers of two. Congruent to the failure effect.
    scale=Q*2**16
    G=[[(i==k)*B[i]*scale**2-2**(i+k)*sum(B[j]*L[j][i]*L[j][k] for j in I)
        for k in I] for i in I]
    # Fraction-free elimination. Each pivot is a leading principal minor.
    previous=1
    for r in I:
        pivot=G[r][r]
        assert pivot>0
        for i in range(r+1,17):
            for k in range(r+1,17):
                v=pivot*G[i][k]-G[i][r]*G[r][k]
                G[i][k],rem=divmod(v,previous)
                assert rem==0
        previous=pivot
    print("PASS contraction by 17 strictly positive leading principal minors")

def shift(poly):
    # Coefficients of poly(1+x).
    return [sum(comb(j,k)*poly[j] for j in range(k,len(poly))) for k in range(len(poly))]

def curves(L,Q,both):
    # P_j is the output square for (1,t,...,t^16), omitting common input
    # scale factors. M=sum P_j, W=(1+t^2)^16, H_j=P_j W - M B_j t^(2j).
    P=[[B[j]*v for v in mul(L[j],L[j])] for j in I]
    M=list(map(sum,zip(*P)))
    W=[0]*33
    W[::2]=B
    factor=4 if both else 1024
    gap=M.copy()
    assert Q**2%4**16==0
    for k in I:
        gap[2*k]-=factor*Q**2*B[k]//4**k
    assert gap[0]==0
    assert all(z>0 for z in shift(gap))
    g=shift(gap[::-1])
    assert all(z>0 for z in g[:-2]) and g[-2]>=0 and g[-1]==0
    print("PASS exact minimum",factor,"/ 4^16 by two polynomial shifts")
    if not both:
        # At t=-1 the output count law is far from the target.
        scores=[B[j]*sum((-1)**k*v for k,v in enumerate(row))**2 for j,row in enumerate(L)]
        assert sum(scores)>0
        den=sum(scores)*2**16
        gap=sum(abs(a*2**16-b*sum(scores)) for a,b in zip(scores,B))
        assert gap*100>2*49*den
        print("PASS return failure at t=-1, conditional TV above 0.49")
    H=[]
    for j in I:
        col=mul(P[j],W)
        for i,x in enumerate(M):
            col[i+2*j]-=B[j]*x
        H.append(col)
    H.append(mul(M,W))
    # Bernstein rows for x=t/(1+t) after homogenizing to degree 64.
    return [[v*(factorial(64)//comb(64,k)) for v in vals]
            for k,vals in enumerate(zip(*H))]

def split(rows):
    left=[]
    right=[]
    for k in reversed(range(65)):
        left.append([v<<k for v in rows[0]])
        right.append([v<<k for v in rows[-1]])
        rows=[[v+w for v,w in zip(a,b)] for a,b in zip(rows,rows[1:])]
    return left, right[::-1]

def check_curve(rows,precision,depth=0):
    assert depth<16
    if all(r[17]>0 and precision*sum(map(abs,r[:17]))<2*r[17] for r in rows):
        return 1,depth
    a,b=split(rows)
    l,i=check_curve(a,precision,depth+1)
    r,j=check_curve(b,precision,depth+1)
    return l+r,max(i,j)

if __name__=="__main__":
    for both in (False,True):
        print("Both directions" if both else "Outward only")
        L,Q=matrix(both)
        print("PASS exact homogeneous division and both endpoint columns")
        check_effect(L,Q)
        precision=1000 if both else 10000
        count,depth=check_curve(curves(L,Q,both),precision)
        print("PASS TV below 1 /",precision,"on",count,"Bernstein intervals, max depth",depth)
