"""Local ideal circuit check of the parity test. No provider calls.
The middle ancillas stay in the circuit. No postselection is used.
"""
import sys
from pathlib import Path
from importlib.metadata import version
from math import atan,sqrt,pi,cos,sin
import numpy as np
from qiskit import QuantumCircuit,transpile,qasm3
from qiskit_aer import AerSimulator

def build(sign,t,mode,start=0,kicks=0):
    # h=(sqrt(2) X+Z)/sqrt(3) is R_y(theta) Z R_y(-theta).
    q=QuantumCircuit(4)
    for j in range(2):
        if start>>j&1:q.x(j)
    for stage in range(2):
        for j,factor in [(0,1),(1,sign)]:
            q.ry(-atan(sqrt(2)),j)
            q.rz(2*t*factor,j)
            q.ry(atan(sqrt(2)),j)
        if stage==0:
            if mode=='parity':
                q.cx(0,2);q.cx(1,2)
            elif mode=='bits':
                q.cx(0,2);q.cx(1,3)
            if kicks&1:q.z(0)
            if kicks&2:q.z(1)
    return q

def exact(sign,t,mode,start,kicks):
    a=cos(t)-1j*sin(t)/sqrt(3)
    b=-1j*sin(t)*sqrt(2/3)
    u=np.array([[a,b],[b,a.conjugate()]])
    V=np.kron(u if sign==1 else u.conj(),u)
    expected=np.zeros(16)
    for p in range(4):
        def label(i):return (i.bit_count()%2 if mode=='parity' else i if mode=='bits' else 0)
        v=[V[i,start]*(-1)**((kicks&i).bit_count())*(p==label(i)) for i in range(4)]
        expected[4*p:4*p+4]=abs(V@v)**2
    return expected

def compile_q(q):
    return transpile(q,basis_gates=['u','cx'],optimization_level=2,num_processes=1,seed_transpiler=588)
def flip(row):
    return sum(row[i] for i in range(16) if ((i&3).bit_count()+(i>>2).bit_count())%2)
def main():
    print('Local',*[version(x) for x in ('qiskit','qiskit-aer','qiskit-qasm3-import')])
    cases=[];cs=[]
    for s in [1,-1]:
        for t in [pi/3,.29,.68,1.29]:
            for m in ['none','bits','parity']:
                for st in range(4):
                    for k in (range(4) if (m=='parity' and t==pi/3) else [0]):
                        q=build(s,t,m,st,k)
                        if t==pi/3 and m=='parity' and st==k==0:
                            path=Path(__file__).with_name('plus.qasm' if s==1 else 'minus.qasm')
                            if '--export' in sys.argv:
                                path.write_text(qasm3.dumps(q),encoding='utf8',newline='\n')
                            q=qasm3.loads(path.read_text(encoding='utf8'))
                        c=compile_q(q)
                        if m=='parity':assert c.count_ops().get('cx',0)==2
                        c.save_probabilities([0,1,2,3])
                        cases.append((s,t,m,st,k));cs.append(c)
    backend=AerSimulator(method='statevector',device='CPU',max_parallel_threads=1)
    res=backend.run(cs,shots=1,seed_simulator=588).result()
    assert res.success
    table={}
    for i,key in enumerate(cases):
        row=np.array(res.data(i)['probabilities'])
        assert np.max(abs(row-exact(*key)))<1.e-11
        table[key]=row
    print(len(cs),'level 2 circuits agree with direct branch products within 1e-11')
    for t in [pi/3,.29,.68,1.29]:
        for m in ['none','bits']:
            for st in range(4):
                assert np.max(abs(table[1,t,m,st,0]-table[-1,t,m,st,0]))<1.e-11
    for s in [1,-1]:
        for st in range(4):
            for k in range(4):
                row=table[s,pi/3,'parity',st,k]
                assert abs(flip(row)-int((s==1)^(st in [1,2])^(k in [1,2])))<1.e-11
        for mode in ['bits','parity']:
            row=table[s,pi/3,mode,0,0]
            print('sign',s,mode,'flip %.9f'%flip(row))
            if mode=='parity':
                for p in range(2):
                    print(' middle',p,'final 00 01 10 11 joint',*('%.2f'%x for x in row[4*p:4*p+4]))
    for t in [pi/3,.29,.68,1.29]:
        p=flip(table[1,t,'parity',0,0])
        r=flip(table[-1,t,'parity',0,0])
        print('t %.6f   P(change) plus %.8f minus %.8f'%(t,p,r))
    print('All 4 launches and all 4 deterministic intermediate phase errors at the design time checked.')
    print('Statevector probabilities only. No measurements on a device or provider connection.')

if __name__=='__main__':main()
