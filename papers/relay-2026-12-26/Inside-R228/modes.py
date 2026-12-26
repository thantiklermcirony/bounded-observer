"""R228. One material line, fully coupled temporal rank. Python 3, no packages.
All power series and the recovered squared lapse use exact rational arithmetic.
"""
from fractions import Fraction as F
from itertools import combinations
from math import prod

class Jet:
    """Ordinary Taylor coefficients in the counter t through known order."""
    def __init__(self,v):
        self.a = list(map(F,v))
        assert self.a
    def __getitem__(self,i): return self.a[i]
    def __len__(self): return len(self.a)
    def constant(self,c): return Jet([c]+[0]*(len(self)-1))
    def __neg__(self): return Jet([-x for x in self])
    def __add__(self,y):
        if not isinstance(y,Jet): y=self.constant(y)
        return Jet([a+b for a,b in zip(self,y)])
    __radd__=__add__
    def __sub__(self,y): return self+(-y)
    def __rsub__(self,y): return -self+y
    def __mul__(self,y):
        if not isinstance(y,Jet): return Jet([x*y for x in self])
        return Jet([sum(self[j]*y[i-j] for j in range(i+1))
                    for i in range(min(len(self),len(y)))])
    __rmul__=__mul__
    def __truediv__(self,y):
        if not isinstance(y,Jet): return Jet([x/y for x in self])
        a=[]
        for i in range(min(len(self),len(y))):
            a.append((self[i]-sum(a[j]*y[i-j] for j in range(i)))/y[0])
        return Jet(a)
    def d(self): return Jet([i*self[i] for i in range(1,len(self))])

def mat(n,m,fn): return [[fn(i,j) for j in range(m)] for i in range(n)]
def inner(x,y): return sum(a*b for a,b in zip(x,y))
def mm(A,B): return [[inner(row,col) for col in zip(*B)] for row in A]
def trace(A): return sum(row[i] for i,row in enumerate(A))
def block(z): return [z[0:3],z[3:6],z[6:9]]
def flat(A): return [x for row in A for x in row]

def reduce_rows(A):
    """Gauss-Jordan with coefficient columns first. Returns signed pivot product."""
    B=[list(map(F,row)) for row in A]
    pivots=[]
    det=F(1)
    for j in range(len(B[0])):
        i=len(pivots)
        row=next((k for k in range(i,len(B)) if B[k][j]),None)
        if row is None: continue
        if row!=i:
            B[i],B[row]=B[row],B[i]
            det=-det
        d=B[i][j]
        det*=d
        pivots.append(j)
        B[i]=[x/d for x in B[i]]
        for k in range(len(B)):
            if k!=i and B[k][j]:
                B[k]=[x-B[k][j]*y for x,y in zip(B[k],B[i])]
    return B,pivots,det

def inverse(A):
    n=len(A)
    R,cols,det=reduce_rows([row+[int(i==j) for j in range(n)] for i,row in enumerate(A)])
    assert cols==list(range(n)), "singular"
    return [row[n:] for row in R],det

def forward():
    # Two homogeneous modes followed by ten standing pairs.
    K=[(0,0,0)]*2+[(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1),
                     (1,-1,-1),(1,-1,0),(1,-1,1),(1,1,-1)]
    ident=flat(mat(3,3,lambda i,j:int(i==j)))
    init=ident+ident+[1,F(3,10)]+[1,F(1,2)]+[F(1,10)]*10
    init.extend(F(x,4) for x in (1,-1,1,1,-1,1,-1,0,-1,0,0,0))
    X=[[v] for v in init]
    for l in range(11):
        z=list(map(Jet,X))
        U,H=block(z[:9]),block(z[9:18])
        n,B=z[18:20]
        A,V=z[20:32],z[32:]
        W=inner(A,A)
        theta=trace(H)
        S=mat(3,3,lambda i,j:sum(a*a*k[i]*k[j] for a,k in zip(A,K)))
        US=mm(U,S)
        HU=mm(H,U)
        if l==0:
            # Nonzero projected stress and variable trace for OneLine section 4.
            assert [[v[0] for v in row] for row in S]==[
                [F(j,100) for j in row] for row in ((7,-1,0),(-1,7,0),(0,0,6))]
        tau=n+n*W/2-inner(V,V)+trace(US)+2*W
        if l==1:
            assert tau[0]==F(163,40) and tau[1]==-F(3,2)
            print("Initial stress projection -1/100, trace 163/40, rate -3/2.")
        energy=n+B+n*W/2
        pressure=B/3
        # Hamiltonian constraint and symmetry through each current order.
        assert (theta*theta-trace(mm(H,H))-2*energy-inner(V,V)-W-trace(US))[l]==0
        assert all(U[i][j][l]==U[j][i][l] and HU[i][j][l]==HU[j][i][l]
                   for i,j in combinations(range(3),2))
        dU=[-2*x for x in flat(HU)]
        dH=flat(mat(3,3,lambda i,j:US[i][j]-theta*H[i][j]
                    +(energy-pressure+W)*int(i==j)/2))
        dV=[-theta*v-(1+n+inner(k,[inner(row,k) for row in U]))*a
             for a,v,k in zip(A,V,K)]
        rhs=dU+dH+[-theta*n,-4*theta*B/3]+V+dV
        assert len(rhs)==len(X)
        for dest,entry in zip(X,rhs):
            dest.append((entry/(A[0]*A[0]))[l]/(l+1))
    z=list(map(Jet,X))
    A=z[20:32]
    denom=A[0]*A[0]
    truth=denom.constant(1)/(denom*denom)
    # Q(0) = I, so angular validation uses only the initial covectors.
    angles=[[F(inner(u,v)**2,inner(u,u)*inner(v,v)) for v in K[2:]] for u in K[2:]]
    return [a/A[0] for a in A[1:]],truth,angles

