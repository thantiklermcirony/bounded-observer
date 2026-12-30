"""State-specific loss from timing randomization. Python 3.11.9 and NumPy."""
import numpy as np

def adj(A):
    return A.conj().T

def close(A,B):
    np.testing.assert_allclose(A,B,atol=2.e-11,rtol=2.e-11)

def family(h):
    eye = np.eye(h)
    v = np.ones(h)/np.sqrt(h)
    x = v*(-1.)**np.arange(h)
    Q = np.outer(v,v)
    V = eye-2*Q
    def quiet(t):
        U = np.diag(np.exp(-2j*np.pi*t*np.arange(h)))
        return (U+V@U@V)/2
    def D(t):
        M = quiet(t)
        return eye-adj(M)@M
    # Equally spaced quadrature is exact on the differences of these modes.
    avg = sum(D(j/h) for j in range(h))/h
    close(avg,(eye-Q)/h+(1-1/h)*Q)
    close(x@avg@x,1/h)
    close(D(.5)@x,x)
    close(np.trace(D(.5)),2.)
    close(D(0.),0.)
    rho = np.outer(x,x)
    gates = [quiet(j/h) for j in range(h)]
    for n in range(1,6):
        rho = sum(M@rho@adj(M) for M in gates)/h
        close(np.trace(rho),(1-1/h)**n)
        close(rho@v,np.zeros(h))
    print(f"{h:3d}      1.000000    {1/h:.6f}    {(1-1/h)**5:.6f}   {(1-1/h)**h:.6f}")

def operator_trials():
    rng = np.random.default_rng(437)
    trials = 0
    for r in range(2,13):
        for scale in [.01,1.,30.,1000.]:
            f = rng.normal(size=r)*scale
            B = rng.normal(size=(r,6,3))+1j*rng.normal(size=(r,6,3))
            gaps = f[:,None]-f[None,:]
            gram = np.exp(.5j*gaps)*np.sinc(gaps/(2*np.pi))
            mean = np.einsum("ab,aji,bjk->ik",gram,B.conj(),B)
            for s in [.1,.3,.5,.7,.9]:
                U = np.einsum("a,aij->ij",np.exp(-1j*f*s),B)
                assert np.linalg.eigvalsh(mean*r/min(s,1-s)-adj(U)@U)[0]>-1e-8
                trials += 1
    print(trials,"operator inequalities passed on complex exponential sums.")

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O.")
    print("  h      midpoint    mean red    quiet 5    quiet h")
    for h in (2,4,8,16,32,64,100):
        family(h)
    operator_trials()
