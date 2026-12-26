"""A rank-one control. Compute every response from the full Hermitian Hamiltonian."""
import numpy as np
from fractions import Fraction as F
from math import prod

rng=np.random.default_rng(196040)
def close(a,b):
    assert np.allclose(a,b,rtol=5.e-10,atol=5.e-10),(a,b)
def sample(K,v,e,z):
    H=np.zeros((len(v)+1,)*2,dtype=complex)
    H[0,0]=e
    H[1:,1:]=K
    H[1:,0]=v
    H[0,1:]=v.conj()
    w,U=np.linalg.eigh(H)
    weights=np.abs(U[0])**2
    return sum(weights/(z-w)),w,weights

for k in range(180):
    n=rng.integers(1,19)
    J=(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))/np.sqrt(n)
    K=(J+J.conj().T)/2
    v=(rng.normal(size=n)+1j*rng.normal(size=n))*.28
    e,x=rng.normal(size=2)
    eta=rng.uniform(.05,.7)
    z=x+1j*eta
    a,W=np.linalg.eigh(K)
    nu=np.abs(W.conj().T@v)**2
    G,w,b=sample(K,v,e,z)
    G2,w2,b2=sample(K,v,e+.4,z)
    X=sum(nu/((a-x)**2+eta**2))
    close(1/G,z-e-sum(nu/(z-a)))
    close(1/G-1/G2,.4)
    close(X,(1/G).imag/eta-1)
    peak=1/(1+X)
    tuned,Gw,Gb=sample(K,v,e+(1/G).real,z)
    close(-eta*tuned.imag,peak)
    assert -eta*G.imag<=peak+1.e-10
    # A finite, exponentially weighted time integral, analytically integrated.
    T=4/eta
    approx=sum(b*(1-np.exp(1j*(z-w)*T))/(z-w))
    assert eta*abs(G-approx)<=np.exp(-4)+1.e-10
    # Independently check the derivative of a line in a discrete spectral gap.
    j=np.argmax(b)
    h=1.e-5
    yp=sample(K,v,e+h,z)[1][j]
    ym=sample(K,v,e-h,z)[1][j]
    assert abs((yp-ym)/(2*h)-b[j])<1.e-6
    close(1/(1+sum(nu/(w[j]-a)**2)),b[j])
print("180 full Hamiltonians. Response ceiling attained, determinant-free readout and line slopes checked.")

for n in [1,2,3,8,19,41]:
    for _ in range(32):
        x=rng.uniform(-2,2,37)
        nu=rng.uniform(size=37)
        left,right=sorted(rng.uniform(-2,2,2))
        W=right-left
        eta=W/(2*n)
        E=left+(np.arange(n)+.5)*W/n
        X=np.sum(nu[:,None]/((x[:,None]-E)**2+eta**2),axis=0)
        p=np.min(1/(1+X))
        mass=nu[(x>=left)&(x<=right)].sum()
        assert p*mass<=W**2*(1-p)/(2*n)+1.e-10
        # Prediction from a fixed setting with bounded complex observational error.
        z=E+1j*eta
        G=1/(z-.2-np.sum(nu[:,None]/(z-x[:,None]),axis=0))
        err=.01*abs(G)
        obs=G+err*np.exp(1j*rng.uniform(size=n)*6)
        r=err/(abs(obs)*(abs(obs)-err))
        assert np.all(np.abs(1/obs-1/G)<=r+1.e-10)
print("192 interval covers and inverse-response error checks passed.")

# Exact alternate baths with positive residues. Probe at z = i*j.
def inverse_parts(pairs,j):
    return (sum(-v*b/(b*b+j*j) for b,v in pairs),
            sum(-v*j/(b*b+j*j) for b,v in pairs))
for n in range(1,11):
    poles=range(1,2*n+1)
    for known in [False,True]:
        count=n-int(known)
        w={b:F(prod(b*b+j*j for j in range(1,count+1)),
               prod(b-c for c in poles if c!=b)) for b in poles}
        plus=[(b,v) for b,v in w.items() if v>0]
        minus=[(b,-v) for b,v in w.items() if v<0]
        assert len(plus)==len(minus)==n
        for j in range(1,count+2):
            r,s=inverse_parts(plus,j)
            x,y=inverse_parts(minus,j)
            same=(r-x==0 if known else r-x==-1) and s==y
            assert same==(j<=count)
print("20 exact pairs of positive spectra imitate all probes through the last insufficient count.")

# Continuous uniform band, half-width one and density gamma.
gamma=.08
for n in (1,3,10,30,100,1000):
    eta=1/n
    x=-1+(np.arange(n)+.5)*2/n
    X=gamma*(np.arctan((1-x)/eta)+np.arctan((1+x)/eta))/eta
    p=1/(1+X.max())
    cap=1/(1+gamma*n)
    assert p <= cap+1e-12
    print("N=%4d. Best worst-cell score %.7f. Mass-only ceiling %.7f."%(n,p,cap))
