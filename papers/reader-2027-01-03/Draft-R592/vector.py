"""Independent Cauchy data tests of the spin-one and Dirac stress span.
Taylor coefficients over a prime field, no floating thresholds. Python 3.11.
"""
from itertools import combinations_with_replacement, product
from math import comb
from fractions import Fraction as Q
P = 1009
I = next(x for x in range(P) if x*x % P == P - 1)
sign = [1,-1,-1,-1]
pivots = {}

def add(z,key,w):
    w = (z.get(key,0)+w) % P
    if w:
        z[key] = w
    else:
        z.pop(key,None)

def pivot(z):
    while z:
        k = min(z)
        if k not in pivots:
            inv = pow(z[k],-1,P)
            pivots[k] = {a:b*inv%P for a,b in z.items()}
            break
        t = z[k]
        for u,v in pivots[k].items():
            add(z,u,-t*v)

def out(z,key,i,j,t):
    # Symmetrize and retain off-diagonals and T_ii + T_00
    if i != j:
        add(z,(sum(key),key,10*min(i,j)+max(i,j)),t)
    elif i:
        add(z,(sum(key),key,11*i),2*t)
    else:
        for r in (11,22,33):
            add(z,(sum(key),key,r),2*t)

def seeds(q):
    for a in range(q+1):
        for b in range(q+1-a):
            yield (0,a,b,q-a-b)

def step(x,i,d):
    return x[:i]+(x[i]+d,)+x[i+1:]

def diff(z,i,scale=1):
    return {step(x,i,-1):x[i]*v*scale%P for x,v in z.items() if x[i]}

def lap(z,m2=0):
    w={}
    for i in (1,2,3):
        for x,c in diff(diff(z,i),i).items():
            add(w,x,c)
    for x,c in z.items():
        add(w,x,-m2*c)
    return w

def spin1(n,m2):
    for j in range(n+3):
        for power in seeds(j):
            for k in (range(2) if m2 else range(6)):
                A=[{} for _ in range(4)]
                E=[{} for _ in range(4)]
                if m2:
                    # Spatial potential grad f, electric field -m^2 grad g.
                    f = {power:1}
                    if k==0:
                        for i in (1,2,3):
                            A[i]=diff(f,i)
                    else:
                        A[0]=lap(f)
                        for i in (1,2,3):
                            E[i]=diff(f,i,-m2)
                elif k<3:
                    A[k+1]={power:1}
                else:
                    i,l=1+k%3,1+(k+1)%3
                    E[i]=diff({power:1},l)
                    E[l]=diff({power:1},i,-1)
                t0={}
                for i in (1,2,3):
                    for u,v in diff(A[i],i).items():
                        add(t0,u,v)
                D=[t0]+[diff(A[0],i) for i in (1,2,3)]
                for i in (1,2,3):
                    for u,v in E[i].items():
                        add(D[i],u,v)
                # Propagate all four A components by the wave equations.
                H=[{} for _ in range(4)]
                for t in range(n+2):
                    for i,w in enumerate(A):
                        for u,v in w.items():
                            if t+sum(u)<=n+1:
                                add(H[i],step(u,0,t),v)
                    B=[{u:v*pow((t+1)*(t+2),-1,P)%P for u,v in lap(w,m2).items()} for w in A]
                    A,D=D,B
                lor={}
                for i in range(4):
                    for u,v in diff(H[i],i,sign[i]).items():
                        add(lor,u,v)
                assert not lor
                rows=[]
                for i in range(4):
                    if m2:
                        rows.extend((4,i,w,x) for w,x in H[i].items() if sum(w)<=n)
                    for l in range(4):
                        W=diff(H[l],i)
                        for w,x in diff(H[i],l).items():
                            add(W,w,-x)
                        rows.extend((l,i,w,x) for w,x in W.items())
                if rows:
                    yield min(sum(w) for _,_,w,_ in rows),rows

def vehicle(n,m2):
    rows=list(spin1(n,m2))
    pivots.clear()
    for (r,f),(s,g) in combinations_with_replacement(rows,2):
        if r+s>n:continue
        z={}
        for (a,i,u,x),(b,j,v,y) in product(f,g):
            if a!=b:continue
            w=tuple(k+l for k,l in zip(u,v))
            if sum(w)<=n:
                out(z,w,i,j,x*y*(m2 if a==4 else -sign[a]))
        pivot(z)
    return tally(n)

# Four-component Dirac basis, beta diagonal, alpha_i in Pauli off-diagonal blocks.
def pauli(i,k,h):
    a,b=divmod(k,2)
    if i==0:return k,1
    if i==3:return 2*(1-a)+b,1-2*b
    return 2*(1-a)+1-b,1 if i==1 else (1-2*b)*h

def fermions(n,m,h):
    for q in range(n+2):
        for w in seeds(q):
            for k in range(4):
                row=[]
                z={(w,k):1}
                for t in range(n+2):
                    D={}
                    for (r,l),x in z.items():
                        if t+sum(r)>n+1:continue
                        row.append((step(r,0,t),l,x))
                        g=x*pow(t+1,-1,P)
                        add(D,(r,l),-h*m*(1 if l<2 else -1)*g)
                        for i in (1,2,3):
                            if not r[i]:continue
                            j,c=pauli(i,l,h)
                            add(D,(step(r,i,-1),j),-g*r[i]*c)
                    z=D
                yield q,row

def dirac(n,m):
    L=list(fermions(n,m,-I))
    R=list(fermions(n,m,I))
    pivots.clear()
    for (r,f),(s,g) in product(L,R):
        if r+s>n+1:continue
        z={}
        for (a,i,x),(b,j,y) in product(f,g):
            if sum(a)+sum(b)>n+1:continue
            w=tuple(k+l for k,l in zip(a,b))
            for k in range(4):
                l,c=pauli(k,j,I)
                if l!=i:continue
                for u in range(4):
                    if a[u]!=b[u]:
                        out(z,step(w,u,-1),k,u,sign[k]*c*x*y*(b[u]-a[u]))
        pivot(z)
    return tally(n)

