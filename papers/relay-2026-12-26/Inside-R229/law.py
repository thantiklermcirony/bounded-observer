"""Exact local test of metric actions depending on scalar curvature and Pontryagin density.
Formal Taylor coefficients are rational. No packages required.
"""
from fractions import Fraction as Q
from itertools import permutations, product
from math import prod

# Monomials use sorted tuples of coordinate indices, 0 denotes time.
class Jet(dict):
    def __init__(self,d=0):
        if isinstance(d,dict):
            super().__init__((k,Q(v)) for k,v in d.items() if v and len(k)<=4)
        else:super().__init__({():Q(d)} if d else {})
    @property
    def val(self):return self.get((),Q())
    def __add__(self,o):
        if not isinstance(o,Jet):o=Jet(o)
        z=dict(self)
        for k,v in o.items():z[k]=z.get(k,0)+v
        return Jet(z)
    __radd__=__add__
    def __neg__(self):return Jet({k:-v for k,v in self.items()})
    def __sub__(self,o):return self+(-o)
    def __rsub__(self,o):return (-self)+o
    def __mul__(self,o):
        if not isinstance(o,Jet):return Jet({k:v*o for k,v in self.items()})
        z={}
        for k,v in self.items():
            for j,w in o.items():
                if len(k)+len(j)<=4:
                    q=tuple(sorted(k+j));z[q]=z.get(q,0)+v*w
        return Jet(z)
    __rmul__=__mul__
    def d(self,i):return Jet({k[:k.index(i)]+k[k.index(i)+1:]:v*k.count(i)
                              for k,v in self.items() if i in k})
    def cut(self,r):return Jet({k:v for k,v in self.items() if len(k)<=r})
    def tp(self,r):return Jet({k:v for k,v in self.items() if k.count(0)==r})

T,X,Y,Z=[Jet({(i,):1}) for i in range(4)]
I=range(4)
J=range(1,4)
sign=[1,-1,-1,-1]
pairs=[(a,b) for a in I for b in I if a<=b]
def sg(p):return (-1)**sum(u>v for j,u in enumerate(p) for v in p[j+1:])
def M(fn):return [[fn(i,j) for j in I] for i in I]
def get(A,i,j):return A[i][j]
def mm(A,B):return M(lambda i,j:sum(A[i][l]*B[l][j] for l in I))
def det(A):return sum(sg(p)*prod(A[i][p[i]] for i in I) for p in permutations(I))
def trace(A):return sum(A[i][i] for i in I)
def lift(a):return M(lambda i,j:Jet(a[i-1][j-1]) if i*j else Jet())
def series(A,s,k):
    # A has constant one. Binomial series for A^s.
    assert A.val==1
    r=z=Jet(1)
    for j in range(k):
        z=(z*(A-1)).cut(k)*(Q(s-j)/(j+1))
        r+=z
    return r
def inverse(g):
    # Interpolate inverse at diag(1,-1,-1,-1) by a geometric series.
    z=M(lambda i,j: Jet(sign[i]*int(i==j)))
    a=M(lambda i,j:Jet(int(i==j))-sign[i]*g[i][j])
    inv=z
    for l in range(4):
        z=mm(a,z)
        inv=M(lambda i,j:inv[i][j]+z[i][j])
    return inv

def curvature(g):
    u=inverse(g)
    gam={(i,j,k):sum((g[l][j].d(k)+g[l][k].d(j)-g[j][k].d(l))*u[i][l] for l in I).cut(3)*Q(1,2)
         for i,j,k in product(I,repeat=3)}
    rm={}
    for a,b in product(I,repeat=2):
        for c in I:
            rm[a,b,c,c]=Jet()
            for d in range(c+1,4):
                r=gam[a,d,b].d(c)-gam[a,c,b].d(d)+sum(gam[a,c,l]*gam[l,d,b]-gam[a,d,l]*gam[l,c,b] for l in I)
                rm[a,b,c,d]=r.cut(2)
                rm[a,b,d,c]=-rm[a,b,c,d]
    ric=M(lambda b,d:sum(rm[a,b,a,d] for a in I))
    assert all(ric[i][j]==ric[j][i] for i,j in pairs)
    R=sum(u[i][j]*ric[i][j] for i,j in product(I,repeat=2)).cut(2)
    P=(-4*series(-det(g),Q(-1,2),2)*sum(rm[i,j,0,a]*rm[j,i,b,c]
         for a,b,c in ((1,2,3),(2,3,1),(3,1,2)) for i,j in product(I,repeat=2))).cut(2)
    return u,gam,rm,ric,R,P

