"""Exchange calibration, ray fitting and two ports. Exact real rational examples."""
from fractions import Fraction as Q
from itertools import combinations
from math import factorial, prod, exp

if not __debug__:
    raise RuntimeError("Enable assertions")

def tr(A):
    return [list(r) for r in zip(*A)]

def mat(A,B):
    return [[sum(x*y for x,y in zip(r,c)) for c in tr(B)] for r in A]

def mv(A,x):
    return tr(mat(A,tr([x])))[0]

def diag(vals):
    return [[Q(x) if i==j else Q(0) for j in range(len(vals))]
            for i,x in enumerate(vals)]

def eliminate(A):
    n=len(A)
    R=[list(map(Q,r))+s for r,s in zip(A,diag([1]*n))]
    det=Q(1)
    for k in range(n):
        index=next((i for i in range(k,n) if R[i][k]),None)
        if index is None:
            return Q(0),None
        if k!=index:
            det=-det
            R[k],R[index]=R[index],R[k]
        h=R[k][k]
        det*=h
        R[k]=[x/h for x in R[k]]
        for j in range(n):
            if j!=k:
                h=R[j][k]
                R[j]=[x-h*y for x,y in zip(R[j],R[k])]
    return det,[r[n:] for r in R]

def inverse(A):
    d,m=eliminate(A)
    assert d
    return m

def same_ray(x,y):
    return any(x) and any(y) and all(a*d==b*c for a,b in zip(x,y) for c,d in zip(x,y))

def moment(t,n):
    return [Q(0)]*(n-1)+[Q(1)] if t is None else [Q(t)**k for k in range(n)]

def emit(t,w,levels,A):
    v=w if t is None else [weight/(x-t) for weight,x in zip(w,levels)]
    # Each recorded return may carry a completely different scalar.
    return [c*(Q(-7) if t is None else t*t+2) for c in mv(A,v)]

def exchange(vectors):
    n=len(vectors)
    gram=mat(vectors,tr(vectors))
    r=eliminate(gram)[0]/(factorial(n)*prod(gram[i][i] for i in range(n)))
    assert 0<=r<=Q(1,factorial(n))
    return r

def position(a,b,x,blank,pad):
    p=lambda u,v:exchange(pad+[u,v])
    d=p(x,blank)*p(a,b)
    R=p(x,a)*p(b,blank)/d
    S=p(x,b)*p(a,blank)/d
    return (1+R-S)/2,R,S

def fit(grid,vs):
    n=len(vs[0])
    A=tr([moment(t,n) for t in grid[:n]])
    B=tr(vs[:n])
    f=mv(inverse(A),moment(grid[n],n))
    b=mv(inverse(B),vs[n])
    return mat(mat(B,diag([v/u for u,v in zip(f,b)])),inverse(A))

def check_curve(grid,vs,V):
    return all(same_ray(mv(V,moment(t,len(V))),v) for t,v in zip(grid,vs))

def hankel(V):
    H=inverse(mat(tr(V),V))
    n=len(H)
    return all(H[i+1][j]==H[i][j+1] for i in range(n-1) for j in range(n-1))

def known_part(V):
    n=len(V)
    S=[[Q(i+1==j) for j in range(n)] for i in range(n)]
    return mat(mat(V,S),inverse(V))

def combine(U,V):
    # Solve A + u*x^T = B + v*y^T one column at a time.
    A,B=known_part(U),known_part(V)
    u,v=tr(U)[-1],tr(V)[-1]
    i,j=next((i,j) for i,j in combinations(range(len(U)),2) if u[i]*v[j]!=u[j]*v[i])
    inv=inverse([[u[i],-v[i]],[u[j],-v[j]]])
    result=[]
    for a,b in zip(tr(A),tr(B)):
        x,y=mv(inv,[b[i]-a[i],b[j]-a[j]])
        col=[p+x*q for p,q in zip(a,u)]
        assert col==[p+y*q for p,q in zip(b,v)]
        result.append(col)
    return tr(result)

