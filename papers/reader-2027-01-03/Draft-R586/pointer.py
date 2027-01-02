"""Five-site chain and a sensor, simulated at unit spacing in the site basis."""
import numpy as np
from math import pi,sqrt,sin
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from importlib.metadata import version
from hidden import near,Z,row,C,mul

def chain():
    a=1+4*pi/5
    b=np.array([pi*j/5*sqrt((25-j*j)/(4*j*j-1)) for j in range(1,5)])
    A=a*np.eye(5)+np.diag(b,1)+np.diag(b,-1)
    H=np.zeros((32,32))
    for s in range(32):
        H[s,s]=a*s.bit_count()
        for j in range(4):
            if ((s>>j)&3) in (1,2):H[s^(3<<j),s]=b[j]
    e,Q=np.linalg.eigh(A)
    times=np.arange(5)
    M=((np.exp(-1j*np.outer(times,e-a))*Q[0])@Q.T)
    V=np.stack([row(t) for t in times])
    T=V.T@M
    near(T@T.conj().T,np.eye(5))
    modes=np.tensordot(T,C,axes=1)
    X=modes+modes.conj().transpose(0,2,1)
    Y=-1j*(modes-modes.conj().transpose(0,2,1))
    def invariant(idx):
        # Independent expansion of the rotation average.
        L=len(idx)
        W=np.zeros((32,32),complex)
        for k in range(2**L):
            j=k.bit_count()
            if j%2:continue
            h=(1 if L==0 else .5 if L==2 else 3/8 if j in (0,4) else 1/8)
            W+=h*mul([Y[t] if (k>>i)&1 else X[t] for i,t in enumerate(idx)])
        return (1j)**(L//2)*Z@W
    D=[invariant(i) for i in ([],[1,2],[3,4],[1,2,3,4])]
    for W in D:near(W@H,H@W)
    e,Q=np.linalg.eigh(H)
    v=np.exp(-.01*e)
    G=(Q*(v/v.sum()))@Q.T
    L=G-(3/128)*Z
    U=(Q*np.exp(-1j*e))@Q.T
    return a,U,[G,L]+[L-.0035*W for W in D[1:]]

def main():
    print("Local",version('qiskit'),version('qiskit-aer'))
    a,U,states=chain()
    sim=AerSimulator(method='statevector',device='CPU',max_parallel_threads=1)
    values=[]
    for rho in states:
        v,Q=np.linalg.eigh(rho)
        assert v.min()>.001
        purification=((Q*np.sqrt(v))@Q.conj().T).T.reshape(-1)
        W=purification.reshape((32,32))
        near(W.T@W.conj(),rho)
        res=[]
        for subst in [(),(0,1),(0,2),(0,1,2,3)]:
            # Sensor in qubit 10. The only contacts are with physical qubit 0.
            q=QuantumCircuit(11)
            q.set_statevector(np.r_[purification,np.zeros(1024)])
            q.h(10)
            for k in range(5):
                if k:q.unitary(U,list(range(5)))
                if k in subst:
                    q.rz(a*k,0);q.cy(10,0);q.rz(-a*k,0)
                else:q.cz(10,0)
            if len(subst)==2:q.s(10)
            q.h(10)
            q.save_probabilities([10])
            r=sim.run(q,shots=1,seed_simulator=586).result()
            assert r.success
            p=r.data(0)['probabilities']
            res.append(p[0]-p[1])
        values.append(res)
    values=np.array(values)
    a,b=sin(2*pi/5)/5,sin(4*pi/5)/5
    expected=32*.0035*np.array([[0,0,0,0],[0,a,b,0],[0,b,-a,0],[0,0,0,-3/(8*sqrt(5))]])
    expected[:,0]=.75
    near(values[0]-values[1:],expected)
    print("20 tests. G minus each alternative, probabilities of sensor zero")
    for rr in (values[0]-values[1:])/2:
        print(" ".join(f"{x if abs(x)>1e-10 else 0:.9f}" for x in rr))
    print("All four contrasts reconstructed in the physical site basis")

if __name__=='__main__':main()
