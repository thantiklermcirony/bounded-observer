"""Sampling test with just one locally measured qubit. Independent
Bernoulli draws at the four durations. The same empirical time table is
used to form both squared comparison tables."""
from quantum import I,X,tensor,basis,make,read,windows,costs,action_coefficients,influence
import numpy as np
import csv

def compile_constants(pauli,coords):
    eye=np.eye(8)
    R=np.linalg.pinv(coords[:,1:])@(np.eye(64)-np.ones((64,64))/64)
    # Precomputed vectorized map for the 63 nonidentity Pauli matrices
    return R,np.stack([np.kron(p,eye) for p in pauli[1:]]),np.stack([np.kron(eye,p.T) for p in pauli[1:]])

def recover_unitary(D,E,constants):
    R,M,N=constants
    C=-R@D@R.T/2
    H=-R@E@R.T/2
    Q=np.linalg.eigh((C+C.T)/2)[1][:,-3:]
    T=np.einsum('jl,jab->lab',C@Q,M)-np.einsum('jl,jab->lab',H@Q,N)
    T=T.reshape(-1,64)
    vals,vec=np.linalg.eigh(T.conj().T@T)
    a,_,b=np.linalg.svd(vec[:,0].reshape(8,8))
    return a@b

def report(W,U,ps):
    s=[]
    # Transformed observable at site 2 projected onto terms acting on site 0
    for k in [1,2,3]:
        V=W.conj().T@ps[k]@W
        coeff=np.einsum("ij,bji->b",V,ps[16:])/8
        s.append(np.linalg.norm(coeff)**2)
    return float(np.sqrt(sum(s)/3)),float(1-abs(np.vdot(U,W)/8)**2)

if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions")
    rng=np.random.default_rng(50219)
    rho,pauli=basis()
    U,_,_=make()
    F=tensor(I,(I+X)/2,I)
    # Rotation on the two end sites in a frame that commutes with F and U†FU
    Z=pauli[3]
    edge_phase=.31*pauli[60]+.47*pauli[15]
    R=np.diag(np.exp(1j*np.diag(edge_phase)))@U
    remote=R.conj().T@pauli[51]@R
    rival=(.6*np.eye(8)-.8j*remote)@U
    C=compile_constants(pauli,read(rho,pauli))
    rows=[]
    base=windows(rho,U,np.array([F]),3)
    for tag,W in [('chain',U),('shortcut',rival)]:
        data=windows(rho,W,np.array([F]),3)
        assert np.max(abs(data[:,:3]-base[:,:3]))<1e-12
        ideal=report(W,W,pauli)[0]
        exact=recover_unitary(*costs(data),C)
        i,e=report(exact,W,pauli)
        print(tag,"true direct 0->2 influence",round(ideal,8),"ideal inferred",round(i,8),"max third-tick change",round(float(np.max(abs(data-base))),8))
        assert abs(i-ideal)<1.e-9 and e<1.e-10
        for shots in (128,512,2048,8192,32768):
            trial=[]
            for j in range(40):
                measured=rng.binomial(shots,data)/shots
                fitted=recover_unitary(*costs(measured),C)
                q,err=report(fitted,W,pauli)
                trial.append(q)
                rows.append([tag,shots,j,ideal,q,err])
            lo,med,hi=np.quantile(trial,[.05,.5,.95])
            print(shots,tag,"5,50,95 pct",*[f"{x:.5f}" for x in (lo,med,hi)])
        assert abs(med-ideal)<.07
    with open("shots.csv","w",newline="") as f:
        w=csv.writer(f)
        w.writerow(["world","repetitions_per_cell","trial","reference","fit","process_infidelity"])
        w.writerows(rows)
    print("PASS  Synthetic sampling only. 64 inputs by 4 durations, no hardware noise.")
