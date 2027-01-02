"""Controlled reciprocity. Exact arithmetic using switching.py, no device data."""
from fractions import Fraction as F
from itertools import product
from random import Random
from switching import dot, mv, tr, eye, lin, make_arms, chain, solve

def reverse(P):
    n=len(P)-1
    a,K=P[0][1:],[r[1:] for r in P[1:]]
    m=[F(1)]+tr(solve(lin(1,eye(n),-1,tr(K)),[[x] for x in a]))[0]
    rev=[[m[j]*P[j][i]/m[i] for j in range(n+1)] for i in range(n+1)]
    assert min(m)>0 and all(sum(r)==1 for r in rev)
    return rev

def arms(P):
    n=len(P)-1
    K=[row[1:] for row in P[1:]]
    return make_arms(K,[[F(j,n+1) for j in range(1,n+1)]])

def survival(P,word):
    v=[F(1)]*(len(P)-1)
    for K in reversed(word):
        v=mv(K,v)
    return dot(P[0][1:],v)

def gap(P,word):
    return survival(P,word)-survival(P,word[::-1])

def check(P):
    n=len(P)-1
    dual=reverse(P)
    direct,back=arms(P),arms(dual)
    count=0
    asymmetric=0
    for k in range(2*n-1):
        for labels in product((0,1),repeat=k):
            word=[direct[i] for i in labels]
            revword=[back[i] for i in labels]
            assert survival(dual,revword)==survival(P,word[::-1])
            count+=1
            asymmetric+=bool(gap(P,word))
    assert bool(asymmetric)==(P!=dual)
    return count,asymmetric

def stem(n):
    # Unit flows on both directions of the stem, directed unit triangle.
    N=n+1
    A=[[0]*N for _ in range(N)]
    for i in range(n-2):
        A[i][i+1]=A[i+1][i]=1
    A[n-2][n-1]=A[n-1][n]=A[n][n-2]=1
    return [[F(x,sum(r)) for x in r] for r in A]

def bound(n):
    P=stem(n)
    normal,tag=arms(P)
    L=2*n-2
    word=[normal]*L
    word[n-2]=tag
    first=gap(P,word)
    stem_weight=F(1,2**(2*n-4))
    assert first==stem_weight*F(1,n+1)
    if n<=5:
        for k in range(L):
            assert all(not gap(P,w) for w in product((normal,tag),repeat=k))
    return first

def random_pair(P):
    n=len(P)-1
    A,B=arms(P)
    rng=Random(576)
    grid=256
    word=[]
    for _ in range(2*n-2):
        p,q=F(rng.randrange(grid),2*grid),F(rng.randrange(grid),2*grid)
        word.append(lin(1,lin(p,A,q,B),1-p-q,eye(n)))
    val=gap(P,word)
    assert val
    return float(val)

def main():
    if not __debug__:
        raise RuntimeError("Run with assertions")
    rng=Random(576)
    for n in range(2,6):
        cnt=viol=0
        for _ in range(8):
            A=[[rng.randint(1,9) for j in range(n+1)] for i in range(n+1)]
            for W in (A,lin(1,A,1,tr(A))):
                P=[[F(x,sum(row)) for x in row] for row in W]
                total,bad=check(P)
                cnt+=total
                viol+=bad
        print("Interior",n,"checked words",cnt,"asymmetric",viol,
              "triangle first difference tick",2*n-1,"size",bound(n))
    for n in (8,12):
        print("Triangle first difference tick",2*n-1,"size",bound(n),
              "random opposite-schedule gap %.9g"%random_pair(stem(n)))
    print("All controlled reversal laws and shortest records agree with prediction.")

if __name__=="__main__":
    main()