def tally(n):
    return [sum(k[0]<=j for k in pivots) for j in range(n+1)]

def target(j,trace):
    return (9+trace)*comb(j+4,4)-4*comb(j+3,4)-trace


# A rational massive positive-energy spinor mode bank. Velocity-like coordinates
# w give (E,k)=((1+w.w),2w)/(1-w.w) in units m=1.
def bank(N,offset):
    pivots.clear()
    keys=[x[1:] for k in range(N+1) for x in seeds(k)]
    target=4*len(keys)
    for xyz in product(range(offset,offset+6),repeat=3):
        den=625-sum(x*x for x in xyz)
        assert den>0
        k=[50*x*pow(den,-1,P)%P for x in xyz]
        E=(1250-den)*pow(den,-1,P)%P
        assert (E*E-sum(t*t for t in k)-1)%P==0
        w=[x*pow(25,-1,P)%P for x in xyz]
        for index in range(2):
            vec={index:1}
            for j in (1,2,3):
                l,b=pauli(j,index,I)
                add(vec,l,w[j-1]*b)
            test={}
            for a,v in vec.items():
                add(test,a,(1-2*(a//2)-E)*v)
                for j in (1,2,3):
                    l,b=pauli(j,a,I)
                    add(test,l,k[j-1]*b*v)
            assert not test
            z={}
            for r,(a,b,c) in enumerate(keys):
                t=pow(k[0],a,P)*pow(k[1],b,P)*pow(k[2],c,P)
                for i,v in vec.items():add(z,4*r+i,t*v)
            pivot(z)
            if len(pivots)==target:return target
    raise AssertionError(len(pivots))

def det(A):
    A=[list(map(Q,row)) for row in A]
    d=Q(1)
    for k in range(len(A)):
        l=next((i for i in range(k,len(A)) if A[i][k]),None)
        if l is None:return Q(0)
        if k!=l:
            A[l],A[k]=A[k],A[l]
            d=-d
        d*=A[k][k]
        for i in range(k+1,len(A)):
            scale=A[i][k]/A[k][k]
            A[i]=[u-scale*v for u,v in zip(A[i],A[k])]
    return d

def harmonic(w,k):
    # Direct expansion at the sum frequency including the i^2 in F term.
    g=sign
    m2=w*w-k*k
    rows=[]
    for both,axis in product((0,1),range(3)):
        i,j,l=[1+(axis+t)%3 for t in range(3)]
        p=[w,0,0,0];q=p.copy()
        p[l],q[l]=k,-k
        a=[0]*4;a[i]=1;a[j]=both
        F=[[p[u]*a[v]-p[v]*a[u] for v in range(4)] for u in range(4)]
        G=[[q[u]*a[v]-q[v]*a[u] for v in range(4)] for u in range(4)]
        T=[[m2*a[u]*a[v]+sum(g[r]*(F[u][r]*G[v][r]+G[u][r]*F[v][r]) for r in range(4))/Q(2)
            for v in range(4)] for u in range(4)]
        # trace of Maxwell pressure vanishes. Full trace is -m^2 a.a.
        scalar=-sum(g[r]*T[r][r] for r in range(4))/Q(4)-m2*sum(g[r]*a[r]*a[r] for r in range(4))/Q(4)
        for r in range(4):T[r][r]+=g[r]*scalar
        assert T[0]==[0]*4
        rows.append([T[r][s]/(1+both) for r,s in [(1,1),(2,2),(3,3),(1,2),(2,3),(3,1)]])
        assert T[l][l]==-m2*(1+both)
        if not both:assert T[i][i]==w*w and T[j][j]==-w*w
    assert abs(det(rows))==m2*(3*w**4+m2**2)*w**6
    return abs(det(rows))

def metric(n):
    return 10*comb(n+6,4)-4*comb(n+7,4)+10-comb(n+2,4)
def pc(n):
    return 6*comb(n+3,3)+3*comb(n+3,2)-2*n-5
def dc(n):
    return 8*comb(n+4,3)

def main():
    print('Projected stress ranks at orders 0..4 modulo',P)
    for name,solve in [('longitudinal Proca / Maxwell',vehicle),('Dirac',dirac)]:
        for mu in (0,1,3):
            n=4
            got=solve(n,mu*mu if solve==vehicle else mu)
            print(name,'mass',mu,got)
            assert got==[target(j,int(mu!=0)) for j in range(n+1)]
    for f in [(5,3),(5,4),(5,5),(13,12)]:
        print('Transverse modes (energy, momentum)',f,'absolute determinant',harmonic(*f))
    for N in (2,3,4):
        a,b=bank(N,1),bank(N,7)
        assert a==b==4*comb(N+3,3)
        print('Two disjoint positive-energy banks at Cauchy order',N,'complex ranks',a,b)
    for name,cost in [('none',lambda n:0),('Proca',pc),('Dirac',dc)]:
        margin=lambda n:target(n,1)-metric(n)-cost(n)
        n=next(j for j in range(2,200) if margin(j)>0)
        print(name,'companion, threshold',n,'margin before, at',margin(n-1),margin(n))
    for n in range(101):
        assert pc(n)==6*comb(n+3,3)+3*comb(n+3,2)-comb(n+4,2)+comb(n+2,2)
        assert pc(n)<3*(comb(n+4,3)+comb(n+3,3))
        assert dc(n)<=5*(comb(n+4,3)+comb(n+3,3)) or n<4
    print('All checks passed')

if __name__=='__main__':main()
