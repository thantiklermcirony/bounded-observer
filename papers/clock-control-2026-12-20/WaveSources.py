"""Exact on-shell currents and ranks from free massive scalar waves."""
from fractions import Fraction as Q
from itertools import product, combinations_with_replacement
from math import isqrt
if not __debug__:
    raise SystemExit("Run with assertions enabled.")
I=range(4)
S=list(combinations_with_replacement(I,2))
sgn=[1,-1,-1,-1]
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def dual(v):
    return [x*s for s,x in zip(sgn,v)]
def eta(x,y):
    return dot(dual(x),y)
def solve(a,b):
    a=[list(map(Q,row))+[Q(y)] for row,y in zip(a,b)]
    for j in range(len(a)):
        h=next(k for k in range(j,len(a)) if a[k][j])
        a[h],a[j]=a[j],a[h]
        a[j]=[v/a[j][j] for v in a[j]]
        for k in range(len(a)):
            if k!=j:
                a[k]=[u-a[k][j]*v for u,v in zip(a[k],a[j])]
    return [row[-1] for row in a]
def rank(rows):
    p=1009
    pivots={}
    for row in rows:
        v=[x.numerator*pow(x.denominator,-1,p)%p for x in row]
        for j in sorted(pivots):
            if v[j]:
                v=[(a-v[j]*b)%p for a,b in zip(v,pivots[j])]
        if any(v):
            j=next(i for i,a in enumerate(v) if a)
            pivots[j]=[x*pow(v[j],-1,p)%p for x in v]
    return len(pivots)
def wave(U,w,q,four):
    W=-eta(w,w)
    assert W>0 and dot(U,w)==0 and eta(U,U)==1
    pairs=[]
    for n in ([6,8,12,24] if four else [6,8,12]):
        k=Q(4*n,n*n-W)
        L=Q(n*n+W,n*n-W)
        assert k>0 and L**2==1+W*k*k/4
        p,r=([L*x+s*k*v/2 for x,v in zip(U,dual(w))] for s in [-1,1])
        assert eta(p,p)==eta(r,r)==1 and p[0]>0 and r[0]>0
        t=[(p[a]*r[b]+p[b]*r[a])/2-(sgn[a]*(eta(p,r)-1)/2 if a==b else 0) for a,b in S]
        j=[q*(x+y)/2 for x,y in zip(p,r)]
        assert dot(w,j)==0 and all(dot(w,[t[S.index((min(a,b),max(a,b)))] for a in I])==0 for b in I)
        assert all(t[h]==L**2*U[a]*U[b]-k*k/4*(dual(w)[a]*dual(w)[b]+(W*sgn[a] if a==b else 0)) for h,(a,b) in enumerate(S))
        pairs.append((k,L,t,j,p,r))
    table=[[1,L,L*L,L/(k*k)] for k,L,*_ in pairs]
    weights=solve(list(zip(*table))[:len(table)],[1,1,1,0])
    assert sum(weights)==1 and sum(b*k*k for b,(k,*_) in zip(weights,pairs))==0
    T1=[Q(0)]*10
    J1=[Q(0)]*4
    field=[Q(0)]*4
    energy=Q(0)
    for b,(k,L,t,j,p,r) in zip(weights,pairs):
        intensity=abs(b)/(2*k)
        assert intensity>0
        energy+=intensity*(p[0]**2+r[0]**2)
        for i in range(10):
            T1[i]+=b*t[i]
        for i in I:
            J1[i]+=b*j[i]
            field[i]+=b*j[i]/(k*k*W)
    assert T1==[U[a]*U[b] for a,b in S] and J1==[q*x for x in U]
    if four: assert not any(field)
    else: assert any(field)
    return T1,J1,energy,sum(map(abs,weights))
V=[b for b in product(range(-2,3),repeat=3) if dot(b,b) in (5,8)]
D=[d for d in product(range(-1,2),repeat=3) if any(d)]
rows=[]; values=[]; selected=[]; columns=[]; costs=[]; norms=[]
for i in range(25):
    b=V[5*i%36]
    d=D[((i+1)**3+i)%26]
    r=isqrt(9-dot(b,b))
    U=[Q(x,r) for x in (3,*b)]
    q=(-1)**i
    for idx,d0 in enumerate([d,(1,0,0),(0,1,0),(0,0,1)]):
        w=[-dot(b,d0),*(3*x for x in d0)]
        t,j,cost,norm=wave(U,w,q,True)
        t0,j0,_,_=wave(U,w,q,False)
        assert t==t0 and j==j0
        if idx:
            columns.append([x*y for x in t+j for y in w])
            continue
        costs.append(cost);norms.append(norm)
        values.append(t+j)
        selected.append([x*y for x in t for y in w])
        for mu in I:
            row=[]
            for a,h in S:
                coeff=w[a] if h==mu else w[h] if a==mu else 0
                row.extend(coeff*x for x in t)
            assert sum(row[11*a] for a in range(10))==0
            rows.append(row)