def infer(ratios):
    """Input: local ratio series only. No metric, masses or directions."""
    f=ratios[0]
    Fvol=f.d().constant(f.d()[0])/f.d()
    rates=[-(g.d().d()-f.d().d()*g.d()/f.d())/g for g in ratios[1:]]
    rows=[[r[i] for i in (0,2,3,4,5,6)] for r in rates]
    A=rows[:6]
    back,det=inverse(A)
    print("Six-mode determinant",det)
    residue=det.numerator*pow(det.denominator,-1,1009)%1009
    assert residue==516
    print("Nonzero residue modulo 1009:",residue)
    norm=lambda Z:max(sum(map(abs,row)) for row in Z)
    print("Floor of infinity-norm condition number",int(norm(A)*norm(back)))
    X=mm(rows,back)
    # First six rows become coordinate vectors. Require agreement on
    # all ten through the extra held-out Taylor orders as well.
    assert all(inner(row,rates[:6]).a==r.a for row,r in zip(X,rates))

    # Vanishing gradient at all six axes already removes every cubic
    # containing a repeated index. Only 20 squarefree terms remain.
    terms=list(combinations(range(6),3))
    equations=[[prod(x[j] for j in t if j!=i) if i in t else 0
                for t in terms] for x in X[6:] for i in range(6)]
    rref,pivots,_=reduce_rows(equations)
    assert len(pivots)==19
    print("Remaining cubic rank",len(pivots),"of 20. Total rank 55 of 56.")
    free,=set(range(20))-set(pivots)
    c=[F(0)]*20
    c[free]=F(1)
    for j,row in zip(pivots,rref): c[j]=-row[free]
    assert all(inner(row,c)==0 for row in equations)
    def cubic(x):
        return sum(z*prod(x[i] for i in t) for z,t in zip(c,terms) if z)
    def partial(x,*ind):
        return sum(z*prod(x[i] for i in t if i not in ind)
                   for z,t in zip(c,terms) if all(i in t for i in ind))
    base=[sum(col) for col in zip(*X)]
    def curvature(x):
        D=cubic(x)
        assert D
        b=[partial(x,i) for i in range(6)]
        # Hessian of -log|D|. Diagonal second partials of D vanish.
        return mat(6,6,lambda i,j:b[i]*b[j]/(D*D)
                   -(partial(x,i,j)/D if i!=j else 0))
    G=curvature(base)
    Gi=inverse(G)[0]
    dual=[inner(row,rates[:6]) for row in Gi]
    d=cubic(dual)
    lapse2=Fvol*Fvol*d/d[0]
    # Inverse Hessian of the dual determinant resolves squared angles.
    W=mm(mm(Gi,curvature([v[0] for v in dual])),Gi)
    C=mm(mm(X,inverse(W)[0]),list(zip(*X)))
    angles=mat(10,10,lambda i,j:C[i][j]/(rates[i][0]*rates[j][0]))
    return lapse2,angles

if __name__=="__main__":
    records,truth,reference=forward()
    estimate,angles=infer(records)
    assert len(estimate)==10 and estimate.a==truth.a[:10]
    print("Squared relative lapse through order 9: all ten coefficients exact.")
    print("First four coefficients:",*(str(x) for x in estimate[:4]))
    assert angles==reference
    print("Initial squared cosines: all 45 pairs exact.")
