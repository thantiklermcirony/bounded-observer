"""R340. Tests of single and shared records on finite channels. NumPy only."""
import numpy as np

tol = 1.e-11
I = np.eye(2)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.])
axes = (X,Y,Z)
kron = np.kron
cycle = (I-1j*(X+Y+Z))/2
frame = [P@np.linalg.matrix_power(cycle,j) for P in (I,X,Y,Z) for j in range(3)]
units = np.eye(4).reshape(4,2,2)
states = (units[0],units[3])
star = (1+1/np.sqrt(2))/2

def adj(M):
    return M.conj().T

def rotate(U, M):
    return U@M@adj(U)

def check(a, b):
    assert np.max(np.abs(np.asarray(a)-b)) < tol

def distance(a, b):
    return np.sum(np.abs(np.linalg.eigvalsh(a-b)))/2

def outputs(M, n=2):
    T = M.reshape(n,2,n,2)
    return np.trace(T,axis1=1,axis2=3), np.trace(T,axis1=0,axis2=2)

def mean_test():
    R = []
    for U in frame:
        check(adj(U)@U,I)
        r = np.array([[np.trace(a@rotate(U,b)).real/2 for b in axes] for a in axes])
        check(r.T@r,np.eye(3))
        R.append(r)
    # Test the whole linear map on 3 by 3 matrices.
    T = np.mean([kron(r,r) for r in R], axis=0)
    check(T,np.outer(np.eye(3).ravel(),np.eye(3).ravel())/3)
    check(np.vdot(T,T),1.)
    n = np.array([1.,-2.,3.])/np.sqrt(14)
    Q = np.mean([np.outer(r@n,r@n) for r in R],axis=0)
    check(Q,np.eye(3)/3)
    print("12 commands. F_A=1. Mean squared overlap in every direction=1/3.")

def single_receiver():
    # B uses four dimensions in a five-dimensional output. Its ancillary
    # qubit D is entangled with C. The 5th direction is unused.
    j = np.arange(5)
    F = np.exp(2j*np.pi*np.outer(j,j)/5)/np.sqrt(5)
    K = F[:,:4]
    unused = np.outer(F[:,4],F[:,4].conj())
    bell = I.reshape(4,1)/np.sqrt(2)
    J = kron(K,I)@kron(I,bell)
    check(adj(J)@J,I)
    M = K@kron(states[0],I)@adj(K)
    def channel(rho):
        return outputs(rotate(J,rho),5)
    def recover(B):
        return outputs(adj(K)@B@K)[0]+np.trace(unused@B)*I/2
    check(np.linalg.eigvalsh(channel(I/2)[0]),[0,.25,.25,.25,.25])
    for U in frame:
        T = U.conj()  # nontrivial dynamics of the ancillary subsystem
        W = K@kron(U,T)@adj(K)+np.exp(.31j)*unused
        check(adj(W)@W,np.eye(5))
        check(kron(rotate(W,M),I)@J,J@rotate(U,states[0]))
        # Matrix units span all inputs, including coherences.
        for E in units:
            B,C = channel(E)
            check(recover(B),E)
            check(C,np.trace(E)*I/2)
            check(channel(rotate(U,E))[0],rotate(W,B))
    print("Single receiver. Support rank 4 of 5, ancillary motion present.")
    print("12 intertwining tests, 48 covariance checks. Recovery on all matrix units, C independent.")

def copy_label(rho):
    return np.diag([rho[0,0],0.,0.,rho[1,1]])

def fixed_axis():
    axial = np.cos(.4)*I-1j*np.sin(.4)*Z
    transverse = (I-1j*Y)/np.sqrt(2)
    for E in units:
        check(copy_label(rotate(axial,E)),copy_label(E))
    for rho in states:
        for original,rotated in zip(outputs(copy_label(rho)),outputs(copy_label(rotate(transverse,rho)))):
            check(original,rho)
            check(rotated,I/2)
            check(distance(original,rotated),.5)
    print("Two label copies. Axial covariance exact. Transverse quarter turn gives success 1/2 and distance 1/2.")

def noisy(label,w):
    swap = np.eye(4).reshape(2,2,2,2).transpose(1,0,2,3).reshape(4,4)
    S = (np.eye(4)+swap)/2
    # Mix label copying, a symmetric output, transmission only to B,
    # and replacement by a fixed mixed state.
    def channel(rho):
        return (w[0]*copy_label(rho)+w[1]*(2/3)*S@kron(rho,I)@S
                +w[2]*kron(rho,I/2)+w[3]*np.trace(rho)*np.eye(4)/4)
    check(sum(w),1.)
    assert min(w) >= 0
    choi = sum(kron(E,channel(E)) for E in units)
    assert np.linalg.eigvalsh(choi).min() >= -tol
    for E in units:
        check(np.trace(channel(E)),np.trace(E))
    original = [outputs(channel(rho)) for rho in states]
    p = np.mean([[np.trace(rho@B).real for B in pair] for pair,rho in zip(original,states)],axis=0)
    check(p,.5+w[0]/2+w[1]/3+w[2]*np.array([.5,0.]))
    delta = 0.
    worst = 1.
    for U in frame:
        losses, success = [], []
        for rho,pair in zip(states,original):
            question = rotate(U,rho)
            rotated = outputs(channel(question))
            losses.append([distance(out,rotate(U,base)) for out,base in zip(rotated,pair)])
            success.append([np.trace(question@out).real for out in rotated])
        err = np.mean(losses,axis=0)
        actual = np.mean(success,axis=0)
        assert np.all(p-actual <= err+tol)
        delta = max(delta,max(err))
        worst = min(worst,min(actual))
    check(delta,w[0]/2)
    check(worst,min(p)-delta)
    assert delta+tol >= min(p)-star
    print(f"{label:23s} {p[0]:.6f}  {p[1]:.6f}  {delta:.6f}   {worst:.6f}   {max(0.,min(p)-star):.6f}")

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    mean_test()
    single_receiver()
    fixed_axis()
    print(f"Threshold p*={star:.9f}. Both decoders rotated for each command.")
    print("channel                 p_B       p_C       max delta  worst p    required minimum delta")
    noisy("symmetric", (0,1,0,0))
    noisy("symmetric + label", (.5,.5,0,0))
    noisy("asymmetric mixture", (.55,.3,.1,.05))
    noisy("label + 2% replacement", (.98,0,0,.02))
