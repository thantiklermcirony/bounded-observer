"""Exact algebra for a compact classical laboratory. No PDE evolution performed."""
from fractions import Fraction as Q
from itertools import product, combinations_with_replacement as cwr
if not __debug__:
    raise SystemExit("Run with assertions enabled.")
I=range(4)
S=list(cwr(I,2))
D=[1,-1,-1,-1]
def g(a,b):
    return D[a] if a==b else 0
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
def rank(M):
    piv={}
    for row in M:
        v=[(a.numerator*pow(a.denominator,-1,1009))%1009 for a in row]
        for j in sorted(piv):
            if v[j]:
                v=[(x-v[j]*z)%1009 for x,z in zip(v,piv[j])]
        if any(v):
            j=next(j for j,x in enumerate(v) if x)
            piv[j]=[x*pow(v[j],-1,1009)%1009 for x in v]
    return len(piv)
def inverse(X):
    tr=[sum(D[a]*X[c,a,a] for a in I) for c in I]
    Y=lambda c,a,b:X[c,a,b]-g(a,b)*tr[c]/2
    return {(c,a,b):(Y(c,a,b)+Y(a,c,b)-Y(b,c,a))/2 for c,a,b in product(I,repeat=3)}
def forward(U):
    return {(c,a,b):U[c,a,b]+U[c,b,a]-g(a,b)*sum(D[d]*U[c,d,d] for d in I)
            for c,a,b in product(I,repeat=3)}
def vec(X):return [X[c,a,b] for c in I for a,b in S]
# The first four real fields have linearly independent gradients.
# U is the contraction of a symmetric second derivative with a first derivative.
basis=[]
for b in I:
    for i,j in S[1:]:
        U={k:Q(0) for k in product(I,repeat=3)}
        U[i,j,b]=U[j,i,b]=Q(1)
        U[0,0,b]=Q(i==j)
        X=forward(U)
        assert inverse(X)==U
        assert all(sum(D[d]*X[d,d,t] for d in I)==0 for t in I)
        basis.append(vec(X))
assert rank(basis)==36
print('Trace-free scalar Hessians onto force-compatible stress slopes: rank 36.')
selected=[]
constraints=[]
for i in range(1,26):
    a,b,c,d,e,f=[i**j%29-14 for j in range(1,7)]
    u=(1024+a*a+b*b+c*c,64*a,64*b,64*c)
    w=(-64*(a*d+b*e+c*f),u[0]*d,u[0]*e,u[0]*f)
    assert dot(u,w)==0
    X={(l,r,s):Q(w[l]*u[r]*D[r]*u[s]*D[s]) for l,r,s in product(I,repeat=3)}
    U=inverse(X)
    assert forward(U)==X
    assert all(U[r,s,t]==U[s,r,t] for r,s,t in product(I,repeat=3))
    assert all(sum(D[r]*U[r,r,t] for r in I)==0 for t in I)
    selected.append(vec(X))
    for nu in I:
        row=[]
        for r,t in S:
            alpha=w[r] if nu==t else w[t] if nu==r else 0
            row.extend(alpha*u[a]*u[b] for a,b in S)
        assert sum(row[11*j] for j in range(10))==0
        constraints.append(row)
assert rank(selected)==25 and rank(constraints)==99
print('All 25 old directions recovered exactly. Inverse gravity constraints: rank 99.')
# Central changes of T and j by real frame gradients and imaginary anchor gradients.
central=[]
for i,j in product(I,repeat=2):
    central.append([int(a==i and b==j)+int(a==j and b==i)-g(a,b)*g(i,j) for a,b in S]+[0]*4)
for i in I:central.append([0]*10+[int(i==a) for a in I])
assert rank(central)==14
print('Central stress and charge values: rank 14.')
# Positive radial branch of the room constraints with rational input cases.
count=0
for t in range(1,13):
    b=Q(4,5)*Q(10000-t*t,10000+t*t)
    z=Q(4,5)*Q(200*t,10000+t*t)
    assert b*b+z*z+Q(3,5)**2==1
    for sign in [-1,1]:
        tang=[Q(sign*i,40) for i in (1,2,3)]
        A=[Q(i,50) for i in (2,3,4)]
        charge=Q(sign*t,100)
        momentum=[x-charge*y for x,y in zip(tang,A)]
        Y=[x+charge*y for x,y in zip(momentum,A)]
        assert Y==tang
        G=3+dot(A,A)
        rho=(b*b+dot(Y,Y)+charge**2+G+1)/2
        assert 2*rho-dot(Y,Y)-charge**2-G-1==b*b
        count+=1
