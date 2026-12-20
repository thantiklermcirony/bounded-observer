"""Exact elimination for JointLaw and FieldError, using the standard library."""
from fractions import Fraction as Q
from itertools import combinations,combinations_with_replacement,product
D=range(4); I=range(6)
F=list(combinations(D,2))
S=list(combinations_with_replacement(D,2))
H=list(combinations_with_replacement(I,2))
def pair(a,b): return (a,b) if a<=b else (b,a)

def jets(vec):
    x,y,z=vec
    n=(x*x+y*y+z*z)
    from math import isqrt
    w=isqrt(n)
    assert n==w**2
    k=(w,x,y,z)
    a,b,c=sorted([1,2,3],key=lambda i: abs(k[i]),reverse=True)
    for t in [b,c]:
        u=[0]*4
        u[a]=-k[t]
        u[t]=k[a]
        X=tuple(k[i]*u[j]-k[j]*u[i] for i,j in F)
        yield k,X

def rows(vecs,order):
    for v in vecs:
        for k,X in jets(v):
            for j in D:
                for l in (I if order==2 else [None]):
                    row={}
                    for i,f in product(D,I):
                        val=k[i]*X[f]
                        if val:
                            row[10*(f if order==1 else H.index(pair(f,l)))+S.index(pair(i,j))]=val
                    yield row

def reduce_rows(rows):
    basis={}
    for row in rows:
        r={i:Q(a) for i,a in row.items() if a}
        while r:
            i=min(r)
            v=r[i]
            if i not in basis:
                basis[i]={j:a/v for j,a in r.items()}
                break
            for j,a in basis[i].items():
                t=r.get(j,0)-v*a
                if t: r[j]=t
                else: r.pop(j,None)
    return basis
vec=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1),(1,2,2)]

# Algebraic curvature, omit (03,12) fixed by Bianchi.
RC=[(f,h) for f,h in H if (f,h)!=(2,3)]
def gravity_jet(k,s):
    def h(i,j):
        return int(pair(i,j)==s)
    def curv(a,b,c,d):
        return k[a]*k[c]*h(b,d)-k[b]*k[c]*h(a,d)-k[a]*k[d]*h(b,c)+k[b]*k[d]*h(a,c)
    assert curv(0,1,2,3)-curv(0,2,1,3)+curv(0,3,1,2)==0
    return [curv(*F[m],*F[n]) for m,n in RC]
ks=[tuple(int(i==j) for j in D) for i in D]+[
  tuple(int(i==a)+sgn*int(i==b) for i in D) for a,b in F for sgn in (1,-1)]+[
 tuple(int(i!=a) for i in D) for a in D]
def grows():
    for k,s,j in product(ks,S,D):
        X=gravity_jet(k,s)
        yield {10*l+S.index(pair(i,j)):k[i]*x for i in D for l,x in enumerate(X) if k[i]*x}
def kernel(p,n):
    for t in range(n):
        if t not in p:
            z={t:Q(1)}
            for i in sorted(p,reverse=True):
                v=-sum(a*z[j] for j,a in p[i].items() if j in z)
                if v:z[i]=v
            yield z
def mixed(K,n):
    for a,b in combinations(range(n),2):
        for s in range(10):
            row={}
            for i,B in enumerate(K):
                h=B.get(10*b+s)
                g=B.get(10*a+s)
                if h:row[n*i+a]=h
                if g:row[n*i+b]=-g
            if row: yield row
G=reduce_rows(grows())
W=reduce_rows(rows(vec[:7],1))
KG=list(kernel(G,200))
KW=list(kernel(W,60))
K=KG+[{i+200:v for i,v in b.items()} for b in KW]

sg=(1,-1,-1,-1)
def basis(K,n):
    return list(kernel(reduce_rows(K),n))
def rc(A,a,b,c,d):
    if a==b or c==d:return 0
    i,j=pair(F.index(pair(a,b)),F.index(pair(c,d)))
    if (i,j)==(2,3):
        x=A[RC.index((1,4))]-A[RC.index((0,5))]
    else:x=A[RC.index((i,j))]
    return (1 if a<b else -1)*(1 if c<d else -1)*x
