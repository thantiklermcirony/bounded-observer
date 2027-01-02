"""Travelling qubit, static interactions, no sampled hops."""
from math import sqrt,pi,ceil,cos,sin,comb
import numpy as np
from scipy.special import jv

I=np.eye(2)
Z=np.diag([1.,-1.])
h=(sqrt(2)*np.fliplr(I)+Z)/sqrt(3)
A,B=np.kron(h,I),np.kron(I,h)
t=pi/3

def unit(s,u):
    return cos(u)*I-1j*sin(u)*s*h

def clock(D,gap):
    T=(5+gap)*t
    g=pi/(2*T)
    theta=np.array([.5,1.5,2.5,2.5+gap,3.5+gap,4.5+gap])*t*g
    edges=np.ceil(D*np.sin(theta)**2).astype(int)
    assert min(np.diff(edges))>0
    return T,g,edges

def active(D,a,b,gap,drop,at):
    T,g,edges=clock(D,gap)
    idx=np.arange(1,D+1)
    hop=g*np.sqrt(idx*(D+1-idx))
    gates=np.ones((D,4))
    for i,e in enumerate(edges):
        if i!=drop:gates[e-1]=[1,1,-1,-1] if i<3 else [1,-1,1,-1]
    radius=D*g+2
    F=(a*A+b*B)/radius
    off=gates[:,:,None]*hop[:,None,None]/radius
    def act(v):
        res=F@v
        res[1:]+=off*v[:-1]
        res[:-1]+=off*v[1:]
        return res
    z=radius*T*at
    j=np.arange(ceil(z+16*z**(1/3))+39)
    ck=2*(-1j)**j*jv(j,z)
    w=np.zeros((D+1,4,4),complex)
    w[0]=np.eye(4)
    v=act(w)
    ans=ck[0]/2*w+ck[1]*v
    for c in ck[2:]:
        w,v=v,2*act(v)-w
        ans+=c*v
    u=ans.reshape(-1,4)
    assert np.linalg.norm(u.conj().T@u-np.eye(4))<2.e-10
    if D<=32:
        H=np.kron(np.eye(D+1),F*radius)
        for j in range(D):
            E=np.diag(hop[j]*gates[j])
            H[4*j:4*j+4,4*j+4:4*j+8]=E
            H[4*j+4:4*j+8,4*j:4*j+4]=E
        vals,V=np.linalg.eigh(H)
        assert np.max(np.abs((V*np.exp(-1j*vals*T*at))@V[:4].T-u))<2.e-11
    return ans

def combine(D,a,b,gap=2.,drop=-1,at=1.,region=1):
    T,g,_=clock(D,gap)
    last=active(D,a,b,gap,drop,at)[-region:]
    W=np.kron(unit(a,T*at),unit(b,T*at))
    if at==1.:
        ref=(-1j)**D*W
        overlap=ref.conj().T@last[-1]
    else:
        p=cos(pi*at/2)
        q=-1j*sin(pi*at/2)
        overlap=sum((sqrt(comb(D,k))*p**(D-k)*q**k*W).conj().T@last[k-D-1]
                    for k in range(D+1-region,D+1))
    score=.5*np.eye(4)-a*b*(overlap+overlap.conj().T)/4
    return np.linalg.eigvalsh(score)

signs=[(1,1),(1,-1),(-1,1),(-1,-1)]
def main():
    print('Endpoint test with a fair fallback on every absence')
    print('D    edges                     worst       mixed(min)   best       guaranteed')
    for D in [12,20,32,48,64,96,128,192,256,384,512]:
        T,g,edges=clock(D,2.)
        rows=np.array([combine(D,a,b) for a,b in signs])
        bound=1-min(1.,(6*sqrt(2/3)*sqrt(2*pi)/g)**2/D)
        assert rows.min()>=bound-1e-10
        print('%3d  %-25s  %.8f  %.8f  %.8f  %.6f'%(
            D,' '.join(map(str,edges)),rows.min(),rows.mean(1).min(),rows.max(),bound))
    for gap in [.7,1.,2.,3.8,5.]:
        print('D=96  crossing interval %.2f tau   worst %.8f'%(
            gap,min(combine(96,a,b,gap).min() for a,b in signs)))
    for drop in range(6):
        rows=np.array([combine(64,a,b,drop=drop) for a,b in signs])
        print('D=64  missing contact %d  worst %.8f  mixed average %.8f'%(drop,rows.min(),rows.mean()))
    D=128
    for at in [.90,.95,.98,1.,1.02,1.05,1.10]:
        print('D=128  time %.3f   worst at last site %.8f   worst last three %.8f'%(at,
            *[min(combine(D,a,b,at=at,region=w).min() for a,b in signs)
              for w in [1,3]]))
    print('Full Chebyshev propagation with small-path independent dense check. Numerical.')
if __name__=='__main__':main()
