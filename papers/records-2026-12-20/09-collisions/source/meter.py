"""Generate and independently simulate a binary current echo.
OpenQASM 2; q0 is the meter, q1 encodes alternatives A and B.
"""
import csv, re, math
import numpy as np
from pathlib import Path

def make(deg,kind):
    a=math.radians(deg)*2
    turn="rz" if kind=="control" else "rx"
    tag="cz q[0],q[1];"
    return '\n'.join(['OPENQASM 2.0;','include "qelib1.inc";','qreg q[2];','creg c[1];',
        'h q[0];',tag,'barrier q;',f'{turn}({a:.17f}) q[1];','barrier q;',tag,'barrier q;',
        f'{turn}({-a:.17f}) q[1];','h q[0];','measure q[0] -> c[0];',''])

def simulate(file,initial):
    # State order q1 q0. Run the gate strings, without using the predicted probability.
    I=np.eye(2)
    H=np.array([[1,1],[1,-1]])/np.sqrt(2)
    phi=np.kron(initial,np.array([1,0],complex))
    lines=Path(file).read_text().strip().splitlines()
    assert lines[:4]==['OPENQASM 2.0;','include "qelib1.inc";','qreg q[2];','creg c[1];']
    assert lines[-1]=='measure q[0] -> c[0];'
    for line in lines[4:-1]:
        if line=='barrier q;': continue
        if line=='h q[0];':g=np.kron(I,H)
        elif line=='cz q[0],q[1];':g=np.diag([1,1,1,-1])
        else:
            m=re.fullmatch(r'r([xz])\(([-.0-9]+)\) q\[1\];',line)
            assert m
            x=float(m[2])/2
            P=np.array([[0,1],[1,0]]) if m[1]=='x' else np.diag([1,-1])
            g=np.kron(math.cos(x)*I-1j*math.sin(x)*P,I)
        phi=g@phi
    return float(np.linalg.norm(phi[1::2])**2)

def run():
    data=[]
    for d in [0,15,30,45,60,75,90]:
        for kind in ['mix','control']:
            file=f'{kind}-{d:02d}.qasm'
            Path(file).write_text(make(d,kind),encoding='ascii')
            ps=[simulate(file,y) for y in ([1,0],[0,1],np.array([1,1j])/np.sqrt(2))]
            predicted=0 if kind=='control' else math.sin(math.radians(d))**2
            assert max(abs(p-predicted) for p in ps)<2e-15
            data.append([file,kind,d,*ps,predicted])
    with open('meter.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['file','branch','degrees','P1_A','P1_B','P1_coherent','theory'])
        w.writerows(data)
    print('PASS  14 gate files, 42 ideal simulations, no hardware.')
if __name__=="__main__":
    if not __debug__:raise RuntimeError('Enable assertions')
    run()
