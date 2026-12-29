"""R390. Finite internal sign reader. Run on one BLAS thread."""
import itertools as it
import numpy as np
from math import pi

def certificate(d, L, margin, B, m):
    h = 16*L/d
    assert d%4 == 0 and 2*h <= margin
    p = (2*h/margin)**3.5
    alpha = 3*h*m*B
    beta = h*h*m*B*(2/margin + 3*B)
    zeta = (2+20*pi*L/h)*p
    a = alpha+4*p+zeta
    b = beta+alpha*alpha/2+4*p+zeta
    return 2*b + a*a

def signs():
    # Four phase positions at step pi/2. The hidden position is present
    # in both alternatives. Construct the autonomous generator explicitly.
    bits = list(it.product(range(2), repeat=2))
    F = np.array([[(-1)**(a*c+b*d) for c,d in bits] for a,b in bits])/2
    P = np.eye(16).reshape(4,4,4,4).transpose(1,0,2,3).reshape(16,16)
    Z = np.kron(np.eye(4),P)
    projs = [(np.eye(64)+s*Z)/2 for s in (1,-1)]
    for v in (False,True):
        m = np.array([[b+(c+a*d if v else a+c*d) for c,d in bits] for a,b in bits])
        w = [(F * (1j**(m*t)))@F.T for t in range(4)]
        # Free Schrödinger positions are W(t)^dagger on the first carrier.
        J = np.zeros((64,64),complex)
        for t in range(4):
            j = (t+1)%4
            J[16*j:16*j+16,16*t:16*t+16] = np.kron(w[j].conj().T@w[t],np.eye(4))
        powers = [np.linalg.matrix_power(J,j) for j in range(4)]
        assert np.allclose(J@powers[3],np.eye(64))
        H = sum((k-1.5)*sum((1j**(j*k))*powers[j] for j in range(4))/4 for k in range(4))
        if not v:
            R=np.diag([a+b for a,b in bits])
            C=F@np.diag([a*b for a,b in bits])@F.T
            H=np.kron(np.eye(4),np.kron(R,np.eye(4))-np.kron(np.eye(4),C)-0.5*np.eye(16))
        assert np.allclose(H,H.conj().T)
        vals,V = np.linalg.eigh(H)
        assert max(abs(vals)) <= 1.5+1e-11
        def evolve(t):
            return (V*np.exp(-1j*vals*t*pi/2))@V.conj().T
        launch = np.eye(64)[:,:16]/4
        runs = []
        for start in (4,5):
            probs = {}
            for word in it.product(range(2), repeat=3):
                state = launch
                for gap,obs in zip((start,2,2),word):
                    state = projs[obs]@evolve(gap)@state
                probs[word] = np.linalg.norm(state)**2
            assert abs(sum(probs.values())-1)<1e-12
            runs.append(sum(p for w,p in probs.items() if w[0]!=w[2]))
        assert np.allclose(runs,[.25,0 if v else .25],atol=1e-12,rtol=0)
        print("Varying" if v else "Steady","phase-source ideal outer mismatch", *[round(abs(x),9) for x in runs])

def device(d,omega):
    # Continuous clock and 3 persistent records. Unknown source is the
    # 01/10 sector of two qubits, X is its swap, H = omega Z/2.
    # Diagonalize each memory-X block of the full constant Hamiltonian.
    assert d%20==0
    M=d//4
    sites=np.arange(d)
    F=np.exp(2j*pi*sites[:,None]*sites/d)/np.sqrt(d)
    K=(F*(2*pi/20*sites))@F.conj().T
    q0=(np.exp(2j*pi*sites[:,None]*np.arange(M)/d).mean(axis=1))**4
    q0/=np.linalg.norm(q0)
    T=np.linspace(4,5,9)
    bits=np.array(list(it.product(range(2),repeat=3)))
    probs=np.zeros((len(T),8))
    # Uniform two-sector program rounds all three boundaries jointly.
    for side in (0,1):
        wave=np.zeros((8,len(T),2,d,2),complex)
        cuts=np.arange(1,4)*d//20+side
        crossed=(sites[:,None]>=cuts)&(sites[:,None]<3*d//4)
        for j,b in enumerate(bits):
            flip=(crossed@b)%2
            if j==0:
                assert np.all(flip==0)
            for z in (0,1):
                h=K+np.diag(omega/2*(1-2*z)*(1-2*flip))
                vals,V=np.linalg.eigh(h)
                phi=np.exp(-1j*T[:,None]*vals)
                init=q0[:,None]*np.eye(2)[z^flip]
                amplitudes=V@(phi[:,:,None]*(V.conj().T@init))
                for finish in (0,1):
                    wave[j,:,finish,:,:]+=amplitudes*(z^flip==finish)[None,:,None]
        hist=np.einsum("ij,jtlab->tilab",(-1.)**(bits@bits.T)/8,wave)
        probs+=np.sum(abs(hist)**2,axis=(2,3,4))/4
    assert np.max(abs(probs.sum(axis=1)-1)) < 2e-11
    ideal=np.array([np.prod([np.cos(omega/2)**2 if a==b else np.sin(omega/2)**2
                    for a,b in zip(w,w[1:])])/2 for w in bits])
    return max(abs(probs-ideal).sum(axis=1)/2)

if __name__=="__main__":
    signs()
    print("16-step multiples, upper bound for three readings plus any inspections")
    for d in (2**16,2**17,2**18,2**19):
        eps=certificate(d,6*pi,pi/2,3,3)
        print(d,format(eps,".8f"))
    assert eps<0.01
    for w in (pi/3,pi/2):
        print("Same apparatus, splitting/pi",round(w/pi,5))
        for d in (40,80,160,320):
            dist=device(d,w)
            print("levels",d,"max TV over nine inspection times",format(dist,".8f"))
        assert dist<0.02
