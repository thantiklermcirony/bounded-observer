"""Local CPU Aer audit of a coherent pressure controller and an imperfect record."""
from qiskit import QuantumCircuit,transpile
from qiskit_aer import AerSimulator
import qiskit,qiskit_aer
from math import sqrt
import numpy as np
from elastic import P,B,paths,mask,charge

# Low bits 0..2 controller, 3..13 packet lanes and 14..16 retained reading.
lanes=[1,2,8]
keys=[sum((x in b)<<j for j,x in enumerate(lanes)) for b in B]
assert len(set(keys))==7
dims=2**17
def selector():
    q=QuantumCircuit(14)
    for j,path in enumerate(paths):
        for r,s in zip(path,path[1:]):
            a,b=set(B[r])-set(B[s]),set(B[s])-set(B[r])
            assert charge(a)==charge(b)
            support=sorted(a|b)
            def code(v):
                return j+8*sum((i in v)<<k for k,i in enumerate(support))
            m,n=code(a),code(b)
            U=np.eye(128)
            U[[m,n]]=U[[n,m]]
            q.unitary(U,[0,1,2]+[3+i for i in support])
    return q
def vectors(f):
    # e_j = common component plus a centered regular simplex.
    E=np.zeros((7,8))
    for a in range(7):
        for b in range(7):
            E[a,keys[b]]=sqrt(f/7)+sqrt(7*(1-f)/6)*((a==b)-1/7)
    assert np.allclose(np.sum(E**2,axis=1),1)
    return E
def record(E):
    # Each three-lane code controls a reflection preparing the retained state.
    W=np.eye(64)
    for j,k in enumerate(keys):
        v=E[j].copy()
        v[0]-=1
        if v@v>1.e-20:
            ids=np.arange(8)*8+k
            W[np.ix_(ids,ids)]-=2*np.outer(v,v)/(v@v)
    return W
def main():
    print('CPU Qiskit',qiskit.__version__,'Aer',qiskit_aer.__version__,'NumPy',np.__version__)
    sim=AerSimulator(method='statevector',device='CPU',max_parallel_threads=1)
    op=selector()
    codes=[mask(b) for b in B]
    print('Seventeen qubits. Controlled elastic exchanges',op.size(),'per direction')
    for f in [0.,1/7,.5,.9,1.]:
        E=vectors(f)
        qc=QuantumCircuit(17)
        start=np.zeros(dims,complex)
        start[(codes[2]<<3)+np.arange(7)]=1/sqrt(7)
        qc.set_statevector(start)
        qc.compose(op,qubits=list(range(14)),inplace=True)
        qc.save_statevector(label='launched')
        qc.unitary(record(E),[i+3 for i in lanes]+[14,15,16])
        qc.compose(op.inverse(),qubits=list(range(14)),inplace=True)
        qc.save_statevector(label='end')
        circ=transpile(qc,sim,optimization_level=2,seed_transpiler=593)
        if circ.layout is not None:
            perm=circ.layout.final_index_layout()
            assert perm==list(range(17))
        result=sim.run(circ,shots=1).result()
        assert result.success
        before=np.asarray(result.data(0)['launched'])
        after=np.asarray(result.data(0)['end'])
        expected=np.zeros_like(start)
        expected[(np.array(codes)<<3)+np.arange(7)]=1/sqrt(7)
        assert np.linalg.norm(before-expected)<1.e-10
        actual=after.reshape(8,2048,8)[:,codes[2],:7].T
        assert np.linalg.norm(actual-E/sqrt(7))<1e-10
        assert abs(np.linalg.norm(actual)-1)<1e-10
        F=np.linalg.norm(actual.sum(axis=0))**2/7
        guess=sum(abs(actual[j,k])**2 for j,k in enumerate(keys))
        bound=(sqrt(f)+sqrt(6*(1-f)))**2/7
        assert abs(F-f)+abs(guess-bound)<1e-10
        print('Program return %.9f, recovered branch %.9f, bound attained'%(F,guess))
    print('All launches, occupation returns and conditional record amplitudes verified')
if __name__=='__main__':main()
