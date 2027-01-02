"""Parse two explicit evolution circuits, verify their unitaries, and run local ideal Aer.
No model of noise, external providers, hardware, or cloud.
"""
from pathlib import Path
import sys
import numpy as np
from math import pi
from qiskit import qasm3,QuantumCircuit,transpile,__version__ as qv
from qiskit.quantum_info import Operator
from qiskit_aer import AerSimulator,__version__ as av

def source(moving):
    s='OPENQASM 3.0;\ninclude "stdgates.inc";\nqubit[3] q;\n'
    if moving:
        s+='''p(-3*pi/2) q[0];
p(-2*pi) q[1];
p(-3*pi/2) q[2];
h q[0]; h q[2];
cx q[0], q[2]; rz(pi/2) q[2]; cx q[0], q[2];
h q[0]; h q[2];
sdg q[0]; sdg q[2]; h q[0]; h q[2];
cx q[0], q[2]; rz(pi/2) q[2]; cx q[0], q[2];
h q[0]; h q[2]; s q[0]; s q[2];
'''
    else:
        for j in range(3):s+='p(-5*pi/3) q[%d];\n'%j
    return s
def main():
    print('Local ideal QASM 3 circuit replay. Qiskit',qv,'Aer',av)
    N=np.diag([j.bit_count() for j in range(8)])
    P=np.zeros((8,8))
    for k in (0,2):
        psi=np.zeros(8)
        psi[k+1]=1/np.sqrt(2)
        psi[k+4]=-1/np.sqrt(2)
        P+=np.outer(psi,psi)
        P[k+5,k+5]=1
    rho=np.diag([2**(3-j.bit_count())/27 for j in range(8)])
    sim=AerSimulator(method='statevector',max_parallel_threads=1)
    for moving,name in [(False,'still'),(True,'moving')]:
        H=2*N-P if moving else (5/3)*N
        w,v=np.linalg.eigh(H)
        target=(v*np.exp(-1j*pi*w))@v.conj().T
        path=Path(__file__).with_name(name+'.qasm')
        if '--export' in sys.argv:path.write_text(source(moving),encoding='utf8',newline='\n')
        op=qasm3.loads(path.read_text(encoding='utf8'))
        U=Operator(op).data
        assert abs(w[-1]-w[0]-5)<1e-12 and np.linalg.norm(U-target)<1e-12
        assert np.linalg.norm(U@rho@U.conj().T-rho)<1e-12
        # Gates implement the evolution, not the decomposition of a physical device.
        tc=transpile(op,basis_gates=['u','cx'],optimization_level=2,seed_transpiler=582)
        assert np.linalg.norm(Operator(tc).data-target)<1e-10
        print(name,'B=5, time=pi, stationary, native and u,cx matrices agree. CX count',tc.count_ops().get('cx',0))
        jobs=[]
        for spect in (0,1):
            for basis in ['Z','X','Y']:
                for sign in (0,1):
                    q=QuantumCircuit(3,1)
                    if spect:q.x(1)
                    if sign:q.x(0)
                    if basis!='Z':q.h(0)
                    if basis=='Y':q.s(0)
                    q.barrier()
                    q.compose(tc,qubits=[0,1,2],inplace=True)
                    q.barrier()
                    if basis=='Y':q.sdg(2)
                    if basis!='Z':q.h(2)
                    q.measure(2,0);jobs.append(q)
        run=sim.run(jobs,shots=1024,seed_simulator=582).result()
        correct=[run.get_counts(k).get(str(k%2),0) for k in range(12)]
        print('Spectator 0 then 1, correct Z+,Z-,X+,X-,Y+,Y- out of 1024:',correct)
        if moving:assert min(correct)==1024
        else:assert correct[0:2]==correct[6:8]==[1024,0]
    print('24 circuits, 24576 shots. Only the two source unitaries were tested.')
if __name__=='__main__':main()
