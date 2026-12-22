"""Check the rate filter on matrices with many frequencies, including a rare fast block."""
import numpy as np
from trial import close,n,J,direct,adj,motion,inner,words

def erase(x,i):
    out=np.zeros_like(x,complex)
    ix=[np.array([k for k,w in enumerate(words) if w[i]==a]) for a in range(3)]
    block=sum(x[:,i[:,None],i] for i in ix)/3
    for a in ix:out[:,a[:,None],a]=block
    return out
def noise(x,p):
    for i in range(n):x=p*x+(1-p)*erase(x,i)
    return x
def weights(x):
    out=np.zeros(n+1)
    for mask in range(2**n):
        a=x
        for i in range(n):
            y=erase(a,i)
            a=a-y if mask>>i&1 else y
        out[mask.bit_count()]+=inner(a,a)
    close(out.sum(),inner(x,x))
    return out
def trial(h,b):
    f,_=motion(h)
    reverse=f(J,0)
    D=[inner(reverse,reverse-f(J,r)) for r in (1,2,3)]
    residual=(1+b)**2*D[0]/24-(4+b)**2*D[1]/15+(9+b)**2*D[2]/40
    def diff(s):
        return (4+b)*(f(J,2,s)-reverse)-(1+b)*(f(J,1,s)-reverse)
    R=diff(1);L=-diff(-1)
    B=(R+L)/2;E=(R-L)/2
    spectrum,U=np.linalg.eigh(h)
    gap=spectrum[:,:,None]-spectrum[:,None,:]
    x=gap**2
    block=adj(U)@J@U
    close(B,U@(1j*gap*(2*(b+4)/(4+x)-(b+1)/(1+x))*block)@adj(U))
    close(E,U@((3*x*(b-x)/((1+x)*(4+x)))*block)@adj(U))
    assert inner(E,E)<=12*residual+1e-9
    def estimate(p):return inner(L,noise(R,p))
    z=estimate(.25)-estimate(.5)/2+estimate(1)/16
    v,e=weights(B),weights(E)
    close(z,((.5**np.arange(n+1)-.25)**2)@(v-e))
    outside=v[0]+v[1]+v[3]
    assert outside<=64*z+432*residual+1e-8
    return max(0,residual),outside,64*z+432*residual
if __name__=='__main__':
    rng=np.random.default_rng(206)
    print('Full frequency test: J residual, filtered outside weight, upper bound')
    for a in (0,.001,.1,1):
        r=rng.normal(size=direct.shape)+1j*rng.normal(size=direct.shape)
        v=trial(direct+a*(r+adj(r)),4)
        print('strength %5.3f    %.8f    %.8f    %.8f'%(a,*map(lambda x:max(0,x),v)))
    omega=np.exp(2j*np.pi/3)
    spectator=np.diag([omega**w[2] for w in words])
    raising=np.diag([int(w[0]==1 and w[1]==1) for w in words])@direct[0]
    A=raising@spectator
    fast=A+adj(A)
    V=1j*(fast@J-J@fast)
    close(weights(V[None]),[0,0,0,8/9])
    print('Rare block: upper bound on data distance, fraction of raw derivative weight on three sites')
    for m in (10,100,1000,1000000):
        rate=np.sqrt(m)
        wk=weights(rate*V[None])[3]/m
        frac=wk/(wk+(1-1/m)*8/9)
        close(frac,m/(2*m-1))
        print('%.6f    %.8f'%(1/m,frac))
