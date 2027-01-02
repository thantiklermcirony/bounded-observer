"""Exact switched return tomography. Python >=3.11 standard library only."""
from fractions import Fraction as F
from math import lcm
from random import Random
from itertools import combinations, product

def dot(x, y):
    return sum(a*b for a, b in zip(x,y) if a and b)

def tr(M):
    return [list(row) for row in zip(*M)]

def mul(X, Y):
    cols = tr(Y)
    return [[dot(row,col) for col in cols] for row in X]

def mv(A, v):
    return [dot(r, v) for r in A]

def eye(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]

def lin(a, X, b, Y):
    return [[a*x+b*y for x,y in zip(r,s)] for r,s in zip(X,Y)]

def clear(block):
    denominator = lcm(*(v.denominator for row in block for v in row))
    return [[v.numerator*(denominator//v.denominator) for v in row] for row in block], denominator

def exactdiv(a,b):
    q,r = divmod(a,b)
    assert not r
    return q

def invert_solve(X,Y):
    """Solve XY' = Y over Q with fraction-free elimination, common scale ret."""
    n = len(X)
    m = len(Y[0])
    A = [x+y for x,y in zip(X,Y)]   # integer input
    last = 1
    for i in range(n):
        k = next((k for k in range(i,n) if A[k][i]),None)
        if k is None:
            raise ValueError("singular input")
        A[i],A[k]=A[k],A[i]
        p = A[i][i]
        for k in range(i+1,n):
            a = A[k][i]
            for j in range(i+1,n+m):
                A[k][j] = exactdiv(A[k][j]*p-a*A[i][j],last)
            A[k][i] = 0
        last = p
    Z = [[0]*m for _ in range(n)]
    for i in reversed(range(n)):
        for j in range(m):
            v = A[i][n+j]*last - sum(A[i][k]*Z[k][j] for k in range(i+1,n))
            Z[i][j] = exactdiv(v,A[i][i])
    return Z, last

def solve(X,Y):
    A, m = clear(X)
    B, n = clear(Y)
    Z, d = invert_solve(A,B)
    return [[F(m*x,n*d) for x in z] for z in Z]

def recover(h, responses, tags):
    """Only inputs are survival probabilities and declared clock patterns."""
    n = len(h)
    # BA^-1 = R diag(tag) R^-1.
    A = lin(1,h,-1,responses[0])
    B = lin(1,h,-1,responses[1])
    # Collapse bit masks to the joint integer signature.
    if len(responses)>2:
        B = [[0]*n for _ in range(n)]
        for j,arm in enumerate(responses[1:]):
            B = lin(1,B,2**(j+1),lin(1,arm,-1,responses[0]))
        c = [sum(2**(j+1)*(1-r) for j,r in enumerate(group)) for group in zip(*tags)]
    else:
        c = tags[0]
    assert len(set(c))==n
    Aint, am = clear(A)
    Bint, bm = clear(B)
    mult = lcm(*(t.denominator for t in c))
    c = [int(v*mult) for v in c]
    # Obtain columns R 1, R c, ..., R c^(n-1) by iteration from R 1.
    Z, d = invert_solve(tr(Aint),tr(Bint))
    M = tr(Z)
    v, den = clear([[row[0]] for row in h])
    cols = [[F(x,den) for x in tr(v)[0]]]
    for _ in range(1,n):
        y = mv(M,cols[-1])
        cols.append([F(mult*am*x,d*bm) for x in y])
    V = [[j**i for i in range(n)] for j in c]
    R = tr(solve(tr(V),cols))
    Q = solve(R,h)
    assert all(q[0]==1 for q in Q)
    KQ = solve(R,responses[0])
    K = tr(solve(tr(Q),tr(KQ)))
    e = R[0]
    assert all(t>=0 for t in e) and sum(e)<=1
    assert all(min(row)>=0 and sum(row)<=1 for row in K)
    return e,K

def make_arms(K,tags):
    n=len(K)
    return [K]+[[[r*v+(1-r)*(i==j) for j,v in enumerate(row)]
                  for i,(r,row) in enumerate(zip(tag,K))] for tag in tags]

def record(e,K,tags,seed):
    """Construct exact survival probabilities for the randomized settings."""
    rng=Random(seed)
    n=len(e)
    arms=make_arms(K,tags)
    count=len(arms)
    den=1<<(max(2,n*(n-1)*4)-1).bit_length()
    steps=1<<(count-1).bit_length()
    def slot():
        result=eye(n)
        for arm in arms:
            p=F(rng.randrange(den),den*steps)
            result=lin(1,result,p,lin(1,arm,-1,eye(n)))
        return result
    def words(state, transpose):
        rows=[state]
        for length in range(1,n):
            x=state
            for _ in range(length):
                mat=slot()
                x=mv(tr(mat) if transpose else mat,x)
            rows.append(x)
        return rows
    rows=words(e,True)
    columns=tr(words([F(1)]*n,False))
    H=mul(rows,columns)
    Ht=[mul(mul(rows,A),columns) for A in arms]
    return H,Ht

def run(name,e,K,binary=False,seed=5):
    n=len(e)
    if binary and n>2:
        patterns=[[1-F((i>>k)&1,2) for i in range(n)] for k in range((n-1).bit_length())]
    else:
        patterns=[[F(j+1,1<<(n-1).bit_length()) for j in range(n)]]
    H,Ha = record(e,K,patterns,seed)
    found = recover(H,Ha,patterns)
    assert found==(e,K)
    print(name,"sites",n,"patterns",len(patterns),"settings",(2+len(patterns))*n*n,
          "ticks",2*n,"exact",flush=True)
    return found

def chain(raw):
    P=[[F(t,sum(r)) for t in r] for r in raw]
    assert all(min(row)>=0 and sum(row)==1 for row in P)
    return P[0][1:],[r[1:] for r in P[1:]]

def bcc(weights):
    points=list(product(range(3), repeat=3))
    jumps=[x for x in product(range(2),repeat=3) if any(x)]
    jumps+=[tuple(-v for v in x) for x in jumps]
    W=[[0]*len(points) for _ in points]
    for i,x in enumerate(points):
        for u in jumps:
            j=points.index(tuple((t+v)%3 for t,v in zip(x,u)))
            assert not W[i][j]
            W[i][j]=weights[abs(sum(u))-1]
        W[i][i]=64-sum(W[i])
    assert W==tr(W)
    return chain(W)


def pair_tables(e,K):
    """No internal readouts. Average over independent 0..n-1 prefix and suffix."""
    n=len(e)
    I=eye(n)
    R=eye(n)
    X=I
    for _ in range(n-1):
        X=mul(K,X)
        R=lin(1,R,1,X)
    R=[[F(x,n) for x in row] for row in R]
    p=mul([e],R)[0]
    q=mv(R,[1]*n)
    C=[[1-F(i==j,2) for j in range(n)] for i in range(n)]
    arms=make_arms(K,C)[1:]
    left=[mul([p],A)[0] for A in arms]
    right=tr([mv(A,q) for A in arms])
    return C,mv(left,q),mul(left,right),dot(p,q)

def pair_inverse(C,x,Y):
    n=len(x)
    I=eye(n)
    ones=[1]*n
    f=dot(x,tr(solve(Y,[[v] for v in x]))[0])
    U=tr(solve(C,[[f-v] for v in x]))[0]
    T=[[Y[i][j]+f-x[i]-x[j] for j in range(n)] for i in range(n)]
    V=tr(solve(C,tr(solve(C,T))))
    assert all(v>0 for v in U)
    B=[[v/u for v in row] for row,u in zip(V,U)]
    Kt=lin(1,I,-1,B)
    R=eye(n)
    X=I
    for _ in range(n-1):
        X=mul(Kt,X)
        R=lin(1,R,1,X)
    R=[[F(x,n) for x in row] for row in R]
    invd=tr(solve(mul(B,R),[[1] for _ in ones]))[0]
    assert min(invd)>0
    K=[[v*invd[j]/invd[i] for j,v in enumerate(row)] for i,row in enumerate(Kt)]
    a=tr(solve(tr(R),[[u] for u in U]))[0]
    e=[v*w for v,w in zip(a,invd)]
    return e,K,f

def pair_check(name,e,K):
    C,x,Y,f=pair_tables(e,K)
    assert pair_inverse(C,x,Y)==(e,K,f)
    print("Two pulses",name,"sites",len(e),"survival entries",len(e)*(len(e)+1),"exact")

def twins():
    """Rook and Shrikhande graphs have identical single-site controlled laws."""
    pts=list(product(range(4),repeat=2))
    cases=[]
    for kind in ("rook","Shrikhande"):
        def edge(x,y):
            if kind=="rook":
                return x!=y and (x[0]==y[0] or x[1]==y[1])
            d=tuple((i-j)%4 for i,j in zip(x,y))
            return d in {(1,0),(3,0),(0,1),(0,3),(1,1),(3,3)}
        A=[[int(edge(x,y)) for y in pts] for x in pts]
        assert A==tr(A) and all(sum(row)==6 for row in A)
        assert mul(A,A)==[[6 if i==j else 2 for j in range(16)] for i in range(16)]
        for x in range(16):
            parts=[[x],[y for y in range(16) if A[x][y]],
                   [y for y in range(16) if y!=x and not A[x][y]]]
            for p,expected in zip(parts,[[0,6,0],[1,2,3],[0,2,4]]):
                assert all([sum(A[y][z] for z in r) for r in parts]==expected for y in p)
        cliques=sum(all(A[x][y] for x,y in combinations(S,2))
                    for S in combinations(range(16),4))
        assert cliques==(8 if kind=="rook" else 0)
        e=[F(1,16)]*16
        K=[[F(v+(i==j),8) for j,v in enumerate(row)] for i,row in enumerate(A)]
        hits=0
        for i,j in combinations(range(16),2):
            C=[[1-F(x==y,2) for x in range(16)] for y in (i,j)]
            base,L,R=make_arms(K,C)
            gap=dot(e,mv(lin(1,L,-1,base),mv(lin(1,R,-1,base),[1]*16)))
            assert gap==-F(A[i][j],4096)
            hits+=bool(gap)
        print(kind,"four-cliques",cliques,"nonzero two-pulse pairs",hits)
        pair_check(kind,e,K)
        cases.append((e,K))
    return cases

def sharp_path(n):
    """Changing only the far hold first changes the answer on tick 2n."""
    laws=[]
    for value in [F(1,2),F(1,4)]:
        P=[[F(0)]*(n+1) for _ in range(n+1)]
        P[0][1]=1
        for i in range(1,n):
            P[i][i-1]=P[i][i+1]=F(1,2)
        P[n][n-1]=value
        P[n][n]=1-value
        e,K=P[0][1:],[row[1:] for row in P[1:]]
        pair_check("path",e,K)
        a=[F(1)]*n
        vals=[]
        for _ in range(2*n):
            vals.append(dot(e,a))
            a=mv(K,a)
        laws.append(vals)
    assert laws[0][:-1]==laws[1][:-1]
    assert laws[1][-1]-laws[0][-1]==F(1,2**(2*n))
    print("Path horizon",2*n,"gap",laws[1][-1]-laws[0][-1])

def direct():
    for name,W in [
        ("R574 holding", [[0,1],[1,2]]),
        ("R574 equal leaves",[[0,1,1],[1,0,0],[1,0,0]]),
        ("R574 cross links",[[0,1,1,2],[1,3,1,1],[1,1,4,2],[2,1,2,1]]),
        ("R574 two branches",[[2,3,1,4,0],[3,1,2,0,0],[1,2,5,0,0],[4,0,0,2,3],[0,0,0,3,4]]),
        ("irreversible directed cycle",[[0,1,0,0,0],[0,0,1,0,0],[0,0,0,1,0],
                                        [0,0,0,0,1],[1,0,0,0,0]])]:
        run(name,*chain(W),binary=True)
        pair_check(name,*chain(W))
    twins()
    sharp_path(6)
    for weights in [(6,2,6),(7,1,7)]:
        e,K=run("R574 BCC "+str(weights),*bcc(weights))
        print("  recovered origin probabilities",e[8],e[11],e[12],"hold",1-sum(e))
        assert [e[8],e[11],e[12]]==[F(w,64) for w in weights]

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    direct()
