"""Finite contact metric, operational difference, spectator controls."""
import os
for k in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[k]="1"
import numpy as np
from scipy.linalg import expm

def norm(A):
    return np.linalg.norm(A,ord=2)
def close(a,b,tol=1e-9):
    if np.max(np.abs(a-b))>tol:
        raise ArithmeticError(np.max(np.abs(a-b)))
def comm(a,b):
    return a@b-b@a
def projector(x):
    return np.outer(x,x.conj())
def width(A):
    u=np.linalg.eigvalsh(A)
    return u[-1]-u[0]
def main():
    # Order P,A,L. P and L dimension 3. A has one label for + and three for -.
    p=np.eye(3)
    bell=p.reshape(-1)/np.sqrt(3.)
    pairs=np.array([(np.kron(p[a],p[b])-np.kron(p[b],p[a]))/np.sqrt(2.)
                    for a,b in ((0,1),(1,2),(0,2))])
    P=projector(bell)
    Q=sum(projector(x) for x in pairs)
    C=P-Q
    witness=(P-Q/3)/2
    close(np.trace(C@witness),1.)
    close(np.linalg.norm(witness,ord='nuc'),1.)
    close(np.trace(witness.reshape(3,3,3,3),axis1=0,axis2=2),np.zeros((3,3)))
    A=np.eye(4)
    def embed(v,a):
        return np.einsum("ij,k->ikj",v.reshape(3,3),A[a]).reshape(12,3)
    plus=embed(bell,0)
    minus=sum(emb for emb in [embed(v,i+1)/np.sqrt(3.) for i,v in enumerate(pairs)])
    # Orthogonal Schmidt frames across P,A versus L.
    F=plus*np.sqrt(3.)
    G=minus*np.sqrt(3.)
    close(F.T@F,p)
    close(G.T@G,p)
    close(G.T@F,0.)
    U=np.eye(12)-(F-G)@(F-G).T
    close(U@U,np.eye(12))
    close(U@plus,minus)
    U=np.kron(U,p)
    rng=np.random.default_rng(454)
    print("Added memory scale  total width   exact b   amplified speed")
    for scale in (0,1,10,100,1000):
        B=scale*np.diag([-1.,.2,1.])
        actual=C+np.kron(p,B)
        full=np.einsum("ijkl,ab->iajkbl",actual.reshape(3,3,3,3),A).reshape(36,36)
        speed=norm(comm(full,U))
        close(speed,2.)
        close(np.trace(actual@witness),1.)
        close(norm(actual-np.kron(p,B)),1.)
        for _ in range(10):
            s=rng.normal(size=(3,3))
            assert norm(actual-np.kron(p,B+s+s.T))>=1.-1e-9
        print(f"{scale:6d}              {width(actual):10.4f}   1         {speed:.6f}")
    print("The trace witness certifies the minimum. 50 shifted candidates also checked.")
    # Changing a coupled memory can affect later dynamics. Disconnected factors cannot.
    X=np.array([[0.,1.],[1.,0.]])
    Z=np.diag([1.,-1.])
    eye=np.eye(2)
    x=np.eye(4)[:,0]
    detect=np.kron(np.diag([0.,1.]),eye)
    print("Memory bias   speed   P(port excited)   independent spectator")
    for bias in [0.,2.,9.,50.]:
        H=np.kron(X,X)+bias*np.kron(eye,Z)
        speed=norm(comm(H,np.kron(Z,eye)))
        close(speed,2.)
        u=expm(-1j*H)@x
        prob=np.vdot(u,detect@u).real
        close(prob,np.sin(np.sqrt(1+bias*bias))**2/(1+bias*bias))
        enlarged=np.kron(H,eye)+np.kron(np.eye(4),200*X)
        z=expm(-1j*enlarged)@np.kron(x,eye[:,0])
        joint=np.vdot(z,np.kron(detect,eye)@z).real
        close(prob,joint)
        print(f"{bias:8.1f}        {speed:.1f}     {prob:.8f}         {joint:.8f}")
    print("Synthetic matrices. Contact speed constrains costs, not every later probability.")

if __name__=="__main__":
    main()