def read(slot,Z):
    a,b=slot
    if a==b: return 0
    return Z[F.index(pair(a,b))]*(1 if a<b else -1)
def ein(A):
    ric=[[sum(sg[i]*rc(A,i,a,i,b) for i in D) for b in D] for a in D]
    sc=sum(sg[i]*ric[i][i] for i in D)
    return [sg[a]*sg[b]*ric[a][b] - (sg[a]*Q(sc,2) if a==b else 0) for a,b in S]
def maxwell(Z):
    v=sum(sg[i]*sg[j]*Z[l]**2 for l,(i,j) in enumerate(F))
    return [-sg[a]*sg[b]*sum(sg[i]*read((a,i),Z)*read((b,i),Z) for i in D)
            + (sg[a]*Q(v,2) if a==b else 0) for a,b in S]
def unit(n,i):
    return [int(i==j) for j in range(n)]
def polar(X,Y):
    return [s-x-y for s,x,y in zip(maxwell([a+b for a,b in zip(X,Y)]),maxwell(X),maxwell(Y))]
def ein_vector():
    return {10*l+j:v for l in range(20) for j,v in enumerate(ein(unit(20,l))) if v}
def maxwell_vector(y):
    return {10*l+j:v for l in I for j,v in enumerate(polar(unit(6,l),unit(6,y))) if v}
def apply(A,X):
    return [sum(A.get(10*i+j,0)*x for i,x in enumerate(X)) for j in range(10)]

def lorentz(K,kind):
    # Generators act on lower indices. A symmetric contravariant output
    # has the negative transpose on each index.
    dlt=lambda a,b:int(a==b)
    for r,t in F:
        def L(a,b):
            return dlt(a,r)*dlt(b,t)-sg[r]*sg[t]*dlt(a,t)*dlt(b,r)
        for m in range([1,6,20][kind]):
            U=unit([1,6,20][kind],m)
            if kind==0: V=[0]
            elif kind==1:
                V=[sum(L(a,i)*read((i,b),U)+L(b,i)*read((a,i),U) for i in D) for a,b in F]
            else:
                def R(a,b,c,d):
                    return sum(L(a,i)*rc(U,i,b,c,d)+L(b,i)*rc(U,a,i,c,d)+
                               L(c,i)*rc(U,a,b,i,d)+L(d,i)*rc(U,a,b,c,i) for i in D)
                V=[R(*F[a],*F[b]) for a,b in RC]
            out=[{} for _ in S]
            for l,Z in enumerate(K):
                T=apply(Z,U)
                Y=apply(Z,V)
                for j,(a,b) in enumerate(S):
                    y=Y[j]+sum(L(i,a)*T[S.index(pair(i,b))]+L(i,b)*T[S.index(pair(i,a))] for i in D)
                    if y:out[j][l]=y
            yield from out

def factor(rows,n):
    # Each pivot row is accompanied by its exact expression in the original tests.
    piv={}
    def sub(v,k,w):
        for j,a in w.items():
            new=v.get(j,0)-k*a
            if new:v[j]=new
            else:v.pop(j,None)
    for m,A in enumerate(rows):
        V={i:Q(x) for i,x in A.items() if x}
        e={m:Q(1)}
        while V:
            l=min(V)
            k=V[l]
            if l not in piv:
                piv[l]=({j:x/k for j,x in V.items()},{j:x/k for j,x in e.items()})
                break
            row,r=piv[l]
            sub(V,k,row)
            sub(e,k,r)
    for i in sorted(piv,reverse=True):
        V,e=piv[i]
        for j in list(V):
            if j>i and j in piv:
                k=V[j]
                sub(V,k,piv[j][0])
                sub(e,k,piv[j][1])
        assert [j for j in V if j in piv]==[i]
    error=max(sum(abs(a) for a in f.values()) for b,f in piv.values())
    growth=max(sum(abs(b.get(j,0)) for b in kernel({i:v for i,(v,e) in piv.items()},n))
               for j in range(n))
    return len(piv),error,growth

def check_zero(rows,v):
    assert all(sum(t*v.get(i,0) for i,t in row.items())==0 for row in rows)

