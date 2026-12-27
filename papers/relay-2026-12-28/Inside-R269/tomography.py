"""Two ticks, two gaps. Exact tomography with Gaussian integer propagation."""
import numpy as np
from fractions import Fraction as F
from itertools import product

# Each index denotes (cos chi, sin chi) multiplied by the third entry.
phases=[(1,0,1),(3,4,5),(4,-3,5),(-3,4,5),(3,-4,5),(-4,-3,5),(0,1,1),(5,12,13)]
design=[(7,2),(4,3),(5,7),(0,2),(7,5),(2,1),(2,0),(6,6)]
extra=(1,4)
I=np.eye(4,dtype=object)
Z=0*I
T=np.triu_indices(4,1)

def ops(f,k):
    x,y,n=phases[k]
    assert x*x+y*y==n*n
    U=np.array([[3,4],[4,-3]],dtype=object)
    z=0*U
    p=64-f*f
    q=16*f
    assert p*p+q*q==(64+f*f)**2
    # Real shift blocks. Stay block includes the imaginary unit.
    R=(n*p*np.diag([1,0]).astype(object)@U,z)
    L=(n*p*np.diag([0,1]).astype(object)@U,z)
    S=(q*np.diag([-y,y]).astype(object)@U[::-1,:],q*x*U[::-1,:])
    return [(1,R),(0,S),(-1,L)],5*n*(64+f*f)

def compose(A,B,op=np.matmul):
    a,b=A;c,d=B
    return op(a,c)-op(b,d),op(a,d)+op(b,c)

def add(A,B):return A[0]+B[0],A[1]+B[1]
def square(A,h):
    a,b=A
    X,Y=compose((a.T,-b.T),A)
    return h*X,h*Y

def effects(i,j,f=3,g=4,deadline=2):
    U,p=ops(f,i)
    V,q=ops(g,j)
    blocks=[(l,r,compose(A,B,np.kron)) for l,A in U for r,B in V]
    S={(-1,1):(I,Z)}
    E=[(Z,Z),(Z,Z),(Z,Z)]
    den=(p*q)**(2*deadline)
    for t in range(1,deadline+1):
        out={}
        for (x,y),A in S.items():
            for l,r,B in blocks:
                tag=(x+l,y+r)
                out[tag]=add(out.get(tag,(Z,Z)),compose(B,A))
        for x,y in list(out):
            if y-x in (0,1):
                E[y-x]=add(E[y-x],square(out.pop((x,y)),(p*q)**(2*(deadline-t))))
        S=out
    for A in S.values():E[2]=add(E[2],square(A,1))
    assert np.array_equal(sum(a for a,b in E),den*I)
    assert np.array_equal(sum(b for a,b in E),Z)
    return E,den

# Coordinates are the first three diagonal entries, then upper triangle
# real and imaginary parts in lexicographic order. Last diagonal from trace.
def row(E,den):
    R,W=E
    assert np.array_equal(R,R.T) and np.array_equal(W,-W.T)
    major=[x-R[3,3] for x in R.diagonal()[:3]]
    return [F(int(x),den) for x in [R[3,3],*major,*(2*R[T]),*(2*W[T])]]

def table(settings=design,f=3,g=4,deadline=2):
    data=[]
    for i,j in settings:
        E,den=effects(i,j,f,g,deadline)
        data.extend([row(V,den) for V in E[:2]])
    return np.array(data,dtype=object)

def solve(A):
    n,k=A.shape
    W=np.hstack([A,np.eye(n,dtype=object)])
    h=0
    for j in range(k):
        t=next((t for t in range(h,n) if W[t,j]),None)
        if t is None:continue
        W[[h,t]]=W[[t,h]]
        W[h]=W[h]/W[h,j]
        for l in range(n):
            if l!=h and W[l,j]:
                W[l]=W[l]-W[l,j]*W[h]
        h+=1
    if h==k:assert np.array_equal(W[:k,k:]@A,np.eye(k,dtype=object))
    return h,W

def state():
    R=np.array([1,2,0,1],dtype=object)
    W=np.array([1,0,-2,3],dtype=object)
    a=np.outer(R,R)+np.outer(W,W)
    b=np.outer(W,R)-np.outer(R,W)
    return np.array([F(int(x),int(np.trace(a))) for x in [*a.diagonal()[:3],*a[T],*b[T]]])

def show(a):return ' '.join(f'{float(x):.7f}' for x in a)

def certificate():
    data=table()
    b,A=data[:,0],data[:,1:]
    r,U=solve(A)
    assert r==15
    B=U[:15,15:]
    H=U[15,15:]
    assert all(s==0 for s in H@A) and any(H)
    noise=max(sum(abs(s) for s in r) for r in B)
    G=A.T@A
    _,W=solve(G)
    LS=W[:,15:]@A.T
    assert np.array_equal(LS@A,np.eye(15,dtype=object))
    noise2=max(sum(abs(s) for s in r) for r in LS)
    return data,LS,H,noise,noise2

def main():
    data,B,H,n1,n2=certificate()
    b,A=data[:,0],data[:,1:]
    print('Rank of exact real response on trace-one Hermitian inputs: 15')
    print('Worst absolute row sums. Pivot %.7f. Least squares %.7f.'%(float(n1),float(n2)))
    x=state()
    y=b+A@x
    assert np.array_equal(B@(y-b),x)
    assert H@(y-b)==0
    print('  phases   same         near         no hit')
    for k,(i,j) in enumerate(design):
        s,t=y[2*k:2*k+2]
        assert min(s,t,1-s-t)>=0
        print(f'  {i} {j}     '+show([s,t,1-s-t]))
    C=table([extra])
    held=C[:,0]+C[:,1:]@(B@(y-b))
    assert np.array_equal(held,C[:,0]+C[:,1:]@x)
    print('Held out',extra,show([*held,1-sum(held)]))
    print('Conjugate state. Largest same or near probability change %.7f'%float(max(abs(A[:,9:]@(2*x[9:])))))
    print('One-tick rank',solve(table(deadline=1)[:,1:])[0])
    assert solve(table(deadline=1)[:,1:])[0]==2
    print('Equal stays. Rank on eight settings',solve(table(f=3,g=3)[:,1:])[0])
    assert solve(table(f=3,g=3)[:,1:])[0]==14
    # Repair equal walks. Only one extra position flag in one setting.
    # Gap one at actual positions (+1,+2) forces (+,+) followed by (+,stay).
    # Input effect q^3 p c^2 (C P_R C) tensor (C P_R C).
    C=np.array([[9,12],[12,16]],dtype=object)
    q,p=F(55,73)**2,F(48,73)**2
    r=q**3*p*F(9,25)/625
    flag=np.array(row((np.kron(C,C)*r.numerator,Z),r.denominator),dtype=object)
    for skip in range(8):
        U=table(design[:skip]+design[skip+1:],3,3)
        assert solve(U[:,1:])[0]==14
        V=np.vstack((U,flag))[:,1:]
        assert solve(V)[0]==15
    print('Equal stays. Every seven-setting subset has rank 14. One site flag restores rank 15.')
    axis=table(list(product([0,6],repeat=2)))
    assert not np.any(axis[:,10:])
    k=max(range(16),key=lambda j:abs(H[j]))
    z=y.copy();z[k]+=F(1,1000)
    assert H@(z-b)!=0 and z[k]+z[k^1]<1
    print('Correct data satisfy the redundant equation exactly. A 0.001 perturbation fails.')
    print('Both exact left inverses, every probability normalization and the held out prediction passed.')
if __name__=='__main__':main()
