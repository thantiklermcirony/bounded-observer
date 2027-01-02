"""Local ideal replay of a parity-controlled cycle on three two-spin chains."""
from pathlib import Path
import sys
from math import sqrt, asin
from fractions import Fraction as F
import numpy as np
from qiskit import QuantumCircuit, transpile, qasm3, __version__ as qver
from qiskit.quantum_info import Operator, Statevector
from qiskit_aer import AerSimulator, __version__ as aver

def encode(q,undo=False):
    for i in (0,2,4):
        if undo:q.cx(i,i+1)
        q.h(i)
        if not undo:q.cx(i,i+1)

def cycle():
    q=QuantumCircuit(6)
    encode(q,True)
    for i in (0,2,4):q.cx(1,i)
    q.mcx([0,2,4],1)
    for i in (0,2,4):q.cx(1,i)
    encode(q)
    return q

def analytic():
    # Independently construct the cat basis, labels p,d in little-endian pairs.
    pair=np.array([[1,1,0,0],[0,0,1,-1],[0,0,1,1],[1,-1,0,0]])/sqrt(2)
    E=np.kron(pair,np.kron(pair,pair))
    permutation=np.eye(64)
    for i in [0,8,32,40]:
        permutation[:,[i+2,i+21]]=permutation[:,[i+21,i+2]]
    return E, E@permutation@E.T

def state(c):
    # Purifier qubits 6..11 label an exact mixture. The cycle never touches them.
    q=QuantumCircuit(12)
    for i in range(6):
        q.ry(2*asin(sqrt(1/6 if i%2 else (1-c)/2)),i)
        q.cx(i,i+6)
    encode(q)
    return q

def event(v):
    return 'up' if (v&23)==2 else 'down' if (v&23)==21 else 'idle'

def energy(p):
    return sum(v*((k^(k>>1))&21).bit_count() for k,v in enumerate(p))

def main():
    print('Ideal simulator, Qiskit',qver,'Aer',aver)
    path=Path(__file__).with_name('cycle.qasm')
    comp=lambda q:transpile(q,basis_gates=['u','cx'],optimization_level=2,seed_transpiler=583)
    if '--export' in sys.argv:
        path.write_text(qasm3.dumps(comp(cycle())),encoding='utf8',newline='\n')
    op=comp(qasm3.loads(path.read_text(encoding='utf8')))
    E,U=analytic()
    for q in [cycle(),op]:
        V=Operator(q).data
        phase=np.vdot(U,V)/64
        assert abs(abs(phase)-1)<1e-10 and np.linalg.norm(V-phase*U)<1e-9
    print('64 columns of original and compiled QASM unitaries verified up to global phase')
    sim=AerSimulator(method='statevector',max_parallel_threads=1)
    for c,goal in [(F(0),F(-1,12)),(F(1,3),F(1,54))]:
        q=state(float(c))
        ket=Statevector(q).data.reshape(64,64)
        vec=ket@E
        assert np.linalg.norm(vec-np.diag(np.diag(vec)))<1e-11
        p=np.abs(ket)**2
        tags=p.sum(axis=1)
        hit=lambda z:sum(t for i,t in enumerate(tags) if event(i)==z)
        work=energy(p.sum(axis=0))-energy((abs(ket@Operator(op).data.T)**2).sum(axis=0))
        assert abs(hit('up')-hit('down')-work)<1e-11 and abs(work-float(goal))<1e-11
        print('c=%s, P(pay)=%.9f P(cost)=%.9f W/gap=%.9f'%(c,hit('up'),hit('down'),work))
        q.compose(op,qubits=range(6),inplace=True)
        q.measure_all()
        out=sim.run(comp(q),shots=32768,seed_simulator=583).result().get_counts()
        total=pay=cost=0
        for bits,num in out.items():
            idx=int(bits,2)
            before,after=divmod(idx,64)
            walls=(before&42).bit_count()
            final=((after^(after>>1))&21).bit_count()
            assert walls-final=={'up':1,'down':-1,'idle':0}[event(before)]
            pay+=num*(walls-final==1)
            cost+=num*(walls-final==-1)
            total+=num
        assert abs((pay-cost)/total-work)<0.012
        print('Shots',total,'pay',pay,'cost',cost,'empirical W/gap %.7f'%((pay-cost)/total))
    print('Only the six system wires enter the unitary. Reference labels give the initial wall counts.')
    print('Purification, gate time, noise, control and reset costs are outside this ideal comparison.')
if __name__=='__main__':main()
