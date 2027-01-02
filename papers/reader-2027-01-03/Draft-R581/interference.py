"""Ideal closed-system check of the two-mode proposal, including a phase nuisance.
Each step is simulated in the original branch basis from rotations and a flip.
No provider, files of observed data, or physical hardware are used.
"""
from math import pi,cos,sin
from pathlib import Path
import sys
import numpy as np
from qiskit import QuantumCircuit,transpile,qasm3,__version__ as qv
from qiskit.circuit.library import RXGate,RYGate,RZGate
from qiskit.quantum_info import Statevector
from qiskit_aer import AerSimulator,__version__ as av
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1.,-1.])
I=np.eye(2,dtype=complex)
def rot(t,P):return cos(t)*I+1j*sin(t)*P
def physical(y,D,mode):
    t=mode*pi/2
    W=rot(t,X)@rot(y,Y)@rot(t,Z)
    V=rot(t,Z)@rot(y,Y)@rot(t,X)
    A,B=(W+V)/2,(V-W)/2
    return np.block([[A,B@D],[-B,-A@D]])

def matrix_probe(y,z,F,D,ref_offset=0.,phase=0.):
    P=np.vstack([I,I*0]); L=np.kron(I,X)
    r=L@physical(z+ref_offset,D,0)@physical(y,F,0)@L@P
    s=physical(z,D,1)@physical(y,F,1)@P*np.exp(1j*phase)
    return np.linalg.norm(r-s)**2/8

def circuit(y,z,angle,phase=0.,bias=0.,flip=True):
    # |0> on qubit 1 is plus. The path bit labels modes (0,0) and (pi/2,pi/2).
    c=QuantumCircuit(4); c.h(0);c.cx(0,3);c.h(2)
    if flip:c.x(2);c.cx(2,0);c.x(2)
    for step,t in enumerate((y,z)):
        # Competing rotation only on minus. First rotation deliberately different.
        c.crx(-2*(angle if step else .377),1,0)
        c.h(1);c.x(1)
        # Output physical branch 0 gets W+, branch 1 gets W-.
        for out in (0,1):
            if out==0:c.x(1)
            first,last=(RZGate,RXGate) if out==0 else (RXGate,RZGate)
            c.append(first(-pi).control(2),[2,1,0])
            if out==0:c.x(1)
        c.ry(-2*t,0)
        if bias and step:c.x(2);c.cry(-2*bias,2,0);c.x(2)
        for out in (0,1):
            if out==0:c.x(1)
            last=RXGate if out==0 else RZGate
            c.append(last(-pi).control(2),[2,1,0])
            if out==0:c.x(1)
        c.h(1)
    if flip:c.x(2);c.cx(2,0);c.x(2)
    c.p(phase,2);c.h(2)
    return c

def raw(c):
    t=Statevector.from_instruction(c)
    assert t.probabilities([1])[1]<1e-18
    return t.probabilities([2])[1]

def main():
    rng=np.random.default_rng(581)
    print('Ideal Qiskit',qv,'Aer',av)
    def rand():
        # Arbitrary U(2) with an absolute phase, including nonspecial unitaries.
        a,b,c,d=rng.uniform(-pi,pi,4)
        return rot(a,X)@rot(b,Y)@rot(c,Z)*np.exp(1j*d)
    for _ in range(1024):
        y,z=rng.uniform(-pi,pi,2);F,D=rand(),rand()
        p=matrix_probe(y,z,F,D)
        assert abs(p-(.5-np.trace(D).real/4))<1e-12
    print('1024 U(2) matrix comparisons passed with unrelated first and second phases')
    for _ in range(24):
        y,z,a=rng.uniform(-pi,pi,3)
        assert abs(raw(circuit(y,z,a))-sin(a/2)**2)<1e-11
    print('24 independent rotation-circuit probabilities passed')
    for label,c,expect in [
        ('reference',circuit(.4,1.1,0),0.),('central reversal',circuit(.4,1.1,pi),1.),
        ('old target missed',circuit(.1,3*pi/8,6*pi),0.),
        ('shifted target caught',circuit(.1,7*pi/16,7*pi),1.),
        ('path phase',circuit(.2,1.,0,phase=.3),sin(.15)**2),
        ('differential angle',circuit(.2,1.,0,bias=.23),sin(.115)**2),
        ('no X controls',circuit(.2,.7,0,flip=False),sin(.9)**2),
        ('fault masked by phase',circuit(.4,1.1,pi,phase=pi),0.)]:
        p=raw(c)
        assert abs(p-expect)<1e-12
        print('%25s %.9f'%(label,p))
    # Export deterministic controls and a halfway case. Read back the actual text.
    jobs=[]
    for name,angle in [('aligned',0.),('half',pi/2),('opposite',pi)]:
        c=circuit(.4,1.1,angle)
        c.add_register(__import__('qiskit').ClassicalRegister(1,'outcome'))
        c.measure(2,0)
        t=transpile(c,basis_gates=['u','cx'],optimization_level=0,seed_transpiler=581)
        path=Path(__file__).with_name(name+'.qasm')
        if '--export' in sys.argv:path.write_text(qasm3.dumps(t),encoding='utf8',newline='\n')
        jobs.append(qasm3.loads(path.read_text(encoding='utf8')))
    sim=AerSimulator(method='statevector',max_parallel_threads=1)
    result=sim.run(jobs,shots=4096,seed_simulator=581).result()
    hits=[result.get_counts(i).get('1',0) for i in range(3)]
    print('QASM 3 path clicks out of 4096 per case',hits)
    assert hits[0]==0 and hits[2]==4096 and abs(hits[1]-2048)<160
if __name__=='__main__':main()
