"""R443. An internal schedule and pointer for a fixed comparison.
Use only ordinary matrix operations on finite registers. No measurements
or free resets are made during the two visits. The port is shared once.
"""
from itertools import product
import numpy as np
from room import local, check

def run(p, shared, soft):
    n = 2
    scripts = [(0, 0), (1, 1)] if shared else list(product(range(2), repeat=2))
    # The internal clock also controls the readout, then a hold slice.
    count = len(scripts)
    timing = 4
    v = 6  # 2 port times 3 flag
    z = 5  # private blank + two age-stamped copies of a discarded qubit
    x = np.zeros((timing, count, 2, v*z),complex)
    x[0, :, 0, 0] = x[0, :, 0, 3*z] = 1/np.sqrt(2*count)
    plus = np.zeros(v)
    plus[0], plus[3] = 1/np.sqrt(2), -1/np.sqrt(2)
    P = np.kron(np.outer(plus, plus), np.eye(z))
    I = np.eye(v*z)
    # Event strength 1 or a nonprojective softened version.
    a = .7 if soft else 1.
    b = .1 if soft else 0.
    E = a*P+b*(I-P)
    F = np.sqrt(a)*P+np.sqrt(b)*(I-P)
    G = np.sqrt(1-a)*P+np.sqrt(1-b)*(I-P)
    detect = np.block([[G,-F],[F,G]])
    gates = np.empty((timing,count,2*v*z,2*v*z),complex)
    for l, w in enumerate(scripts):
        for j,bit in enumerate(w):
            K = np.sqrt(p)*np.diag([1,(-1)**bit])
            U = local(K,np.sqrt(1-p)*np.eye(2),j+1,n)
            gates[j,l]=np.kron(np.eye(2),U)
        gates[2,l],gates[3,l]=detect,np.eye(2*v*z)
        for j in range(timing):
            check(gates[j,l].conj().T @ gates[j,l],np.eye(2*v*z))
    before = None
    for tick in range(1,5):
        # Same fixed block shift at every tick, no selected external control.
        x = np.roll(np.einsum('slij,slj->sli',gates,x.reshape(timing,count,-1)),1,axis=0).reshape(x.shape)
        check(np.linalg.norm(x),1)
        if tick==2:
            before = sum(np.vdot(v0,E@v0).real for v0 in x[2,:,0,:])
        if tick>=3:
            actual = np.linalg.norm(x[:,:,1,:])**2
            check(actual,before)
            check(actual,b+(a-b)*(0 if shared else p**2/2))
    return x.size,actual

print('p      gap       independent / repeated total dimension')
for p in [0., .25, 2**(-.5), .8, 1.]:
    d1,fresh=run(p,False,False)
    d2,same=run(p,True,False)
    print(f'{p:.5f} {fresh-same:.6f}     {d1} / {d2}')
    run(p,True,True)
    run(p,False,True)
print('All 20 pointer and hold checks passed, including nonprojective effects.')

# Check Code.md for a nonorthogonal record with overlap 3/5.
M=np.diag([.8,.2])
Y=np.kron(M,M)/2
# Eigenbasis of the ensemble is used for Y. Compare its spectrum to
# the Gram matrix in the basis of all four possible inputs.
gram=np.array([[1.,.6],[.6,1.]])
check(np.linalg.eigvalsh(Y),np.linalg.eigvalsh(np.kron(gram,gram)/8))
check(np.trace(Y)-np.max(np.linalg.eigvalsh(Y)),.18)
print('Two-visit record spectrum',np.diag(Y),'rank-one lower gap 0.18')