def witness():
    # Six axial directions leave a candidate local Hessian.
    # This test imposes wave equations only, without a covariance test.
    piv=reduce_rows(rows(vec[:6],2))
    assert len(piv)==200
    for w in kernel(piv,210):
        for j,row in enumerate(rows([vec[6]],2)):
            r=sum(v*w.get(i,0) for i,v in row.items())
            if r:
                check_zero(rows(vec[:6],2),w)
                print('Six axes pass. Oblique equation',j,'gives',r)
                print('Witness (symmetric field-pair slot times 10 plus output index, value):',
                      sorted((i,str(v)) for i,v in w.items()))
                return
    raise AssertionError('seventh wave should see a discrepancy')

def divergence_tests():
    # Check the sign of the field divergence on generators H=k times (k wedge a).
    count=0
    # Four axes plus six pair sums suffice to span symmetric products.
    cov=[k for k in ks if min(k)>=0 and sum(k)<=2]
    assert len(cov)==10
    for a,k,z in product(D,cov,I):
        X=[k[i]*int(j==a)-k[j]*int(i==a) for i,j in F]
        Z=unit(6,z)
        M=[sum(k[i]*sg[i]*sg[j]*read((i,j),X) for i in D) for j in D]
        T=polar(X,Z)
        for j in D:
            lhs=sum(k[i]*T[S.index(pair(i,j))] for i in D)
            rhs=-sg[j]*sum(read((j,i),Z)*M[i] for i in D)
            assert lhs==rhs
            count+=1
    return count

def main():
    assert len(ks)==20 and len(RC)==20
    # Every homogeneous cubic polynomial in a covector is determined by these values.
    cub=list(combinations_with_replacement(D,3))
    assert len(reduce_rows({l:k[a]*k[b]*k[c] for l,(a,b,c) in enumerate(cub)} for k in ks))==20
    assert len(reduce_rows(dict(enumerate(gravity_jet(k,h))) for k,h in product(ks,S)))==20
    assert len(G)==190 and len(W)==54
    assert len(reduce_rows(mixed(K,26)))==415
    print('Metric probes: rank 190 of 200. Twenty cubic samples span.')
    print('Two light polarizations at each of seven directions: rank 54 of 60.')
    print('Symmetry of the full second derivative: rank 415 of 416.')
    eye=[{j:1} for j in range(10)]
    ranks=[len(reduce_rows(lorentz(B,a))) for a,B in enumerate([eye,KW,KG])]
    assert ranks==[9,6,9]
    metric={S.index((a,a)):sg[a] for a in D}
    check_zero(lorentz([metric],0),{0:1})
    E=ein_vector()
    assert E
    check_zero(grows(),E)
    check_zero(lorentz([E],2),{0:1})
    print('Frame equivariance ranks on constant, field and curvature slots:',*ranks)
    B=[maxwell_vector(i) for i in I]
    for v in B:check_zero(rows(vec[:7],1),v)
    assert B[5][59]==1
    for i,j,l in product(I,I,range(10)):
        assert B[i].get(10*j+l,0)==B[j].get(10*i+l,0)
    # Flatten the Hessian in its independent derivative coordinates.
    free=[i for i in range(60) if i not in W]
    assert free[-1]==59
    h={26*(10+z)+20+l:B[l].get(t,0) for z,t in enumerate(free) for l in I}
    check_zero(mixed(K,26),h)
    A=factor(grows(),200)
    P=factor(rows(vec[:7],1),60)
    M=factor(mixed(K,26),416)
    assert [A,P,M]==[(190,18,2),(54,Q(125,8),1),(415,10,1)]
    assert 415 not in reduce_rows(mixed(K,26))
    cost=max(A[1],P[1])*(1+2*M[1]*max(A[2],P[2]))
    print('Pivot error, free-column growth:',[(str(p[1]),str(p[2])) for p in [A,P,M]])
    print('Maximum Hessian error coefficient',cost,'at normalization F23,F23 -> T33.')
    print(divergence_tests(),'field divergence component checks. Sign is minus the material force.')
    witness()
    print('Rational arithmetic only. No physical data.')
if __name__=='__main__':
    main()
