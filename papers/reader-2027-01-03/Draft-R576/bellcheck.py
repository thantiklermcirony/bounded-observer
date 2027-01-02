import numpy as np
from qiskit import qasm3
from qiskit.quantum_info import Operator
B=np.array([[1,0,1,0],[0,1,0,1],[0,1,0,-1],[1,0,-1,0]])/np.sqrt(2)
qc=qasm3.load('pairs.qasm')
assert qc.count_ops()['cx']==2
ix=[int(f'{k:04b}'[::-1],2) for k in range(16)]
U=Operator(qc.remove_final_measurements(inplace=False)).data[np.ix_(ix,ix)]
assert np.allclose(U@np.kron(B,B),np.eye(16))
print('All 16 ordered Bell pairs decode exactly up to floating tolerance. Two CNOTs.')
