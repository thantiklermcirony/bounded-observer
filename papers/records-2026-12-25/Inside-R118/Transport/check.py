"""R118 transport checks on large periodic cutoffs and a small exact model."""
import numpy as np

def ft(y):
    return np.fft.fft(y, norm="ortho")

def back(y):
    return np.fft.ifft(y, norm="ortho")

def grid(N):
    return (2*np.pi*np.fft.fftfreq(N),
            np.rint(N*np.fft.fftfreq(N)).astype(int))

def dispersions(k):
    c = np.cos(k)
    return 3 - 2*c, 4 - 2*c + .25*c**3, 4 - 1.5*c

def ordered(psi, u, phase):
    # Arms are U K and K U. Only positive free-flight times.
    path1 = back(ft(psi*phase)*u)
    flight = back(ft(psi)*u)
    path2 = flight*phase
    return np.vdot(path1, path2), abs(flight)**2

def packet(t, oversample, report):
    N = oversample*t
    k,x = grid(N)
    width = t**(-1/3)
    a = np.exp(-(1-np.cos(k-np.pi/2))/(2*width**2))
    psi = back(a/np.linalg.norm(a))
    a0 = .25
    kick = np.exp(1j*a0*x/t)
    U = [np.exp(-1j*t*E) for E in dispersions(k)]
    phase, density = ordered(psi,U[0],kick)
    moment0 = np.linalg.norm(x*psi)/t
    drift = (2*np.sin(k), (2-.75*np.cos(k)**2)*np.sin(k),
             1.5*np.sin(k))
    error = [moment0+np.linalg.norm((d-v)*a)/np.linalg.norm(a)
             for d,v in zip(drift,(2.,2.,1.5))]
    r = int(2*np.sqrt(t))
    near = abs(x-2*t) <= r
    q0 = abs(psi[abs(x) <= r] @ psi[abs(x) <= r].conjugate())**2
    values = []
    for second in (1,2):
        phase2, density2 = ordered(psi,U[second],kick.conj())
        p = max(0., (1-(phase*phase2).real)/2)
        q = density[near].sum()*density2[near].sum()
        ideal = 0. if second == 1 else np.sin(a0/4)
        assert abs(np.sqrt(p)-ideal) <= a0*((error[0]+error[second])/2+moment0)+1e-9
        if second == 1:
            assert 1-q <= (error[0]**2+error[1]**2)*(t/r)**2+1e-9
        elif .5*t>2*r:
            assert np.sqrt(q)*(.5-2*r/t) <= error[0]+error[2]+1e-9
        # This also holds on the ring using the assigned signed coordinates.
        u = (a0*r/t)**2
        assert np.sqrt(p) <= np.sqrt(max(0., u+1-q0))+np.sqrt(max(0., u+1-q))+1e-10
        fine = abs(x-2*t) <= 3*t**(1/3)+1e-10
        small = abs(x-2*t) <= t**.16
        values.extend((q,p,density[fine].sum()*density2[fine].sum(),
                       density[small].sum()*density2[small].sum()))
    if report:
        print(f"{t:5d}", *(f"{z:.8f}" for z in values[:4]+values[4:6]))
    return np.array(values)

def direct_pair():
    # Nonfactorized pure states. Compare joint arms directly with the
    # characteristic function, then check a distribution-free aperture bound.
    rng = np.random.default_rng(118)
    N = 23
    _,x = grid(N)
    rel = x[:,None]-x[None,:]
    for _ in range(80):
        t = rng.uniform(3,65)
        a = rng.uniform(-2.5,2.5)
        D = int(rng.integers(1,11))
        inside = (abs(x[:,None])<=D) & (abs(x[None,:])<=D)
        z = rng.normal(size=(N,N)) + 1j*rng.normal(size=(N,N))
        z *= np.exp(-(.04*x[:,None]**2+.03*x[None,:]**2))
        z /= np.linalg.norm(z)
        E = rng.uniform(-np.pi,np.pi,size=(N,N))
        phase = np.exp(-1j*E)
        U = lambda w: np.fft.ifft2(phase*np.fft.fft2(w))
        y = U(z)
        K = np.exp(1j*a*rel/t)
        p = np.linalg.norm(U(z*K)-y*K)**2/4
        p0 = np.sum(abs(z)**2 * np.sin(a*rel/(2*t))**2)
        p1 = np.sum(abs(y)**2 * np.sin(a*rel/(2*t))**2)
        assert abs(np.sqrt(p)-np.sqrt(p1)) <= np.sqrt(p0)+1e-12
        q = np.sum(abs(y[inside])**2)
        assert q <= 1+(a*D/t)**2 - max(0,np.sqrt(p)-np.sqrt(p0))**2+1e-12
    print("80 nonfactorized input and joint evolution checks passed.")

def flat_weights():
    # Branch-dependent orthogonal internal tags. At fixed launch, relative
    # access in sublinear windows should approach the double-flat weight.
    print("T    relative equal bands    with double-flat weight 0.3")
    for t in (64,256,1024,4096):
        k,x = grid(16*t)
        prob = abs(np.fft.ifft(np.exp(-1j*t*dispersions(k)[0])))**2
        rel = np.fft.ifft(abs(np.fft.fft(prob))**2).real
        assert abs(rel.sum()-1.) < 1e-12
        near = abs(x)<=np.sqrt(t)
        print(f"{t:5d} {rel[near].sum():18.8f} {(.3+.7*rel[near].sum()):25.8f}")
    assert rel[near].sum() < .08

def interacting():
    N = 11
    S = np.roll(np.eye(N), 1, axis=0)
    I = np.eye(N)
    T = S+S.T
    free = np.kron(3*I-T,I)+np.kron(I,3*I-.5*T)
    idx = np.arange(N)*(N+1)
    J = np.eye(N*N)[:,idx]
    Q = np.eye(N*N)-J@J.T
    pair = 4*I-1.25*T
    H = Q@free@Q + J@pair@J.T
    trans = np.kron(S,S)
    assert np.all(H@trans == trans@H)
    assert np.all(H@J == J@pair)
    assert np.all(Q@H@J == 0)
    print("Co-located invariant pair and simultaneous translations passed.")
    print("Maximum speeds. Singles 2 and 1, composite 2.5.")

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    direct_pair()
    print("T      matched q   matched p  q(3T^1/3)  q(T^.16)  split q     split p")
    for t in (64,256,1024,4096):
        values = packet(t,16,True)
        other = packet(t,32,False)
        assert max(abs(values-other)) < 1e-9
    print(f"Split asymptotic dark port {np.sin(1/16)**2:.8f}")
    print(f"Matched pair using energies divided by k0 instead {np.sin(1/(4*np.pi))**2:.8f}")
    print("Doubling each periodic cutoff changed packet entries by less than 1e-9.")
    flat_weights()
    interacting()
