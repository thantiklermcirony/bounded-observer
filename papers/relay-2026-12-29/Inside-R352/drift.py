"""Test the finite-time error bound directly on perturbed Hermitian matrices."""
import numpy as np
from numpy.linalg import norm
from scipy.linalg import expm
if not __debug__:
    raise RuntimeError("Assertions required.")
rng=np.random.default_rng(35227)
m,k=3,4
n=m+k
I=np.eye(n)
a=np.vstack([np.ones(m),np.ones((m,m))+np.eye(m)])
s=len(a)
def cross(H):
    z=H[:m,:m].copy()
    np.fill_diagonal(z,0)
    return z

def bip(V):
    return np.block([[np.zeros((m,m)),V.conj().T],[V,np.zeros((k,k))]])

def values(H):
    d=np.diagonal(H,axis1=1,axis2=2)[:,:m].real
    x=H[:,:,:m]-I[None,:,:m]*d[:,None,:]
    y=H@x-x*d[:,None,:]
    z=H@y-y*d[:,None,:]
    g=norm(x,axis=1)**2
    c=norm(x+x[0],axis=1)**2
    b=norm(y,axis=1)**2/12+g*g/4
    Z=norm(cross(y[0]))**2-4/3*np.vdot(cross(x[0]),cross(z[0])).real
    return d,g,b,c,Z

def bound(g,b,c,Z,L):
    D=(1+a)*g+a*(1+a)*g[0]-a*c
    # Pad for squared norm cancellation. This is a check, not interval arithmetic.
    assert np.min(D)>-1e-10
    D=np.maximum(D,0)+1e-13
    D[0]=0
    E=D.sum(axis=1)**.5
    B=np.zeros((m,m))
    delta=np.zeros(s)
    for j in range(m):
        for i in range(m):
            if j==i:continue
            B[j,i]=min((D[t,i]**.5+D[t,j]**.5)/abs(a[t,i]-a[t,j])
                       for t in range(s) if a[t,i]!=a[t,j])
            delta+=(a[:,i]*B[j,i]+np.sqrt(D[:,i]))**2
    delta=np.sqrt(delta)
    S=g.sum(axis=1)**.5
    u=np.maximum(0,12*b-4*g*g)
    lo=(u/a**2).sum(axis=1)
    up=a**2@u[0]
    M=max(0,max(0,Z-4*delta[0]*L[0]**2*S[0]/3)**.5-L[0]*delta[0])**2
    top=a.max(axis=1)
    J=(L*delta+(S+top*S[0]+L)*E)/a.min(axis=1)
    rb=max(0,(lo[0]**.5+J[0])**2-M)
    Ms=np.maximum(0,np.maximum(0,np.sqrt(up)-top*J[0])**2-top**2*rb)
    R=np.maximum(0,(np.sqrt(lo)+J)**2-Ms)**.5
    R[0]=rb**.5
    return E,delta,R

def run(noise,count):
    worst=0.
    largest=0.
    good=0
    for trial in range(count):
        V=(rng.normal(size=(k,m))+1j*rng.normal(size=(k,m)))/3
        if trial%2==0:V[:,-1]=V[:,0]+.5j*V[:,1]
        H=np.array([bip(V*t)+rng.normal()*I for t in a])
        X=rng.normal(size=H.shape)+1j*rng.normal(size=H.shape)
        H+=noise*(X+X.conj().transpose(0,2,1))/5
        if trial%4==1:
            H[:,m:,m:]+=.17*I[m:,m:]
        d,g,b,c,Z=values(H)
        L=np.ptp(np.linalg.eigvalsh(H),axis=1)
        E,delta,R=bound(g,b,c,Z,L)
        V=H[0,m:,:m]
        target=[bip(V*t) for t in a]
        for t in range(s):
            assert norm(cross(H[t]))<=delta[t]+1e-10
            assert norm(H[t,m:,:m]-V*a[t])<=E[t]+1e-10
            assert norm(H[t,m:,m:]@V-V*d[t])<=R[t]+1e-9
        for T in (.2,1.,3.):
            u=v=I.copy()
            for t,time in zip(rng.integers(s,size=6),T*rng.dirichlet(np.ones(6))):
                u=expm(-1j*time*H[t])@u
                v=expm(-1j*time*target[t])@v
            diff=np.max(abs(abs(u[:m,:m])**2-abs(v[:m,:m])**2))
            budget=min(1,T*max(E+delta)+T*T*.5*a.max()*R.max())
            assert diff<=budget+1e-10
            worst=max(worst,diff)
            largest=max(largest,budget)
            good+=int(budget<1)
    print(f"{noise:7.0e}   {3*count:4d}     {worst:10.3g}     {largest:.5g}       {good}")

def exact():
    V=np.array([[1,1,0],[1,0,1],[0,-1,-1],[0,0,0]],complex)
    H=np.array([bip(V*l)+(t+1)*I for t,l in enumerate(a)])
    d,g,b,c,Z=values(H)
    Y=(12*b-4*g*g)/a**2
    assert np.allclose((1+a)*g+a*(1+a)*g[0]-a*c,0)
    assert abs(Y[0].sum()-Z)<1e-12
    assert np.allclose(Y.sum(axis=1),a**2@Y[0])
    assert np.allclose(Y[1:]-Y[0],3*abs(cross(V.T@V))**2)
    print(f"Shared calibration: Z={Z:.0f}, baseline total={Y[0].sum():.0f}, loaded totals={Y[1:].sum(axis=1).round().astype(int).tolist()}")
    reversed_h=H.copy()
    reversed_h[1,:m,m:]*=-1
    reversed_h[1,m:,:m]*=-1
    _,_,_,other,_=values(reversed_h)
    assert np.allclose((1+a[1])*g[1]+a[1]*(1+a[1])*g[0]-a[1]*other[1],4*g[1])
    print("Hidden sign reversal: velocity residual is exactly four times the loaded loss coefficient.")
    # Same private signals from each launch in its own copy, including switched words.
    full=np.kron(H,np.eye(m))
    names=[j*m+j for j in range(m)]
    perm=names+[q for q in range(n*m) if q not in names]
    clone=full[:,perm,:][:,:,perm]
    u=np.eye(n)
    v=np.eye(n*m)
    for step in range(16):
        t=step%s
        u=expm(-1j*.13*H[t])@u
        v=expm(-1j*.13*clone[t])@v
        assert np.allclose(u.diagonal()[:m],v.diagonal()[:m])
        assert norm(cross(v))<1e-12
    print("Private copies: 16 switched prefixes agree, all named cross transfers vanish.")

exact()
print("3 ports, 4 hidden directions, 6 segments. One quarter have extra hidden detuning.")
print("noise    words   max error      max bound   nonvacuous")
for e in (0,1e-7,1e-5,.001,.03):
    run(e,40)
