"""Finite matrix tests for the signal return and record bounds."""
from math import comb, cos, factorial, log, pi, sin, sqrt, tan
import numpy as np

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled")


def near(a, b, tol=5e-12):
    np.testing.assert_allclose(a, b, rtol=tol, atol=tol)


def information(P, prior):
    mean = prior @ P
    member = P > 0
    ii, jj = np.nonzero(member)
    return np.sum(prior[ii]*P[ii,jj]*np.log(P[ii,jj]/mean[jj]))


def edge_bound(m, W, B, mu, eps, epj):
    if m == 0:
        return (sqrt(max(0., 1 - mu**2))*(sqrt(eps) + sqrt(epj)) + sqrt(eps*epj))/mu
    R = (W+B)/2
    M = R**m / 2**(m-1)
    Mp = M * np.cosh(m*np.arccosh(1+B/R))
    return (M*(sqrt(eps)+sqrt(epj))+Mp*sqrt(eps*epj))/mu


def spectral_pair(m):
    p = np.array([comb(m,k) for k in range(m+1)]) / 2**m
    U = np.column_stack([np.sqrt(p), (-1.)**np.arange(m+1) * np.sqrt(p)])
    near(U.T @ U, np.eye(2))
    for j in range(m+1):
        moment = U[:,0] @ (U[:,1] * np.arange(m+1)**j)
        near(moment, 0 if j < m else (-1)**m*factorial(m)/2**m)
    return U


def launch(m, W, a=None):
    # Axis order is signal, clock, two-level pointer, signal label.
    U = spectral_pair(m)
    n = np.arange(W+1)
    r = np.ones(W+1)
    if a is None:
        r = ((n+1.)*(W+1.-n))**(2*m)
    r /= r.sum()
    A = U[:,None,:] * np.sqrt(r)[None,:,None]
    Y = np.zeros((m+1,W+1,2,2))
    T = Y.copy()
    if a is None:
        # Orthogonal ideal pointer labels for the conserving optimum.
        T[:,:,0,0] = A[:,:,0]
        T[:,:,1,1] = A[:,:,1]
    else:
        assert W >= 4*m
        x = n / W
        g = np.where((x > .25) & (x < .75),
                     np.sin(2*pi*(x-.25))**(2*m), 0.)
        T[:,:,0,:] = A*np.sqrt(1-a*g)[None,:,None]
        T[:,:,1,:] = A*np.sqrt(a*g)[None,:,None]*np.array([1.,-1.])
    penalty = 0.
    lower_sum = 0.
    for l in range(W+m+1):
        k = np.arange(max(l-W, 0), min(l, m)+1)
        c = l-k
        X = A[k,c,:]
        gram = X.T @ X
        q = gram[0,0]
        gamma = np.clip(gram[0,1]/q, -1, 1)
        ideal = T[k,c,:,:].reshape(-1,2)
        if a is None:
            angle = np.arcsin(gamma)/2
            repaired = ideal @ np.array([[cos(angle), sin(angle)],
                                         [sin(angle), cos(angle)]])
            # Compare to the trace norm of the block density difference.
            difference = np.outer(X[:,0], X[:,0])-np.outer(X[:,1], X[:,1])
            penalty += q/2 - abs(np.linalg.eigvalsh(difference)).sum()/4
            lower_sum += q*gamma**2/4
        elif np.any(g[c] > 0):
            near(gram/q, np.eye(2))
            M = ideal.T @ ideal/q
            assert abs(M[0,1]) <= 2*a*min(1., (2*pi*m/W)**m) + 1e-12
            vals, mat = np.linalg.eigh(M)
            repaired = ideal @ mat @ np.diag(vals**(-.5)) @ mat.T
        else:
            repaired = ideal
        near((repaired.T @ repaired)/q, gram/q)
        Y[k,c,:,:] = repaired.reshape(len(k), 2, 2)
    near(np.sum(Y**2, axis=(0,1,2)), np.ones(2))
    # Measure the original signal projector directly via its residual vector.
    u = np.einsum('si,snpi->npi', U, Y)
    e = np.sum((Y-U[:,None,None,:]*u[None,:,:,:])**2, axis=(0,1,2))
    if a is None:
        P = np.sum(Y**2, axis=(0,1)).T
        near(P[0,1], penalty)
        near(P[1,0], penalty)
        assert max(e) <= 2*penalty + 1e-13
        mu = factorial(m)/2**m
        M = 2*((W+m)/4)**m
        assert lower_sum <= penalty+1e-13
        assert lower_sum + 1e-13 >= mu**2/(4*M*M)
    else:
        hadamard = np.array([[1.,1.],[1.,-1.]])/sqrt(2)
        P = np.sum(np.einsum('bp,snpi->snbi', hadamard, Y)**2, axis=(0,1)).T
        assert max(e) <= (2*a*(2*pi*m/W)**m)**2+1e-14
    near(P.sum(axis=1), np.ones(2))
    I = information(P, np.ones(2)/2)
    b = edge_bound(m,W,m,factorial(m)/2**m,*e)
    assert abs(1-np.sum(u[:,:,0]*u[:,:,1])) <= b+2e-13
    assert I <= b+1e-12
    assert I <= 1-np.sqrt(P[0]*P[1]).sum()+1e-13
    return max(e), I, penalty


