"""Full matrices on three shape pairs, plus a one-half readout. NumPy."""
import numpy as np
from math import pi,sqrt
if not __debug__:raise RuntimeError("Enable assertions")

def tensor(*ms):
    t=1
    for m in ms:t=np.kron(t,m)
    return t

def outer(u,v):
    return np.outer(u,v.conj())

X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.])
I=np.eye(4)
ground=np.array([1.,0.,0.,1.])/sqrt(2)
bright=np.array([1.,0.,0.,-1.])/sqrt(2)
H=24*I-12*(tensor(X,X)+tensor(Z,Z))
B=outer(ground,bright)
A=tensor(H,I,I)+tensor(I,H,I)+tensor(I,I,H)
L=tensor(B.T,B,I)+tensor(I,B.T,B)
initial=tensor(ground,ground,ground)
particle=tensor(bright,ground,ground)
target=tensor(ground,ground,bright)
def end(state):
    M=state.reshape(16,4)
    return M.T@M.conj()
def trace_distance(a,b):
    return sum(abs(np.linalg.eigvalsh(a-b)))/2

print("g, first gap, t, target defect probability, mean cost, bit success")
for g in [0.,1.,3.,6.]:
    vals,U=np.linalg.eigh(A-g*(L+L.T))
    assert abs(vals[0])<1e-11 and vals[1]>=24-2*g-1e-11
    assert abs(abs(U[:,0]@initial)-1)<1e-12
    T=pi/(sqrt(2)*(g or 1.))
    for t in np.linspace(0,T,11):
        V=(U*np.exp(-1j*vals*t))@U.T
        amp=target@V@particle
        assert abs(amp-np.exp(-24j*t)*(np.cos(sqrt(2)*g*t)-1)/2)<1e-12
    for p in [0.,1/100,.1,.25,.5]:
        # Precompensate phase so a single Z readout on one half suffices.
        a,b=[end(V@(sqrt(1-p)*initial+s*sqrt(p)*np.exp(24j*T)*particle)) for s in [1,-1]]
        q=p if g else 0.
        cost=np.trace(H@a).real
        opt=(1+trace_distance(a,b))/2
        single=abs(np.trace(tensor(Z,np.eye(2))@(a-b)))/4+.5
        assert abs(cost-24*q)<1e-11 and abs(np.trace(H@b).real-cost)<1e-11
        assert abs(opt-(.5+sqrt(q*(1-q))))<1e-12 and abs(single-opt)<1e-12
        if g or p==.5:print(f"{g:2.0f}  {vals[1]:.6f}  {T:.6f}  {q:.3f}  {cost:.4f}  {opt:.8f}")
print("All spectra, times, costs, optimal scores and one-half readouts passed.")
