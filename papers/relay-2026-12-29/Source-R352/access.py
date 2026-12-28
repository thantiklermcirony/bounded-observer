"""R352. One repeated label block. NumPy floating-point replay."""
from math import pi, sqrt, sin, cos
import numpy as np
if not __debug__:
    raise RuntimeError("Assertions required.")

I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
blank=(I+Z)/2
k=np.kron
adj=lambda a:a.conj().T
power=np.linalg.matrix_power

def ctrl(R):
    return k(I,blank)+k(R,I-blank)

def cov(U,P,Q):
    assert np.linalg.norm(adj(U)@U-np.eye(4))<2e-8
    state=U@k(I/2,blank)@adj(U)
    return np.array([np.trace(state@k(F,I)).real for F in (P,Q)])

def finite(R,S,M):
    # All memory angles and counts are independent of c.
    C,D=ctrl(R),ctrl(S)
    def step(t,sign):
        a=C@k(I,cos(t/4)*I-1j*sin(t/4)*X)@C
        b=D@k(I,cos(t/2)*I-1j*sign*sin(t/2)*X)@D
        return a@b@a
    def comm(t):
        a,b=step(t,1),step(t,-1)
        return a@b@adj(a)@adj(b)
    t=sqrt(pi/(16*M))
    first=power(step(pi/(4*M),-1),M)
    second=power(comm(t)@comm(-t),M)
    W=k(I,(I+1j*X)/sqrt(2))
    return first@W@C@second@C@adj(W)

def test(c):
    s=sqrt(1-c*c)
    R,S=c*Z+s*X,c*Z-s*X
    P,Q=(I+R)/2,(I+S)/2
    assert np.linalg.norm(P@Q@P-c*c*P)<1e-12
    assert np.linalg.norm(ctrl(R)@k(Y,I)@ctrl(R)-k(Y,Z))<1e-12
    def poly(x,N):
        h,value=1.,1.
        for j in range(1,N+1):
            h*=x*(2*j-1)/(2*j)
            value+=h
        return value
    def rot(t,A):
        return cos(t)*np.eye(4)-1j*sin(t)*A
    prev,results=0.,{}
    for N in (0,1,4,16,64,256,1024):
        a,b=c*poly(s*s,N),s*poly(c*c,N)
        U=rot(pi*b/4,k(X,X))@rot(pi*a*b/4,k(Y,Y))
        w=(1+c*sin(pi*b/2)*sin(pi*a*b/2))/2
        assert max(abs(cov(U,P,Q)-w))<1e-11
        assert prev-1e-11<=w<=(1+c)/2+1e-11
        prev,results[N]=w,w
    errors=[max(abs(cov(finite(R,S,M),P,Q)-results[0])) for M in (4,32,256)]
    assert errors[-1]<1e-4, (c,errors)
    for j in (1,2,4,8):
        h=power((P+Q)/2,j)
        state=h@adj(h)/2
        prob=np.trace(state).real
        u,v=(1+c)/2,(1-c)/2
        assert abs(prob-(u**(2*j)+v**(2*j))/2)<1e-10
        for F in (P,Q):
            w=np.trace(state@F).real/prob
            target=(u**(2*j+1)+v**(2*j+1))/(2*prob)
            assert abs(w-target)<1e-10 and u-w<=1/(4*np.e*j)+1e-11
    return results,errors

if __name__=="__main__":
    print("d=2n. Ideal partial swaps. Last column is finite circuit error at N=0.")
    print(" c       N=0       N=16      N=256     N=1024    ceiling   error M=256")
    for c in (0.,.05,.2,.6,.9,.99,.999,.9999,1.):
        result,err=test(c)
        ceiling=(1+c)/2 if c<1 else 0.5
        print(f"{c:6.4f}  "+"  ".join(f"{result[j]:.6f}" for j in (0,16,256,1024))
              +f"  {ceiling:.6f}  {err[-1]:.2e}")
    largest=np.max([test(j/100)[1] for j in range(101)],axis=0)
    for M,e in zip((4,32,256),largest):
        print(f"N=0, M={M:3d}, {54*M+2:5d} controlled reflections, largest error on 101 points {e:.3e}")
    print("Also checked four heralded filter lengths. No laboratory observations.")
