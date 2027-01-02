from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator
from frames import pauli_twirl_2q_circuit
import numpy as np
class Pick:
    def __init__(self,j):self.j=j
    def integers(self,n):
        assert n==16
        return self.j
count=0
for first,second in [(0,1),(1,0)]:
    for gate in ['cx','cz','rzz']:
        c=QuantumCircuit(2)
        c.global_phase=.277
        if gate=='rzz':c.rzz(.7,first,second)
        else:getattr(c,gate)(first,second)
        for j in range(16):
            val=pauli_twirl_2q_circuit(c,Pick(j))
            assert np.allclose(Operator(c).data,Operator(val).data,atol=1e-12,rtol=0)
            count+=1
print('All',count,'Qiskit operator comparisons passed including global phase and both wire orders.')
