"""Compile the archived small circuits and count gates. No backend execution."""
from pathlib import Path
import qiskit,qiskit_aer
from qiskit import qasm3,transpile
from qiskit_aer import AerSimulator
print("Qiskit",qiskit.__version__,"Aer",qiskit_aer.__version__)
src=Path(__file__).resolve().parent.parent/'R577-Circuit-followup'/'qasm3_exports'
files=sorted(src.glob('*.qasm'))
assert len(files)==10
def gates(qc):
    return sum(i.operation.name!='barrier' and len(i.qubits)==2 for i in qc.data)
for p in files:
    qc=qasm3.loads(p.read_text(encoding="utf8"))
    out=transpile(qc,AerSimulator(),optimization_level=2,seed_transpiler=578,num_processes=1)
    print(p.stem,gates(qc),gates(out),"same" if gates(qc)==gates(out) else "changed")
