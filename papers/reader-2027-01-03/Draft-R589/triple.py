"""Local circuit check of three controls at each site. No simulated path approximation here."""
from math import pi,atan,sqrt,cos,sin
import sys
from pathlib import Path
from importlib.metadata import version
import numpy as np
from qiskit import QuantumCircuit,qasm3,transpile
from qiskit_aer import AerSimulator

def main():
    print('Local',*[version(x) for x in ('qiskit','qiskit-aer','qiskit-qasm3-import')])
    cases=[]
    jobs=[]
    h=(sqrt(2)*np.fliplr(np.eye(2))+np.diag([1.,-1.]))/sqrt(3)
    def free(s,t):return cos(t)*np.eye(2)-1j*sin(t)*s*h
    for a,b in [(1,1),(1,-1),(-1,1),(-1,-1)]:
        for x in [.127,pi/3,4.389,13.08]:
            for delay in [0.,.197]:
                for drop in [-1,0,4]:
                    q=QuantumCircuit(3)
                    q.h(2)
                    for i,w in enumerate([delay,pi/3,pi/3,x,pi/3,pi/3]):
                        for j,s in enumerate((a,b)):
                            q.ry(-atan(sqrt(2)),j)
                            q.rz(2*s*w,j)
                            q.ry(atan(sqrt(2)),j)
                        if i!=drop:q.cz(2,int(i>=3))
                    q.h(2)
                    if a==1 and x==.127 and delay==0. and drop<0:
                        f=Path(__file__).with_name('same.qasm' if b==1 else 'opposite.qasm')
                        if '--export' in sys.argv:f.write_text(qasm3.dumps(q),encoding='utf8',newline='\n')
                        q=qasm3.loads(f.read_text(encoding='utf8'))
                    jobs.append(q)
                    cases.append((a,b,x+4*pi/3+delay,drop))
    comp=transpile(jobs,basis_gates=['u','cx'],optimization_level=2,num_processes=1,seed_transpiler=589)
    for c in comp:c.save_unitary()
    sim=AerSimulator(method='unitary',device='CPU',max_parallel_threads=1)
    result=sim.run(comp,shots=1,seed_simulator=589).result()
    assert result.success
    for i,(a,b,T,drop) in enumerate(cases):
        u=np.asarray(result.data(i)['unitary'])
        if drop==-1:
            ideal=np.kron(np.eye(2) if a*b==-1 else np.fliplr(np.eye(2)),np.kron(free(b,T),free(a,T)))
            # Textual QASM need not preserve a circuit-wide phase.
            assert abs(abs(np.vdot(ideal,u))/8-1)<1e-11
        else:
            assert abs(np.linalg.norm(u[:4,:4])**2/4-.5)<1e-11
    print(len(cases),'level-2 ideal circuit checks, including two QASM reimports')
    print('32 full unitaries agree up to global phase for arbitrary initial spins')
    print('64 missing-contact controls give one half on the mixed input')
    print('The path Hamiltonian and static pointer are tested separately. No provider calls.')

if __name__=='__main__':main()
