"""Independent checks for the two-reader charge and a tight finite store."""
from fractions import Fraction as F
from itertools import product
import numpy as np

def subtract(x,y):
    return tuple(a-b for a,b in zip(x,y))

def defect(a,c,z,t):
    e,p,E,P=t
    return P-z*E-a*(p-z*e)+c*e

def calibration():
    n=0
    for h,k,L,R in product([F(i,4) for i in range(1,9)],repeat=4):
        z=F(-3,4)
        l,u=z-h,z+k
        a,c=(h*L+k*R)/(h+k),h*k*(L-R)/(h+k)
        left=k/(h+k)
        right=1-left
        T=L*left+R*right
        U=L*left*l+R*right*u
        for x,g in [(l,L),(u,R)]:
            assert defect(a,c,z,(1,x,g,g*x))==0
        # A balanced, B charged.
        incoming=1,z,T,z*T
        outgoing=1,l*left+u*right,T,U
        assert subtract(incoming,outgoing)==(0,0,0,c)
        assert defect(a,c,z,incoming)==c
        assert defect(a,c,z,outgoing)==0
        n+=1
    print(n,'two-reader balances in exact rational arithmetic')

def ladder(m,n):
    """Direct sum of swaps, including missed requests. One time for all inputs."""
    M=2**m
    # block k labels the test word with total energy (k+1)/M.
    # k+1 steps of size 3/(4M). Final apparatus states are 0..n-1.
    win=0
    for k in range(1,M+1):
        e=F(k,M)
        E=2*e
        parent=(e,-3*e/4,E,-3*E/4)
        pair=(e,-3*e/4,E,-9*E/8)
        q=F(3,4*M)
        assert subtract(parent,pair)==(0,0,0,q*k)
        # Joint charges, with an arbitrary energy offset on the apparatus.
        def total(t,j):
            return (t[0]+1,t[1],t[2]+2,t[3]+q*j)
        shift=np.zeros((2*n,2*n))
        charges=[total(t,j) for t in (parent,pair) for j in range(n)]
        for j in range(n-k):
            assert charges[j]==charges[n+j+k]
            shift[j,n+j+k]=shift[n+j+k,j]=1.
        vals,U=np.linalg.eigh(shift)
        V=(U*np.exp(-1j*np.pi*vals/2))@U.T
        assert np.max(abs(V.conj().T@V-np.eye(2*n)))<1e-11
        for charge in zip(*charges):
            C=np.diag(np.array(charge,float))
            assert np.max(abs(C@V-V@C))<1e-11
        p=np.linalg.norm(V[n:,0])**2
        assert abs(p-float(k<n))<1e-11
        win+=round(p)
    assert win==min(M,n-1)
    return win,M

def coherent_test():
    rng=np.random.default_rng(149)
    total=0
    for d,M in product(range(2,15),[4,8,16,32]):
        r=rng.normal(size=d)+1j*rng.normal(size=d)
        r=r/np.linalg.norm(r)
        # Irregular apparatus charge values and a coherent amplitude.
        S=sorted(rng.choice(np.arange(3*d),d,replace=False))
        p=0
        for delta in range(1,M+1):
            A=np.equal.outer(S,np.array(S)+delta)
            y=A@r
            p+=np.vdot(y,y).real
        assert p<=min(M,d-1)+1e-10
        total+=1
    print(total,'coherent initial-state tests')

if __name__=='__main__':
    calibration()
    for m in (1,3,5):
        for n in (2,5,9,17,33):
            w,M=ladder(m,n)
            print('words %2d | sectors %2d | accepted %2d'%(M,n,w))
    coherent_test()
    print('PASS')
