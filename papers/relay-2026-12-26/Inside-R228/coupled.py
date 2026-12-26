"""R227. A self-gravitating wave recorder, from evolution to stored phases.
The inverse receives phase windows (one recorded homogeneous ratio and six
standing-wave pairs and registered material labels). No background metric.
"""
import numpy as np
from scipy.integrate import solve_ivp

K=np.array([[1,0,0],[0,1,0],[0,0,1],[1,1,0],[1,0,1],[0,1,1]],float)
unit=np.eye(3)
bare=1.
lam=1.
n0=.5
m=1.
b=.3
freqs=np.vstack((np.zeros((2,3)),K))
X,W=np.polynomial.legendre.leggauss(36)
W=W*(1+np.cos(np.pi*X))/2
assert abs(W.sum()-1)<1.e-13

def join(T,h,L,A,V):
    return np.concatenate(([T],h.ravel(),L.ravel(),A,V))

def split(state):
    return state[0],state[1:10].reshape(3,3),state[10:19].reshape(3,3),state[19:27],state[27:35]

def stress(h,A,V):
    h_inv=np.linalg.inv(h)
    n=n0/np.sqrt(np.linalg.det(h))
    mat2=A@A
    rf=m*n+b*n**(4/3)+lam*n*mat2/2
    pf=b*n**(4/3)/3
    S=(freqs.T*A**2)@freqs
    omega=np.sum((freqs@h_inv)*freqs,axis=1)
    wave=(V@V+bare*mat2+np.trace(h_inv@S))/2
    return h_inv,n,rf,pf,S,omega,wave

def initial():
    A=np.array([1.,.6]+[.4]*6)
    V=A*np.array([.25,-.3]+[0.]*3+[.5]*3)
    _,_,rf,_,_,_,wave=stress(unit,A,V)
    H=np.sqrt((rf+wave)/3)
    return join(0.,unit,unit*H,A,V)

def evolution(t,state):
    T,h,L,A,V=split(state)
    hi,n,rf,pf,S,omega,_=stress(h,A,V)
    theta=np.trace(L)
    dL=hi@S+.5*(rf-pf+bare*(A@A))*unit-theta*L
    dV=-theta*V-(bare+lam*n+omega)*A
    return join(1.,2*h@L,dL,V,dV)/(lam*A[0]**2)

def evolve(lam_step=.01):
    sol=solve_ivp(evolution,(0,.8),initial(),method="DOP853",
                  max_step=lam_step,atol=5e-14,rtol=5e-13,dense_output=True)
    assert sol.success
    for t in np.linspace(0,.8,101):
        T,h,L,A,V=split(sol.sol(t))
        assert min(A)>.05 and min(np.linalg.eigvalsh(h))>.5
        assert np.max(abs(h-h.T))<1e-11 and np.max(abs(h@L-L.T@h))<1e-11
        hi,n,rf,pf,S,omega,wave=stress(h,A,V)
        assert abs((np.trace(L)**2-np.trace(L@L))/2-rf-wave)<1.e-10
        # Ric_TT = -theta_dot - tr(L^2). Check the trace-reversed time equation.
        dL=split(evolution(t,sol.sol(t)))[2]*lam*A[0]**2
        rtt=-np.trace(dL)-np.trace(L@L)
        assert abs(rtt-(V@V-.5*bare*(A@A)+.5*(rf+3*pf)))<1e-10
        # Total energy exchange: U(rho_f)+theta(rho_f+P_f) = lambda n A.V.
        dn=-n*np.trace(L)
        dr=dn*(m+4*b*n**(1/3)/3+lam*(A@A)/2)+lam*n*(A@V)
        assert abs(dr+np.trace(L)*(rf+pf)-lam*n*(A@V))<1e-11
    return sol.sol

def write(forward,ts,step,pos):
    # Simulate 13 physical pointer integrals on a labelled material line.
    samples=(ts[:,None]+step*X[None,:]).ravel()
    assert min(samples)>=0 and max(samples)<=.8
    amps=forward(samples)[19:27].T
    field=np.empty((len(samples),13))
    field[:,0]=amps[:,1]
    field[:,1::2]=amps[:,2:]*np.cos(K@pos+.4)
    field[:,2::2]=amps[:,2:]*np.sin(K@pos+.4)
    phases=step*((field/amps[:,0:1])**2).reshape(len(ts),36,13).transpose(0,2,1)@W
    assert np.min(phases)>=0 and np.max(phases)<np.pi/4
    return -np.sin(phases) # mean sigma_y after the windows close

def read(y,step):
    phi=np.arcsin(-y)
    rates=np.column_stack((phi[:,0],phi[:,1::2]+phi[:,2::2]))/step
    assert np.min(rates)>0
    return np.sqrt(rates)

class NonPositive(Exception):
    pass

