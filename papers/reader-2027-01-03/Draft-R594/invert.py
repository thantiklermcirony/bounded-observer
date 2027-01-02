"""Finite single-point gravitational reconstruction, rational arithmetic."""
from fractions import Fraction as F
from itertools import combinations_with_replacement as choose
from math import prod
def mons(d):return list(choose(range(3),d))
def sym(x,u):return prod(x[i] for i in u)
def dot(x,y):return sum(i*j for i,j in zip(x,y))
def cross(x,y):return tuple(x[i]*y[j]-x[j]*y[i] for i,j in [(1,2),(2,0),(0,1)])
def data(n,u,c,d):
    e=cross(n,u);f=cross(n,e);h=dot(n,n)
    A=[[c*(h*e[i]*e[j]-f[i]*f[j])+d*(e[i]*f[j]+f[i]*e[j]) for i in range(3)] for j in range(3)]
    assert all(dot(row,n)==0 for row in A) and sum(A[j][j] for j in range(3))==0
    assert any(any(row) for row in A)
    return n,A
def rows(n,A,a):
    assert a in (0,1)
    columns=mons(4) if a==0 else mons(3)+mons(5)
    result=[]
    for i,j in mons(2):
        co=dict.fromkeys(columns,0)
        def add(m,v):co[tuple(sorted(m))]+=v
        for b in range(3):
            for c in range(3):
                w=A[b][c]
                if a==0:add((i,j,b,c),w)
                else:
                    add((i,b,c),n[j]*w);add((j,b,c),n[i]*w)
                    for k in range(3):add((i,j,b,c,k),-2*n[k]*w)
        result.append(list(co.values()))
    return result
