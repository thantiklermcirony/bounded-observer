"""Check moving contacts from grid.py by exact six-qubit local Aer simulation."""
from math import pi,atan,sqrt,cos,sin
import sys
from pathlib import Path
from importlib.metadata import version
import numpy as np
from qiskit import QuantumCircuit,qasm3,transpile
from qiskit_aer import AerSimulator
from grid import journey

def main():
    print('Local',*[version(x) for x in ('qiskit','qiskit-aer','qiskit-qasm3-import')])
    h=(sqrt(2)*np.fliplr(np.eye(2))+np.diag([1.,-1.]))/sqrt(3)
    def free(s,t):return cos(t)*np.eye(2)-1j*sin(t)*s*h
    # Ordered targets, A memory, outgoing, B memory, returning.
    hops={('emit',0):(2,3),('accept',0):(3,4),('emit',1):(4,5),('accept',1):(5,2)}
    jobs=[];cases=[];imported=0
    for pair in [('FS','SF'),('FF','FF')]:
        stamps,logs=journey(pair)
        for lane,log in enumerate(logs):
            assert stamps[lane]*5==log[-1][0]
            for a,b in [(1,1),(1,-1),(-1,1),(-1,-1)]:
                for drop in range(-1,6):
                    q=QuantumCircuit(6);time=0;idx=0
                    for t,op,site in log:
                        dt=(t-time)%6
                        if dt:
                            for j,s in enumerate((a,b)):
                                q.ry(-atan(sqrt(2)),j)
                                q.rz(2*s*dt*pi/3,j)
                                q.ry(atan(sqrt(2)),j)
                        time=t
                        if op=='sense':
                            if idx!=drop:q.cz(2+2*site,site)
                            idx+=1
                        else:q.swap(*hops[op,site])
                    assert idx==6
                    if pair[0]=='FS' and a==1 and b==1 and drop==-1:
                        f=Path(__file__).with_name('route-'+pair[lane]+'.qasm')
                        if '--export' in sys.argv:f.write_text(qasm3.dumps(q),encoding='utf8',newline='\n')
                        assert qasm3.dumps(q)==f.read_text(encoding='utf8')
                        q=qasm3.loads(f.read_text(encoding='utf8'))
                        imported+=1
                    cases.append((a,b,(time%6)*pi/3,drop))
                    jobs.append(q)
    comp=transpile(jobs,basis_gates=['u','cx'],optimization_level=2,num_processes=1,seed_transpiler=590)
    for c in comp:c.save_unitary()
    sim=AerSimulator(method='unitary',device='CPU',max_parallel_threads=1)
    result=sim.run(comp,shots=1,seed_simulator=590).result()
    assert result.success
    ok=0
    for i,(a,b,T,drop) in enumerate(cases):
        U=np.asarray(result.data(i)['unitary'])[:,:8]
        assert np.linalg.norm(U[8:])<1e-11
        u=U[:8]
        if drop==-1:
            expected=np.kron(np.diag([1,-a*b]),np.kron(free(b,T),free(a,T)))
            z=np.vdot(expected,u)/8
            assert np.linalg.norm(u-z*expected)<1e-11 and abs(abs(z)-1)<1e-11
            ok+=1
        else:
            # Mixed spins, X+ meter, project returned meter onto X+.
            w=np.kron(np.ones((2,1))/sqrt(2),np.eye(4))
            assert abs(np.linalg.norm(w.T@u@w)**2/4-.5)<1e-11
    print('Ideal level-2 checks',len(cases),'including',imported,'QASM reimports')
    print(ok,'whole-input isometries for unknown spins and meter, all travel slots empty at return')
    print(len(cases)-ok,'single contact omissions yield half on mixed spin inputs')
    print('Local CPU only. Classical propagation and counter checks are in grid.py.')
if __name__=='__main__':main()
