"""Recover a process from signed combinations of probabilities. Exact rationals."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb


def eye(n):
    return [[F(i==j) for j in range(n)] for i in range(n)]


def sub(X,Y):
    return [[x-y for x,y in zip(a,b)] for a,b in zip(X,Y)]


def scale(X,c):
    return [[x*c for x in row] for row in X]


def tr(X):
    return sum(X[j][j] for j in range(len(X)))


def flat(X):
    return [z for row in X for z in row]


def cols(X):
    return list(map(list,zip(*X)))


def mv(X,v):
    return [sum(x*y for x,y in zip(row,v) if x and y) for row in X]


def mm(X,Y):
    return cols([mv(X,v) for v in cols(Y)])


def indep(X):
    # Independent columns, taken from the left.
    used, basis = [], {}
    for j,v in enumerate(cols(X)):
        a = v[:]
        for i in sorted(basis):
            if a[i]:
                a = [x-a[i]*y for x,y in zip(a,basis[i])]
        pivot = next((k for k,x in enumerate(a) if x),None)
        if pivot is not None:
            used.append(j)
            basis[pivot]=[x/a[pivot] for x in a]
    return used


def inv(X):
    n=len(X)
    M=[a+b for a,b in zip(X,eye(n))]
    for i in range(n):
        j=next(j for j in range(i,n) if M[j][i])
        M[i],M[j]=M[j],M[i]
        M[i]=[x/M[i][i] for x in M[i]]
        for k in range(n):
            if k!=i and M[k][i]:
                M[k]=[x-M[k][i]*y for x,y in zip(M[k],M[i])]
    return [a[n:] for a in M]


def mix(coeffs,words):
    z={}
    for a,w in zip(coeffs,words):
        if a:
            for s,b in w.items():
                z[s]=z.get(s,0)+a*b
    return {s:a for s,a in z.items() if a}


def add_letter(w,letter,left):
    return {(letter+s if left else s+letter):x for s,x in w.items()}


def power(w,j,left):
    # (2R-I)^j, using forward R only
    return mix([comb(j,k)*2**k*(-1)**(j-k) for k in range(j+1)],
               [add_letter(w,'r'*k,left) for k in range(j+1)])


def recover(oracle):
    # No matrices, dimensions or time parameters from the source enter here.
    def entry(a,b):
        return sum(x*y*oracle(s+t) for s,x in a.items() for t,y in b.items())
    def matrix(A,B):
        return [[entry(a,b) for b in B] for a in A]
    V,W=[{'':F(1)}],[{'':F(1)}]
    stages=[]
    while True:
        X=V+[add_letter(x,'p',True) for x in V]
        Y=W+[add_letter(y,'p',False) for y in W]
        ids=indep(matrix(Y,X))
        if len(ids)==len(V):
            break
        X,Y=[X[i] for i in ids],[Y[i] for i in ids]
        M=[]
        for j in range(100): # demo guard only
            M.append(matrix(Y,[power(x,j,True) for x in X]))
            G=[[M[b-a][i][k] if b>=a else M[a-b][k][i]
                for b in range(j+1) for k in range(len(X))]
               for a in range(j+1) for i in range(len(X))]
            # Real example. Complex data require conjugation below diagonal.
            piv=indep(G)
            if max(piv)<j*len(X):
                break
        else:
            raise RuntimeError("no stopping certificate within demo budget")
        G=[[G[h][l] for l in piv] for h in piv]
        V=[power(X[k%len(X)],k//len(X),True) for k in piv]
        # Find bras using only forward rows on this reducing space.
        rows=[power(y,a,False) for a in range(j) for y in Y]
        rows=[rows[k] for k in indep(cols(matrix(rows,V)))]
        assert len(rows)==len(V)
        W=[mix(q,rows) for q in mm(G,inv(matrix(rows,V)))]
        assert matrix(W,V)==G
        stages.append((len(X),j,len(V)))
    K=inv(matrix(W,V))
    def operation(s):
        return mm(K,matrix(W,[add_letter(v,s,True) for v in V]))
    return operation('p'),operation('r'),matrix([{'':F(1)}],V)[0],stages


def build_algebra(D,L):
    # L[X] denotes left multiplication by X. L[DX]=D L[X]-L[X] D.
    n=len(D)
    mats=[eye(n)]
    while len(mats)<n:
        candidates=mats+[mm(L,B) for B in mats]+[sub(mm(D,B),mm(B,D)) for B in mats]
        idx=indep(cols([B[0] for B in map(cols,candidates)]))
        assert len(idx)>len(mats)
        mats=[candidates[j] for j in idx]
    X=cols([cols(B)[0] for B in mats])
    # Recover the right action X -> X P.
    P=cols(L)[0]
    return mm(cols([mv(B,P) for B in mats]),inv(X))


def source():
    # Three real levels. H=iA and D(X)=XA-AX. Only P is read or phase tagged.
    A=[[0,1,0],[-1,0,2],[0,-2,0]]
    e=eye(9)
    unflat=lambda v:[v[j:j+3] for j in range(0,9,3)]
    D=cols([flat(sub(mm(unflat(v),A),mm(A,unflat(v)))) for v in e])
    R=inv(sub(e,D))
    def left(v):
        return v[:3]+[F(0)]*6
    I=flat(eye(3))
    # Each request for P X is expanded into physical probabilities.
    # Projective yes/no for P and Q, or known phase +/-i on the P line.
    # Phase string h (l) means U X U* with U=Q+iP (U=Q-iP).
    # Store a complex matrix as its two rational vectors.
    @lru_cache(None)
    def moment(s):
        if not s:
            return I,[F(0)]*9
        x,y=moment(s[1:])
        c=s[0]
        if c=='r':
            return mv(R,x),mv(R,y)
        forket=lambda i:i//3==0
        forbra=lambda i:i%3==0
        X,Y=x[:],y[:]
        for i in range(9):
            a,b=forket(i),forbra(i)
            if c in 'yn':
                if a!=(c=='y') or b!=(c=='y'):
                    X[i]=Y[i]=F(0)
            elif a!=b:
                sign=1 if a==(c=='h') else -1
                X[i],Y[i]=-sign*y[i],sign*x[i]
        return X,Y
    from itertools import product
    import re
    paths=set()
    @lru_cache(None)
    def raw(w):
        paths.add(w)
        x,y=moment(w)
        z=tr(unflat(x))/3
        assert tr(unflat(y))==0 and 0<=z<=1
        return z
    @lru_cache(None)
    def combo(s):
        gaps=s.split('p')
        if len(gaps)==1:
            return F(1)
        if len(gaps)==2:
            return raw('y')
        weights={'':(2,0),'y':(2,0),'n':(-2,0),'h':(0,-1),'l':(0,1)}
        real=imag=0
        for choices in product(weights,repeat=len(gaps)-3):
            word='y'+gaps[1]
            a,b=1,0
            for c,r in zip(choices,gaps[2:-1]):
                word+=c+r
                f,h=weights[c]
                a,b=a*f-b*h,a*h+b*f
            q=raw(word+'y')
            real+=a*q
            imag+=b*q
        assert imag==0
        return real/4**(len(gaps)-3)
    def oracle(s):
        # Collapse consecutive left P and use R(I)=I and trace preservation.
        p=combo(re.sub('p+','p',s.strip('r')))
        v=I
        for letter in s[::-1]:
            v=mv(R,v) if letter=='r' else left(v)
        assert p==tr(unflat(v))/3
        return p
    oracle.paths=paths
    def independent_truth(pattern,rates):
        # Direct sandwich probabilities. No fitted or transformed operator.
        v=I
        for j,yes in reversed(list(enumerate(pattern))):
            v=[x if (k//3==0)==yes and (k%3==0)==yes else F(0) for k,x in enumerate(v)]
            if j:
                v=mv(inv(sub(e,scale(D,1/rates[j-1]))),v)
        return tr(unflat(v))/3
    return oracle,independent_truth


if __name__=='__main__':
    from itertools import product
    oracle,truth=source()
    seen=set()
    def query(s):
        seen.add(s)
        return oracle(s)
    L,R,state,stages=recover(query)
    n=len(R)
    print("Starting columns, power at closure, closed dimension:",stages)
    print("Distinct transformed input words",len(seen),"longest",max(map(len,seen)))
    print("Unique raw record probabilities",len(oracle.paths),"longest",max(map(len,oracle.paths)))
    print("Operator dimension",n)
    I=eye(n)
    D=sub(I,inv(R))
    J=build_algebra(D,L)
    assert mm(L,J)==mm(J,L)
    project=[mm(sub(I,L),sub(I,J)),mm(L,J)]
    def predict(pattern,rates):
        v=I[0]
        for j,yes in reversed(list(enumerate(pattern))):
            v=mv(project[yes],v)
            if j:
                v=mv(inv(sub(I,scale(D,1/rates[j-1]))),v)
        return sum(x*y for x,y in zip(state,v))
    rates=[F(1,2),F(2),F(3,4),F(7,3)]
    total=0
    for key in product([0,1],repeat=5):
        prob=predict(key,rates)
        assert prob==truth(key,rates) and prob>=0
        total+=prob
    assert total==1
    print("All 32 five-sign predictions at four new rates agree exactly.")
    for pattern in [(1,1),(1,0,1),(1,0,1,0,1)]:
        p=predict(pattern,rates)
        print("".join(map(str,pattern)),str(p),"%.9f"%p)
    for rate in (F(1,2),F(1),F(2),F(4)):
        q=predict((1,1),[rate])/predict((1,),[])
        print("rate",rate,"conditional return",q,"%.6f"%q)
