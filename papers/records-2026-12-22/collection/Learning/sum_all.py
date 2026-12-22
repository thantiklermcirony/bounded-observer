"""Deterministic integration. Sum the binomial likelihoods as finite Fourier series.
No sampled shots or starting phases enter the result. Floating point throughout.
"""
from test import np,angle,decide,comb,Q,family,bounds,f
from functools import lru_cache
@lru_cache(None)
def lookup(m,grid=512):
    assert grid>4*m
    x=np.arange(m+1)
    c=np.array([float(comb(m,j)) for j in x])
    phase=np.arange(grid)*2*np.pi/grid
    def prob(t):
        p=(1+t[:,None])/2
        return c*p**x*(1-p)**(m-x)
    a,b=prob(np.cos(phase)),prob(np.sin(phase))
    idx=angle(2*x[:,None]-m,2*x[None,:]-m).ravel()
    p=np.array([np.bincount(idx,weights=np.outer(u,v).ravel(),minlength=Q) for u,v in zip(a,b)])
    assert np.max(abs(p.sum(1)-1))<5.e-13
    # response[r,s] = coefficient of exp(i*s*theta) in E exp(i*r*binAngle)
    resp=np.fft.fft(np.fft.ifft(p,axis=1)*Q,axis=0).T/grid
    assert np.max(abs(resp[:,2*m+1:-2*m]))<1.e-12
    return resp
@lru_cache(None)
def kernel(m,weights,grid=512):
    response=lookup(m,grid)
    freq=np.arange(-2*m,2*m+1)
    a,b=freq[:,None],freq[None,:]
    c=-1-a-b
    target=np.zeros(c.shape,complex)
    decision=np.fft.fft(decide(np.arange(Q)))/Q
    for r,w in enumerate(decision):
        if w==0:continue
        l,u,v=(response[(d*r)%Q] for d in weights)
        target+=w*l[a]*u[b]*v[c]
    return np.where(abs(c)<=2*m,target,0.)
def power(z,m):
    u=np.empty((4*m+1,len(z)),complex)
    u[2*m]=1.
    for j in range(1,2*m+1):
        u[2*m+j]=u[2*m+j-1]*z
        u[2*m-j]=u[2*m+j].conj()
    return u
def moment(z,m):
    total=0.
    for start in range(0,len(z),2048):
        a,b,c,d=z[start:start+2048].T
        total+=(power(a*c.conj(),m)*(d*c.conj()))@power(b*c.conj(),m).T
    return total/len(z)
def solve(z,m):
    assert abs(abs(z)-1).max()<1.e-10
    avg=moment(z,m)
    return [.5+.5*np.sum(avg*kernel(m,weights)).real for weights in [(0,-1,2),(1,-3,3),(-1,1,1)]]
def brute(z):
    # Small exact control. Enumerate the 64 ordered strings for six probes.
    import itertools
    phase=z*np.exp(2j*np.pi*np.arange(32)[:,None]/32)
    p=np.stack([phase[:,:3].real,phase[:,:3].imag],axis=-1)
    val=0.
    for bits in itertools.product([-1,1],repeat=6):
        s=np.reshape(bits,(3,2))
        a,b,c=angle(*s.T)
        weight=np.prod((1+p*s)*.5,axis=(1,2))
        val+=np.mean(weight*decide(3*c-3*b+a)*phase[:,3].real)
    return .5+.5*val
def main():
    print('n side m masses upper_AB upper_AC upper_BC steady corrected reverse_error flipped')
    for n,side in [(8,'left'),(8,'right'),(9,'left'),(9,'right')]:
        for m,num in ([(1,65536),(7,65536),(31,65536),(63,65536),(63,131072)] if (n,side)==(8,'left') else [(63,65536)]):
            z,delta=family(n,side,num)
            bound=bounds(z,3*m) # all 6m training probes at the second event, first phase perfect
            score=solve(z,m)
            print(n,side,m,num,f([*bound,*score,1-score[1]]),flush=True)
            if m==1:
                check=z[:17]
                assert abs(solve(check,1)[1]-np.mean([brute(y) for y in check]))<3.e-13
            if m==63:
                assert max(bound)<.525 and score[1]>.78
                assert abs(kernel(m,(1,-3,3))-kernel(m,(1,-3,3),1024)).max()<2.e-13
if __name__=='__main__':main()
