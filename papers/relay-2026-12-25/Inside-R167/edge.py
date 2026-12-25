"""Sharp-preparation test. Synthetic conserved algebras and a missing bracket."""
import numpy as np
from rebuild import X,Y,Z,I,tensor,adj,near,hs

def tau(A):return np.trace(A).real/len(A)
def record(H,B):
    v,U=np.linalg.eigh(H)
    w=np.exp(v-v.max())
    return np.dot(w,np.diag(adj(U)@B@U).real)/w.sum()
def score(A,B,b,t):
    return record(b*A+t*B,B)-record(b*A-t*B,B)
def bracket(A,B):return -1j*(A@B-B@A)
def setup(d):
    t=2*d*np.log(d)
    b=2*t*d*np.sqrt(d-1)
    return b,t
def validate(frame):
    near([[tau(A@B) for A in frame] for B in frame],np.eye(len(frame)))
    def miss(A):return hs(A-sum(tau(A@C)*C for C in frame))
    return max(miss(bracket(A,B)) for A in frame for B in frame)
def radial(frame,n,rng):
    b,t=setup(len(frame[0]))
    bank=[]
    for _ in range(n):
        a,c=np.linalg.qr(rng.standard_normal((len(frame),2)))[0].T
        A=np.einsum("a,aij->ij",a,frame)
        B=np.einsum("a,aij->ij",c,frame)
        observed=score(A,B,b,t)
        s=(b*b+t*t)**.5
        near(observed,2*t*record(s*A,A)/s)
        assert observed<=1/len(A)+1e-9
        bank.append(observed)
    near(max(bank),min(bank))
    return bank[0]
def poly(xy):
    # Find every supporting segment, including any nonvertex pairs.
    d=len(xy)
    b,t=setup(d)
    best=None
    for i,x in enumerate(xy):
        for y in xy[:i]:
            width=np.linalg.norm(y-x)
            if width<1e-10: continue
            along=(y-x)/width
            for sign in [1.,-1.]:
                normal=np.array([along[1],-along[0]])*sign
                if max((xy-x)@normal)>1e-9: continue
                A,B=np.diag(xy@normal),np.diag(xy@along)
                if best is None or width>best[0]:best=width,A,B
    width,A,B=best
    near(validate([A,B]),0.)
    hit=score(A,B,b,t)
    assert width>=4/d-1e-10 and hit>=width-1/d-1e-9 and hit>=3/d-1e-9
    return hit
def run():
    rng=np.random.default_rng(16703)
    collective=[(tensor(P,I)+tensor(I,P))/np.sqrt(2.) for P in (X,Y,Z)]
    sw=np.eye(4)[[0,2,1,3]]
    for P in collective:near(sw@P@sw,P)
    near(validate(collective),0.)
    a=radial(collective,100,rng)
    print('Two exchanged qubits. 100 tilt scores %.8f, predicted at most 1/4.'%a)
    xd=np.array([[1.,1.],[1.,-1.],[-1.,1.],[-1.,-1.]])
    b=poly(xd)
    print('Commuting four-state square. Edge score %.8f, predicted at least 3/4.'%b)
    assert b>1.999
    for d in range(3,13):
        for _ in range(20):
            xy=rng.normal(size=(d,2))
            xy-=xy.mean(axis=0)
            poly(np.sqrt(d)*np.linalg.qr(xy)[0])
    print('200 jointly diagonal tests in dimensions 3 through 12 pass the finite lower bound.')
    # The algebra of a spin-one system has three directions with a middle level.
    J=np.diag([1.,0.,-1.])
    F=np.array([[0.,1.,0.],[0.,0.,1.],[0.,0.,0.]])/np.sqrt(2.)
    spin=[np.sqrt(1.5)*P for P in [F+F.T,1j*(F.T-F),J]]
    near(validate(spin),0.)
    c=radial(spin,100,rng)
    print('Spin one. 100 tilt scores %.8f. A middle level survives.'%c)
    four=[tensor(X,I),tensor(Y,I),tensor(Z,X),tensor(Z,Y)]
    assert validate(four)>1
    a=radial(four,100,rng)
    print('Four truncated directions. 100 small scores %.8f. Missing brackets confirmed.'%a)
    print('PASS. Finite examples only. The universal statement needs closure under brackets.')
if __name__=='__main__':run()
