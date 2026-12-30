"""Test edge budgets with exact integers and cofactor saturation with rational arithmetic."""
import itertools as it
from fractions import Fraction as Q
from functools import reduce
import numpy as np

I, X, Y, Z = np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])
P = [I,X,Y,Z]
def word(n,labels):
    return reduce(np.kron,(P[labels.get(j,0)] for j in range(n)))


def edge(n,i,j):
    return sum(word(n,{i:a,j:a}) for a in range(1,4))


def singleton(n,d=1):
    return np.array([np.kron(word(n,{i:a}),np.eye(d)) for i in range(n) for a in range(1,4)])


def returns(h,p):
    current=p
    ans=[]
    for k in range(5):
        ans.append(np.einsum("aij,bij->ab",p.conj(),current)/len(h))
        current=1j*(h@current-current@h)
    return ans


def cofactor(a):
    return np.array([[a[(i+1)%3,(j+1)%3]*a[(i+2)%3,(j+2)%3]-
                      a[(i+1)%3,(j+2)%3]*a[(i+2)%3,(j+1)%3]
                      for j in range(3)] for i in range(3)])


def check_matrices():
    ident = np.eye(3,dtype=int)
    count=0
    for seq in it.product((-1,0,1),repeat=9):
        a=np.array(seq,dtype=int).reshape(3,3)
        diff=int((a*a).sum()-np.trace(cofactor(a)))
        sym=3*(a+a.T)-2*np.trace(a)*ident
        skew=a-a.T
        assert 24*diff==(sym*sym).sum()+3*(skew*skew).sum()
        assert diff>=0 and ((diff==0)==np.array_equal(a,a[0,0]*ident))
        count+=1
    print(count,"integer matrix gaps and characterization of equality")
    J=np.array([[2,3,4],[1,1,1],[3,7,2]],dtype=object)
    assert sum(J[0,j]*cofactor(J)[0,j] for j in range(3))!=0
    for k in range(1,30):
        vals=[Q(1-k*k,1+k*k),Q(2*k,1+k*k)]
        assert np.array_equal(sum(cofactor(c*J) for c in vals),cofactor(J))
        assert np.array_equal(sum((c*J)@(c*J).T for c in vals),J@J.T)
    print("29 rational scalar-slice families preserve cofactor and budget")


def main():
    check_matrices()
    n=4
    p=singleton(n)
    left,mid,right=edge(n,0,1),edge(n,1,2),edge(n,2,3)
    # Repeated axes at rescaled strengths. Both terms have unit norm.
    root=np.sqrt(3)
    h0=(left+mid+right)/root
    h1=left@right/3+mid/root
    a,b=returns(h0,p),returns(h1,p)
    for k in [0,1,2]:assert np.max(abs(a[k]-b[k]))<1e-12
    assert np.max(abs(a[4]-b[4]))>1e-5
    # X1X2 acts on Y1 to produce -2 Z1X2
    def read(h):
        q=word(4,{0:2})
        return np.vdot(word(4,{0:3,1:1}),1j*(h@q-q@h)).real/16
    assert abs(read(h0)+2/root)<1e-12 and abs(read(h1))<1e-12
    print("Path and four-site term agree on 144 entries at each order 0,1,2")
    print("First joint coefficient",round(read(h0),8),"vs",round(abs(read(h1)),8))
    star=[edge(4,0,j) for j in (1,2,3)]
    target=np.kron(sum(star),I)
    actual=sum(np.kron(e,s) for e,s in zip(star,(X,Y,Z))) + np.kron(np.eye(16),X+Z)
    p=singleton(4,2)
    r0=returns(target,p)
    for term,q in [(actual,"noncommuting spectator"),(target+np.kron(np.eye(16),Y+Z),"inert spectator")]:
        r1=returns(term,p)
        delta=[np.max(abs(a-b)) for a,b in zip(r0,r1)]
        assert max(delta[:3])==0
        if term is actual:assert max(delta[3:])>1
        else:assert max(delta)==0
        print("Star,",q,"matched through",2 if term is actual else 4)
    print("Constructed examples only. No device data.")


if __name__=="__main__":
    main()
