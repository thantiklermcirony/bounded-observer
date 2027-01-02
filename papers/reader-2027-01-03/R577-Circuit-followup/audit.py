"""Offline QASM3 parse and measurement-map audit. No provider or device calls."""
from pathlib import Path
import hashlib
from qiskit import qasm3
from qiskit.quantum_info import Statevector
from importlib.metadata import version
print('Qiskit',version('qiskit'),'qasm3-import',version('qiskit-qasm3-import'))
target={'vacuum':.858458,'precursor':.620893,'peak':.513621}
src=Path(__file__).parent/'qasm3_exports'
files=sorted(src.glob('*.qasm'))
assert len(files)==10
for p in files:
    print(p.name,hashlib.sha256(p.read_bytes()).hexdigest())
    qc=qasm3.loads(p.read_text(encoding='utf8'))
    M={qc.find_bit(item.clbits[0]).index:qc.find_bit(item.qubits[0]).index for item in qc.data if item.operation.name=='measure'}
    expected_map={0:6,1:0,2:7,3:1,4:8,5:2,6:9,7:3} if p.name.startswith('ibm') else {0:0,1:6,2:1,3:7,4:2,5:8,6:3,7:9}
    assert M==expected_map
    assert all({M[2*j],M[2*j+1]}=={j,j+6} for j in range(4))
    cnt=sum(len(i.qubits)==2 and i.operation.name!='barrier' for i in qc.data)
    folded=3 if 'lam3' in p.name else 1
    expect=(152 if 'peak' in p.name else 88) if p.name.startswith('ibm') else (80 if 'peak' in p.name else 48)
    assert cnt==folded*expect
    st=Statevector.from_instruction(qc.remove_final_measurements(inplace=False))
    y=0.
    for j,prob in enumerate(st.probabilities()):
        y+=prob*(-1)**sum(((j>>M[k])&1)*((j>>M[k+1])&1) for k in range(0,8,2))
    goal=next(v for tag,v in target.items() if tag in p.name)
    print('gates',cnt,'barriers',qc.count_ops().get('barrier',0),'ideal signed mean %.9f'%y)
    assert abs(y-goal)<.000001
print('All ten exports verified at logical level. No backend, compilation or noise test.')
