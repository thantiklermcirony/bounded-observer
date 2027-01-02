"""Test all 43 frequency-basis reconstruction rows by operating on the first physical spin."""
import numpy as np
from math import pi,sqrt
import json,sys
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from importlib.metadata import version
from hidden import near
from plan import label,basis,file,mats,word,date,exact_mats,row,invert

def main():
    print("Local",version("qiskit"),version("qiskit-aer"))
    a=1+4*pi/5
    b=np.array([pi*j/5*sqrt((25-j*j)/(4*j*j-1)) for j in range(1,5)])
    A=a*np.eye(5)+np.diag(b,1)+np.diag(b,-1)
    e,Q=np.linalg.eigh(A)
    Q*=np.sign(Q[0])
    near(Q[0],1/sqrt(5))
    occ=[[k for k in range(5) if (i>>k)&1] for i in range(32)]
    S=np.array([[np.linalg.det(Q[np.ix_(r,c)]) if len(r)==len(c) else 0. for c in occ] for r in occ])
    near(S.T@S,np.eye(32))
    E=np.array([e[r].sum() for r in occ])
    H=np.zeros((32,32))
    for i in range(32):
        H[i,i]=a*i.bit_count()
        for j in range(4):
            if ((i>>j)&3) in [1,2]:H[i^(3<<j),i]=b[j]
    near(H,(S*E)@S.T)
    # Distinct values for all mixing coherences. The instrument does
    # not receive these values in the inversion.
    rng=np.random.default_rng(58605)
    W=rng.normal(size=(32,32))+1j*rng.normal(size=(32,32))
    W*=np.array([[label(i)==label(j) for j in range(32)] for i in range(32)])
    rho=W@W.conj().T;rho/=np.trace(rho)
    v,V=np.linalg.eigh(S@rho@S.T)
    assert min(v)>0
    # Site bits 0..4 are the fast index, so each ancillary index labels
    # one column of the amplitude matrix. Reverse the flattening order.
    root=(V*np.sqrt(v))@V.conj().T
    purification=root.T.reshape(-1)
    W=purification.reshape((32,32))
    near(W.T@W.conj(),S@rho@S.T)
    assert np.max(abs(root.T@root.conj()-S@rho@S.T))>.0001
    print("Rejected conjugated state from wrong purification order")
    means=[];readings=[];axes=mats()
    sim=AerSimulator(method='statevector',device='CPU',max_parallel_threads=1)
    settings=json.loads(file.read_text(encoding='utf8'))['settings']
    qs=[]
    for w in settings:
        q=QuantumCircuit(11)
        q.set_statevector(np.r_[purification,np.zeros(1024)])
        q.h(10);last=0.
        for t,gate in zip(date,w[:6]):
            if gate=='I':continue
            if t>last:q.unitary((S*np.exp(-1j*E*(t-last)))@S.T,list(range(5)))
            if gate=='Z':q.cz(10,0)
            else:
                q.rz(a*t,0)
                if gate=='X':q.cx(10,0)
                else:q.cy(10,0)
                q.rz(-a*t,0)
            last=t
        if w[-1]=='J':q.sdg(10)
        q.h(10);q.save_probabilities([10])
        qs.append(q)
    result=sim.run(qs,shots=1,seed_simulator=586).result()
    assert result.success
    for k,w in enumerate(settings):
        v=result.data(k)["probabilities"]
        obs=v[0]-v[1]
        means.append(float(obs))
        F=word(axes,w)
        near(obs,np.trace(rho@F).real)
        readings.append(obs-np.trace(F).real/32)
    op=exact_mats()
    K=np.array(invert([row(op,w) for w in settings]),dtype=float)
    x=K@np.array(readings)
    pred=(np.eye(32)+np.tensordot(x,basis,axes=1))/32
    near(pred,rho)
    err=sum(abs(np.linalg.eigvalsh(pred-rho)))/2
    assert err<1.e-11
    assert np.max(abs(pred-rho.T))>.001
    path=file.with_name("sample.json")
    if "--sample" in sys.argv:
        assert not path.exists()
        path.write_text(json.dumps(dict(settings=settings,means=means,radius=1.e-10),indent=2)+'\n',encoding='utf8',newline='\n')
    sample=json.loads(path.read_text(encoding='utf8'))
    assert sample["settings"]==settings
    near(np.array(sample["means"]),means)
    print("43 controlled schedules on site zero of the five-spin chain matched")
    print("Trace distance to stationary input below 1e-11")
    print("Six degenerate pairs including imaginary coherences recovered")
if __name__=='__main__':main()
