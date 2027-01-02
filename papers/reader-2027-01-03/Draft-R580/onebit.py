"""Raw, ideal gate check. No hardware. Schedule is visible in this simulator."""
from qiskit import qasm3, __version__ as q_version
from qiskit_aer import AerSimulator,__version__ as aer_version
def source(x,delay,same,flip):
    lines=['OPENQASM 3.0;', 'include "stdgates.inc";','qubit[1] q;','bit[1] c;']
    if x:lines.append('x q[0];')
    for i in range(delay):
        if not same:lines.append('z q[0];')
        lines.append('h q[0];')
    lines.append('barrier q;')
    if flip:lines.append('x q[0];')
    lines.append('barrier q;')
    for i in range(delay):lines.append('h q[0];')
    lines.append('c[0] = measure q[0];')
    return '\n'.join(lines)+'\n'

sim=AerSimulator(method='statevector',max_parallel_threads=1)
print("Ideal local simulation only", q_version,aer_version)
cases=[(x,j,s,f) for s,f in [(True,False),(False,False),(False,True)]
       for j in range(3) for x in range(2)]
circuits=[qasm3.loads(source(*t)) for t in cases]
runs=sim.run(circuits,shots=256,seed_simulator=58001).result()
for i,(x,j,same,flip) in enumerate(cases):
    expected=x^int(flip and j!=1)^int(j==2 and not same)
    assert runs.get_counts(i)=={str(expected):256}
for i in [0,6,12]:
    vals=[sum(runs.get_counts(k).get(str(cases[k][0]),0) for k in [i+j,i+j+1])/512
          for j in (0,2,4)]
    print("same tick",cases[i][2],"converter flips",cases[i][3],"label hit by delay",vals)
print("18 QASM 3 input circuits, 4608 individual simulated outcomes checked")
