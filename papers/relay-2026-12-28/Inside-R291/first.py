"""R291. Check all oriented perfect matchings of four words.
Split circuit into equal chronological halves. Reverse half runs through
the same set since either orientation is available. The inner product
of the two terminal states is precisely the return amplitude.
"""
from math import sin,cos,pi,ceil,acos
from itertools import product
import numpy as np
def matchings():
    for j in (1,2,3):
        a,b=[k for k in (1,2,3) if k!=j]
        for m,n in product([-1,1],repeat=2):
            J=np.zeros((4,4))
            J[j,0]=m
            J[0,j]=-m
            J[b,a]=n
            J[a,b]=-n
            assert np.array_equal(J@J,-np.eye(4))
            yield J
def states(x,d):
    a=np.eye(4)[:1]
    for _ in range(d):
        a=np.concatenate([cos(x)*a+sin(x)*(a@J.T) for J in matchings()])
    return a
def exact(x,n):
    return min(abs(cos(n*x)),cos(x)*cos((n-1)*x))
def brute(x,n):
    a,b=states(x,n//2),states(x,n-n//2)
    best=1.
    for i in range(0,len(a),128):
        best=min(best,np.min(np.abs(a[i:i+128]@b.T)))
    return best
def check():
    total=0
    for n in range(2,8):
        for shift in [.05,.26,.5,.89]:
            x=pi/(2*(n-shift))
            assert ceil(pi/(2*x))==n
            assert abs(brute(x,n)-exact(x,n))<1e-12
            total+=12**n
    print(total,"four-word sequences in 24 angle tests, all sharp.")
    x=pi/15
    p=exact(x,8)**2
    print("At 12 degrees and eight contacts")
    print("minimum probability of the identity transcript",f"{p:.12f}")
    print("optimal equal-prior success",f"{1-p/2:.12f}")
    print("optimal worst-label success with arbitrary coins",f"{1/(1+p):.12f}")
    for x in np.linspace(.0001,pi/4,2000):
        n=ceil(pi/(2*x))
        c=cos(x)
        d=2*x-acos(c*c)
        assert 2*d>=x-1e-12
        for r in {1,2,n-1,max(1,n//2)}:
            if r<n:assert (r+1)*x-acos(c*cos(r*x))>=d-1e-12
    rng=np.random.default_rng(291)
    for W in [4,8,32,256]:
        for n in (3,4,5,8,12,20):
            for shift in (.25,.5,.75):
                x=pi/(2*(n-shift))
                S=np.zeros((80,W))
                S[:,0]=1
                for _ in range(n):
                    ix=rng.random(S.shape).argsort(axis=1)
                    i,j=ix[:,0::2],ix[:,1::2]
                    b=np.arange(80)[:,None]
                    S[b,i],S[b,j]=cos(x)*S[b,i]+sin(x)*S[b,j],cos(x)*S[b,j]-sin(x)*S[b,i]
                assert np.min(np.abs(S[:,0]))>=exact(x,n)-1e-12
    print("2000 angle checks and 5760 random circuits through 256 states passed.")
if __name__=='__main__': check()
