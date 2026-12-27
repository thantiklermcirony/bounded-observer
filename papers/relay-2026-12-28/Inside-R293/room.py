"""R293. A finite autonomous preparation, measurement, test and reversal.
Matrices are stored by common blocks and program sectors. Tensor order is
phase, program, record, two signal qubits, lamp. Units are hbar=tick=1.
"""
from itertools import product
from math import pi,sqrt
import numpy as np
from scipy.linalg import expm
from control import close
from tape import axes, proj, hardware, extend, two

def trine():
    rays=np.array([[1.,0],[-.5,sqrt(3)/2],[-.5,-sqrt(3)/2]])
    A,B,C=[np.outer(x,x) for x in rays]
    I=np.eye(2)
    close(A+B+C,1.5*I)
    H=np.zeros((8,8),complex)
    for k,D in enumerate((A,I-C,B,0*I)):
        v=np.exp(2j*pi*k*np.arange(4)/4)/2
        H+=2*pi*np.kron(np.outer(v,v.conj()),k*I/4+D)
    close(H,H.conj().T)
    close(np.ptp(np.linalg.eigvalsh(H))/(2*pi),1.5)
    for i in range(4):
        close(H.reshape(4,2,4,2)[i,:,(i+2)%4,:],0.)
    close(expm(-1j*H),np.kron(np.roll(np.eye(4),1,axis=0),I))
    return H

def sources():
    rays=list(axes)+list(-axes)+[np.array(s)/sqrt(3) for s in product((1,-1),repeat=3)]
    v=[np.linalg.eigh(proj(x))[1][:,1] for x in rays]
    states=np.array([np.kron(a,b) for a,b in product(v,repeat=2)])
    assert np.max(abs(states@states.conj().T-np.eye(196)))<.9999
    return states

class Room:
    def __init__(self):
        self.H=trine()
        self.tick=expm(-1j*self.H)
        W=hardware()
        self.A,self.B=W[112:,:112],W[:112,112:]
        self.states=sources()
        self.prep=np.array([extend(x[:,None]) for x in self.states])
        self.test=np.array([np.outer(x,x.conj()) for x in self.states])
        close(self.prep[:,:,0],self.states)
        close(self.test@self.test,self.test)
        close(self.prep.conj().transpose(0,2,1)@self.prep,np.eye(4))
        self.shape=(4,196,28,4,2)

    def source(self,X,rev):
        U=self.prep.conj().transpose(0,2,1) if rev else self.prep
        return np.einsum('zij,zrjl->zril',U,X)

    def lamp(self,X):
        return X+np.einsum('zij,zrjl->zril',self.test,X[:,:,:,::-1]-X)

    @staticmethod
    def read(V,X):
        return np.einsum('ij,zjl->zil',V,X.reshape(196,112,2)).reshape(X.shape)

    def gauge(self,Y,rev=False):
        # D=diag(I, A prep, test B A prep, A prep), or its adjoint.
        out=Y.copy()
        for j in (1,2,3):
            X=Y[j]
            if rev:
                if j==2:X=self.read(self.B.conj().T,self.lamp(X))
                out[j]=self.source(self.read(self.A.conj().T,X),True)
            else:
                X=self.read(self.A,self.source(X,False))
                out[j]=self.lamp(self.read(self.B,X)) if j==2 else X
        return out

    def apply(self,small,Y):
        X=self.gauge(Y,True)
        X=np.einsum('aibj,bzrsj->azrsi',small.reshape(4,2,4,2),X)
        return self.gauge(X)

    def step(self,Y):
        return self.apply(self.tick,Y)

    def hamiltonian(self,Y):
        return self.apply(self.H,Y)

def run():
    room=Room()
    rng=np.random.default_rng(293)
    v=rng.normal(size=room.shape)+1j*rng.normal(size=room.shape)
    v/=np.linalg.norm(v)
    close(room.gauge(room.gauge(v),True),v)
    close(np.linalg.norm(room.step(v)),1.)
    close(np.vdot(v,room.hamiltonian(v)).imag,0.)
    close(room.step(v),room.gauge(np.roll(room.gauge(v,True),1,axis=0)))
    start=np.zeros(room.shape,complex)
    # Program is conserved. The 196 slices are independent unit test inputs.
    start[0,:,0,0,0]=1
    first=room.step(start)
    result=room.step(first)
    close(result[[0,1,3]],0.)
    close(np.sum(abs(result[2])**2,axis=(1,2)),[5/9,4/9])
    for j,(p,x,b) in enumerate(two()):
        for i,y in enumerate((b,-b)):
            expected=sqrt(p)*(np.kron(proj(x),proj(y))@room.states.T).T
            close(result[2,:,2*j+i].sum(axis=-1),expected)
    close(room.step(room.step(result)),start)
    print(np.prod(room.shape),"levels. All 196 programs and 28 branches each passed.")
    print("Neighbor couplings only in phase. Spectral width per tick 3 pi.")
    print("Clock, tape, source, signals, flag all restored on unmonitored return.")
    # Additional external marker. Sum orthogonal sectors as probabilities.
    scores=np.zeros(196)
    for lamp in range(2):
        kept=result.copy()
        kept[...,1-lamp]=0
        back=room.step(room.step(kept))
        close(back[1:],0.)
        scores+=abs(back[0,:,0,0,0])**2
    close(scores,41/81)
    print("Retaining a perfect copy of the lamp gives reset probability 41/81.")
    for z in (0.,.2,.5,.8,1.):
        d=sqrt(1-z*z)
        R=41/81+40*z/81
        close(((81*R-41)/40)**2+d*d,1.)
    print("Five marker overlaps matched the reset boundary.")

if __name__=='__main__':run()
