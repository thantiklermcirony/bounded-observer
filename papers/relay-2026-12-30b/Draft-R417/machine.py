"""R417. Two input energies, one fixed gated shift, no phase in the controller."""
from math import comb
import numpy as np
from scipy import sparse as sp

# The logical energy bit is the physical qubit in |s,1+a-s> in each shell.
# Array order within a clock position is lag, s, x, y, used.
I = np.eye(16)
H = np.kron(np.array([[1.,1.],[1.,-1.]])/np.sqrt(2),np.eye(8))
def flip(b,c=0):
    return I[:,[k^b if (not c or k&c) else k for k in range(16)]]

first = H @ flip(4,8) @ H
last = flip(8,2) @ flip(2,8) @ H

def build(d,p,a):
    lag = np.flatnonzero(p)
    v = np.eye(len(lag))[0] - np.sqrt(p[lag])
    prep = np.eye(len(lag))
    if v@v > 0:
        prep -= 2*np.outer(v,v)/(v@v)
    b = 16*len(lag)
    blocks = []
    for k in range(d+1):
        g = sp.eye(b,format='csr')
        if k == 0:
            erase_sign = np.diag([(-1 if a and i&4 else 1) for i in range(16)])
            g = sp.kron(prep,erase_sign@first,format='csr')
        g = sp.block_diag([last if j==k else I for j in lag],format='csr')@g
        if k == d:
            g = sp.kron(np.eye(len(lag)),flip(1)@(flip(8) if a else I))@g
        blocks.append(g)
    shift = sp.csr_matrix(np.roll(np.eye(d+1),1,axis=0))
    U = sp.kron(shift,sp.eye(b),format='csr')@sp.block_diag(blocks,format='csr')
    assert abs(U.T@U-sp.eye(U.shape[0])).max()<1e-13
    excited = np.arange(U.shape[0]) & 8 != 0
    def run(z,common=False):
        assert len(z)==d
        state = np.zeros(U.shape[0],complex)
        state[a*8]=1
        for k,w in enumerate([1]+list(z)):
            # Common evolution under H_S+H_B gives one scalar in this shell.
            state = U @ (state*(w**(1+a) if common else np.where(excited,w,1.)))
            assert np.linalg.norm(state[1::2])<1e-12 if k<d else np.linalg.norm(state[::2])<1e-12
        assert np.linalg.norm(state[b:])<1e-13
        tape = state[:b].reshape(-1,2,2,2,2)
        assert np.linalg.norm(tape[:,1-a])<1e-13
        return tape[:,a,:,:,1].copy()
    return run

def test(d,parity):
    p = np.array([comb(d,j)/2**(d-1) if j%2==parity else 0 for j in range(d+1)])
    assert p.sum()==1
    lag = np.flatnonzero(p)
    masks = np.ones((d+1,d))
    masks[1:]-=2*np.eye(d)
    rng = np.random.default_rng(100+d)
    Z = np.vstack([masks,np.exp(1j*rng.uniform(-np.pi,np.pi,(11,d)))])
    char = np.cumprod(np.c_[np.ones(len(Z)),Z],axis=1)[:,lag]
    sig = np.array([[1,-1],[-1,1]])
    target = (np.sqrt(p[lag])[None,:,None,None]/np.sqrt(8))*(1+sig*char[:,:,None,None])
    kernel = (1+(char.conj()*p[lag])@char.T)/2
    outputs=[]
    for a in (0,1):
        run = build(d,p,a)
        tape = np.array([run(z) for z in Z])
        assert abs(tape-target).max()<2e-13
        assert np.linalg.norm(run(Z[-1],True) - tape[0]*np.prod(Z[-1])**(1+a))<2e-13
        flat = tape.reshape(len(Z),-1)
        assert abs(flat.conj()@flat.T-kernel).max()<2e-13
        outputs.append(tape)
    assert abs(outputs[0]-outputs[1]).max()<2e-13
    q = len(lag) - int(p[0]>0)
    def rank(x):
        return np.linalg.matrix_rank(x.reshape(len(Z),-1),tol=1e-10)
    ranks = [rank(tape),rank(tape[:,:,sig==1]),rank(tape[:,:,sig==-1])]
    assert ranks==[q+1,len(lag),q]
    assert sum(rank(tape[:,:,x,y]) for x in (0,1) for y in (0,1))==2*sum(ranks[1:])
    flipprob = (abs(tape[d,:,0,1])**2+abs(tape[d,:,1,0])**2).sum()
    assert abs(flipprob-p[-1])<1e-13
    print('%2d   %d     %2d     %2d    %2d     %2d       %.10f' %
          (d,parity,len(lag),*ranks,flipprob))

if __name__=='__main__':
    print(' d parity lags   all  agree  differ   last-only flip')
    for d in (3,4,8,32):
        for parity in (0,1):
            test(d,parity)
    print('Both shells, orthogonal shifts, full tapes, flags, kernels and common evolution checked.')
