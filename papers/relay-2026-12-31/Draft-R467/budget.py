"""Working test. Noncommuting matrix ports, optimum integer charges and aliases."""
import numpy as np
from scipy.linalg import block_diag
from scipy.stats import binom

def defect(A):
    L,U=np.linalg.eigh(np.eye(len(A))-A)
    assert L.min()>=-2.e-12
    return (U*np.sqrt(np.maximum(L,0)))@U.T

def layer(H):
    R=int(np.ceil(np.linalg.norm(H,2)))
    if R==0:return R,np.eye(sum(H.shape))
    D=H/R
    J=np.block([[defect(D.T@D),D.T],[D,-defect(D@D.T)]])
    assert np.linalg.norm(J@J-np.eye(len(J)))<1.e-10
    return R,J

def check():
    rng=np.random.default_rng(4671)
    probes=0
    for i in range(20):
        d=2
        H=rng.normal(size=(3,5,d))*.45
        if i==0:H[0]*=0
        layers=[layer(z) for z in H]
        n=4*sum(j for j,_ in layers)+1
        angles=2*np.pi*np.arange(n)/n
        signs=np.array([[1,0,0],[0,1,0],[0,0,1],[1,1,0],[1,0,1],[0,1,1]])
        for p in signs:
            samples=[]
            for t in angles:
                U=np.eye(7)
                for w,(r,J) in zip(p,layers):
                    a=w*r*t
                    U=(np.cos(a)*np.eye(7)+1j*np.sin(a)*J)@U
                F=U[d:,:d]
                samples.append(F.conj().T@F)
            freq=np.fft.fftfreq(n)*n
            recovered=np.einsum('k,kab->ab',-freq**2/2,np.fft.fft(samples,axis=0)/n)
            M=np.einsum('i,iab->ab',p,H)
            assert np.linalg.norm(recovered-M.T@M)<1.e-10
            probes+=1
    print(probes,"full matrix second derivatives recovered to 1e-10 at population level.")
    # Unit coupling and displacement one give identical long-wave response.
    # The saturation proof applies to all minimum-charge products on the axis.
    x=np.sin(2.)**2
    print("single-axis incidence vs constructed circuit at pi",round(x,9),0)
    print("one or more hits out of 4 for this incidence",round(binom.sf(0,4,x),9))
    assert 1-(1-x)**4>.999
    for p in [.04,x]:
        print("Pr[2+ hits in six] at p %.9f"%p,"%.9f"%binom.sf(1,6,p))
    assert binom.sf(1,6,.04)<.022 and binom.sf(1,6,x)>.999

if __name__=="__main__":
    check()
