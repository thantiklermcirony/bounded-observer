"""Two active qubits. Emit OpenQASM 2 and independently evaluate the text.
This is a synthetic overlap experiment, not a device result."""
from math import sin,cos,pi,ceil,log
from pathlib import Path
import re,csv
import numpy as np

def gate(theta,ctrl,tgt):
    # Controlled R_y(2 theta)
    return [f"ry({theta:.17f}) q[{tgt}];",f"cx q[{ctrl}],q[{tgt}];",
            f"ry({-theta:.17f}) q[{tgt}];",f"cx q[{ctrl}],q[{tgt}];"]

def lower(t):
    return ["x q[1];"]+gate(t,1,0)+["x q[1];"]


def circuit(z,w,theta,phi):
    head=['OPENQASM 2.0;','include "qelib1.inc";','qreg q[2];','creg c[2];']
    ops=lower(z)+gate(theta,0,1)+["barrier q;"]+gate(-phi,0,1)+lower(-w)
    return "\n".join(head+ops+["measure q -> c;"])+"\n"

def simulate(path):
    state=np.zeros(4)
    state[0]=1.
    terms=path.read_text().splitlines()
    assert terms[:4]==['OPENQASM 2.0;','include "qelib1.inc";','qreg q[2];','creg c[2];']
    assert terms[-1]=='measure q -> c;'
    for line in terms[4:-1]:
        if line=="barrier q;":continue
        m=re.fullmatch(r"cx q\[(\d)\],q\[(\d)\];",line)
        if m:
            a,b=map(int,m.groups())
            state=state[[i^(1<<b) if i&(1<<a) else i for i in range(4)]]
            continue
        if line=="x q[1];":
            state=state[[2,3,0,1]]
            continue
        m=re.fullmatch(r"ry\(([^)]+)\) q\[(\d)\];",line)
        assert m,line
        angle=float(m[1])/2
        Y=np.array([[cos(angle),-sin(angle)],[sin(angle),cos(angle)]])
        op=np.kron(Y,np.eye(2)) if m[2]=="1" else np.kron(np.eye(2),Y)
        state=op@state
    assert abs(state@state-1)<1.e-13
    return state**2

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    results=[]
    for t in (.4,.6,.8):
        z=t*t/4
        for tag,phi,w in [("centre",pi/3,0.),("same",pi/3,z),("cross",-pi/3,z),("reverse",pi/3,z)]:
            theta=-pi/3 if tag=="reverse" else pi/3
            path=Path(f"{tag}-{round(t*10):02d}.qasm")
            path.write_text(circuit(z,w,theta,phi),encoding="ascii")
            p=simulate(path)
            ret=(cos(z)*cos(w)+sin(z)*sin(w)*cos(theta-phi))**2
            assert abs(ret-p[0])<1.e-13
            n=ceil(log(.05)/log(ret)) if ret<1-1.e-12 else ""
            if n:
                assert ret**n<=.05<ret**(n-1)
            results.append(dict(step=t,comparison=tag,circuit=path.name,p00=p[0],
                         p01=p[1],p10=p[2],p11=p[3],nonreturn=sum(p[1:]),trials95=n))
        print(t, "cross mismatch",results[-2]['nonreturn'],"ideal trials for >=95% chance of any mismatch",results[-2]['trials95'])
    with open("circuits.csv","w",newline="") as f:
        w=csv.DictWriter(f,list(results[0]))
        w.writeheader()
        w.writerows(results)
    print("PASS  12 parsed two-qubit circuits. No noise, no hardware.")
