"""Check the coefficient intervals and the bound with nonzero commutator."""
from math import sqrt,exp,factorial,ceil,log
from itertools import product
import numpy as np
from records import examples,sq,comm

def terms(H):
    x=np.arange(len(H))
    r=x[:,None]^x[None,:]
    Q=np.diag(1-2*(x&1))
    v=[Q]
    for j in range(1,5):v.append(-1j*comm(H,v[-1])/j)
    U,W,T=[(r==3)*z for z in v[2:]]
    a=sq(U)/len(H)
    b=(2*np.vdot(U,T).real-sq(W))/len(H)
    V=np.diag(H).real
    B=V[x^1]+V[x^2]-V-V[x^3]
    f,g=H[x^1,x],H[x^2,x]
    mu=min(abs(f).min(),abs(g).min())
    assert mu>0
    assert np.linalg.norm(B)/sqrt(len(H))*mu**2<=3*sqrt(abs(b)+4*sqrt(a)/3)+4*sqrt(a)+1e-11
    return a,b

def example(H,h,eps):
    w,V=np.linalg.eigh(H)
    assert max(abs(w))<1+1e-12
    a,b=terms(H)
    y=[];q=[]
    for t in [h,2*h]:
        U=(V*np.exp(-1j*w*t))@V.conj().T
        A=np.diag([1,-1,1,-1])
        mask=(np.arange(4)[:,None]^np.arange(4)[None,:])==3
        obs=np.vdot(U.conj().T@A@U,mask*(U@A@U.conj().T)).real/4
        y.append(obs/t**4)
        q.append((exp(4*t)*(4*t)**8/factorial(8)+eps)/t**4)
    ar=(4*q[0]+q[1])/3
    br=(q[0]+q[1])/(3*h**2)
    def inv(m,n):return (4*m-n)/3,(n-m)/(3*h**2)
    for u,v in product([-1,1],repeat=2):
        est=inv(y[0]+u*eps/h**4,y[1]+v*eps/(2*h)**4)
        assert abs(est[0]-a)<=ar and abs(est[1]-b)<=br
    aa,bb=inv(*y)
    print('true a,b %.7g %.7g | intervals [%.8g, %.8g] [%.8g, %.8g]'%(a,b,aa-ar,aa+ar,bb-br,bb+br))
    return aa>ar or abs(bb)>br

def main():
    for k,(_,H) in enumerate(examples(),1):terms(H/np.linalg.norm(H,2))
    print('mixed difference estimate checked on first pair of',k,'models')
    X=np.array([[0,1],[1,0]])
    x=np.kron(np.eye(2),X);y=np.kron(X,np.eye(2))
    w=np.diag([1,1,-1,-1]);z=np.diag([1,-1,1,-1])
    h=.02
    eps=1e-13
    print('h',h,'illustrative synthetic error',eps)
    assert not example((x+y)/2,h,eps)
    assert example((x@w+y)/sqrt(2),h,eps)
    assert example((sqrt(3)*(x+y)/2+z@w)/2,h,eps)
    print('sufficient independent shots per setting at 99 percent via Hoeffding: %.4g'%(32*log(1600)/eps**2))
    print('a finite bound can still be impractical')
if __name__=='__main__':main()
