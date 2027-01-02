"""Independent coordinate Hamiltonian and spatial Ricci check of the signal."""
from itertools import product
from pathlib import Path
import re
import numpy as np
from scipy.integrate import solve_ivp

def spatial(h,k):
    # Evaluate the metric at z=0. The coframe rotation gives the two derivatives.
    g=np.array([[0,k,0],[-k,0,0],[0,0,0.]])
    u=np.diag(h)
    v=u@g-g@u
    a=v@g-g@v
    G=np.zeros((3,3,3));Gz=np.zeros_like(G)
    for l,i,j in product(range(3),repeat=3):
        G[l,i,j]=((i==2)*v[l,j]+(j==2)*v[l,i]-(l==2)*v[i,j])/(2*h[l])
        Gz[l,i,j]=((i==2)*a[l,j]+(j==2)*a[l,i]-(l==2)*a[i,j])/(2*h[l])
    Gz-=np.einsum('kl,lij->kij',v/h[:,None],G)
    ric=Gz[2]-np.outer(np.einsum('kik->i',Gz),[0,0,1])
    ric+=np.einsum('kkl,lij->ij',G,G)-np.einsum('kjl,lik->ij',G,G)
    assert np.linalg.norm(ric-np.diag(ric.diagonal()))<1e-11
    return ric.diagonal()

def other(bias,k=2,s=0.75,b=45/64):
    p0=np.array(list(product([-1.,1.],repeat=3)))
    w=(1+bias*p0.prod(axis=1))/2
    H=np.sqrt((s*s+(9+b)/3)/3)
    def deriv(t,y):
        h,K=y[:3],y[3:6]
        theta=sum(K/h);vol=np.sqrt(h.prod())
        z,P=y[6:14],y[14:22]
        # Canonical px and py constant at their initial values on rays launched at z=0.
        c=np.cos(k*z);sn=np.sin(k*z)
        X=c*p0[:,0]+sn*p0[:,1];Y=-sn*p0[:,0]+c*p0[:,1]
        p=np.stack([X,Y,P],axis=1)
        E=np.sqrt(1+(p**2/h).sum(axis=1))
        zdot=P/(h[2]*E)
        Pdot=-k*(X*Y/h[0]-Y*X/h[1])/E
        freq=1/np.sqrt(h[2])
        S=((p.T*(w/E))@p+np.diag([0.,0.,b*freq*h[2]]))/vol
        rho=(1+w@E+b*freq)/vol
        assert np.max(np.abs(S-np.diag(S.diagonal())))<1e-10
        assert np.max(np.abs(w@p))<1e-10
        ric=spatial(h,k)
        matter=S.diagonal()+h*(rho-np.trace(S/h))/2
        Kdot=2*K*K/h-theta*K-ric+matter/3
        return np.r_[2*K,Kdot,zdot,Pdot,freq]
    y0=np.r_[np.ones(3),H+s,H-s,H,np.zeros(8),p0[:,2],0.]
    r=solve_ivp(deriv,(0,.25),y0,method='DOP853',atol=2e-14,rtol=2e-13)
    assert r.success
    h=r.y[:3,-1]
    return 1/np.sqrt(h.prod()),1/np.sqrt(h[2]),r.y[-1,-1]

def main():
    content=Path(__file__).with_name('helix.txt').read_text(encoding='utf8')
    print('bias    volume inverse     frequency      signal displacement')
    for j in range(5):
        bounds=re.findall(r'\[(\d+),(\d+)\]',content.splitlines()[j+1])
        val=other((j-2)/2)
        assert len(bounds)==3 and all(int(x)/1e24<t<int(y)/1e24 for t,(x,y) in zip(val,bounds))
        print('%4.1f   %.11f    %.11f    %.11f'%((j-2)/2,*val))
    print('Independent coordinate evolution inside all fifteen enclosures')
    x,y=re.search(r'Extra bias -1/3 \[(\d+),(\d+)\]',content).groups()
    extra=other(-1/3)[2]
    assert int(x)/1e24<extra<int(y)/1e24
    print('Additional -1/3 phase inside enclosure %.11f'%extra)
    for kw in (dict(s=0.,b=153/64),dict(k=0)):
        assert np.max(abs(np.array(other(-1,**kw))-other(1,**kw)))<1e-11
    print('Opposite-sign equalities at zero shear or zero twist confirmed')
    b0=np.array([other(i/2,b=0)[2] for i in range(-2,3)])
    b1=np.array([other(i/2)[2] for i in range(-2,3)])
    print('If beam energy omitted, H adjusted, minimum displacement shift %.9f'%min(abs(b0-b1)))
if __name__=='__main__':main()