def preparation(slope=1,offset=0):
    # The three contributions linear in x,y,z are trace-free and transverse.
    x,y,z=slope*X+offset,slope*Y,slope*Z
    K=lift([[1+2*y-z,3*z,2*y],[3*z,2-x+z,x],[2*y,x,3+x-2*y]])
    assert trace(K)==Jet(6)
    assert all(not sum(K[i][j].d(i) for i in J) for j in J)
    v2=9+14-trace(mm(K,K))
    v=series(v2*Q(1,9),Q(1,2),3)*3
    assert (v*v-v2).cut(3)==Jet()
    return K,v

waves=[(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1)]
def fields(v):
    out=[]
    for j,k in enumerate([(0,0,0)]*2+waves):
        a=Q(1) if not j else Q(1,2)
        d=v if not j else Jet(Q(int(j>=5),2))
        out.append((a+d*T+(-6*d-a*(2+sum(l*l for l in k)))*T*T*Q(1,2)).cut(2))
    return out

def evolve(slope=1,offset=0):
    K,v=preparation(slope,offset)
    A=fields(v)
    W=sum(a*a for a in A).cut(2)
    S=M(lambda i,j: (T*T*v.d(i)*v.d(j)+sum(k[i-1]*k[j-1]*a*a
                for k,a in zip(waves,A[2:]))).cut(2) if i*j else Jet())
    g=M(lambda i,j:Jet(int(i==j)*sign[i])-2*T*K[i][j])
    for l in range(4):
        u,gam,rm,ric,R,P=curvature(g)
        n=series(-det(g),Q(-1,2),2)
        p=series(n,Q(4,3),2)*Q(5,12)
        iso=((n+2*p+n*W*Q(1,2)+W)*Q(1,2)).cut(2)
        diff=M(lambda i,j:(S[i][j]-iso*g[i][j]-ric[i][j]).cut(2) if i*j else Jet())
        if l==3:break
        assert not any(diff[i][j].tp(m) for i in J for j in J for m in range(l))
        g=M(lambda i,j:g[i][j]-diff[i][j].tp(l)*T*T*Q(2,(l+1)*(l+2)))
    assert not any(diff[i][j] for i in J for j in J)
    assert all(ric[0][i].tp(0)==Jet() for i in J)
    assert ((ric[0][0]-R*Q(1,2)).tp(0)-(36-trace(mm(K,K)))*Q(1,2)).cut(2)==Jet()
    assert ((ric[0][0]-R*Q(1,2)).tp(0)-(Q(21,4)+Q(5,4)+v*v*Q(1,2))).cut(2)==Jet()
    return g,u,gam,rm,ric,R,P

def determinant(A):
    z=[list(map(Q,row)) for row in A]
    result=Q(1)
    for j in range(len(z)):
        piv=next((k for k in range(j,len(z)) if z[k][j]),None)
        if piv is None:return Q()
        if piv!=j:
            z[j],z[piv]=z[piv],z[j]
            result=-result
        val=z[j][j]
        result*=val
        z[j]=[v/val for v in z[j]]
        for k in range(j+1,len(z)):
            z[k]=[x-z[k][j]*y for x,y in zip(z[k],z[j])]
    return result

def columns(fields):
    g,u,gam,rm,ric,R,P=fields
    grad=lambda z:[z.d(i).val for i in I]
    def hess(z):
        return M(lambda i,j:z.d(i).d(j).val-sum(gam[l,i,j].val*z.d(l).val for l in I))
    def A(z):
        h=hess(z)
        tr=sum(h[a][a]*sign[a] for a in I)
        return M(lambda i,j:g[i][j].val*tr-h[i][j])
    def dr(c,i,j):
        return ric[i][j].d(c).val-sum(gam[l,c,i].val*ric[l][j].val+
                                         gam[l,c,j].val*ric[i][l].val for l in I)
    div={(j,c,d):dr(c,j,d)-dr(d,j,c) for j,c,d in product(I,repeat=3)}
    def C(z):
        # Covariant form of the variation of v P, v=z.
        h=hess(z);v=grad(z)
        w=M(lambda i,j:Q(0))
        for a,i,c,d in permutations(I):
            m=sg([a,i,c,d])*sign[i]
            for j in I:
                w[i][j]+=m*(sum(h[a][l]*rm[l,j,c,d].val for l in I)+v[a]*div[j,c,d])
        assert sum(sign[i]*w[i][i] for i in I)==0
        return M(lambda i,j:w[i][j]+w[j][i])
    def plus(X,Y):return M(lambda i,j:X[i][j]+Y[i][j])
    r,p=R-R.val,P-P.val
    rr,rp,pp=r*r*Q(1,2),r*p,p*p*Q(1,2)
    basis=[M(lambda i,j:g[i][j].val),M(lambda i,j:ric[i][j].val),
           A(r),plus(A(p),C(r)),C(p),
           A(rr),plus(A(rp),C(rr)),plus(A(pp),C(rp)),C(pp),
           M(lambda i,j:Q(int(i==j==0)))]
    return [[B[i][j] for B in basis] for i,j in pairs]

