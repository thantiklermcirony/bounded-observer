"""Three quanta per sign. Check the full coherent reader and its two controls.
Local CPU Aer on four logical qubits, no physical hardware is addressed.
"""
import sys
from pathlib import Path
from math import pi,sqrt
from importlib.metadata import version
import numpy as np
from qiskit import QuantumCircuit,qasm3,transpile
from qiskit_aer import AerSimulator

def decode():
    q=QuantumCircuit(3)
    # i on 0, j on little-endian 1 and 2. j += i (mod 4).
    q.ccx(0,1,2)
    q.cx(0,1)
    # Apply S-dagger then H only on h=1,2.
    q.cx(2,1)
    q.cp(-pi/2,1,0)
    q.ch(1,0)
    q.cx(2,1)
    # j -= i. All eight input columns preserve i+j.
    q.cx(0,1)
    q.ccx(0,1,2)
    return q

def reader(guard=True):
    d=decode()
    q=QuantumCircuit(4)
    q.compose(d,[0,1,2],inplace=True)
    if guard:
        # For decoded i=1, only j=0,1 correspond to physical interior sectors.
        q.x(2)
        q.ccx(0,2,3)
        q.x(2)
    else:
        q.cx(0,3)  # earlier failed copy for h=3

    q.compose(d.inverse(),[0,1,2],inplace=True)
    return q

def state(s,t=0):
    x=np.zeros(8,complex)
    for h in (1,2):
        x[2*h]=(-1j)**(h-1)*np.exp(1j*h*t)/2
        x[2*h-1]=1j*s*x[2*h]
    return x

def main():
    print('Local CPU',*[version(n) for n in ['qiskit','qiskit-aer','qiskit-qasm3-import']])
    f=Path(__file__).with_name('read-sign.qasm')
    q=reader()
    if '--export' in sys.argv:f.write_text(qasm3.dumps(q),encoding='utf-8',newline='\n')
    assert qasm3.dumps(q)==f.read_text(encoding='utf-8')
    circuits=[decode(),q,qasm3.loads(f.read_text(encoding='utf-8')),reader(False)]
    comp=transpile(circuits,optimization_level=2,basis_gates=['u','cx'],seed_transpiler=591,num_processes=1)
    for c in comp:c.save_unitary()
    sim=AerSimulator(method='unitary',device='CPU',max_parallel_threads=1)
    r=sim.run(comp,shots=1,seed_simulator=591).result()
    assert r.success
    d,u,w,old=[np.asarray(r.data(i)['unitary']) for i in range(4)]
    assert np.linalg.norm(u-w*(np.vdot(w,u)/16))<1e-11
    number=np.array([i//2+i%2 for i in range(8)])
    for v,weights in [(d,number),(u,np.tile(number,2)),(w,np.tile(number,2))]:
        assert np.linalg.norm((weights[None,:]-weights[:,None])*v)<1.e-11
        assert np.linalg.norm(v.conj().T@v-np.eye(len(v)))<1.e-11
    print('All columns preserve total sector and norm, QASM reimport agrees up to global phase')
    # Each transfer raises the occupation of the first of its two modes.
    J=np.zeros((8,8))
    K=np.zeros((8,8))
    for j in range(3):
        J[2*j+1,2*j]=1
        if j<2:
            for i in (0,1):K[2*j+i+2,2*j+i]=sqrt((j+1)*(2-j))
    A=J.T@K
    obs=(A-A.T)/(1j*sqrt(2))
    keep=np.diag([int(h in (1,2)) for h in number])
    Z=np.diag([(-1)**i for i in range(8)])
    assert np.linalg.norm(keep@(d.conj().T@Z@d)@keep-obs)<1.e-11
    target=np.eye(16)+np.kron(np.fliplr(np.eye(2))-np.eye(2),(obs@obs-obs)/2)
    for version_u in [u,w]:
        assert np.linalg.norm(version_u-version_u[0,0]*target)<1.e-11
    print('Both readers agree with the predicted interaction on all 16 columns, including edge and padding')
    failed=list(np.flatnonzero(np.linalg.norm(old-old[0,0]*target,axis=0)>1.e-9))
    assert failed==[5,7,13,15] and abs(old[13,5])>1-1.e-12
    print('Unguarded regression retained. Wrong meter at h=3 and on i=1 padded slots, either meter input')
    calls=0
    for s in (1,-1):
        x=state(s)
        assert abs(np.vdot(x,J@x)-s/4)<1e-12
        assert abs(np.vdot(x,K@x)-1j/sqrt(2))<1e-12
        for i in range(97):
            x=state(s,2*pi*i/97)
            assert np.linalg.norm(obs@x-s*x)<1.e-11
            for k in (0,1):
                start=np.kron(np.eye(2)[k],x)
                end=np.kron(np.eye(2)[k^int(s<0)],x)
                for V in [u,w]:
                    z=V@start
                    assert np.linalg.norm(z-end*np.vdot(end,z))<1.e-11
                    assert np.linalg.norm(z-end*V[0,0])<1.e-11
                    calls+=1
    print(calls,'coherent sign checks, two inputs, 97 common shifts, two meter values and two reader versions')
    # Completely unknown common origin. Compare with two independently unknown origins.
    def twirl(x,common):
        rho=np.outer(x,x.conj())
        return rho*((number[None,:]==number[:,None]) if common else np.eye(8))
    for flag in (True,False):
        plus,minus=[twirl(state(s),flag) for s in [1,-1]]
        distance=np.sum(abs(np.linalg.eigvalsh(plus-minus)))/2
        assert abs(distance-float(flag))<1e-12
        assert abs(np.trace(J@plus))+abs(np.trace(K@plus))<1e-12
        print('Common origin' if flag else 'Independent origins','one-body signals vanish, best sign success %.3f'%((1+distance)/2))
    # Optimal finite reference profile within equal occupation, pure, perfect-read codes.
    for N in range(1,65):
        x=np.sqrt(2/(N+1))*np.sin(pi*np.arange(1,N+1)/(N+1))
        H=(np.eye(N,k=1)+np.eye(N,k=-1))/2
        assert abs(x@H@x-np.cos(pi/(N+1)))<1.e-12
        assert abs(np.linalg.eigvalsh(H)[-1]-x@H@x)<1.e-12
    print('Reference visibility optimum through N=64. N=1 gives zero and N=2 gives one half.')
if __name__=='__main__':main()
