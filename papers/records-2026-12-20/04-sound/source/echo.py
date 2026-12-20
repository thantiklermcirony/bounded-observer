"""Finite ring one-tick / coherent return / tagged return controls.
Generates 12 QASM 2 programs and checks the parsed programs with Qiskit.
No remote service, credentials, device or pulse calibration is used.
"""
import math,csv
import numpy as np
from pathlib import Path
import qiskit
from qiskit import qasm2
from qiskit.quantum_info import Statevector
from walks import cases,circuit


def X(j): return [('x',(j,),None)]
def cx(j,t): return [('cx',(j,t),None)]
def cc(a,b,t): return [('ccx',(a,b,t),None)]
def inv(gates):
    return [(name,bits,-v if v is not None else None) for name,bits,v in reversed(gates)]


def zero_rotate(control,target,t):
    # The amplitude of the basis state with target 0 becomes cos(t).
    ry=lambda a:[('ry',(target,),a)]
    return X(control)+ry(t)+cx(control,target)+ry(-t)+cx(control,target)+X(control)


def plus():
    # Shift position (q3 q2) by +1 mod 4 on channel (q1 q0)=00.
    # Scratch q4 starts and ends at zero.
    test=X(0)+X(1)+cc(0,1,4)
    return test+cc(4,2,3)+cx(4,2)+inv(test)


def step(name,a,b):
    if name=='pair':
        theta=math.atan2(a[1],a[0])
        A=zero_rotate(1,0,theta)
        B=zero_rotate(1,0,-theta)
        D=[]
    else:
        A=zero_rotate(0,1,math.atan2(a[2],a[0]))
        B=zero_rotate(0,1,math.atan2(b[2],b[1]))+X(1)+cx(1,0)+X(1)
        D=X(0)+[('cz',(0,1),None)]+X(0)
    return inv(B)+inv(plus())+B+inv(A)+plus()+A+D


def program(name,a,b,j,variant):
    start=(X(0) if j else [])+step(name,a,b)
    seq=start
    if variant!='one':
        seq=seq+([('barrier',tuple(range(6)),None)])
        if variant=='tag': seq=seq+cx(1,5)
        seq=seq+[('barrier',tuple(range(6)),None)]+inv(start)
    lines=['OPENQASM 2.0;', 'include "qelib1.inc";','qreg q[6];','creg c[6];']
    for op,bits,angle in seq:
        label=op if angle is None else f"{op}({angle:.17f})"
        lines.append(label+' '+','.join(f'q[{i}]' for i in bits)+';')
    lines.append('measure q -> c;')
    return '\n'.join(lines)+'\n'


def run():
    print("Qiskit",qiskit.__version__,"NumPy",np.__version__)
    out=[]
    for name,a,b,D,slopes in cases():
        for j in (0,1):
            x=np.zeros((len(a),4))
            x[j,0]=1.
            y=circuit(x,a,b,D)
            p=float(np.sum(abs(y[2:])**2))
            ref=np.zeros(64,dtype=complex)
            for chan in range(len(a)):
                for pos in range(4): ref[chan+4*pos]=y[chan,pos]
            for variant in ('one','echo','tag'):
                path=Path(f'{name}_{j}_{variant}.qasm')
                path.write_text(program(name,a,b,j,variant),encoding='ascii',newline='\n')
                qc=qasm2.load(str(path),strict=True)
                sim=Statevector.from_instruction(qc.remove_final_measurements(inplace=False))
                prob=sim.probabilities()
                assert abs(prob.sum()-1)<2.e-12 and prob[np.arange(64)&16!=0].sum()<1.e-13
                target=(1-p)**2+p**2 if variant=='tag' else 1.
                # Return tests ignore the tag (q5), but include all five other bits.
                back=float(prob[0]+prob[32])
                if variant=='one':
                    np.testing.assert_allclose(sim.data,ref,rtol=0,atol=1.e-13)
                    assert abs(prob[np.arange(64)&2!=0].sum()-p)<1.e-13
                else:
                    assert abs(back-target)<2.e-13
                    if variant=='tag': assert abs(sum(prob[32:])-p)<1.e-13
                for i,z in enumerate(prob):
                    out.append(dict(file=path.name,bits=f'{i:06b}',probability=f"{z:.15g}"))
            print(f"{name} input {j} missing={p:.10f} echo=1 tagged return={back:.10f}")
    with open("echo.csv","w",newline='') as f:
        w=csv.DictWriter(f,list(out[0]))
        w.writeheader()
        w.writerows(out)
    print("PASS  All twelve local statevector checks against the direct walk or analytic return.")
    return out


if __name__=="__main__":
    if not __debug__: raise RuntimeError("Enable assertions")
    run()
