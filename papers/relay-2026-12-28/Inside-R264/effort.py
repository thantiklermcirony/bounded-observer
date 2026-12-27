"""Explicit phase readout and coherent sign construction, with local operations only."""
import numpy as np
from turn import emission,slice_state,pauli,matrix,I,X,Y,Z

def kernel(lam,M):
    w = np.sqrt(2/(M+1))*np.sin(np.pi*(np.arange(M)+1)/(M+1))
    phi = np.pi*np.arange(2*M)/M
    sign = np.where((np.arange(2*M)*2<=M)|(np.arange(2*M)*2>=3*M),1.,-1.)
    theta = np.arccos(np.clip(lam,-1,1))
    packet = np.exp(1j*np.outer(theta,np.arange(M)))*w
    p = abs(np.fft.fft(packet,2*M)/np.sqrt(2*M))**2
    assert np.max(abs(np.sum(p,axis=1)-1))<1e-11
    d2 = 2-2*np.cos(np.pi/(M+1))
    assert np.max(abs(p@np.exp(1j*phi)-np.exp(1j*theta)*np.cos(np.pi/(M+1))))<1e-11
    return p@sign,d2

def test_small():
    rng = np.random.default_rng(28)
    L = rng.standard_normal((2,2,2))+1j*rng.standard_normal((2,2,2))
    L /= np.linalg.norm(L)
    J = np.kron(L.reshape(-1,1),I)
    R = 2*J@J.conj().T-np.eye(16)
    for P in (X,Y,Z):
        V = np.kron(P,np.eye(8)).reshape((2,)*8).swapaxes(1,3).reshape(16,16)
        D = matrix(L,P)
        assert abs(J.conj().T@V@J-D).max()<1e-12
        W = R@V
        lam,B = np.linalg.eigh(D)
        for M in (2,4,8,32):
            b = np.sqrt(2/(M+1))*np.sin(np.pi*(np.arange(M)+1)/(M+1))
            F = np.fft.fft(np.eye(2*M),axis=0)[:,:M]/np.sqrt(2*M)
            blocks = np.einsum('kj,jab->kab',F,[b[j]*np.linalg.matrix_power(W,j)@J for j in range(M)])
            exact = sum((1 if 2*i<=M or 2*i>=3*M else -1)*A.conj().T@A for i,A in enumerate(blocks))
            vals,_ = kernel(lam,M)
            assert abs(exact-(B*vals)@B.conj().T).max()<1e-11
    print("12 small coherent compressions match the spectral calculation.")

if __name__=='__main__':
    test_small()
    psi,*_ = emission()
    for s in (tuple(range(1,8)),(2,3,4,5,6,7)):
        state = slice_state(psi,s)
        print("Held",s)
        spectra = [np.linalg.eigvalsh(matrix(state,P)) for P in pauli[1:]]
        spectra = [u[abs(u)>1e-12] for u in spectra]
        print("Effective numerical ranks",*[len(u) for u in spectra])
        print("M    X amplitude   Y amplitude  Z amplitude  Bell lower   worst rank bound on loss")
        for M in (8,16,32,64,128,256,512):
            scores = []
            for lam in spectra:
                h,d2 = kernel(lam,M)
                val = h@lam
                gap = sum(abs(lam))-val
                assert -1e-10<=gap<=2*sum(np.minimum(abs(lam),d2/abs(lam)))+1e-10
                scores.append(val)
            print("%3d   %.7f     %.7f    %.7f     %.7f     %.7f"%(
                  M,*scores,(1+np.dot(scores,scores))/4,2*max(map(len,spectra))*np.pi/(M+1)))
    print("M counts the length of the sine window. At most 2(M-1) walk steps per turn branch.")
