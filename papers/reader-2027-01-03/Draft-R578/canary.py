"""Native Aer canary for a two-wire readout model on individual measurement instructions."""
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, ReadoutError
import qiskit,qiskit_aer
import numpy as np
print("Qiskit",qiskit.__version__,"Aer",qiskit_aer.__version__)
def canary(reverse=False):
    maps=[(k,6+k) for k in range(4)]
    if reverse:maps=[(b,a) for a,b in maps]
    qs=[j for pair in maps for j in pair]
    cases=[]
    for r in range(4):
        qc=QuantumCircuit(12,8)
        for i,q in enumerate(qs):
            if (r>>(i%2))&1:qc.x(q)
        for i,q in enumerate(qs):qc.measure(q,i)
        cases.append(qc)
    for kind in ["single","pair"]:
        noise=NoiseModel()
        size=2 if kind=='single' else 4
        flip=ReadoutError(np.eye(size)[::-1].copy())
        for target in ([[q] for q in qs] if kind=='single' else [[k,k+6] for k in range(4)]):
            noise.add_readout_error(flip,target)
        sim=AerSimulator(noise_model=noise,max_parallel_threads=1)
        counts=sim.run(cases,shots=128,seed_simulator=578).result().get_counts()
        assert all(len(row)==1 for row in counts)
        out=[int(next(iter(row)),2) for row in counts]
        expected=[255-85*r for r in range(4)]
        untouched=[85*r for r in range(4)]
        print("reversed" if reverse else "forward",kind,out,"expected",expected,
              "applied" if out==expected else "unchanged" if out==untouched else "unexpected")
        if kind=='single':assert out==expected
        else:assert out==untouched or out==expected
canary()
canary(True)
