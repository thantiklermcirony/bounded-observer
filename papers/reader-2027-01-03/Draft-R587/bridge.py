"""Ideal local Aer check. Bell pairs purify I/4, three fresh ancillas retain readings.
Aer acts on precisely the compiled circuit tested against independent 4x4 matrices.
"""
from importlib.metadata import version
from math import pi,sqrt
from pathlib import Path
import sys
import numpy as np
from qiskit import QuantumCircuit,transpile,qasm3
from qiskit_aer import AerSimulator

X=np.array([[0,1],[1,0]])
Z=np.diag([1,-1])
I=np.eye(2)
x,y,z,w=np.kron(I,X),np.kron(X,I),np.kron(I,Z),np.kron(Z,I)
D=np.diag([1,1,1,-1])
models={'independent':(x+y)/2, 'rephased':(x@w+z@y)/2,
        'order':(x@w+y)/sqrt(2), 'cost':sqrt(3)*(x+y)/2+z@w}
targets=[[-1,0,-1,0,-1],[-1,0,-1,0,0],[1,0,0,0,0],[-1,0,0,0,0]]

def experiment(H,t,mid):
    e,v=np.linalg.eigh(H)
    U=(v*np.exp(-1j*t*e))@v.T
    q=QuantumCircuit(7)
    for i in range(2):
        q.h(i);q.cx(i,i+2)
    q.cx(0,4)
    q.unitary(U,[0,1])
    A=U@z@U.conj().T
    if mid==4:
        q.h(1);q.cx(1,6);q.h(1)
        A=(A+y@A@y)/2
    else:
        for i,P in enumerate([z,w]):
            if (mid>>i)&1:
                q.cx(i,5+i)
                A=(A+P@A@P)/2
    q.unitary(U,[0,1])
    mean=np.trace(z@U@A@U.conj().T).real/4
    return q,mean

def compile_local(q):
    return transpile(q,basis_gates=['u','cx'],optimization_level=2,seed_transpiler=587,num_processes=1)

def main():
    print('Local Python packages',*[version(k) for k in ('qiskit','qiskit-aer','qiskit-qasm3-import')])
    cs=[];cases=[]
    path=Path(__file__).with_name('bridge.qasm')
    for i,H in enumerate(models.values()):
        for t in [pi/2,.2,.45,.9]:
            for mid in range(5):
                q,want=experiment(H,t,mid)
                if i==3 and t==pi/2 and mid==2:
                    if '--export' in sys.argv:
                        path.write_text(qasm3.dumps(compile_local(q)),encoding='utf8',newline='\n')
                    q=qasm3.loads(path.read_text(encoding='utf8'))
                comp=compile_local(q)
                comp.save_probabilities([0,4])
                cs.append(comp)
                cases.append((i,t,mid,want))
    backend=AerSimulator(method='statevector',device='CPU',max_parallel_threads=1)
    result=backend.run(cs,shots=1,seed_simulator=587).result()
    assert result.success
    means={}
    for j,(i,t,k,target) in enumerate(cases):
        p=np.array(result.data(j)['probabilities'])
        mean=float(p[0]-p[1]-p[2]+p[3])
        assert abs(mean-target)<1.e-10
        means[i,t,k]=mean
    print(len(cs),'level 2 circuits confirmed within 1e-10, one via OpenQASM 3')
    print('t=pi/2   none   Z0   Z1   Z0Z1   X1   | shared E, extra X1 contrast')
    for i,label in enumerate(models):
        row=np.array([means[i,pi/2,k] for k in range(5)])
        assert max(abs(row-np.array(targets[i])))<1.e-10
        v=row.round().astype(int)
        print(label,*v,'|',v[0]-v[1]-v[2]+v[3],v[0]-v[4])
    for t in [pi/2,.2,.45,.9]:
        assert max(abs(means[0,t,k]-means[1,t,k]) for k in range(4))<1.e-10
    assert np.allclose(D@models['independent']@D,models['rephased'])
    print('No stochastic draws, hardware, noise calibration or provider connection.')

if __name__=='__main__':main()