def graph_checks():
    rng = np.random.default_rng(118)
    H = np.arange(4)
    W = 6
    # Three pure inputs. The outer two have disjoint energy support.
    # A middle signal links them. All overlaps are taken before return.
    for _ in range(120):
        S = np.array([[1.,1.,0.],[1.,1.,0.],[0.,1.,1.],[0.,1.,1.]])
        S[:,1] *= rng.uniform(.6,1.4,4)
        S /= np.linalg.norm(S,axis=0)
        c = rng.normal(size=(W+1,2))
        c /= np.linalg.norm(c)
        raw = S[:,None,None,:] * c[None,:,:,None]
        Y = raw.astype(complex)
        strength = 10**rng.uniform(-6,0)
        for l in range(W+4):
            k = np.arange(max(0,l-W),min(l,3)+1)
            X = raw[k,l-k,:,:].reshape(-1,3)
            n = len(X)
            Z = rng.normal(size=(n,n)) + 1j*rng.normal(size=(n,n))
            vals, V = np.linalg.eigh(Z+Z.conj().T)
            U = V @ np.diag(np.exp(1j*strength*vals)) @ V.conj().T
            Y[k,l-k,:,:] = (U @ X).reshape(-1,2,3)
        u = np.einsum('si,snpi->npi', S, Y)
        e = np.sum(abs(Y - S[:,None,None,:]*u[None,:,:,:])**2,axis=(0,1,2))
        P = np.sum(abs(Y)**2,axis=0).reshape(-1,3).T
        d = np.zeros((3,3))
        for i,j in [(0,1),(1,2)]:
            mu = abs(S[:,i] @ S[:,j])
            b = edge_bound(0,W,H[-1],mu,e[i],e[j])
            assert abs(1-np.vdot(u[:,:,i],u[:,:,j])) <= b+1e-12
            d[i,j] = sqrt(2*min(1.,b))
        d[0,2] = min(sqrt(2),d[0,1]+d[1,2])
        prior = rng.dirichlet(np.ones(3))
        upper = 0.
        for i,j in [(0,1),(0,2),(1,2)]:
            assert np.linalg.norm(np.sqrt(P[i])-np.sqrt(P[j])) <= d[i,j]+1e-12
            upper += (prior[i]+prior[j])*d[i,j]**2
        assert information(P,prior) <= upper+1e-12
    print("120 three-signal path and information checks passed")


def erasure_checks():
    for m in range(1,5):
        H = np.r_[0.,0.,np.arange(m+1)]
        for delta in [.2, .001, 1e-6]:
            U = np.vstack([sqrt(1-delta)*np.eye(2), sqrt(delta)*spectral_pair(m)])
            near(U.T@U, np.eye(2))
            labels = np.r_[0, 1, np.full(m+1,2)]
            Y = U[:,None,:]*np.eye(3)[labels,:,None]
            near(np.sum(Y**2,axis=1),U**2)
            near(U[:,0]@(U[:,1]*H**m),delta*(-1)**m*factorial(m)/2**m)
            P = np.sum(Y**2,axis=0).T
            near(information(P,np.ones(2)/2),(1-delta)*log(2))
            u = np.einsum('si,spi->pi', U, Y)
            near(1-np.sum(u**2,axis=0),2*delta*(1-delta)*np.ones(2))
    print("12 fixed-spectrum erasure checks passed")


def main():
    graph_checks()
    erasure_checks()
    for theta in [.25,.65,1.05]:
        for delta in [1e-2,1e-4,1e-6]:
            z = cos(theta)/cos(theta-2*delta)
            bias = sqrt(1-z*z)
            P = np.array([[1+bias,1-bias],[1-bias,1+bias]])/2
            near(np.sqrt(P[0]*P[1]).sum()*cos(theta-2*delta), cos(theta))
            I = information(P,np.ones(2)/2)
            e = sin(delta)**2
            assert I <= edge_bound(0,0,0,cos(theta),e,e)
        assert abs(I/(2*tan(theta)*sin(delta))-1)<1e-5
    print("Zero-order leading coefficients matched for three ray angles")
    print("m   width    weak infidelity       weak nats    best error     strong infidelity")
    for m in range(1,5):
        for W in [32,64,128,256]:
            for a in [.0001,.01,.05]:
                weak, I, _ = launch(m,W,a)
            strong, _, error = launch(m,W)
            print(f"{m}   {W:3d}      {weak:.7e}       {I:.7f}    {error:.7e}    {strong:.7e}")
    print("64 sector isometries and record comparisons passed")


if __name__ == "__main__":
    main()
