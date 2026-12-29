"""Word tests with unobserved prefixes, adaptive visible controls and hidden drift."""
from itertools import product
import numpy as np
from marker import I, H, Z, outer, close, adj
from recover import flow

kron = np.kron
norm = np.linalg.norm


def example(d):
    V = flow(d,2)
    B = kron(H,V)
    return np.block([[B,0*B],[0*B,kron(H@Z,V)]])


def components(U):
    d = len(U)//2
    b = U.reshape(2,d,2,d)
    return b[0,:,0,:],b[1,:,1,:],b[1,:,0,:]


def apply(K,x):
    y = I(len(K[0]))
    for bit in x:
        y = K[bit]@y
    return y


def model(i):
    size = 2**min(i,2)
    D = np.zeros((2*min(2*size,4),2*size))
    for c in (0,1):
        for j in range(size):
            if i<=1:
                D[c*2*size+2*j+c,c*size+j] = 1
            else:
                a,b = divmod(j,2)
                D[4*c+2*b+(a^c),4*c+j] = (-1)**(a*b)
    close(adj(D)@D,I(len(D.T)))
    return D


def compare(U,v,n):
    A,B,L = components(U)
    K = (A,B)
    kernel = []
    for b,c in product(range(2),repeat=2):
        W = (apply(K,[1,b,c])+(-1)**b*apply(K,[0,b,1-c]))/2
        kernel.append(I(len(A))-adj(W)@W)
    # Reduced states after j discarded zero inputs.
    tau = v@adj(v)
    e = []
    for _ in range(n-2):
        val = np.array([np.trace(X@tau).real for X in kernel])
        assert min(val)>=-1e-10
        e.append(2*np.sqrt(max(sum(val),0.)))
        tau = A@tau@adj(A)+L@tau@adj(L)
    J = []
    for j in range(n+1):
        words = [[0]*max(0,j-2)+list(ab) for ab in product(range(2),repeat=min(j,2))]
        J.append(np.stack([(apply(K,x)@v).ravel() for x in words],axis=1))
    error = np.sqrt(np.maximum(0,np.linalg.eigvalsh(adj(J[2])@J[2])))-1
    eta = max(abs(error))
    bound = eta+2*e[0]+2*sum(e)
    for i in range(n):
        mat = kron(U,I(v.shape[1]))@kron(I(2),J[i])-kron(I(2),J[i+1])@model(i)
        assert norm(mat)<=e[max(i-2,0)]+5e-7
    # Coherent feedback via a two-qubit accessible system, one bit fed to each next call.
    initial = flow(4,.87)[:,0]
    x = kron(initial,v.ravel())
    y = initial
    for j in range(n):
        V = flow(4,1.)
        x = kron(I(2),kron(U,I(v.shape[1])))@kron(V,I(v.size))@x
        y = kron(I(2),model(j))@kron(V,I(J[j].shape[1]))@y

    def out(s):
        z = s.reshape(4,-1)
        return z@adj(z)
    trace = sum(abs(np.linalg.eigvalsh(out(x)-out(y))))/2
    assert trace<=bound+1e-9
    return trace,bound,eta,e


def main():
    runs = valid = 0
    for d in (1,2,3):
        U = example(d)
        v = I(2*d)/np.sqrt(2*d)
        for n in (3,5,12):
            for eps in (0.,1e-6,.0002,.3):
                V = flow(4*d,eps)@U
                if eps!=0:
                    x = v+eps*flow(2*d,.9)
                    x = x/norm(x)
                else:
                    x = v
                trace,bound,eta,e = compare(V,x,n)
                runs+=1
                if eps==0: assert trace<1e-11 and max(e)<1e-6
                if 0<eps<.001:
                    assert 0<trace<bound<1
                    valid+=1
                if d==2 and n==5:
                    print(f"noise={eps:.6g}, record distance={trace:.8g}, bound={min(1,bound):.6g}")
    # Four hidden states counting 0 through 3. Only the final counter value flips.
    ideal = example(1)
    X = I(2)[::-1]
    U = sum(kron(ideal if j<3 else kron(X,I(2)),np.outer(I(4)[(j+1)%4],I(4)[j])) for j in range(4))
    close(adj(U)@U,I(16))
    v = kron(I(2)/np.sqrt(2),I(4)[:,:1])
    _,_,eta,e = compare(U,v,4)
    assert eta<1e-10 and e[0]<1e-6 and e[1]>3.99
    close(norm(apply(components(U)[:2],[0]*4)@v),0.)
    print(f"{runs} full prefix tests including {valid} nontrivial perturbed bounds.")
    print("Delayed flip passes all first triple tests and two-step Gram. The next prefix detects it.")
    print("Controlled numerical experiment only.")


if __name__=='__main__':
    main()