def invert(A):
    n=len(A)
    rows=[[Q(v) for v in r]+[Q(i==j) for j in range(n)] for i,r in enumerate(A)]
    for i in range(n):
        k=next(j for j in range(i,n) if rows[j][i])
        rows[i],rows[k]=rows[k],rows[i]
        z=rows[i][i]
        rows[i]=[v/z for v in rows[i]]
        for k in range(n):
            if k!=i:rows[k]=[x-rows[k][i]*y for x,y in zip(rows[k],rows[i])]
    B=[row[n:] for row in rows]
    assert all(sum(B[i][k]*A[k][j] for k in range(n))==int(i==j)
               for i,j in product(range(n),repeat=2))
    return B

def wave_rank():
    # Work in the local phase basis for each spatial pair.
    # Columns: value, time, three spatial, three mixed, six spatial Hessians.
    _,v=preparation()
    rows=[[1,3]+[0]*3+[v.d(i).val for i in J]+[0]*6,[Q(1,2)]+[0]*13]
    for l,k in enumerate(waves):
        a=Q(1,2)
        d=a*int(l>=3)
        rows.append([a,d]+[0]*6+[-a*k[i-1]*k[j-1] for i in J for j in J if i<=j])
        rows.append([0]*2+[a*u for u in k]+[d*u for u in k]+[0]*6)
    return determinant(rows)

def check():
    bundle=evolve()
    R,P=bundle[-2:]
    grad=lambda r:[r.d(i).val for i in I]
    print("Wave jet determinant",wave_rank())
    print("R, P =",R.val,P.val)
    print("dR =",*grad(R))
    print("dP =",*grad(P))
    area=grad(R)[1]*grad(P)[2]-grad(R)[2]*grad(P)[1]
    print("xy invariant minor",area)
    A=columns(bundle)
    d=determinant(A)
    print("Exact 10 by 10 response")
    for row in A:print(*row)
    print("Determinant",d)
    # Independent kinetic tensor at the origin from the wave amplitudes.
    kinetic=[Q(39,4) if i==j==0 else Q(0) if i*j==0 else
             sum(Q(k[i-1]*k[j-1],4) for k in waves) for i,j in pairs]
    response=[sum(x*y for x,y in zip(row,kinetic)) for row in invert(A)]
    assert response==[Q(143,48),1,0,0,0,0,0,0,0,Q(-97,24)]
    print("Recovered response",*response)
    assert wave_rank() and area==1536 and d==Q(-206387368315475783544245800960,3)
    assert determinant(columns(evolve(0)))==0
    print("Constant initial expansion matrix, determinant zero.")
    # Scaled columns. The error norm is the largest row sum.
    sizes=[max(abs(v) for v in col) for col in zip(*A)]
    Y=[[x/s for x,s in zip(row,sizes)] for row in A]
    B=invert(Y)
    norm=max(sum(map(abs,row)) for row in B)
    print("Column maxima",*sizes)
    print("Inverse infinity norm",format(float(norm),'.8f'))
    print("Safe strict row-sum tolerance 1 /",int(norm)+1)
    print("Error in scaled nonlinear terms under unit residual bound")
    print(*(format(float(sum(map(abs,row))),'.6f') for row in B[2:9]))
    # The physical TT slope can also be reversed.
    print("Determinant at opposite slope",determinant(columns(evolve(-1))))
    assert determinant(columns(evolve(-1)))!=0
if __name__=='__main__':check()
