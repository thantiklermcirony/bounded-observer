"""Independent staggered whole ring with clock, metric, wave and null carriers."""
import numpy as np
J=65536
h=1/64
r0=1/4096
# Each null stream has positive equal baseline. The clock increment pays extra.
base=h/16
d=1/73.5
def embed(q,u,phi):
    if q==1:s,c=np.sin(u),np.cos(u)
    elif q==0:s,c=u,np.ones_like(u)
    else:
        v=np.sqrt(-q)
        s,c=np.sinh(v*u)/v,np.cosh(v*u)
    return np.stack((s*np.cos(phi),s*np.sin(phi),c+0*phi),axis=-1)
def wave(q,a,b,den):
    v=b-a
    norm=v[:,:,0]**2+v[:,:,1]**2
    if q:norm+=v[:,:,2]**2/q
    assert np.all(norm>=-1e-13)
    return norm*r0**2/(2*den)
def update(q,S,L,R,rho):
    M=(L+R)/2
    if q==0:return (1+rho)*M-rho*S
    def inner(a,b):return a[:,:,2]*b[:,:,2]+q*(a[:,:,0]*b[:,:,0]+a[:,:,1]*b[:,:,1])
    H=np.sqrt(inner(M,M))
    U=M/H[:,:,None]
    Z=inner(U,S)
    return U*(np.sqrt(1-rho*rho*(1-Z**2))+rho*Z)[:,:,None]-rho*S
def arrival(U,k):
    return np.arctan2(U[:,k,1],U[:,k,0])
def trials(q,v,a,forced=None,missing=False):
    count=len(v)
    U=np.zeros((count,19,64,3))
    T=np.zeros((count,19,64))
    F=np.zeros_like(T)
    U[:,0,::2]=embed(q,np.full((count,1),.15),np.zeros((count,32)))
    phi=np.zeros((count,32))
    phi[:,7]=h*a
    U[:,1,1::2]=embed(q,.15+v[:,None]/64.5,phi)
    T[:,1,1::2]=1/64.5
    F[:,1,1::2]=base+.5/64.5+wave(q,U[:,0,::2],U[:,1,1::2],1/64.5)
    f=np.zeros((count,1))
    energy=np.zeros_like(f)
    maxdef=0.
    for n in range(1,18):
        x=np.arange((n+1)%2,64,2)
        il=(x-1)%64
        ir=(x+1)%64
        rm=1/(64+n-.5)
        rp=1/(64+n+.5)
        rho=rp/rm
        S=U[:,n-1,x]
        L=U[:,n,il]
        R=U[:,n,ir]
        N=update(q,S,L,R,rho)
        U[:,n+1,x]=N
        ts=T[:,n-1,x]
        tl=T[:,n,il]
        tr=T[:,n,ir]
        tn=(1+rho)*(tl+tr)/2-rho*ts
        incoming1=(x==8+n-9)[None,:]*(n>9)
        incoming2=(x==8-n+9)[None,:]*(n>9)
        outgoing1=incoming1.copy()
        outgoing2=incoming2.copy()
        if n==9:
            first=arrival(U[:,8],8)
            j=np.rint(first*J/.008) if forced is None else forced
            f=j[:,None]/(4*J)
            energy=d*(f-f**2/2)
            loc=x==8
            assert np.max(abs(tl[:,loc]-tr[:,loc]))<1e-15
            tn[:,loc]-=d*f
            outgoing1[:,loc]=True
            outgoing2[:,loc]=True
        T[:,n+1,x]=tn
        assert np.all(tn>tl) and np.all(tn>tr)
        charge=((2*tn-tl-tr)/rp-(tl+tr-2*ts)/rm+
                f*(outgoing1*1.+outgoing2-incoming1-incoming2))
        assert np.max(abs(charge))<5e-13
        # Left outgoing edge L->N carries the pulse traveling toward -x.
        c1=(tn-tl)**2/(2*rp)+wave(q,L,N,rp)+base+outgoing2*energy
        c2=(tn-tr)**2/(2*rp)+wave(q,R,N,rp)+base+outgoing1*energy
        if missing and n==9:c1-=outgoing2*energy
        left=F[:,n,il]+c1
        right=F[:,n,ir]+c2
        maxdef=max(maxdef,float(np.max(abs(left-right))))
        F[:,n+1,x]=left
        if n==9:
            # Total new costs on both sides agree with the free step there.
            expected=F[:,n,il]+rp/2+wave(q,L,N,rp)+base
            if not missing:assert np.max(abs(left[:,loc]-expected[:,loc]))<5e-15
    if missing:return maxdef
    assert maxdef<3e-13
    last=arrival(U[:,16],0)
    g=F[:,17,1]-F[:,17,63]
    c=np.prod([(64+n)/(64+n+.5) for n in range(10,17)])
    K=d*(1-c)
    H=d*((80.5/73.5)*c*c-1)/2
    signal=(f*(K+H*f)).ravel()
    assert np.max(abs(signal-g))<2.5e-8
    assert np.max(abs(T[:,17,1]-T[:,17,63]+d*c*f[:,0]))<3e-14
    def decode(val):
        v=np.maximum(val,0)
        return .032*np.minimum(.25,2*v/(K+np.sqrt(K*K+4*H*v)))
    if forced is None:
        lo,hi=[(.686,.717),(.534,.558),(.434,.459),(.364,.391)][1-q]
        assert np.all((last-1e-5)/decode(g+5e-7)>lo)
        assert np.all((last+1e-5)/decode(g-5e-7)<hi)
    return first,last,g,signal,decode(g)

def main():
    rng=np.random.default_rng(73919)
    v=np.r_[6,5.94,5.94,6.06,6.06,rng.uniform(5.94,6.06,251)]
    a=np.r_[1,.7,1.3,.7,1.3,rng.uniform(.7,1.3,251)]
    for q in (1,0,-1,-2):
        first,last,g,signal,decoded=trials(q,v,a)
        print("q=%2d, v=6, alpha=1, true turns %.9f %.9f, contrast %.12f, reconstructed %.9f, ratio %.7f"%
              (q,first[0],last[0],g[0],decoded[0],last[0]/decoded[0]))
        for j in (0,1,J//2,J-1):
            trials(q,v,a,np.full(256,j))
        assert trials(q,v,a,np.full(256,J-1),True)>.002
    print('1024 nominal and 4096 forced-output rings. Both geometry routes, clock charge and receipt passed.')
    print('Omitting one outgoing carrier caused a route mismatch above 0.002 in all four model groups.')
main()
