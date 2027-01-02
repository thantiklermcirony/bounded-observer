"""Independent coordinate Hamiltonian and spatial Ricci check of the fluid. Coordinate chart adapted from R594 rays.py."""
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

def other(bias,k=2,s=0.75,b=45/64,mean=1/16):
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
        D=1/vol
        g=(D-.375)**2
        S+=np.diag(h)*(2*mean*D**2*(D-.375))
        rho=(1+mean*(g-.625**2)+w@E+b*freq)/vol
        assert np.max(np.abs(S-np.diag(S.diagonal())))<1e-10
        assert np.max(np.abs(w@p))<1e-10
        ric=spatial(h,k)
        matter=S.diagonal()+h*(rho-np.trace(S/h))/2
        Kdot=2*K*K/h-theta*K-ric+matter/3
        return np.r_[2*K,Kdot,zdot,Pdot,g]
    y0=np.r_[np.ones(3),H+s,H-s,H,np.zeros(8),p0[:,2],0.]
    def cutoff(t,y):return 1/np.sqrt(y[:3].prod())-.375
    cutoff.terminal=True
    r=solve_ivp(deriv,(0,.5),y0,method="DOP853",events=cutoff,atol=2e-15,rtol=2.5e-14)
    assert r.success and r.status==1
    return r.t[-1],r.y[-1,-1]


from spectrum import witness,phases
from fluid import CASES
def columns(time,offset,p):
    return np.sqrt(p[:,None])*np.exp(-1j*np.outer(offset,time))
def main():
    nodes,wt=witness()
    x=np.array(nodes,float)*1e6
    omega=np.r_[-x[:0:-1],x]
    p=np.r_[np.array(wt[:0:-1],float)/2,float(wt[0]),np.array(wt[1:],float)/2]
    assert len(p)==31 and np.min(p)>0 and abs(p.sum()-1)<1e-14
    rms=np.sqrt(p@omega**2)
    assert abs(p@omega)<1e-8
    a=1/16+omega/320e6
    print('Pressure coefficient extrema %.10f %.10f; frequency RMS %.5f'%(min(a),max(a),rms))
    assert min(a)>0 and max(a)<1/8
    ph=np.array([float(u.mid()) for u in phases()])
    R=columns(ph,omega,p)
    # Polar orthonormalization and completion by SVD.
    U,s,V=np.linalg.svd(R,full_matrices=True)
    basis=np.column_stack((U[:,:6]@V,U[:,6:]))
    adj=basis.conj().T
    assert np.linalg.norm(adj@basis-np.eye(31))<1e-12
    # Store spectral clock in a fixed pointer basis.
    Hamiltonian=(adj*a)@basis
    blank=adj@np.sqrt(p)
    assert np.linalg.norm(Hamiltonian-Hamiltonian.conj().T)<1e-12
    assert abs(blank.conj()@Hamiltonian@blank-1/16)<1e-13
    print('Test of all six in a separate coordinate integrator')
    vals=np.array([other(float(b)) for b in CASES])
    dist=abs(vals[:,1]-ph)
    assert dist.max()<5e-14
    print('Maximum action difference < 5e-14')
    print('bias time action calibrated success     same decoder if dust supplied all reader stress')
    frozen=np.array([other(float(b),mean=0)[1] for b in CASES])
    for j,(b,(t,v)) in enumerate(zip(CASES,vals)):
        score=lambda x:abs((adj@columns([x],omega,p))[j,0])**2
        print('% .6f %.11f %.14f %.12f %.9f'%(b,t,v,score(v),score(frozen[j])))
    for k,s in [(0,.75),(2,0)]:
        z=np.array([other(float(b),k=k,s=s)[1] for b in CASES])
        assert abs(z[0]-z[-1])<1e-13
        print('Zero twist' if not k else 'Zero shear','opposite pure inputs coincide')
    print('Conservative action error 1e-9, failure bound %.9f'%((17.56406e6*1e-9+1e-12)**2))
    print('Full record energies in natural units. Coupling span %.8f of cell mass'%np.ptp(a))
    print('Independent copy count needed for relative pressure RMS <= 1e-4',
          int(np.ceil((rms/(20e6*1e-4))**2)))
    # Controlled dephasing between distinct energy tags, fixed projective decoding.
    incoherent=(abs(adj[:6,:])**2@p).mean()
    assert incoherent<=1/6
    print('Mean correct with fully legible spectral tags %.8f'%(incoherent,))
    print('Best unbiased-prior decision after total dephasing %.8f'%(1/6,))
if __name__=='__main__':main()
