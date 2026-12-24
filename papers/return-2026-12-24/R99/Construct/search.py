"""Optional witness generation, R99. Writes a candidate JSON to stdout only.
Optimizers may find different valid witnesses. Run check.py on saved candidates.
"""
from pathlib import Path
import json
import runpy
import numpy as np
from scipy.optimize import minimize

reader = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'Earlier/R98/Hardware/check.py'))
F = reader['F']
N = reader['N']
DEN = 10**6
A = np.array([[1,0,0], [1,1,0], [1,1j,0],
              [0,1,0], [1,-1,0], [1,-1j,0],
              [1,-1,3], [-1,5,2]], dtype=complex)
A /= np.linalg.norm(A, axis=1, keepdims=True)
P = A[:,:,None]*A.conj()[:,None,:]
mid = (P[6]+P[7])/2
rho = np.array([*P[:6], P[6], mid, mid, P[7], mid, mid])
basis = list(np.array([np.diag(row) for row in np.eye(3)], dtype=complex))
for i,j in [(0,1),(0,2),(1,2)]:
    B = np.outer(np.eye(3)[i], np.eye(3)[j])
    basis.extend([B+B.T, 1j*(B-B.T)])
basis = np.array(basis)
coeff = np.einsum('aij,bji->ab', rho, basis).real


def solve(Y):
    def objective(x):
        d = coeff @ x.reshape(6,9).T - Y
        return 50*(d*d).sum(), (100*d.T@coeff).ravel()

    def spectrum(x, jac=False):
        E = np.einsum('ki,ijl->kjl', x.reshape(6,9), basis)
        ev,V = np.linalg.eigh(E)
        if not jac:
            return np.r_[ev[:,0], 1-ev[:,-1]]
        W = V.transpose(0,2,1)
        B = np.einsum('aki,hij,akj->akh', W.conj(), basis, W).real
        M = np.zeros((12,len(x)))
        for i in range(6):
            M[i,9*i:9*i+9] = B[i,0]
            M[6+i,9*i:9*i+9] = -B[i,2]
        return M

    g = Y[:6].mean(0)
    z,x,y = (Y[:3]-Y[3:6])/2
    h = Y[6:].mean(0) + (Y[6]-Y[9])/2
    start = np.stack([g+z,g-z,h,x,-y,*np.zeros((4,6))],axis=1).ravel()
    constraint = dict(type='ineq', fun=spectrum, jac=lambda v:spectrum(v,True))
    fit = minimize(objective, start, method='SLSQP', jac=True,
                   constraints=[constraint], options=dict(maxiter=120,ftol=1e-9))
    assert spectrum(fit.x).min() > -1.e-7
    # Interior slack for independent rounding of the nine real coefficients.
    w = fit.x.reshape(6,9)*(1-2e-5)
    w[:,:3] += 1e-5
    return np.rint(w*DEN).astype(int).tolist()


ans = {}
for t,data in reader['load']().items():
    Y = np.array([[data[a+g+b] for b in F] for g in ('Gi','Iz') for a in F])/N
    ans[t] = solve(Y)
print(json.dumps(ans))
