"""Read actual OpenQASM 3 instructions, simulate every branch and compare effects."""
from pathlib import Path
import sys
import numpy as np
from qiskit import QuantumCircuit, qasm3
from qiskit.quantum_info import Operator

def kron(*xs):
    out = 1
    for x in xs:
        out = np.kron(out,x)
    return out

def target():
    # D_z in qubit order q[3] to q[0]. Both pairs have equal flags internally.
    xyz = [np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
    D = -6*sum(kron(x,x,x,x) for x in xyz)
    D += 2*sum(-kron(x,x,y,y)+kron(x,y,x,y)+kron(x,y,y,x) for x in xyz for y in xyz)
    w,V = np.linalg.eigh(D)
    assert min(abs(w))>7 and abs(sum(abs(w))-160)<1e-10
    return D,(V*np.sign(w))@V.conj().T

def simulate(text,correct):
    qc = qasm3.loads(text)
    effects = {}
    for d in range(4):
        for e in range(4):
            # Linear map for this complete classical record. Keep every input column.
            M = np.eye(16,dtype=complex)
            for item in qc.data:
                op = item.operation
                qs = [qc.find_bit(q).index for q in item.qubits]
                tmp = QuantumCircuit(4)
                if op.name=="measure":
                    (reg,idx), = qc.find_bit(item.clbits[0]).registers
                    val = {"b_mid":d,"m_out":e}[reg.name] >> idx & 1
                    M[((np.arange(16)>>qs[0])&1)!=val,:] = 0
                    continue
                if op.name=="if_else":
                    reg,val = op.condition
                    assert reg.name=="b_mid" and len(op.blocks)==1
                    if val!=d:
                        continue
                    for gate in op.blocks[0].data:
                        tmp.append(gate.operation,[qs[op.blocks[0].find_bit(q).index] for q in gate.qubits])
                else:
                    tmp.append(op,qs)
                M = Operator(tmp).data@M
            effects[d,e] = M.conj().T@M
    assert np.linalg.norm(sum(effects.values())-np.eye(16))<1e-12
    # Each Bell label in paper order, first index is the high bit.
    B = np.array([[1,0,1,0],[0,1,0,-1],[0,1,0,1],[1,0,-1,0]]) / np.sqrt(2)
    labels = kron(B,B)
    ok=0
    answers=[]
    for left in range(4):
        for right in range(4):
            pair = labels[:,4*right+left]
            p = np.array([np.vdot(pair,sum(effects[d,e] for e in range(4))@pair).real for d in range(4)])
            if abs(p[left^right]-1)<1e-12:
                ok+=1
            answers.append(int(p.argmax()))
    D,E = target()
    actual = sum((1 if (d==0)==(d==e) else -1)*M for (d,e),M in effects.items())
    err = np.linalg.norm(actual-E,ord=2)
    L = np.trace(actual@D).real
    score = .5+.4**4*(2*288+6*L)/(4*16*96)
    print("Parsed XOR for 16 ordered label pairs:",*answers)
    print("Correct XOR labels",ok,"of 16")
    print("Sign operator error", "<1e-12" if err<1e-12 else f"{err:.8f}")
    print("Balanced signed trace %.6f, full ideal score %.6f%%"%(L,100*score))
    if correct:
        assert ok==16 and err<1e-12 and abs(L-160)<1e-11
        for parity in (1,-1):
            assert np.linalg.norm((np.eye(16)+parity*actual)/2-(np.eye(16)+parity*E)/2)<1e-12
    else:
        assert ok==8 and abs(L-112)<1e-9

fixed=Path(__file__).with_name("balanced.qasm").read_text(encoding="utf8")
legacy=fixed
for reg in ("b_mid","m_out"):
    legacy=legacy.replace(reg+"[1] =",reg+"[t] =").replace(reg+"[0] =",reg+"[1] =").replace(reg+"[t] =",reg+"[0] =")
legacy=legacy.replace("5.176036589385496","5.1760365894").replace("0.7297276562269663","0.7297276562")
if len(sys.argv)>1:
    legacy=Path(sys.argv[1]).read_text(encoding="utf8")
print("Original measurement assignments")
simulate(legacy,False)
print("Corrected balanced.qasm")
simulate(fixed,True)