print('Room constraint algebra:',count,'nonzero potential and charge settings.')
# Twenty real equations. Unknowns: ten symmetric coefficients, two sets
# of 4 drift entries and scalar potential for real and imaginary parts.
def pair(coeff,v):
    # coefficients are the Hessian row using the ten upper triangle slots
    return [coeff+v+[0]*5,[0]*10+[0]*5+v]
M=[]
# Four real frame gradients plus an anchor with value one. Scalar
# Hessians may be reduced modulo the pilot rows for this rank test.
for i in range(5):
    v=[Q(j==i) for j in range(5)]
    z=[0]*10
    if i==4:z[0]=-1
    M+=pair(z,v)
for j,(a,b) in enumerate(S[1:],start=1):
    row=[0]*20
    row[j]=2 if a!=b else 1
    row[0]=int(a==b)
    M.append(row)
assert len(M)==19 and rank(M)==19 and rank([v[1:] for v in M])==19
sol=[g(a,b) for a,b in S]+[0]*4+[1]+[0]*5
assert all(dot(v,sol)==0 for v in M)
print('Ten complex fields, rank 19 of 20 real coefficients. Fixing G00 removes the kernel.')
# A massless family on a fixed chart cannot supply the same calibration.
M0=[v.copy() for v in M]
M0[8][0]=0
for s in [Q(1,2),Q(2),Q(5)]:
    assert all(dot(v,[s*g(a,b) for a,b in S]+[0]*10)==0 for v in M0)
print('Massless rescalings tested: 1/2, 2, 5.')

# Cubic metric variations in Gaussian time. Einstein gradient image.
def einstein(ij,abc):
    def dg(i,j,k,l,c):
        return int(tuple(sorted((i,j)))==ij and tuple(sorted((k,l,c)))==abc)
    def twice(a,b,k,l,c):
        return dg(a,l,b,k,c)+dg(b,k,a,l,c)-dg(a,k,b,l,c)-dg(b,l,a,k,c)
    delta={}
    for c in I:
        ric={(a,b):sum(D[k]*twice(k,a,k,b,c) for k in I) for a,b in product(I,repeat=2)}
        tr=sum(D[a]*ric[a,a] for a in I)
        for a,b in product(I,repeat=2):
            delta[c,a,b]=2*ric[a,b]-g(a,b)*tr
    assert all(sum(D[a]*delta[a,a,b] for a in I)==0 for b in I)
    return vec(delta)
cols=[einstein(ij,abc) for ij in cwr(range(1,4),2) for abc in cwr(I,3)]
assert rank(cols)==36
print('Cubic Gaussian metric variations:',len(cols),'columns. Divergence-free image rank 36.')
# Test nonorthogonal spatial gradients. Recover prescribed momentum and current.
def solve(A,b):
    rows=[[Q(x) for x in row]+[Q(y)] for row,y in zip(A,b)]
    for i in range(len(b)):
        j=next(j for j in range(i,len(b)) if rows[j][i])
        rows[i],rows[j]=rows[j],rows[i]
        rows[i]=[x/rows[i][i] for x in rows[i]]
        for j in range(len(b)):
            if i!=j:
                rows[j]=[x-rows[j][i]*y for x,y in zip(rows[j],rows[i])]
    return [t[-1] for t in rows]
for i in range(1,31):
    e=Q(i,1000)
    J=[[1,e,0,e],[e,1,e,0],[0,e,1,e]]
    Phi=[0,0,e,1]
    A=[e,2*e,-e]
    p=[e,-e,e]
    q=-e
    N=dot(Phi,Phi)
    u=solve([[dot(x,y) for y in J] for x in J],[p[j]+q*A[j] for j in range(3)])
    Y=[dot(u,v) for v in zip(*J)]
    z=[-q*v/N for v in Phi]
    assert -dot(z,Phi)==q
    assert [dot(Y,J[j])+A[j]*dot(z,Phi) for j in range(3)]==p
