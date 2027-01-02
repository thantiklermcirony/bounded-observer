"""Optional independent circuit replay with the Qiskit statevector simulator."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from monitor import ARMS, rotation, analytic
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
import qiskit
import numpy as np

def run():
    print('Qiskit',qiskit.__version__,'ideal statevectors, no device submission')
    for name,z in ARMS.items():
        prog=Path(__file__).resolve().parent/(name+'.qasm')
        qc=QuantumCircuit.from_qasm_file(str(prog))
        assert qc.num_clbits==5
        reads=[(qc.find_bit(op.qubits[0]).index,qc.find_bit(op.clbits[0]).index)
               for op in qc.data if op.operation.name=='measure']
        assert reads==[(2+i,i) for i in range(5)]
        sv=Statevector.from_instruction(qc.remove_final_measurements(inplace=False))
        probs=sv.probabilities_dict(qargs=list(range(2,7)))
        words=rotation(float(z))
        assert len(words)==32
        assert max(abs(p-probs.get(''.join(map(str,word[::-1])),0))
                   for word,p in words.items())<1.e-12
        bins=np.zeros(6)
        for key,value in probs.items():
            bins[key[::-1].index('1') if '1' in key else 5]+=value
        assert max(abs(bins-np.asarray(analytic(z)[1],float)))<1.e-12
        print(name,qc.num_qubits,'qubits, 32 words and 6 first-click bins within 1e-12')
if __name__=='__main__':run()
