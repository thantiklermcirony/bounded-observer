"""Physical source checks. Python 3.11 and NumPy."""
import numpy as np
from math import sqrt

I=np.eye(2,dtype=complex)
pauli=(np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1]))
def kron(*factors):
    t=np.array([[1.]])
    for a in factors:t=np.kron(t,a)
    return t

def collective():
    # Two outgoing carriers, then the retained carrier. Order is available here.
    s=np.array([0,1,-1,0],dtype=complex).reshape(4,1)/sqrt(2)
    a=kron(s,I)
    F=np.eye(8).reshape(2,2,2,8).swapaxes(1,2).reshape(8,8)
    b=(2*F-np.eye(8))@a/sqrt(3)
    H=lambda x:x.conj().T
    def ck(t):assert np.linalg.norm(t)<1e-12
    ck(H(a)@a-I)
    ck(H(b)@b-I)
    ck(H(a)@b)
    U=np.eye(8)-(a-b)@H(a-b)
    ck(H(U)@U-np.eye(8))
    ck(U@a-b)
    ck(U@b-a)
    for x in pauli:
        J=(kron(x,I,I)+kron(I,x,I)+kron(I,I,x))/2
        ck(J@U-U@J)
    for label,V in enumerate([a,b]):
        rho=V@H(V)/2
        memory=np.trace(rho.reshape(4,2,4,2),axis1=0,axis2=2)
        pkt=np.trace(rho.reshape(4,2,4,2),axis1=1,axis2=3)
        ck(memory-I/2)
        ck(pkt-((np.eye(4)-s@H(s))/3 if label else s@H(s)))
        distance=sum(abs(np.linalg.eigvalsh(rho-kron(pkt,memory))))/2
        print(f"label {label}   memory marginal preserved   distance from product {distance:.8f}")
        assert abs(distance-label*2/3)<1e-12
        for state in (np.array([1,0]),np.array([0,1]),np.array([1,1j])/sqrt(2)):
            assert abs(np.linalg.norm(H(a)@V@state)**2-(1-label))<1e-12

def exhaustive():
    # Spin j labels, n even. Independent interval scheduling on actual
    # sets of post-loss, post-replacement outputs.
    cases=0
    for n in range(0,17,2):
        for t in range(0,10):
            for l in range(n+1):
                for b in range(n-l+1):
                    m=n-l
                    q=m-b
                    outputs=[]
                    for j in range(min(t,n//2)+1):
                        k=n//2-j
                        zs={v for v in range(q//2+1) if v<=k<=v+l+b}
                        received={u for u in range(m//2+1) if any(z<=u<=z+b for z in zs)}
                        assert received
                        outputs.append(received)
                    last=-1; got=0
                    for u in sorted(outputs,key=max):
                        if min(u)>last:
                            got+=1
                            last=max(u)
                    assert got==1+min(t,n//2)//(l+2*b+1)
                    cases+=1
    print("Separated source-sector checks",cases)

if __name__=="__main__":
    collective()
    exhaustive()
