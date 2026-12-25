"""Reconstruct unknown complex overlaps from 75 rational readings per control."""
from fractions import Fraction as Q
from pencil import line, cross, solve
if not __debug__:
    raise RuntimeError('Assertions required')

# Exact Gaussian rationals are pairs. A Hermitian two by two is [a,b,c,d]
# with diagonal a,b and upper entry c+i*d.
def add(p,q):
    return (p[0]+q[0],p[1]+q[1])
def scale(k,p):
    return (k*p[0],k*p[1])
def mul(p,q):
    return (p[0]*q[0]-p[1]*q[1],p[0]*q[1]+p[1]*q[0])
def conj(p):
    return (p[0],-p[1])
def dot(x,y):
    return add(mul(conj(x[0]),y[0]),mul(conj(x[1]),y[1]))
def vector(*v):
    return tuple((Q(a),Q(b)) for a,b in v)
def action(M,z):
    a,b,c,d=M
    return (add(scale(a,z[0]),mul((c,d),z[1])),add(mul((c,-d),z[0]),scale(b,z[1])))
def physical(z):
    # V columns (1,1), (1+i,2). No entry of V is sent to inference.
    return (add(z[0],mul((1,1),z[1])),add(z[0],scale(2,z[1])))
def rotate(v,reverse=False):
    r=-sn if reverse else sn
    return (add(scale(cs,v[0]),scale(r,v[1])),
            add(scale(-r,v[0]),scale(cs,v[1])))
def model(j,v):
    x,y=rotate(v) if j else v
    out=scale(Q(5,4),x),scale(5,y)
    return rotate(out,True) if j else out

grid=[(t,u) for t in range(5) for u in range(5-t)]
def generate(j):
    data=[]
    for i,(t,u) in enumerate(grid):
        v=physical(vector((1,0),(t,u)))
        x,y=rotate(v) if j else v
        p=mul(conj(x),x)[0]/dot(v,v)[0]
        assert 0<p<1
        samples=[]
        for s in map(Q,(6,7,8,9,10)):
            f=p/(Q(5,4)-s)+(1-p)/(5-s)
            # Different nonsingular chart for each mixture and each control.
            A,B,C,D=2+i+j,3-i,1+i,(-10-i-j)
            assert A*D-B*C
            samples.append((s,(A*f+B)/(C*f+D)))
        data.append((t,u,samples))
    return data

def fit(rows):
    # G11=1 fixes the unobservable scale. Solve the homogeneous Rayleigh data
    # by exact normal equations, then check every original row.
    n=7
    normal=[[sum(r[i]*r[j] for r in rows) for j in range(n+1)] for i in range(n)]
    ans=solve(normal)
    assert all(sum(x*y for x,y in zip(r,ans))==r[-1] for r in rows)
    return [Q(1)]+ans[:3],ans[3:]

def infer(data):
    views=[line(v,2) for t,u,v in data]
    P=cross(views[0],next(l for l in views if l[1]!=views[0][1]))
    T=-P[1]
    rows=[]
    for (t,u,_),(q,D) in zip(data,views):
        assert [a+(P[1]-q[1])*b for a,b in zip(q,D)]==P
        # D(s)=s-d, so the spectral mean is T-d.
        mean=T+D[0]
        b=[1,t*t+u*u,2*t,-2*u]
        rows.append([-mean*x for x in b[1:]]+b+[mean])
    g,k=fit(rows)
    return P,g,k

cs,sn=Q(3,5),Q(4,5)
G=[]
K=[]
for j in (0,1):
    P,g,k=infer(generate(j))
    assert P==[Q(25,4),-Q(25,4),Q(1)]
    assert g==[1,3,Q(3,2),Q(1,2)]
    G.append(g)
    K.append(k)
    print("Control",j,"Gram",*[str(x) for x in g],"energy form",*[str(x) for x in k])
assert G[0]==G[1] and K[0]!=K[1]
# The label-space generator is G^{-1}K. Its matrices need not be Hermitian
# in the arbitrary label coordinates. Compare two untried ordered products.
a,b,c,d=G[0]
det=a*b-c*c-d*d
assert det>0
inv=[z/det for z in [b,a,-c,-d]]
z=vector((1,0),(0,-1))
r=vector((1,2),(-2,3))
def pair(j,k):
    out=action(K[j],action(inv,action(K[k],z)))
    lhs=dot(r,out)
    rhs=scale(Q(1,2),dot(physical(r),model(j,model(k,physical(z)))))
    assert lhs==rhs
    print("Withheld ordered amplitude",j,k,":",str(lhs[0]),"+ i *",str(lhs[1]))
    return lhs
assert pair(0,1)!=pair(1,0)
print("15 mixtures x 5 samples x 2 controls, exact unseen order checks passed.")

def evolve(j,v,operator):
    return tuple(add(scale(Q(25,15),x),scale(Q(-8,15),y)) for x,y in zip(v,operator(j,v)))
def event(j,k):
    mat=lambda a,v:action(inv,action(K[a],v))
    after=evolve(j,evolve(k,z,mat),mat)
    amp=dot(r,action(G[0],after))
    prob=mul(conj(amp),amp)[0]/(dot(r,action(G[0],r))[0]*dot(z,action(G[0],z))[0])
    observed=evolve(j,evolve(k,physical(z),model),model)
    actual=dot(physical(r),observed)
    alt=mul(conj(actual),actual)[0]/(dot(physical(z),physical(z))[0]*dot(physical(r),physical(r))[0])
    assert amp==scale(Q(1,2),actual) and prob==alt and 0<=prob<=1
    print("Control %d then %d, probability %s (%.7f)"%(k,j,prob,float(prob)))
    return prob
assert event(1,0)!=event(0,1)

# Strong contrast designed analytically after the first example.
cs,sn=Q(12,13),Q(5,13)
P,g,K[1]=infer(generate(1))
assert g==G[0] and P==[Q(25,4),-Q(25,4),Q(1)]
print("Second design, control 1 energy form",*[str(x) for x in K[1]])
z=vector((2,0),(-1,0))
r=vector((3,1),(-2,0))
assert event(1,0)==Q(1,57122)
assert event(0,1)==Q(57121,57122)
