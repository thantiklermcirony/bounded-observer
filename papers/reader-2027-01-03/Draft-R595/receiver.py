"""Ideal controlled action test. The histories are inputs, not dynamical gravity in Aer."""
from spectrum import phases,witness
from blank import solve
import numpy as np
import qiskit,qiskit_aer
from qiskit import QuantumCircuit,transpile
from qiskit_aer import AerSimulator
from qiskit.circuit.library import DiagonalGate

def prep(amps):
    v=-np.array(amps,dtype=float)
    v[0]+=1
    return np.eye(len(v))-2*np.outer(v,v)/np.dot(v,v)
def main():
    print('Local CPU, Qiskit',qiskit.__version__,'Aer',qiskit_aer.__version__,'NumPy',np.__version__)
    for blank in (False,True):run(blank)
def run(blank):
    nodes,w=solve() if blank else witness()
    pos=np.array(nodes,float)*1e6
    num=6 if blank else 5
    levels=2**num
    m=7 if blank else 6
    qweights=np.array(w,float)
    z=np.r_[-pos[::-1],pos] if blank else np.r_[-pos[:0:-1],pos]
    p=np.r_[qweights[::-1],qweights]/2 if blank else np.r_[qweights[:0:-1]/2,qweights[0],qweights[1:]/2]
    z=np.pad(z,(0,levels-len(z)));p=np.pad(p,(0,levels-len(p)))
    times=np.array([float(f.mid()) for f in phases()]+([0.] if blank else []))
    v=np.exp(-1j*np.outer(z,times))*np.sqrt(p[:,None])
    u,s,vh=np.linalg.svd(v,full_matrices=True)
    decoder=np.column_stack((u[:,:m]@vh,u[:,m:])).conj().T
    assert np.max(abs(s-1))<1e-9
    sim=AerSimulator(method='statevector',device='CPU',max_parallel_threads=1)
    for drift,tags in [(0.,0),(1e-9,0),(0.,num)]:
        q=QuantumCircuit(3+num+tags)
        q.unitary(prep([1/np.sqrt(m)]*m+[0]*(8-m)),[0,1,2],label='hypotheses')
        q.unitary(prep(np.sqrt(p)),list(range(3,3+num)),label='receiver')
        theta=np.exp(-1j*np.outer(z,np.pad(times+drift,(0,8-m))))
        q.append(DiagonalGate(theta.ravel()),range(3+num))
        for j in range(tags):q.cx(3+j,3+num+j)
        q.unitary(decoder,list(range(3,3+num)),label='fixed decoder')
        q.save_statevector()
        circ=transpile(q,sim,optimization_level=0,seed_transpiler=595)
        result=sim.run(circ,shots=1,seed_simulator=595).result()
        assert result.success
        joint=np.abs(np.asarray(result.data(0)['statevector']).reshape(-1,levels,8))**2
        prob=joint.sum(axis=0)[:,:m]*m
        assert np.max(abs(prob.sum(axis=0)-1))<1e-9
        score=np.diag(prob[:m])
        print('Bits',q.num_qubits,'energy tags',tags,'action offset',drift)
        if tags:
            assert np.max(np.ptp(prob,axis=1))<1e-10
            best=prob.max(axis=1).sum()/m
            print('Best decision after recording every level %.10f'%best)
            assert abs(best-1/m)<1e-10
        else:
            print('Correct probabilities',' '.join('%.9f'%v for v in score))
            assert min(score)>(.99969 if drift else 1-1e-10)
    print('One decoder and blank. Source register retained. No hardware or noise model.')
if __name__=='__main__':main()