ranks=(rank(values),rank(columns),rank([v[:40] for v in columns]),rank(selected),rank(rows))
assert ranks==(14,51,36,25,99)
print("All 100 directions checked with both 3 and 4 wave pairs, 700 pairs in total.")
print("Three pairs leave a nonzero potential gradient. Four cancel it in every case.")
print("Ranks from wave bilinears (value templates, joint slopes, stress slopes, prescribed slopes, inverse):",ranks)
print("Central energy density of 25 four-pair channels for unit slope commands, rounded up:",-(-sum(costs)//1))
print("Largest sum of absolute derivative weights, rounded up:",-(-max(norms)//1))
print("Exact rational field and wave identities. Continuum modes, no physical preparation or nonlinear run.")
# Test the lower-cost one-pair menu without forcing a dust pattern.
lookup={2:(3,4),5:(Q(3,2),1),8:(3,2),9:(Q(5,4),Q(1,2)),
 11:(Q(6,5),Q(2,5)),14:(Q(9,5),Q(4,5)),17:(Q(13,4),Q(3,2)),
 18:(3,Q(4,3)),26:(Q(21,5),Q(8,5)),27:(2,Q(2,3))}
vals=[];slopes=[];jets=[];restrictions=[];pieces=[]
for i in range(25):
    b=V[5*i%36]
    d=D[((i+1)**3+i)%26]
    r=isqrt(9-dot(b,b))
    U=[Q(x,r) for x in (3,*b)]
    q=(-1)**i
    for idx,d0 in enumerate([d,(1,0,0),(0,1,0),(0,0,1)]):
        w=[-dot(b,d0),*(3*x for x in d0)]
        W=-eta(w,w)
        L,k=map(Q,lookup[W])
        p,m=([L*x+s*k*y/2 for x,y in zip(U,dual(w))] for s in [-1,1])
        assert eta(p,p)==eta(m,m)==1 and p[0]>0 and m[0]>0
        assert all((40*x).denominator==1 for x in p+m)
        B=[(p[a]*m[h]+m[a]*p[h])/2-(sgn[a]*(eta(p,m)-1)/2 if a==h else 0) for a,h in S]
        j=[q*(x+y)/2 for x,y in zip(p,m)]
        if idx:
            jets.append([x*y for x in B+j for y in w])
            continue
        vals.append([(p[a]*p[h]+m[a]*m[h])/2 for a,h in S]+j)
        slopes.append([x*y for x in B for y in w])
        pieces.append(B)
        for mu in I:
            row=[]
            for a,h in S:
                row.extend(x*(w[a] if h==mu else w[h] if a==mu else 0) for x in B)
            assert sum(row[11*a] for a in range(10))==0
            restrictions.append(row)
direct=(rank(vals),rank(jets),rank([x[:40] for x in jets]),rank(slopes),rank(pieces),rank(restrictions))
assert direct==(14,51,36,25,10,99)
print("One pair per direction. Momentum units of 1/40. Ranks (central values, joint, stress, prescribed, B, inverse):",direct)
# Certified finite readout. Use rational sine series and an interval residual bound.
from math import factorial
def approx(x):
    assert abs(x)<11
    return sum((-1)**j*x**(2*j+1)/factorial(2*j+1) for j in range(40))
err=Q(11**81,factorial(81))
def infnorm(A):
    return max(sum(map(abs,row)) for row in A)
def certify(freq):
    n=len(freq)
    # Columns are pairs of samples at displacements +/- m.
    S0=[[approx(k*m) for m in range(1,n+1)] for k in freq]
    invcols=[solve(S0,[int(i==j) for i in range(n)]) for j in range(n)]
    B=infnorm(list(zip(*invcols)))
    loss=B*n*err
    assert loss<Q(1,10**20)
    c=solve(S0,freq)
    cinf=max(map(abs,c))
    return sum(map(abs,c))+n*cinf*loss/(1-loss),B/(1-loss)
peak=Q(0)
one=Q(0)
for W,(L,k) in lookup.items():
    one=max(one,certify([Q(k)])[0])
    freq=[Q(4*n,n*n-W) for n in (6,8,12,24)]
    loss,inv=certify(freq)
    peak=max(peak,loss)
def ceil6(v):
    return -(-v*1000000//1)
print('Certified read noise gains at integer displacements in wX, in millionths:',ceil6(one),ceil6(peak))
# The floating solver proposes an inverse. Integer products certify it.
import numpy as np
from math import lcm
def leftbound(raw,cap):
    A=[list(row[1:]) for row in raw]  # subtract N_00 I first
    d=lcm(*(a.denominator for row in A for a in row))
    M=np.array([[int(x*d) for x in row] for row in A],dtype=object)
    scale=10**10
    L=np.linalg.pinv(np.array(A,dtype=float))
    Z=np.array([[round(float(x)*scale) for x in row] for row in L],dtype=object)
    residual=Z@M-scale*d*np.eye(99,dtype=object)
    assert all(isinstance(x,int) for row in residual for x in row)
    delta=infnorm(residual)
    assert delta<scale*d
    assert infnorm(Z)*d < cap*(scale*d-delta)
    print("Certified inverse bound on quotient by identity, max norm below",cap)
leftbound(restrictions,15)
leftbound(rows,48)
assert ceil6(one)<5290000 and ceil6(peak)<4210000
