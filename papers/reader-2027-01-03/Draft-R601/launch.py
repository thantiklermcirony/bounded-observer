"""R601. Uniform nonlinear launch. Exact inequalities and independent Fourier diagnostics."""
from fractions import Fraction as Q
import numpy as np
from numpy.fft import fft2,ifft2,fftfreq

def bounds():
    w=Q(9,8)
    t=Q(1,100)
    d=Q(1,500)
    s=Q(1,50)
    j=3*w*t
    x=j*j
    mu=Q(69,64)
    delta=(Q(9,32)+3*d/16)*d
    mud=Q(9,32)+3*d/8
    assert mu-delta>1 and mud<Q('.29')
    assert x/(1-x)<d and 2*x*mud/(1-x)**2<Q('.001')
    # Rho_normal = mu / D - p. Derivative bound on p.
    pd=(2*(1+d)*(Q(5,8)+d)+(1+d)**2)/8
    assert pd<Q('.29')
    density=(delta+mu*d)/(1-d)+pd*d
    assert density<Q('.0035')
    # Linear cos modes and quadratic trace correction in the Wiener algebra.
    A=Q('.014')
    assert A*A>Q(3,2)*(w*t)**2
    rhs=w**2*s/3+w**3*t/2+Q(4,27)*density+Q(2,9)*((A+s)**2+s**2)
    lip=w**2/3+Q(4,9)*(A+2*s)
    assert rhs<Q('.017') and lip<Q('.45')
    # Uniform mean shift and odd residual estimates for 0 < |a| <= 1/1000.
    odd=s/t*Q(1,99)
    assert odd+Q(1,64)<Q(1,25)
    assert (Q(9,4)+s/3)/7<Q(3,8)-Q(1,25)
    cap=Q('.008')
    assert cap*Q(5,4)==t
    assert s*6/cap**2==1875
    assert Q(1875,100000-125)<Q(1,25)
    print('Exact bounds. Weighted scalar radius <= 1/50, Picard image < .017, Lipschitz < .45.')
    print('For 0 < |a| <= .001 mean trace increment > a^2/7 for all 0 < r <= 1.')
    print('Six-tone extension, max radius 5/4. Sum-amplitude launch cap .008. Mean bound through 1e-5.')
    # Limiting launch fundamental in cosine convention, not the final action.
    H=Q(9,8);s=Q(3,4)
    b2=1/(16*H)
    F3=Q(3,2)/H*(b2-Q(3,32)/H)
    G3=Q(3,8)*s/H**3*Q(3,32)
    assert (3*b2,F3,G3)==(Q(1,6),-Q(1,27),Q(1,54))
    print('Limiting mean quadratic and fundamental / folded cubic coefficients:',3*b2,F3,G3)

def solve(r,a,N):
    # Real collocation with odd side lengths. X=r x, Z=4 z.
    ang=2*np.pi*np.arange(N)/N
    C=np.cos(ang)[:,None]
    Z=np.cos(ang)[None,:]
    P=-3*a*r*np.sin(ang)[:,None]
    mu=lambda d:999/1024+(3*d*d-1.5*d+9/64)/16
    D=np.ones_like(C)
    for _ in range(10):
        D=1/np.sqrt(1+(P/mu(D))**2)
    assert np.max(abs(mu(D)**2*(1/D**2-1)-P**2))<2.e-15
    rho=mu(D)/D-D*D*(D-3/8)/8-1
    H=9/8;s=3/4
    kx=(fftfreq(N)*N*r)[:,None];kz=(fftfreq(N)*N*4)[None,:]
    k2=kx*kx+kz*kz
    k2[0,0]=1
    if not r:
        k2[:,0]=1
    mult=np.stack([kx*kx/k2,0*k2,kz*kz/k2,kx*kz/k2])
    if not r:
        mult[0,1:,0]=1
    mult[:3,0,0]=1/3
    def tensor(t):
        x,y,z,u=ifft2(fft2(t)*mult).real
        return x-a*C,y+a*C/2,z+a*C/2,u
    t=np.zeros_like(k2)
    for _ in range(32):
        x,y,z,u=tensor(t)
        t=(rho/3+s*Z*(x-y)-x*y-x*z-y*z+u*u)/(2*H)
    x,y,z,u=tensor(t)
    err=max(abs(2*H*t-s*Z*(x-y)+x*y+x*z+y*z-u*u-rho/3).max(),
            abs(x+y+z-t).max())
    if r:
        ex=ifft2(1j*(kx*fft2(x-t)+kz*fft2(u))).real+P/3
        ez=ifft2(1j*(kx*fft2(u)+kz*fft2(z-t))).real
        err=max(err,abs(ex).max(),abs(ez).max())
    else:
        Y=np.sqrt(a*a/8+np.sqrt(H**4+a**4/64))
        U=Y-H+a*C/2
        E=(U**2-2*H*U)/(2*(H+U))
        side=s*(E-2*U)/(2*H+E)
        err=max(err,abs(x-E+U).max(),abs(y-U).max(),abs(z-U-side*Z).max(),abs(u).max())
    assert err<3.e-13
    if a:
        assert t.mean()>a*a/7
    return np.array([t.mean(),2*np.mean(t*C),4*np.mean(t*C*Z),4*np.mean(u*np.sin(ang)[:,None]*np.sin(ang)[None,:])])