def infer_modes(archive):
    # Use one window, no input wave numbers. Recover symmetric dyads
    # from phase contrasts on opposite pairs of labelled material lines.
    u=-np.arcsin(archive)
    z=(u[:,1::2]-u[:,2::2])/(u[:,1::2]+u[:,2::2])
    assert np.min(abs(z[0]))>.05
    cosine=(z[1::2]+z[2::2])/(2*z[0])
    assert np.max(abs(cosine))<1.0001
    proj=(np.arccos(np.clip(cosine,-1,1))/.8)**2
    modes=np.zeros((6,6))
    modes[:,:3]=proj[:3].T
    for j,(a,c) in enumerate([(0,1),(0,2),(1,2)]):
        modes[:,3+j]=proj[3+j]-proj[a]-proj[c]
    assert np.linalg.cond(modes)<10
    return modes

def reconstruct(archive,step,modes,stride=1):
    # Inputs are final pointer means, counter step and inferred dyads.
    power=read(archive,step)**2
    k=stride
    if k>1:
        # Smooth the squared rates with a normalized triangular kernel.
        weights=(k-abs(np.arange(1-k,k)))/k**2
        power=np.column_stack([np.convolve(col,weights,mode="valid") for col in power.T])
    f=np.sqrt(power)
    u=f[k:-k]
    v=(f[2*k:]-f[:-2*k])/(2*k*step)
    w=(f[2*k:]-2*u+f[:-2*k])/(k*step)**2
    assert np.min(abs(v[:,0]))>.05
    drift=-w[:,0]/v[:,0]
    radii=-(w[:,1:]+drift[:,None]*v[:,1:])/u[:,1:]
    entries=np.linalg.solve(modes,radii.T).T
    q=np.zeros((len(radii),3,3))
    q[:,range(3),range(3)]=entries[:,:3]
    for j,(a,c) in enumerate([(0,1),(0,2),(1,2)]):
        q[:,a,c]=q[:,c,a]=entries[:,3+j]
    low=np.min(np.linalg.eigvalsh(q))
    if low<=0:
        raise NonPositive(float(low))
    lapse=np.sqrt(np.linalg.det(q))/abs(v[:,0])
    lapse=lapse/lapse[0]
    spatial=np.linalg.inv(q)*lapse[:,None,None]**2
    return lapse,spatial,q

def evaluate(sol,N,noise=0.,series=False,wide=False):
    h=1/N
    k=max(1,N//32)
    pad=2*k-1
    ts=np.arange(N//8-pad,5*N//8+pad+1)*h
    raw=write(sol,ts,h,np.array([.1,.22,-.27]))
    # Read the centre and twelve offsets in a single completed time bin.
    offsets=np.array([[1,0,0],[0,1,0],[0,0,1],[1,1,0],[1,0,1],[0,1,1]])
    positions=[np.array([.1,.22,-.27])+.4*sign*off for off in offsets for sign in (1,-1)]
    lookup=np.vstack([raw[pad]]+[write(sol,ts[pad:pad+1],h,pos)[0] for pos in positions])
    if noise:
        lookup+=noise*np.cos(1.6*np.arange(13)[:,None]+1.25*np.arange(13)[None,:])
    if noise:
        raw+=noise*np.sin(np.arange(len(ts))[:,None]*2.23+np.arange(13)[None,:]*.87)
    lookup[0]=raw[pad]
    modes=infer_modes(lookup)
    data=raw if wide or pad==1 else raw[pad-1:1-pad]
    lapse,spatial,q=reconstruct(data,h,modes,k if wide else 1)
    if not noise:
        other=write(sol,ts,h,np.array([.43,.06,.29]))
        assert np.max(abs(read(other,h)-read(raw,h)))<5e-14
    truth=sol(ts[pad:-pad])
    exact=1/(lam*truth[19]**2)
    H=truth[1:10].T.reshape(-1,3,3)
    truth_space=H/exact[0]**2
    target=exact/exact[0]
    errors=[np.max(abs(lapse-target)),np.max(abs(spatial-truth_space))]
    if series:
        return np.column_stack((ts[pad:-pad],target,lapse,truth_space[:,0,1],spatial[:,0,1]))
    return *errors,target[-1],lapse[-1]

if __name__=="__main__":
    sol=evolve()
    alt=evolve(.005)
    assert np.max(abs(sol(np.linspace(0,.8,41))-alt(np.linspace(0,.8,41))))<1e-10
    print("101 sampled constraints, Ric_TT, exchange, symmetry and positivity checks passed.")
    print("Counter range [0,0.8], recovered interval [1/8,5/8]. Relative units at 1/8.")
    for noise in (0.,1e-9):
        print("Bounded pointer-mean perturbation",noise)
        for N in (16,32,64,128,256):
            try:
                e,d,t,r=evaluate(sol,N,noise)
            except NonPositive as exc:
                assert noise and N==256
                print('1/256: rejected. Spatial inverse has minimum eigenvalue %.6f'%exc.args[0])
                continue
            print(f"1/{N:3d}: lapse max {e:.7f}, spatial max {d:.7f}, final {r:.7f}, truth {t:.7f}")
        if noise==0:assert e<.001 and d<.003
    print("Same perturbed pointer entries, widening numerical differentiation only.")
    for N in (64,128,256):
        e,d,t,r=evaluate(sol,N,1e-9,wide=True)
        print(f"1/{N:3d}: lapse max {e:.7f}, spatial max {d:.7f}, final {r:.7f}")
        assert e<.02 and d<.06
