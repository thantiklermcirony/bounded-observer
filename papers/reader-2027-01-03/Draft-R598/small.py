"""Independent small-sector exercise. Eight-bit channel, not an N=10^6 simulation."""
from frame import load,step,CASES
from waves import Waves,Omega
import numpy as np
h=float(step)
m=8
N=40*m
q=np.arange(2,11)
freq=1000*q/N
patt=np.array([1,-1]*(m//2))
A=np.array([6626,1220,6626,0])
delta=np.array([-4,9,-4,0])
def prepare():
    bits=np.array([[(i>>j)&1 for j in range(m)] for i in range(2**m)])
    y=np.zeros((len(bits),N))
    for j in range(N//8):y[:,8*j:8*j+4]=(-1)**j*A
    for i in range(m):
        y[:,40*i:40*i+4]+=(bits[:,i:i+1]-(i%2))*delta[None,:]
    assert np.max(abs(y.sum(axis=1)-(bits.sum(axis=1)-m//2)))==0
    assert set(map(int,np.unique(abs(y))))=={0,1220,1229,6622,6626}
    Y=np.fft.fft(y,axis=1)[:,q]
    f=np.exp(-2j*np.pi*np.outer(np.arange(m),q)/m)
    F=np.exp(-2j*np.pi*np.outer(np.arange(4),q)/N)
    np.testing.assert_allclose(Y,((bits-.5+.5*patt)@f)*(delta@F),atol=1e-9)
    assert np.max(abs(abs(Y[:,q==m]).ravel()-abs(delta@F[:,q==m]).item()*abs(bits.sum(axis=1)-4)))<1e-9
    sector={a:np.flatnonzero(bits.sum(axis=1)==a+4) for a in range(-2,3)}
    rot={0:np.eye(len(sector[0]))}
    for a in [-1,1,-2,2]:
        b=a-np.sign(a)
        dist=abs(bits[sector[b],None,:]-bits[None,sector[a],:]).sum(axis=-1)
        u,s,v=np.linalg.svd((dist==1).astype(float),full_matrices=False)
        assert s.min()>.1
        rot[a]=rot[b]@(u@v)
        np.testing.assert_allclose(rot[a].T@rot[a],np.eye(len(sector[a])),atol=1e-12)
    return Y,sector,rot,bits,f,F
def fidelities(C,L,setup):
    Y,sector,rot,bits,f,F=setup
    factor=2*h*h/N*np.sinc(q/N)**2
    V=factor*C
    B=factor*L
    def quadratic(v):
        return ((f*(v*abs(delta@F)**2))@f.conj().T).real
    t=bits-.5
    H=quadratic(V);b=quadratic(B)
    assert np.linalg.norm(H,2)<.033 and np.linalg.norm(b,2)<.0008
    bias=(b@patt)[0]
    np.testing.assert_allclose(b@patt,bias*patt,atol=1e-13)
    u=abs(Y)**2@B
    u2=np.sum((t@b)*t,axis=1)+bias*(t@patt)
    np.testing.assert_allclose(u-u[0],u2-u2[0],atol=1e-10)
    def kernel(a,k):
        g=abs(Y[a,None,:]-Y[None,k,:])**2@V
        return np.exp(-g+1j*(u[a,None]-u[None,k]))
    result=np.empty((5,5),complex)
    for i,a in sector.items():
        for j,k in sector.items():
            result[i+2,j+2]=np.trace(rot[i]@kernel(a,k)@rot[j].T)/np.sqrt(len(a)*len(k))
    np.testing.assert_allclose(result.diagonal(),1,atol=1e-12)
    assert np.linalg.eigvalsh(result).min()>-1e-11
    single=np.array([s[0] for s in sector.values()])
    cost=V[q==m].item()*abs(delta@F[:,q==m]).item()**2
    cap=np.exp(-cost*(np.arange(5)[:,None]-np.arange(5))**2)
    assert np.all(abs(result)<=cap+2e-11)
    return np.array([kernel(single,single).mean().real,result.mean().real,cap.mean()])
def main():
    setup=prepare()
    rows=load()
    np.testing.assert_allclose(fidelities(np.zeros(9),np.zeros(9),setup),1,atol=1e-12)
    print('Reduced eight-bit channel. Squared entanglement fidelities for five equal sectors.')
    print('Gas   fixed nested strings   common polar recovery  universal alias ceiling')
    for beta in CASES:
        w=Waves(beta)
        c=[];phase=[]
        for l in freq:
            v=w.run(l)
            d=-v[w.n-1].imag
            c.append(Omega/4*np.linalg.norm(v[:-1])**2)
            phase.append(-Omega/2*v[-1].real)
            for b,lo,hi,x,y,minimum,_,maximum,lp in rows:
                if b==beta and lo<=l<=hi:
                    assert x/1e6<d<y/1e6 and minimum<c[-1]*np.sinc(l/1000)**2
                    assert c[-1]<maximum and abs(phase[-1])<lp
        s=fidelities(np.array(c),np.array(phase),setup)
        print('%s %.10f %.10f %.10f'%(beta,*s))
        assert 0<s[0]<s[1]<s[2]<1
    print('54 forward responses checked against continuous enclosures. Noiseless recovery passed.')
if __name__=='__main__':main()
