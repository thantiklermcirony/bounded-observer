from process import *
import math
def probe(P,Q,rho):
    f=[]
    I0=np.eye(len(P))
    v=kron(plus,plus)
    H=kron(Z,I,P)+kron(I,Z,Q)+a*kron(X,I,I0)
    M=kron((I-X)/2,I,I0)
    def read(H,M,t):
        e,W=np.linalg.eigh(H)
        A=(W*np.exp(2j*pi*t*e))@W.conj().T
        return np.trace(M@A@np.kron(np.outer(v,v),rho)@A.conj().T).real
    f=[read(H,M,j/4) for j in range(7)]
    g=1/(2*math.sqrt(3))
    H2=H-a*kron(X,I,I0)+g*(kron(X,I,I0)-kron(I,X,I0))
    second=read(H2,kron((I-X)/2,(I-X)/2,I0),math.sqrt(3)/2)
    actual=np.trace(64*P@P@Q@Q@rho).real
    assert abs(second-actual)<1e-10,(second,actual)
    pred3=-.7675054*f[2]+3.4250573*f[3]-.5034535*f[4]
    pred4=1.4093223*f[3]+1.1405506*f[4]-.6611957*f[5]+.156723*f[6]
    return abs(pred3-actual),abs(pred4-actual)
if __name__=='__main__':
    if not __debug__: raise SystemExit('Enable assertions')
    errors=np.array([probe(*physical(q)) for q in [[0,.25],[.125]]+
                     [rng.random(3)*.25 for _ in range(100)]])
    print('102 full-Hamiltonian comparisons with the R43 two-flip trial')
    print('maximum three- and four-wait errors',errors.max(axis=0))
    assert np.all(errors.max(axis=0)<[.00067,.00034])
