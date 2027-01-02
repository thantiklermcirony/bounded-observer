"""Compile and re-import the cycle. Simulate two mixtures by exact local Aer probabilities."""
from pathlib import Path
from math import pi
import sys
from importlib.metadata import version
import numpy as np
from qiskit import QuantumCircuit,transpile,qasm3
from qiskit.quantum_info import Operator
from qiskit_aer import AerSimulator
from switches import B,weights,thermal,EDGES
a=EDGES.index((0,1));b=EDGES.index((1,2))
def wait(q):
    # Emulate the fixed free drift H/J=-sum ZZZ
    for v in range(4):
        x,y,z=[i for i,edge in enumerate(EDGES) if v in edge]
        q.cx(x,z);q.cx(y,z);q.rz(-pi/4,z);q.cx(y,z);q.cx(x,z)
def cycle():
    q=QuantumCircuit(6)
    q.h(a);q.cx(a,b);wait(q);q.x(a);wait(q);q.x(a)
    q.cx(a,b);q.rz(pi/2,a);q.h(a)
    return q

def main():
    print("Local",*[version(name) for name in ('qiskit','qiskit-aer','qiskit-qasm3-import')])
    path=Path(__file__).with_name("joined.qasm")
    def comp(q):
        return transpile(q,basis_gates=['u','cx'],optimization_level=2,seed_transpiler=585,num_processes=1)
    if '--export' in sys.argv:path.write_text(qasm3.dumps(comp(cycle())),encoding='utf8',newline='\n')
    run=comp(qasm3.loads(path.read_text(encoding='utf8')))
    E=np.array([-sum(x) for x in B])
    for label,c in [('symbolic',cycle()),('import',run)]:
        U=Operator(c).data
        target=[(x^(1<<a)) if B[x][2]==-1 else x for x in range(64)]
        assert abs(abs(U)-np.eye(64)[target]).max()<1.e-11
        W=np.diag(E)-U.conj().T@np.diag(E)@U
        assert abs(W-np.diag(E-E[target])).max()<1e-11
        print(label,'64 columns and full work operator OK')
    sim=AerSimulator(method="density_matrix",max_parallel_threads=1,device='CPU')
    for label,dist,truth in [('common local temperature',weights,13/25),('global Gibbs',thermal,-12/41)]:
        prob=np.array([float(x) for x in dist])
        q=QuantumCircuit(6)
        q.set_density_matrix(np.diag(prob))
        q.compose(run,inplace=True)
        q.save_probabilities()
        out=sim.run(q,shots=1,seed_simulator=585).result()
        assert out.success
        p=np.asarray(out.data(0)['probabilities'])
        assert abs(p-prob[target]).max()<1e-10
        reduction=(prob-p)@E
        assert abs(reduction-truth)<1.e-10
        print(label,"mean drop in J",f"{reduction:.9f}")
def compare_five():
    from five import data,law
    E,Q,H,U,Z,G,L=data()
    sim=AerSimulator(method='statevector',max_parallel_threads=1,device='CPU')
    for name,rho in [('G',G),('L',L)]:
        x,y=np.linalg.eigh(rho)
        purification=((y*np.sqrt(x))@y.T).reshape(-1)
        for spacing in [1,5]:
            q=QuantumCircuit(15)
            q.set_statevector(np.r_[purification,np.zeros((1<<15)-1024)])
            for j in range(5):
                if j:q.unitary(np.linalg.matrix_power(U,spacing),list(range(5)))
                q.cx(0,10+j)
            q.save_probabilities(list(range(10,15)))
            out=sim.run(q,shots=1,seed_simulator=585).result()
            assert out.success
            p=np.asarray(out.data(0)['probabilities'])
            ref=law(E,Q,spacing*np.arange(5),rho)
            assert max(abs(p-ref[[int(f'{k:05b}'[::-1],2) for k in range(32)]]))<1e-11
            print("Five visits",name,"spacing",spacing,"odd",f"{sum(p[np.diag(Z)<0]):.9f}","32 records matched")

if __name__=='__main__':
    main()
    compare_five()
