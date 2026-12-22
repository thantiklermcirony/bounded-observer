"""Root profile, all directions, precision and branch diagnostics.
Python 3.8+ standard library. All identities asserted over rationals.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod, sqrt


def transpose(M):
    return [list(z) for z in zip(*M)]


def mm(A,B):
    cols = transpose(B)
    return [[sum(x*y for x,y in zip(row,col)) for col in cols] for row in A]


def diag(xs):
    return [[x*int(i==j) for j in range(len(xs))] for i,x in enumerate(xs)]


def scale(k,M):
    return [[k*x for x in row] for row in M]


def inv(M):
    n=len(M)
    A=[row+unit for row,unit in zip(M,diag([F(1)]*n))]
    for i in range(n):
        # Positive definite, so no pivot swaps are needed.
        A[i]=[x/A[i][i] for x in A[i]]
        for j in range(n):
            if i!=j:
                A[j]=[x-A[j][i]*y for x,y in zip(A[j],A[i])]
    assert all(isinstance(x,F) for row in A for x in row)
    return [row[n:] for row in A]


def law(n,E,v):
    # Enumerate signed configurations directly with integer weights.
    a,b=v.numerator,v.denominator
    raw={s:prod(b+a*s[i]*s[j] for i,j in E) for s in product((-1,1),repeat=n)}
    Z=sum(raw.values())
    return {s:F(w,Z) for s,w in raw.items()}


def moment(p):
    n=len(next(iter(p)))
    return [[sum(w*s[i]*s[j] for s,w in p.items()) for j in range(n)] for i in range(n)]


def dist(n,E,r):
    ds={r:0}
    todo=[r]
    for x in todo:
        for i,j in E:
            if x in (i,j):
                y=i+j-x
                if y not in ds:
                    ds[y]=ds[x]+1
                    todo.append(y)
    return ds


def local(n,E,v):
    G=diag([1-v*v]*n)
    for i,j in E:
        G[i][i]+=v*v
        G[j][j]+=v*v
        G[i][j]=G[j][i]=-v
    return G


def check(n,E,v,name=''):
    h=1-v*v
    p=law(n,E,v)
    K=moment(p)
    L=local(n,E,v)
    G=scale(h,inv(K))
    tree=len(E)==n-1
    assert (G==L)==tree
    minus=[]
    for k in range(len(E)):
        sub=E[:k]+E[k+1:]
        minus.append((sub,moment(law(n,sub,v))))
    for r in range(n):
        ds=dist(n,E,r)
        c=K[r]
        assert c==[2*sum(w*s[i] for s,w in p.items() if s[r]>0) for i in range(n)]
        minimum=F(0)
        for (a,b),(sub,K0) in zip(E,minus):
            reachable=dist(n,sub,r)
            for i,j in ((a,b),(b,a)):
                delta=c[j]-v*c[i]
                assert delta==h*K0[r][j]/(1+v*K0[i][j])
                assert (delta==0)==(j not in reachable)
                assert delta==0 or delta>=(1-v)*v**(n-1)
            minimum+=(min(c[a],c[b])-v*max(c[a],c[b]))**2
        best=None
        quiet=0
        for swap in product((False,True),repeat=len(E)):
            arcs=[(j,i) if s else (i,j) for s,(i,j) in zip(swap,E)]
            norm=sum((c[j]-v*c[i])**2 for i,j in arcs)
            best=norm if best is None else min(best,norm)
            quiet+=int(norm==0)
            assert (norm==0)==(tree and all(ds[i]<ds[j] for i,j in arcs))
        assert quiet==int(tree) and best==minimum
        if r==0:
            first=minimum
        if tree:
            assert c==[v**ds[i] for i in range(n)]
            U=[[int(k==r) for k in range(n)]]
            for i,j in E:
                if ds[i]>ds[j]:
                    i,j=j,i
                U.append([int(k==j)-v*int(k==i) for k in range(n)])
            # Root row left unscaled. Apply h in the Gram instead.
            assert mm(mm(U,K),transpose(U))==diag([F(1)]+[h]*(n-1))
            assert mm(mm(transpose(U),diag([h]+[F(1)]*(n-1))),U)==G
        if name in ('triangle','square'):
            assert c==[(v**ds[i]+v**(n-ds[i]))/(1+v**n) for i in range(n)]
            assert G==scale((1+v**n)/(1-v**n),L)
            geom=2*sum(v**(2*k) for k in range((n+1)//2,n))
            assert minimum==(h/(1+v**n))**2*(geom+(n%2)*v**(n-1))
    if name:
        print(f'{name:12s} v={str(v):5s} min squared residual at root 0: {str(first):>20s}  {float(first):.9f}')
    if name=='two hubs':
        # Conditional independence of hubs 0,1 leaves a nonlinear residual.
        w=2*v*v*(1+v*v)/(1+3*v**4)
        assert K[2][3]==w
        beta=-2*v**3/(1+3*v*v)
        shared=beta**2*(1-3*w*w/(1+2*w))
        residual=1-3*K[0][2]**2/(1+2*w)
        assert shared==K[0][1]-3*K[0][2]**2/(1+2*w)>0
        assert G[0][1]==-h*shared/(residual**2-shared**2)<0
        print('  nonedge precision G[0,1] =',G[0][1])
    if name=='star':
        # A strictly positive law with identical proper marginals.
        eps=(1-v)**3/2
        q={s:w+eps*prod(s)/16 for s,w in p.items()}
        assert min(q.values())>0 and sum(q.values())==1 and moment(q)==K
        for y in product((-1,1),repeat=3):
            cond=lambda P:(P[(1,)+y]-P[(-1,)+y])/(P[(1,)+y]+P[(-1,)+y])
            a,b=prod(1+v*x for x in y),prod(1-v*x for x in y)
            assert cond(p)==(a-b)/(a+b)
            assert cond(q)-cond(p)==2*eps*prod(y)/(a+b)!=0
        # Symmetric block of input G in an unnormalized basis.
        R=[[1+2*v*v,-3*v],[-v,F(1)]]
        assert R[0][0]+R[1][1]==2+2*v*v
        assert R[0][0]*R[1][1]-R[0][1]*R[1][0]==h
        hi=1+v*v+float(v)*sqrt(3+v*v)
        lo=float(h)/hi
        print(f'  squared frequencies, transverse 1, open radial {float(1+3*v*v):.8f}, pinned {lo:.8f}, {hi:.8f}')
    return n*2**len(E)


if __name__=='__main__':
    ng=total=0
    for n in range(1,5):
        pairs=list(combinations(range(n),2))
        for use in product((0,1),repeat=len(pairs)):
            E=[e for flag,e in zip(use,pairs) if flag]
            if len(dist(n,E,0))==n:
                ng+=1
                total+=check(n,E,F(3,5))
    print(f'All {ng} connected labelled graphs up to four sites, {total} root/orientation cases at v=3/5.')
    for v in (F(1,2),F(24,25)):
        check(4,[(0,1),(0,2),(0,3)],v,'star')
        check(6,[(0,1),(0,2),(0,3),(1,4),(1,5)],v,'double fork')
        check(3,[(0,1),(1,2),(2,0)],v,'triangle')
        check(4,[(0,1),(1,2),(2,3),(3,0)],v,'square')
        check(4,[(0,1),(1,2),(2,0),(2,3)],v,'ring + leaf')
        check(5,[(i,j) for i in (0,1) for j in (2,3,4)],v,'two hubs')
    print('PASS: deletion, orientation minimum, whitening, precision, loop corrections, hidden conditional term.')
