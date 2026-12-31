"""R463 synthetic first-overrun checks. Python 3.11 with NumPy and SciPy.

Small dimensions have closed forms. Larger searches produce feasible upper
bounds only. Every displayed controller is tested by a direct joint shift.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS"):
    os.environ[key] = "1"

from math import sqrt
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(463)


def close(x,y,tol=2e-9):
    assert np.max(abs(x-y)) < tol


def endpoint_bounds(n,a):
    # Analytic lower bound from pairing the two prefix sums. Include the
    # independent cumulative bound from Budget as a second lower check.
    p = 1-a*a
    lower = min(p*p,2*(1-a)**2)/n
    budget = ((n+1)*p-n*(1-a**(2*(n+1)/n)))/n
    trial = 6*(n+a)**2*(1-a)**2/(n*(n+1)*(2*n+1))
    return lower,budget,trial


def objective(x,a):
    # Scale-invariant ratio. The last coordinate is eliminated analytically.
    # With z_n=a*z_0, the derivative in the omitted coordinate is zero.
    n = len(x)
    z = np.r_[x,a*x[0]]
    c = np.convolve(z,z)[:n]
    num = z @ (z-a*z[::-1])
    den = c @ c
    value = num**2/den
    grad_num = 2*(z-a*z[::-1])[:n]
    grad_den = 4*np.correlate(c,x,mode="full")[n-1:]
    return value,(2*num*grad_num-value*grad_den)/den


def find_vector(n,a):
    starts = [np.ones(n),np.linspace(1.,.2,n)]
    if n == 2:
        starts.append(np.array([1.,sqrt(.5+a)]))
    for _ in range(2):
        starts.append(rng.uniform(.2,1.,n))
    trials = []
    for x in starts:
        # Fix the scale by x_0=1 in the numerical search. This is a trial
        # family, not a claim that the exact minimizer has nonzero x_0.
        def fun(t):
            value,gradient = objective(np.r_[1.,t],a)
            return value,gradient[1:]
        y = x/x[0]
        if n>1:
            result = minimize(fun,y[1:],jac=True,method="L-BFGS-B",
                              bounds=[(0.,8.)]*(n-1),
                              options={"gtol":1e-12,"ftol":1e-15,"maxiter":600})
            y = np.r_[1.,result.x]
        trials.append(y)
    x = min(trials,key=lambda y:objective(y,a)[0])
    z = np.r_[x,a*x[0]]
    return z/np.linalg.norm(z)


def controller(z,a):
    # Reduce the positive-lag amplitude to the first singular-value crossing.
    # This step makes a feasible clock even when the trial z is suboptimal.
    n = len(z)-1
    c = np.convolve(z,z)
    lag = c[:n][::-1]
    hi = (1-a*c[n])/(lag @ lag)
    U = np.zeros((n+1,n+1))
    for j,t in enumerate(lag,1):
        U += np.diag(np.full(n+1-j,t),j)
    I = np.eye(n+1)
    def top(s):
        return np.linalg.norm(a*I+s*U,ord=2)
    assert top(hi) >= 1-1e-12
    lo = 0.
    for _ in range(65):
        mid = (hi+lo)/2
        if top(mid)<1:
            lo = mid
        else:
            hi = mid
    T = a*I+hi*U
    close(top(hi),1.)
    G = I-T.T @ T
    e,v = np.linalg.eigh(G)
    close(e[0],0.)
    states = np.sqrt(np.maximum(e[1:],0.))[:,None]*v[:,1:].T
    close(states.T @ states,G)
    # Columns are the input and output lists of the Gram isometry.
    inputs = np.zeros_like(I)
    inputs[0,0] = 1.
    inputs[1:,1:] = states[:,:n]
    outputs = np.vstack([T[0],states])
    close(inputs.T @ inputs,outputs.T @ outputs)
    left,_,right = np.linalg.svd(outputs @ inputs.T)
    V = left @ right
    close(V.T @ V,I)
    close(V @ inputs,outputs)
    return V,T[0]


def shift_run(V,active,rho):
    # Full clock x shift x purifier vector, never normalized between steps.
    D = len(V)
    L = D+1
    e,v = np.linalg.eigh(rho)
    state = np.zeros((D,L+1,active),complex)
    state[:active,0,:] = v*np.sqrt(np.maximum(e,0.))
    events = []
    for j in range(1,L+1):
        state[:active] = np.roll(state[:active],1,axis=1)
        state = (V @ state.reshape(D,-1)).reshape(state.shape)
        if j>=2:
            events.append(np.linalg.norm(state[:,1,:])**2)
    close(np.linalg.norm(state),1.)
    return np.array(events)


def constructed(n,p):
    a = sqrt(1-p)
    z = find_vector(n,a)
    V,f = controller(z,a)
    observed = shift_run(V,1,np.ones((1,1)))
    close(observed,1-np.cumsum(f*f))
    loss = p-observed[-1]
    c = np.convolve(z,z)
    rayleigh = (1-a*c[n])**2/(c[:n] @ c[:n])
    lower,budget,trial = endpoint_bounds(n,a)
    assert max(lower,budget) <= loss+2e-9
    assert loss <= min(trial,rayleigh)+2e-9
    if n==1:
        close(loss,p*p)
    if n==2:
        close(loss,(1-a)**2*(3+4*a)/4)
    return lower,loss,trial


def pure_reduction(V,h,rho):
    # Two Hermitian effects on the active subspace. The powers use the
    # same V and projections that are independently tested by shift_run.
    D = len(V)
    B,X = V[h:,h:],V[h:,:h]
    Y = np.linalg.matrix_power(B,D-1) @ X
    effects = [np.eye(h),X.conj().T @ X,Y.conj().T @ Y]
    moments = lambda R: np.array([np.trace(E @ R).real for E in effects])
    reference = moments(rho)
    R = rho.copy()
    for r in range(h,1,-1):
        vals,basis = np.linalg.eigh(R)
        positive = vals>1e-11
        if positive.sum()<r:
            continue
        assert positive.sum()==r
        factor = basis[:,positive]*np.sqrt(vals[positive])
        # Four perturbations on two support coordinates, three constraints.
        F = factor[:,:2]
        pauli = [np.eye(2),np.array([[0.,1.],[1.,0.]]),
                 np.array([[0.,-1j],[1j,0.]]),np.diag([1.,-1.])]
        directions = [F @ M @ F.conj().T for M in pauli]
        A = np.column_stack([moments(W) for W in directions])
        coeff = np.linalg.svd(A,full_matrices=True)[2][-1]
        Z = sum(t*M for t,M in zip(coeff,pauli))
        top = max(np.linalg.eigvalsh(Z))
        assert top>0
        # Preserve positivity and lose at least one dimension of support.
        R = R-sum(t*W for t,W in zip(coeff,directions))/top
        R = (R+R.conj().T)/2
        close(moments(R),reference)
        assert min(np.linalg.eigvalsh(R)) >= -2e-10
    close(R @ R,R)
    mixed = shift_run(V,h,rho)
    pure = shift_run(V,h,R)
    close(mixed[[0,-1]],pure[[0,-1]])
    close(mixed[[0,-1]],reference[1:])
    lower,budget,_ = endpoint_bounds(D-1,sqrt(max(0.,1-reference[1])))
    assert reference[1]-reference[2] >= max(lower,budget)-2e-9
    return max(abs(pure-mixed))


def mixed_tests():
    count,max_inside = 0,0.
    for D in range(3,10):
        for h in range(2,D):
            for _ in range(3):
                def random(k):
                    return rng.normal(size=(k,k))+1j*rng.normal(size=(k,k))
                V = np.linalg.qr(random(D))[0]
                A = random(h)
                rho = A @ A.conj().T+.05*np.eye(h)
                rho /= np.trace(rho)
                max_inside = max(max_inside,pure_reduction(V,h,rho))
                count += 1
    assert max_inside > 1e-4
    print(f"Mixed-to-pure tests passed for {count} complex clocks.")
    print(f"Largest intermediate event change with endpoints preserved {max_inside:.7f}")


if __name__ == "__main__":
    print("Synthetic clocks. D = n+1 levels, inspection L = D+1.")
    print("Loss is p_2 minus p_L. The constructed column is a feasible upper bound.")
    print(" n     p_2       lower    constructed   trial bound")
    for p in (.25,.5,.9,1.):
        for n in (1,2,3,6,12,24):
            lower,loss,trial = constructed(n,p)
            print(f"{n:2d}    {p:4.2f}    {lower:9.6f}     {loss:9.6f}       {trial:9.6f}")
    print("Closed forms n=1,2 and all direct joint evolutions passed.")
    mixed_tests()