def gauss(A):
    from math import gcd
    piv={};ids=[]
    for idx,row in enumerate(A):
        vec=list(row)
        for j in range(len(vec)):
            if not vec[j]:continue
            if j not in piv:
                piv[j]=vec;ids.append(idx);break
            v=piv[j]
            vec=[x*v[j]-y*vec[j] for x,y in zip(vec,v)]
            g=gcd(*vec)
            if g>1:vec=[x//g for x in vec]
        if len(piv)==len(row):break
    return ids
def inv(A):
    ids=gauss(A);d=len(A[0]);assert len(ids)==d
    r=[list(map(F,A[j]))+[F(k==i) for k in range(d)] for i,j in enumerate(ids)]
    for i in range(d):
        j=next(h for h in range(i,d) if r[h][i])
        r[j],r[i]=r[i],r[j]
        r[i]=[x/r[i][i] for x in r[i]]
        for h in range(d):
            if h!=i and r[h][i]:
                r[h]=[x-r[h][i]*y for x,y in zip(r[h],r[i])]
    return [[F(0) if j not in ids else h[d+ids.index(j)] for j in range(len(A))] for h in r]
def transpose(A):return list(map(list,zip(*A)))
def rank(packets):
    return [len(gauss([r for n,A in packets for r in rows(n,A,a)])) for a in (0,1)]

packets=[((1, 0, 1), [[-1, -1, 1], [-1, 2, 1], [1, 1, -1]]), ((0, 1, 1), [[2, 0, 0], [0, -1, 1], [0, 1, -1]]), ((1, -1, -1), [[1, 0, 1], [0, -1, 1], [1, 1, 0]]), ((1, -1, 0), [[1, 1, -1], [1, 1, -1], [-1, -1, -2]]), ((1, 1, 0), [[1, -1, 0], [-1, 1, 0], [0, 0, -2]]), ((0, 1, -1), [[-2, 1, 1], [1, 1, 1], [1, 1, 1]])]

def make_rows(a):
    tables=[rows(n,A,a) for n,A in packets]
    return [[sum(sym(n,k)*tables[b][j][l] for b,(n,A) in enumerate(packets))
             for l in range(len(tables[0][0]))] for k in mons(3-a) for j in range(6)]
def matmul(B,C):
    t=transpose(C)
    return [[dot(r,c) for c in t] for r in B]
def left(M):
    T=transpose(M)
    return matmul(inv(matmul(T,M)),T)
def read(src,a):
    # Direct response from the energy weighted gas, no coefficient tables.
    answer=[]
    for u in mons(3-a):
        for i,j in mons(2):
            z=F(0)
            for n,A in packets:
                for energy,v in src:
                    q=dot(v,[dot(r,v) for r in A])
                    sig=v[i]*v[j] if not a else n[i]*v[j]+n[j]*v[i]-2*v[i]*v[j]*dot(v,n)
                    z+=energy*sym(n,u)*q*sig
            answer.append(z)
    return answer
def estimate(M,G,src,a):
    obs=read(src,a)
    m=[dot(r,obs) for r in G]
    assert [dot(r,m) for r in M]==obs
    indices=mons(4) if a==0 else mons(3)+mons(5)
    want=[sum(w*sym(v,q) for w,v in src) for q in indices]
    assert m==want
    return dict(zip(indices,m))
def tetra(beta):
    from itertools import product
    return [(1+beta*prod(x),tuple(F(i,2) for i in x))
            for x in product([-1,1],repeat=3) if 1+beta*prod(x)]
def extra():
    result=[]
    for direction,speed,w in [((1,0,0),F(4,5),F(5,3)),((1,2,2),F(1,3),F(2)),
                                ((2,-3,6),F(5,49),F(13,2))]:
        result+=[(w,tuple(x*speed*t for x in direction)) for t in [-1,1]]
    return result+[(F(1),(0,0,0))]
def main():
    for n,A in packets:
        assert all(dot(row,n)==0 for row in A)
        assert transpose(A)==A and sum(A[i][i] for i in range(3))==0
    assert rank(packets)==[15,31]
    assert len(gauss([[sym(n,m) for m in mons(2)] for n,A in packets]))==6
    print('Six transverse trace-free polarizations, independent squared directions')
    mats=[]
    for a in (0,1):
        M=make_rows(a);G=left(M);d=len(M[0])
        assert matmul(G,M)==[[int(i==j) for j in range(d)] for i in range(d)]
        bound=max(sum(map(abs,r)) for r in G)
        mats.append((M,G))
        print('a =',a,'matrix',len(M),'by',d,'exact left inverse, max row sum <',
              (int(10**6*bound)+1)/10**6)
        if a:
            i=mons(3).index((0,1,2))
            b=sum(map(abs,G[i]))
            print('M_xyz max error multiplier <',(int(10**6*b)+1)/10**6)
    for beta in [F(k,2) for k in range(-2,3)]:
        for gas in [tetra(beta),tetra(beta)+extra()]:
            assert all(dot(v,v)<=1 for w,v in gas)
            assert all(sum(w*v[i] for w,v in gas)==0 for i in range(3))
            m={q:x for a,(M,G) in enumerate(mats) for q,x in estimate(M,G,gas,a).items()}
            assert len(m)==46 and m[0,1,2]==beta
        print('Both samples, bias',str(beta),'46/46 moments, xyz',str(m[0,1,2]))
    # Energy distributions over velocities can agree for different masses.
    u=tuple(F(x,2) for x in (1,1,1))
    den=[(2,u),(2,tuple(-x for x in u))]
    split=[(F(1,2)*4,v) for _,v in den]
    assert all(read(den,a)==read(split,a) for a in range(2))
    # Sixth differences erase all polynomial readings through degree five.
    from math import comb
    def pair(j):
        return [(comb(6,i),(F(i-3,4),0,0)) for i in range(j,7,2)]
    l,r=pair(0),pair(1)
    mm=lambda b,d:sum(w*v[0]**d for w,v in b)
    assert [mm(l,d)==mm(r,d) for d in range(7)]==[True]*6+[False]
    assert all(read(l,a)==read(r,a) for a in (0,1))
    print('Same energy over velocities for a mass swap. Distinct order-six pair, gap',mm(l,6)-mm(r,6))
if __name__=='__main__':main()
