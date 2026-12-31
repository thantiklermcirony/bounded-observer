"""Direct checks of the ordered-mark path identity by finite integration.

Discretized mark bins are a numerical integration test only. The identification
theorem assumes an atomless clock. Tied bin times use sequential sharp reads.
"""
import numpy as np
from scipy.linalg import expm
from itertools import product
from two_waits import I,X,Y,Z,simulate,close

def evaluate(generator,rho,times,weights,k):
    # Joint Gram kernel generated from individual endpoint probabilities.
    n = len(times)
    times = np.r_[0.,times]
    vel = k*Y
    vectors = [X,vel]
    m = 2*(n+1)
    G = np.zeros((m,m))
    for i,t in enumerate(times):
        S = expm(t*generator).conj().T
        state = (S@rho.ravel()).reshape(2,2)
        for j in range(i,n+1):
            T = expm((times[j]-t)*generator)
            for a,b in product(range(2),repeat=2):
                P = vectors[a]
                Q = (T@vectors[b].ravel()).reshape(2,2)
                G[2*i+a,2*j+b] = G[2*j+b,2*i+a] = np.trace(state@P@Q).real
    assert np.linalg.eigvalsh(G).min()>-1e-9
    # Directly enumerate which of the independently selected bins arrived first.
    score = 2.
    for i,x in enumerate(weights,1):
        score -= 2*x*G[0,2*i]
        for j,y in enumerate(weights,1):
            s,t = sorted([i,j])
            score += x*y*(G[0,2*s+1]-G[2*s+1,2*t])
            for l,z in enumerate(weights,1):
                a,b,c = sorted([i,j,l])
                score += x*y*z*G[2*a+1,2*b+1]/3
    # Independent integration of the piecewise linear vector error.
    area = 0.
    history = np.zeros(m)
    history[0] = 1.
    eye = np.eye(m)
    for i,x in enumerate(weights,1):
        v = eye[2*i]-history
        d = eye[2*i+1]
        area += x*(v@G@v) - x*x*(v@G@d) + x**3/3*(d@G@d)
        history += x*d
    close(area,score)
    assert score>=-1e-10
    return score

if __name__=="__main__":
    rho = (I+.39*X+.27*Y)/2
    count = 0
    for jump in [0.,.25,1.]:
        R,_ = simulate(-.85*Z,[jump*(X+1j*Y)/2],1.,rho)
        L = np.eye(4)-np.linalg.inv(R)
        for n in [3,5,9]:
            for t in [.2,.8]:
                w = np.arange(1,n+1,dtype=float)
                w /= w.sum()
                for k in [0.,.7,-1.,1.36]:
                    score = evaluate(L,rho,t*(np.cumsum(w)-w/2),w,k)
                    count += 1
    print(count,"ordered-bin scores equal the integrated squared residual.")
    print("Nonstationary resets and dissipative trajectories included.")
