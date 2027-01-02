"""Infer a visible generator and measure hidden coupling on small closed systems."""
import numpy as np
from itertools import product
from math import pi
rng=np.random.default_rng(58671)
I=np.eye(2)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
words=[np.kron(a,b) for a,b in product([I,X,Y,Z],repeat=2)]
def near(x,y):assert np.max(np.abs(x-y))<5.e-10
def unit(H,t):
    e,Q=np.linalg.eigh(H)
    return (Q*np.exp(-1j*t*e))@Q.conj().T
def state(d):
    R=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    R=R@R.conj().T
    return R/np.trace(R)
def norm(A):return np.linalg.norm(A,ord=2)
def avg(R,M):return np.trace(R@M)
def op(Q,U):return U.conj().T@Q@U
axes=[words[j] for j in [1,3,4,12]]
def pieces(V):
    # Reshape visible indices first, hidden indices second
    return [np.einsum("ij,jaib->ab",P,V.reshape(4,2,4,2))/4 for P in words]
def error(U,V,R):
    W=U@np.kron(V.conj().T,I)
    E=pieces(W)
    h=[avg(R,B.conj().T@B).real for B in E]
    M=np.kron(np.eye(4)/4,R)
    z=0.
    for Q in axes:
        true=op(np.kron(Q,I),U)
        ideal=np.kron(op(Q,V),I)
        z+=1-avg(M,ideal@true).real
    mult=[sum(norm(P@Q-Q@P)>1 for Q in axes) for P in words]
    near(z,2*np.dot(mult,h))
    assert sum(h[1:])<=z/2+1.e-10
    return max(z/2,0.)
def main():
    R=state(2)
    H=sum(rng.uniform(-.32,.32)*P for P in words[1:])
    env=.31*X+.59*Z
    hidden=np.kron(words[9],Z-avg(R,Z)*I)
    for c in [0.,.03,.67]:
        T=np.kron(H,I)+np.kron(np.eye(4),env)+c*hidden
        M=np.kron(np.eye(4)/4,R)
        ind=pieces(T)
        near(sum(np.kron(P,B) for P,B in zip(words,ind)),T)
        coeff={};leaks=[]
        for Q in axes:
            L=1j*(T@np.kron(Q,I)-np.kron(Q,I)@T)
            D=np.zeros_like(T)
            for j,P in enumerate(words):
                if norm(Q@P-P@Q)<1:continue
                B=np.kron(1j*P@Q,I)
                h=avg(M,B@L).real/2
                near(h,avg(R,ind[j]))
                coeff[j]=h
                D+=2*h*B
            g=avg(M,L@L).real/4
            leak=avg(M,(L-D)@(L-D)).real/4
            near(leak,g-avg(M,D@D).real/4);leaks.append(leak)
        assert len(coeff)==15
        near(sum(h*words[j] for j,h in coeff.items()),H)
        near(sum(leaks),3*c*c*(1-avg(R,Z)**2))
        residuals=[]
        for t in [.7,2**.5]:
            U=unit(T,t)
            V=unit(H,t)
            vals=[]
            for Q in axes:
                A=op(np.kron(Q,I),U)
                a=np.array([avg(M,np.kron(P,I)@A).real for P in words])
                D=sum(h*np.kron(P,I) for h,P in zip(a,words))
                near(1-a@a,avg(M,(A-D)@(A-D)))
                if c==0:near(D,np.kron(op(Q,V),I))
                vals.append(max(1-a@a,0))
            residuals.append(sum(vals))
        print("coupling",c,"slope leak",f"{sum(leaks):.7f}","sampled residuals",*(f"{v:.7f}" for v in residuals))
        for _ in range(12):
            # Dynamics in the interaction picture, with independent unitary interventions.
            a=state(4);M=np.kron(a,R);expected=M.copy();total=0.
            for t in [.07,.12,.33]:
                U=unit(T,t);V=unit(H,t)
                B=unit(state(4),1.1)
                G=op(np.kron(B,I),U)
                F=np.kron(op(B,V),I)
                M=G@M@G.conj().T
                expected=F@expected@F.conj().T
                total+=4*np.sqrt(error(U,V,R))
            assert sum(abs(np.linalg.eigvalsh(M-expected)))/2<total+1.e-8
    print("36 three-intervention error estimates")
    # Spin clock with a pure initial environment. Use a controlled bit flip
    # on the direction orthogonal to every scheduled clock state.
    times=[0.,1.,np.sqrt(2),2.,np.pi]
    target=.41
    def ray(t):
        v=np.array([1.])
        for b in times:v=np.kron(v,np.array([1,np.exp(-1j*pi*t/(target-b))])/2**.5)
        return v
    P=np.outer(ray(target),ray(target).conj())
    W=np.kron(I,np.eye(32)-P)+np.kron(X,P)
    energies=[sum(pi*x/(target-b) for x,b in zip(bits,times)) for bits in product([0,1],repeat=len(times))]
    A=W@np.kron(I,np.diag(energies))@W.conj().T
    for t in times+[target]:
        for phi in [np.eye(2)[0],np.eye(2)[1],np.array([1,1j])/2**.5]:
            near(unit(A,t)@np.kron(phi,ray(0)),np.kron(X@phi if t==target else phi,ray(t)))
    print("Unfaithful clock. Five sampled instants exact, perfect flip at",target)
    p=1
    for m in [2,12,70,408,2378]:
        # Nearly invisible alias at two times. A perfect flip is possible earlier.
        err=abs(np.sin(pi*m*np.sqrt(2)))
        assert err<p;p=err
        near(abs(np.sin(pi*m/(2*m))),1)
    print("Two-sample alias at harmonic 2378, error",f"{p:.8f}")

if __name__=='__main__':main()
