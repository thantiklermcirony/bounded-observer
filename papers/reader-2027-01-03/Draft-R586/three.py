"""One switch, unresolved frequencies, and a three-read witness."""
from math import pi,cos,sin
from itertools import product
import numpy as np
from hidden import C,X,Y,near

def real(r,M):
    t=np.trace(r@M)
    near(t.imag,0)
    return t.real
def two(r,A,B):return real(r,(A@B+B@A)/2)
def three(r,A,B,D):
    C=(D+B@D@B)/2
    return two(r,A,C)
def branch(r,L,weights):
    q=len(r)
    total=0.
    for signs in product((-1,1),repeat=len(L)):
        M=r.copy()
        for s,R in zip(signs,L):
            T=(np.eye(q)+s*R)/2
            M=T@M@T
        total+=np.prod([signs[j] for j in weights])*np.trace(M).real
    return total

def span(r,op):
    L=[]
    for n in range(15):
        L.extend(op(i+(n-i)*2**.5) for i in range(n+1))
        M=np.array([[two(r,a,b) for a in L] for b in L])
        rank=np.linalg.matrix_rank(M,1.e-9)
        if n and old==rank:break
        old=rank
    assert rank==old
    return rank,n

def main():
    rng=np.random.default_rng(586)
    for k in range(40):
        R=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
        r=R@R.conj().T;r/=np.trace(r)
        def draw():
            Q=np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))[0]
            return (Q*rng.choice([1.,-1.],4))@Q.conj().T
        A,B,D=draw(),draw(),draw()
        near(two(r,A,B),branch(r,[A,B],[0,1]))
        near(three(r,A,B,D),branch(r,[A,B,D],[0,2]))
        J=(A@B+B@A)/2
        near(three(r,A,B,A),real(r,J@J))
    print("Random full-rank preparations and explicit branches",k+1)
    x=np.array([[0.,1],[1,0]])
    y=np.array([[0.,-1j],[1j,0]])
    z=np.diag([1.,-1.])
    def moving(t):return x*cos(pi*t)+y*sin(pi*t)
    def single(t):return (z+moving(t))/np.sqrt(2.)
    def mixture(t):return np.kron(np.diag([1,0]),z)+np.kron(np.diag([0,1]),moving(t))
    for op,m in [(single,2),(mixture,4)]:
        r=np.eye(m)/m
        for a,b in rng.uniform(0,16,(100,2)):
            near(two(r,op(a),op(b)),.5+.5*cos(pi*(b-a)))
            near(real(r,op(a)),0)
        h=branch(r,[op(0),op(1),op(2)],[0,2])
        near(h,m/2-1)
        print("Same two-read law, levels",m,"return probability",round((1+h)/2,4))
    # Five unresolved frequencies. Centered X(t), returned after five ticks.
    f=1+2*pi*np.arange(5)/5
    t=1.
    def spin(t):return sum((cos(a*t)*x+sin(a*t)*y for a in f))/5
    def true(t):return sum((cos(a*t)*X[i]+sin(a*t)*Y[i] for i,a in enumerate(f)))/np.sqrt(5)
    def fake(t):
        return sum(np.kron(np.diag(np.eye(5)[i]),cos(a*t)*x+sin(a*t)*y) for i,a in enumerate(f))
    for op,m in [(true,32),(fake,10)]:
        r=np.eye(m)/m
        assert span(r,op)[0]==10
        for a,b in rng.uniform(0,10,(60,2)):near(two(r,op(a),op(b)),spin(b-a)[0,1].real)
        A,B=op(0),op(t)
        h=three(r,A,B,A)
        # Replace A by a real combination of ten strictly later reads using Gram data alone.
        later=[op(1.5+j) for j in range(10)]
        G=np.array([[two(r,u,v) for u in later] for v in later])
        coeff=np.linalg.solve(G,[two(r,u,A) for u in later])
        near(sum(c*u for c,u in zip(coeff,later)),A)
        near(sum(c*branch(r,[A,B,u],[0,2]) for c,u in zip(coeff,later)),h)
        near(h,0 if m==32 else .5)
        print("Five frequencies, rank 10, levels",m,"witness",round(abs(h),6),
              "coefficient norm",round(sum(abs(coeff)),6))
    near(2.**-7,1/128)
    print("Seven independent toy records, false mixture 1/128, miss zero")

if __name__=='__main__':main()