cases=0
for n in range(2,6):
    grid=[None,Q(0),Q(1),Q(-1,2),Q(1,3),Q(7,4),Q(8,3),Q(11,4)][:n+3]
    levels=[Q(4+i) for i in range(n)]
    w=[Q(1)]*n
    other=[Q(-1)]+w[1:]
    I=diag([1]*n)
    A=[[Q(2 if i==j else (1 if j==i+1 else 0)) for j in range(n)] for i in range(n)]
    for read in (I,A):
        vs=[emit(t,w,levels,read) for t in grid]
        others=[emit(t,other,levels,read) for t in grid]
        for j in range(3,len(grid)):
            for indices in combinations([i for i in range(3,len(grid)) if i!=j],n-2):
                pad=[vs[i] for i in indices]
                t,R,S=position(vs[1],vs[2],vs[j],vs[0],pad)
                assert t==grid[j] and R==t*t and S==(t-1)**2
                second_step=emit(Q(2),w,levels,read)
                q,r,s=position(vs[1],vs[2],vs[j],second_step,pad)
                assert r==q*q and s==(q-1)**2 and 2*q/(1+q)==t
                cases+=1
        V=fit(grid,vs)
        U=fit(grid,others)
        assert check_curve(grid,vs,V) and check_curve(grid,others,U)
        if read==I:
            assert hankel(V) and hankel(U)
        # The two scalar ports have identical weights. The rays differ.
        assert all(x*x==y*y for x,y in zip(w,other))
        assert combine(U,V)==mat(mat(read,diag(levels)),inverse(read))
        # Unknown unequal increments. A second offset rules out the
        # alternative projective chart with its pole at the first center.
        dx,dy=Q(1,2),Q(3,4)
        path=lambda h: emit(h,w,levels,read)
        pad=[path(Q(-j-1)) for j in range(n-2)]
        q,R,S=position(path(Q(0)),path(dx),path(dy),path(dx+dy),pad)
        r=dy/dx
        assert q==r*r and R==q*q and S==(1-q)**2
        for h in [Q(1,8),Q(-1,8),Q(7,4)]:
            qu,_,_=position(path(Q(0)),path(dx),path(h),path(dx+dy),pad)
            assert (1+r)*qu/(qu+r)==h/dx
        c=(dx+dy)/2
        chart=lambda h:h*(dx-c)/(dx*(h-c))
        mixed=lambda h:chart(h+dx+dy)-chart(h+dy)-chart(h+dx)+chart(h)
        assert chart(dy)==-r and mixed(Q(0))==0 and mixed(Q(1,10))!=0
        # n+1 projective samples alone always fit another general frame.
        wrong=grid.copy()
        wrong[2]=Q(5,6)
        alt=fit(wrong,vs)
        assert check_curve(wrong[:n+1],vs[:n+1],alt)
        assert not check_curve(wrong,vs,alt)
    print("Size",n,"same scalar weights and distinct ports. Two exact recoveries.")
print(cases,"signed-coordinate checks with different reference subsets.")

# Four complex rays (1,0), (1,1), (1,i), (0,1) in dimension two.
# Their two-copy events are half the squared determinant divided by
# both squared vector norms. A real load would force the residual to vanish.
def complex_pair(a,b):
    def norm(z):
        return Q(z.real)**2+Q(z.imag)**2
    return norm(a[0]*b[1]-b[0]*a[1])/(2*sum(map(norm,a))*sum(map(norm,b)))
a,b,x,z=(1,0),(1,1),(1,1j),(0,1)
d=complex_pair(x,z)*complex_pair(a,b)
R=complex_pair(x,a)*complex_pair(b,z)/d
S=complex_pair(x,b)*complex_pair(a,z)/d
assert R-((1+R-S)/2)**2==1

# A polynomial frame with no Hermitian realization in its observed metric.
assert not hankel(diag([1,1,1]))
# A common non-affine transformation preserves all response rays,
# but changes what a direct reference should be.
T=lambda x: x/(1+x)
for x in levels:
    assert 1+x>0
new=[T(x) for x in levels]
w2=[a/(1+x) for a,x in zip(w,levels)]
for t in grid[1:]:
    assert same_ray(emit(t,w,levels,I),emit(T(t),w2,new,I))
    f=sum(a*a/(x-t) for a,x in zip(w,levels))
    f2=sum(a*a/(x-T(t)) for a,x in zip(w2,new))
    assert f2==f-sum(a*a/(1+x) for a,x in zip(w,levels))
assert not same_ray(w,w2)
print("Non-Hankel frame rejected. Nonlinear duplicate broken by direct reference.")

# Conservative elementary finite error propagation for two modes.
levels=[Q(-1),Q(1)]
w=[Q(1),Q(1)]
I=diag([1,1])
a,b,x,z=[emit(t,w,levels,I) for t in [Q(-1,2),Q(1,2),Q(1,4),None]]
t,R,S=position(a,b,x,z,[])
assert (t,R,S)==(Q(3,4),Q(9,16),Q(1,16))
p=lambda u,v:exchange([u,v])
values=[p(x,a),p(b,z),p(x,b),p(a,z),p(x,z),p(a,b)]
print("Six event probabilities",*[str(i) for i in values])
def interval(e):
    assert min(values)>e
    def extreme(offset,i):
        return (values[i]+offset)*(values[i+1]+offset)/((values[4]-offset)*(values[5]-offset))
    return ((1+extreme(-e,0)-extreme(e,2))/2,
            (1+extreme(e,0)-extreme(-e,2))/2)
for e in (Q(1,200),Q(1,100)):
    l,r=interval(e)
    assert Q(69,100)<l<t<r<Q(81,100)
    print("Radius",e,"coordinate in [%.8f, %.8f]"%(float(l),float(r)))
assert 12*exp(-2*160000*(1/200)**2)<0.005
