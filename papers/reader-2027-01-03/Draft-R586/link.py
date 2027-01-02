"""A forward-only local comparison with a matched disconnected device."""
from fractions import Fraction as F
from pathlib import Path
from importlib.metadata import version
from math import sin,pi,comb
import sys
from qiskit import QuantumCircuit,transpile,qasm3
from qiskit_aer import AerSimulator
from qiskit.quantum_info import Statevector
import numpy as np

def fixture(t,link,frame,interrupt):
    # Qubits 0-2 are the specimen, 3-5 purify its initial completely mixed state.
    # 6 stores the first readout. 7 is never inspected.
    q=QuantumCircuit(8)
    for i in range(3):
        q.h(i);q.cx(i,3+i)
    def read(i,k):
        q.h(i);q.cx(i,k);q.h(i)
    read(0,6)
    def wait(rotate):
        if rotate:q.h(1)
        q.cx(0,1);q.rz(2*t,1);q.cx(0,1)
        if link:q.cx(2,1)
        q.rz(2*t,1)
        if link:q.cx(2,1)
        if rotate:q.h(1)
    wait(False);wait(frame)
    if interrupt:read(2,7)
    wait(frame);wait(False)
    q.h(0)
    return q
def pmiss(p):
    return sum(p[i] for i in [1,2])
def tails():
    # Choose connected above or at k disagreements.
    def upper(n,k,p):return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1))
    for margin in [F(0),F(1,50)]:
        for n in range(1,101):
            ok=False
            for k in range(1,n+1):
                a=upper(n,k,margin)
                b=1-upper(n,k,F(1,2)-margin)
                if max(a,b)<F(1,100):
                    print("error",margin,"trials",n,"threshold",k,"risks",f"{float(a):.9f}",f"{float(b):.9f}")
                    ok=True
                    break
            if ok:break
        assert ok
def main():
    print("Local",*[version(n) for n in ['qiskit','qiskit-aer','qiskit-qasm3-import']])
    aer=AerSimulator(method='statevector',device='CPU',max_parallel_threads=1)
    def compile_local(q):
        return transpile(q,basis_gates=['u','cx'],optimization_level=2,seed_transpiler=586,num_processes=1)
    path=Path(__file__).with_name('link.qasm')
    if '--export' in sys.argv:
        path.write_text(qasm3.dumps(fixture(pi/4,True,True,True)),encoding='utf8',newline='\n')
    qs=[];targets=[];checks=[]
    for t in [pi/4,pi/8,.19,.42,.69]:
        for link in [False,True]:
            for frame in [False,True]:
                for interrupt in [False,True]:
                    orig=fixture(t,link,frame,interrupt)
                    want=Statevector.from_instruction(orig).probabilities([0,6])
                    src=qasm3.loads(path.read_text(encoding='utf8')) if (t==pi/4 and link and frame and interrupt) else orig
                    circ=compile_local(src)
                    circ.save_probabilities([0,6])
                    qs.append(circ);targets.append(want);checks.append((t,link,frame,interrupt))
    results=aer.run(qs,shots=1,seed_simulator=586).result()
    assert results.success
    table={}
    for j,key in enumerate(checks):
        p=np.asarray(results.data(j)['probabilities'])
        assert max(abs(p-targets[j]))<1.e-10
        table[key]=pmiss(p)
    for t in [pi/4,pi/8,.19,.42,.69]:
        for frame in [False,True]:
            base=table[t,False,frame,False]
            assert abs(base-(sin(4*t)**2)*(.5 if frame else 1.))<1.e-10
            for link in [False,True]:
                before=table[t,link,frame,False]
                after=table[t,link,frame,True]
                assert abs(before-base)<1.e-10
                assert abs(2*(after-before)-(sin(2*t)**4 if frame and link else 0))<1.e-10
                if t==pi/4:
                    print("linked",link,"rotate",frame,"P(different) no read / ignored read",f"{abs(before):.8f}",f"{abs(after):.8f}")
    print("Full compiled joint probabilities matched",len(checks),"circuits")
    print("Reimported test circuit CX count",qs[7].count_ops().get('cx',0))
    tails()
if __name__=='__main__':main()
