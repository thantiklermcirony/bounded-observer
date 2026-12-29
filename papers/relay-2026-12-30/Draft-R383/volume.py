"""Interaction cost for an arbitrary quantum controller at a specified port."""
import numpy as np
from math import pi,sqrt,sin
from waves import arrays,magnet
from reader import chains

def opnorm(x):
    return np.linalg.norm(x,2)

def evolution(h,z,t):
    d,v=np.linalg.eigh(h)
    return v@(np.exp(-1j*t*d)*(v.conj().T@z))

def experiment():
    rng=np.random.default_rng(383)
    n,eta,coords,ops,lap,H=arrays((4,),.5)
    # Unrestricted fast port. Principal checks do not require large spin.
    H=H-.2*magnet(eta,ops[2])
    d,U=np.linalg.eigh(H)
    C=ops[0]*eta[:,None,None]
    ground=U[:,0]
    # Second medium has the identical port indexing and a different state space.
    J=list(chains(4))[0][0]
    H2=np.zeros((5,5))
    H2[1:,1:]=J
    g2=np.eye(5)[0]
    D=np.zeros((4,5,5))
    for i in range(4):
        D[i,0,i+1]=D[i,i+1,0]=1.
    def random():
        z=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
        return (z+z.conj().T)/5
    chi=np.eye(3)[:,0]
    I=np.eye(3)
    counts=0
    for j in range(24):
        T=rng.uniform(.18,.35)
        B=[.05*random() if i<=j%4 else 0.*I for i in range(4)]
        V=[.03*random() if i>=j%4 else 0.*I for i in range(4)]
        if j%3==2:
            B[-1]=-sum(B[:-1])
            V[-1]=-sum(V[:-1])
        schedule=[(T,random(),B),(T*.6,random(),V)]
        answers=[]
        limits=[]
        for K,F,v in [(H,C,ground),(H2,D,g2)]:
            gram=(F@v)@(F@v).conj().T
            proj=np.eye(n)-np.ones((n,n))/n if j%3==2 else np.eye(n)
            sigma=sqrt(np.linalg.eigvalsh(proj@gram@proj)[-1])
            x=np.kron(v,chi)
            y=x.copy()
            length=0.
            for t,A,terms in schedule:
                free=np.kron(K,I)+np.kron(np.eye(len(v)),A)
                W=sum(np.kron(c,b) for c,b in zip(F,terms))
                inner=t*sqrt(sum(opnorm(b)**2 for b in terms))
                assert np.linalg.norm(W@y)*t<=sigma*inner+2.e-12
                x=evolution(free+W,x,t)
                y=evolution(free,y,t)
                length+=inner
                assert np.linalg.norm(x-y)<=sigma*length+5.e-12
                counts+=1
            answers.append(np.linalg.norm(x.reshape(-1,3)[:,1]))
            limits.append(sigma*length)
        assert abs(answers[0]-answers[1])<=sum(limits)+5.e-12
    print(counts,"matrix-valued controller intervals, 24 contrasting observations passed.")

def envelopes():
    S=512
    a=S*(S+1)
    k=.1*sqrt(2)*(2*pi)**1.5*(12*a)**.25
    T=2.62/(4*sqrt(10*a))
    A=T*k
    V=sqrt(13*a)/8
    zero=A*(sqrt(V)+sqrt(1/8))
    allm=A*(sqrt(32*V)+sqrt(1/8))
    d=sqrt(.00225)-sqrt(.000031)
    assert zero<.59 and allm<3.28 and d>.0418
    assert (.0418/.59)**2>.005 and (.0418/3.28)**2>.00016
    print("Budget constants: k=%.8f time=%.10f balanced=%.9f unrestricted=%.9f"%(k,T,zero,allm))
    print("Root probability separation > %.6f"%(d-1.e-6))
    for l in list(range(4,602,2))+[1024,8192]:
        h=S/(64*l*l)
        p=4*sin(pi/l)**2
        om=sqrt(a*p*(12-p))
        assert sqrt(2*S/h)/l**3<=1/sqrt(2)+1.e-12
        assert h*S/(a*p)<=1/1024
        assert 5*pi/(6*om)<=l*T
        assert .1*sqrt(p*om)*sqrt(2/l**3)<=k/l**3
        assert sqrt(13*a*S/h)/2<=32*V*l+1.e-7
    print("301 even-side inequalities with alternative selection field passed.")
    print("Small systems for identities, large systems checked by formula only.")
if __name__=="__main__":
    assert __debug__
    experiment()
    envelopes()
