"""Optional independent check using Qiskit. No provider or device connection."""
import numpy as np
import qiskit
from qiskit.quantum_info import Statevector
from qiskit import QuantumCircuit
from pathlib import Path
import check

if not __debug__:
    raise RuntimeError("Enable assertions")
print("Qiskit",qiskit.__version__)
p=Path(__file__).resolve().parent
out=1.
for base,sign in [('plus',1),('minus',-1)]:
    val=0j
    for suffix,c in [('x',1),('y',1j)]:
        file=p/f'{base}_{suffix}.qasm'
        circ=QuantumCircuit.from_qasm_file(str(file))
        assert circ.num_qubits==2
        pure=circ.remove_final_measurements(inplace=False)
        s=Statevector.from_instruction(pure)
        prob=float(s.probabilities(qargs=[0])[0])
        print(file.name,"zero probability %.12f"%prob)
        val+=c*(2*prob-1)
    assert abs(val-check.amplitude(sign,8)[0])<3e-12
    out*=val
print("Product angle %.12f, magnitude %.12f"%(np.angle(out),abs(out)))
assert abs(np.angle(out)-.492234131845)<2e-12
print("Four parsed QASM circuits match the direct Hamiltonian calculation.")