print("Nonorthogonal gradient compensation checks: 30.")
# At a normal origin, a cubic TT metric variation changes the scalar
# equation first in degree three at earliest, including the first-order
# coefficient from the derivative of the inverse metric density.
def lower(v):return [x*s for x,s in zip(v,D)]
polar=[]
for t in range(1,6):
    k=(1+t*t+t**4,2*t,2*t*t,1-t*t-t**4)
    e=(0,1-t*t+t**4,-2*t**3,-2*t)
    f=(0,-2*t**3,1+t*t-t**4,-2*t*t)
    assert dot(k,lower(k))==0
    for h in [lambda a,b:e[a]*e[b]-f[a]*f[b],lambda a,b:e[a]*f[b]+f[a]*e[b]]:
        trace=sum(D[i]*h(i,i) for i in I)
        assert trace==0
        assert all(2*dot(lower(k),[h(i,j) for i in I])-trace*k[j]==0 for j in I)
        # R_0i0j,0 has a term proportional to k_0^3 h_ij. The first
        # 4-jet obstruction needs just one nonzero component per wave.
        assert any(k[0]**3*h(i,j)!=0 for i,j in S)
        def change(a,b,c,d):
            return k[a]*k[c]*h(b,d)-k[b]*k[c]*h(a,d)-k[a]*k[d]*h(b,c)+k[b]*k[d]*h(a,c)
        polar.append([change(*v) for v in product(I,repeat=4)])
assert rank(polar)==10
print("Ten TT changes leave the scalar operator unchanged through degree two.")
# A concrete calibration in the central orthonormal frame. Four real
# marker waves, one nonvanishing anchor and five two-component pilots.
# Columns 0..9 are metric, columns 10..19 drift and scalar coefficients.
# Apply an invertible field combination and an arbitrary Hessian
# contribution from a nonlinear chart. Upper off-diagonal entries double.
for seed in range(1,14):
    def mix(row):
        r=row.copy()
        for j,(a,b) in enumerate(S):
            factor=1+(a!=b)
            for m in range(4):
                r[j]+=factor*(seed+j-m)*row[10+m]
        return r
    M1=[mix(r) for r in M]
    for i in range(4):
        for j in range(9):
            M1[2*i]=[a+(i-j)*seed*b for a,b in zip(M1[2*i],M1[10+j])]
    assert rank([r[1:] for r in M1])==19
print('Rank retained for 13 changes of the chart Hessian and of marker Hessians.')

# Nonzero pilot value, NO reduction by the anchor or the fourth marker.
# Round slice. Time derivative of the last pilot is zero. All mixed
# derivatives for the fourth marker vanish at the pole. For the first
# three they equal r times the corresponding spatial gradients.
for t in [Q(1,61),Q(1,97),Q(1,157)]:
    c=Q(8,5)*t/(1+t*t)
    r=Q(4,5)*(1-t*t)/(1+t*t)
    assert c*c+r*r==Q(16,25) and r>Q(3,5)
    raw=[]
    def add(val,vel,sp,free):
        h=[Q(0)]*10
        for ab,v in free.items():
            h[S.index(ab)]=(1+(ab[0]!=ab[1]))*v
        h[0]=sum(h[S.index((i,i))] for i in range(1,4))-val
        raw.extend(pair(h,[vel]+sp+[val]))
    zero=[0]*3
    add(1,Q(3,5),zero,{})
    for i in range(1,4):
        add(0,0,[int(j==i) for j in range(1,4)],{(0,i):r})
    add(1,r,zero,{(i,i):-1 for i in range(1,4)})
    slots=[ab for ab in S[1:] if ab!=(1,2)]
    for a,b in zip(slots[::2],slots[1::2]):
        add(0,0,zero,{a:t})
        raw[-1][S.index(b)]=(1+(b[0]!=b[1]))*t
        raw[-1][0]=int(b[0]==b[1])*t
    add(c,0,zero,{(1,2):t})
    assert len(raw)==20 and all(dot(v,sol)==0 for v in raw)
    assert rank(raw)==rank([v[1:] for v in raw])==19
print("Unreduced calibration with a nonzero pilot and zero pilot velocity: rank 19 in three settings.")