def check(r,N):
    a=.004
    def even_odd(t):
        v=solve(r,t,N)
        w=solve(r,-t,N)
        assert abs(v[0]-w[0])<1.e-14 and abs(v[1:]+w[1:]).max()<1.e-14
        return v
    x=even_odd(a);y=even_odd(2*a)
    leading=(8*x[1:]-y[1:])/(6*a)
    cubic=(y[1:]-2*x[1:])/(6*a**3)
    mean2=(16*x[0]-y[0])/(12*a*a)
    assert abs(leading[1]+.5)<r*r/32+3.e-9
    assert abs(leading[0])<r*r/32+3.e-9
    if not r:
        assert abs(mean2-1/6)<1.e-9
        assert abs(cubic[0]+1/27)<2.e-6 and abs(cubic[1]-1/54)<2.e-6
    return np.r_[mean2,leading[:2],cubic[:2]]

def multitone(a,N):
    # Two axes, two tilted modes and the resonant equality 2+3=5.
    from numpy.fft import fftn,ifftn
    shape=(N,N,21)
    x,y,z=np.meshgrid(*(2*np.pi*np.arange(n)/n for n in shape),indexing='ij',sparse=True)
    k=2*np.pi/26
    q=np.array([[5,0],[0,5],[3,4],[4,-3],[2,0],[3,0]])
    r=k*np.linalg.norm(q,axis=1)
    assert 1.2<r.max()<1.25
    u=np.zeros((6,)+shape)
    jx=np.zeros(shape)
    jy=np.zeros(shape)
    ij=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]
    for i,(m,n) in enumerate(q):
        f=m*x+n*y+.03*i
        J=-3*(a/6)*k*np.sin(f)
        jx+=m*J
        jy+=n*J
        unit=np.array([m,n,0])*k/r[i]
        t=np.eye(3)/2-1.5*np.outer(unit,unit)
        for h,(b,c) in enumerate(ij):
            u[h]+=t[b,c]*(a/6)*np.cos(f)
    mu=lambda d:999/1024+(3*d*d-1.5*d+9/64)/16
    D=np.ones(shape)
    for _ in range(5):
        D=1/np.sqrt(1+(jx**2+jy**2)/mu(D)**2)
    rho=mu(D)/D-D*D*(D-3/8)/8-1
    K=np.meshgrid(*(fftfreq(n)*n*d for n,d in zip(shape,(k,k,4))),indexing='ij',sparse=True)
    d2=sum(h*h for h in K)
    d2[0,0,0]=1
    project=np.array([K[b]*K[c]/d2 for b,c in ij])
    project[:3,0,0,0]=1/3
    make=lambda w:u+ifftn(project*fftn(w),axes=(1,2,3)).real
    def mapping(v):
        X,Y,Z,A,B,C=v
        return (rho/3+.75*(np.cos(z)*(X-Y)+2*np.sin(z)*A)-X*Y-X*Z-Y*Z+A*A+B*B+C*C)/2.25
    w=np.zeros(shape)
    for _ in range(19):
        w=mapping(make(w))
    v=make(w)
    residual=abs(w-mapping(v)).max()
    for j,components in enumerate(((0,3,4),(3,1,5),(4,5,2))):
        div=sum(b*fftn(v[i]) for b,i in zip(K,components))-K[j]*fftn(w)
        mom=ifftn(1j*div).real+([jx,jy,0][j])/3
        residual=max(residual,abs(mom).max())
    assert residual<1.e-12
    assert w.mean()>a*a/(6*7)
    return np.mean(2*w*np.cos(5*x)),w.mean()

def main():
    bounds()
    print('Diagnostic coefficients from two amplitudes. r, mean/a^2, trace linear C,CZ, trace cubic C,CZ')
    for r in [1.,.5,.25,.0625,.015625,.00390625,0.]:
        x=check(r,31)
        y=check(r,63)
        assert abs(x-y).max()<1.e-9
        print('%.8f'%r,*['%.7f'%(v if abs(v)>5.e-8 else 0.) for v in y])
    print('56 real launches, 31 and 63 grids. Hamiltonian, momentum or continued-shape residual < 3e-13.')
    print('Positive and reversed drive symmetry checks passed. These are launch data only.')
    b=.006
    x,y=[multitone(t,45) for t in (b,-b)]
    for t,w in ((b,x),(-b,y)):
        assert max(abs(np.array(w)-np.array(multitone(t,63))))<2.e-13
    assert abs(x[0]+y[0])>1.e-9
    print('Full-torus simultaneous six tones. Two grids, both signs, constraint residuals below 1e-12.')
    print('Central launch trace at mode (5,0). Even and odd parts %.10f %.10f'%((x[0]+y[0])/2,(x[0]-y[0])/2))

if __name__=='__main__':
    main()
