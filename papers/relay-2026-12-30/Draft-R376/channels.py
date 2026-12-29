"""Seeded noncommuting finite channel checks. NumPy. No physical data."""
import numpy as np
from numpy.linalg import norm, solve

rng=np.random.default_rng(376)
def unitary(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    a,b=np.linalg.qr(z)
    return a*(np.diag(b)/np.abs(np.diag(b)))

def cp(n):
    u=unitary(n)
    return np.kron(u.conj().T,u.T)

def test(n,mixed):
    U=unitary(n)
    a=((U@np.diag([1 if j%2 else -1 for j in range(n)])@U.conj().T).reshape(-1)/np.sqrt(n))
    corr=lambda M:float(np.vdot(a,M@a).real)
    I=np.eye(n*n)
    T=cp(n)
    if mixed:
        T=.49*T+.32*cp(n)+.19*cp(n)
    q=rng.uniform(.12,.86)
    h=rng.uniform(q*q,.92*q) if mixed else q*q
    wait=lambda p:(1-p)*solve(I-p*T,I)
    R,S=wait(q),wait(h)
    r,s,c=corr(R),corr(S),corr(R@S)
    x=(r-c)/(s-r)
    tie=(1-2*q+h)/(1-h)
    t=(1-tie)/(1+tie)
    assert s-r>=((q-h)/(q*(1+h)))*(1-r)-1e-12
    assert abs(x*t-h)<2e-12 and abs(t*(1+x)/(1+t)-q)<2e-12
    if not mixed:
        assert abs(x-q)<2e-12
    V=((1+x)*R-I)/x
    N=4
    moments=[corr(np.linalg.matrix_power(V,j)) for j in range(N+1)]
    gram=np.array([[moments[abs(i-j)] for j in range(N+1)] for i in range(N+1)])
    bound=((x-q)*(1+x)*(1-r)**2/(q*x**2))**N
    assert np.linalg.det(gram)>=bound-1e-11
    assert np.linalg.eigvalsh(gram).min()>-1e-11
    # Race of an arbitrary number of correlated controllers.
    p,k=rng.uniform(.12,.9,2)
    for m in range(1,9):
        z=p**m
        h_m=k*z/(1-(1-k)*z)
        alt=(1-z)*solve(I-z*((1-k)*I+k*T),I)
        assert norm(wait(h_m)-alt)<1e-11
    return 1
trials=sum(test(n,mixed) for n in [2,3,4,6] for mixed in [False,True] for _ in range(28))
print(trials,'stationary channels, dimensions 2,3,4,6. Inversion, tie and Gram bounds passed.')
print(8*trials,'race-map comparisons under shared failures passed.')
