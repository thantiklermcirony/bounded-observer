"""R269. Exact finite calibration with two ternary experiments. Python integers."""
from fractions import Fraction as F
from itertools import product
import numpy as np

I=np.eye(4,dtype=object)
sg=list(product([1,-1],repeat=2))
def coin(a,b):
    return np.array([[a,b],[b,-a]],dtype=object)
C,D=coin(3,4),coin(4,3)
J=np.eye(2,dtype=object)
inputs=[np.kron(5*J+s*C,5*J+t*D) for s,t in sg] # divide by 100

def step(C,L,g):
    # tan(lambda/2)=g/(8L), g=0 or 5. i^(t+x) removed.
    a,b=8*L,g
    p,q=a*a-b*b,2*a*b
    pieces={1:-p*np.diag([1,0]).astype(object)@C,
            -1:p*np.diag([0,1]).astype(object)@C}
    if g:pieces[0]=q*C[::-1,:]
    return pieces,5*(a*a+b*b)

def propagate(L,f,g):
    U,p=step(C,L,f)
    V,q=step(D,L,g)
    blocks=[(i,j,np.kron(A,B)) for i,A in U.items() for j,B in V.items()]
    stepden=(p*q)**2
    S={(-L,L):I}
    hits=[np.zeros_like(I),np.zeros_like(I)]
    tags={}
    T=3*L
    for t in range(1,T+1):
        out={}
        for (x,y),M in S.items():
            for i,j,N in blocks:
                d=x+i,y+j
                A=N@M
                if d in out:out[d]+=A
                else:out[d]=A
        for x,y in list(out):
            assert x<=y+1
            if y-x in (0,1):
                A=out.pop((x,y))
                E=(A.T@A)*stepden**(T-t)
                hits[y-x]+=E
                tags[t,y,y-x]=E
        S=out
    left=sum((A.T@A for A in S.values()),np.zeros_like(I))
    base=stepden**T
    assert np.array_equal(hits[0]+hits[1]+left,base*I)
    def row(E):
        return tuple(F(int(np.sum(E*R)),100*base) for R in inputs)
    return [row(E) for E in [*hits,left]],{k:row(E) for k,E in tags.items()}

def mm(x,y):return [sum(a*b for a,b in zip(r,y)) for r in x]

def inverse(A):
    W=[list(map(F,row))+list(map(F,i)) for row,i in zip(A,I)]
    det=F(1)
    for k in range(4):
        j=next(j for j in range(k,4) if W[j][k])
        if j!=k:
            W[k],W[j]=W[j],W[k]
            det=-det
        d=W[k][k]
        det*=d
        W[k]=[v/d for v in W[k]]
        for j in range(4):
            if j!=k:
                W[j]=[a-W[j][k]*b for a,b in zip(W[j],W[k])]
    Q=[r[4:] for r in W]
    for i in range(4):assert mm(Q,[r[i] for r in A])==list(I[:,i])
    return det,Q

def combine(A,B):
    return [[F(1)]*4,[(2-x-y)/2 for x,y in zip(A[2],B[2])],
            [x-y for x,y in zip(A[0],A[1])],[x-y for x,y in zip(B[0],B[1])]]

def norm(Q):return max(sum(map(abs,r[1:])) for r in Q)
def show(v):return ' '.join('% .8f'%float(x) for x in v)

def trial(L):
    A,TA=propagate(L,5,0)
    B,TB=propagate(L,0,5)
    M=combine(A,B)
    det,Q=inverse(M)
    print('L',L,'T',3*L,'det %.10g'%float(det),'max row sum %.4f'%float(norm(Q)))
    assert abs(det)>F(1,1000000)
    assert all(x>=0 for row in A+B for x in row)
    assert all(sum(r)==1 for r in list(zip(*A))+list(zip(*B)))
    w=[F(x,10) for x in [1,2,3,4]]
    y=mm(M,w)
    z=mm(Q,y)
    assert z==w
    if L==4:
        print('         ++          +-          -+          --')
        for r in M:print(show(r))
        print('A and B. Same, adjacent, no hit.')
        print(show(mm(A,w)),show(mm(B,w)))
        print('Recovered mixture',show(z))
        # Every time-site-gap probability in both arms is reconstructed.
        print('Time, site, gap rows',len(TA)+len(TB))
        print('Determinant exact',det)
    for tags in (TA,TB):
        for r in tags.values():
            predicted=[sum(r[i]*Q[i][j] for i in range(4)) for j in range(4)]
            assert mm([predicted],y)==mm([r],w)
    return M,Q

if __name__=='__main__':
    for L in [1,2,3,4,6,8]:
        trial(L)
    print('Exact integer matrix norm and rational inverse checks passed.')
