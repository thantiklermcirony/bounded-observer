"""Continuous-time lattice collision. Python 3.10+ and NumPy, no external files."""
import numpy as np

def close(a,b,eps=3e-12):
    assert np.max(np.abs(a-b)) < eps, np.max(np.abs(a-b))

Js, Jf = 0.5, 1.5
I = np.eye(2)
X = I[::-1]
H = np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
a,b = np.sqrt(np.array([Js,Jf])/(Js+Jf))
make = np.array([[a,-b],[b,a]])
Pp,Pm=(I+X)/2,(I-X)/2

def symbol(ks,kf):
    # Branch operators from the assignment to the joint assignment and rail choice.
    w=2*Jf*np.sin(kf)-2*Js*np.sin(ks)
    V=2*(Js+Jf)
    m=[]
    for port in range(2):
        kets=[]
        for coeff,rho,k in [(a,1,ks),(b,-1,kf)]:
            U=Pp+1j*rho*np.exp(1j*k)*Pm
            K=np.diag(U[port,:])
            kets.append(coeff*K)
            restored=H@np.linalg.matrix_power(X,port)@U.conj().T@K@H[:,0]
            close(restored,H[:,0]/np.sqrt(2))
        K=np.vstack(kets)
        F=K.conj().T@K
        close(F,0.5*(I+(-1)**port*np.diag([w,-w])/V))
        m.append(F)
    close(m[0]+m[1],I)
    return m[0][0,0].real

# Fixed total momentum P, amplitudes e^(i P x) f(y-x), cyclic r grid.
# Internal indices in order assignment A, retained flag F, copy G, selector T, partner D.
N=2048
r=np.arange(N)-N//2
q=2*np.pi*np.fft.fftfreq(N)
P=np.pi
E=2*Js*(1-np.cos(P-q))+2*Jf*(1-np.cos(q))
shape=(N,2,2,2,2,2)
cuts=[-120,-80,-40,0,40,80,120]
def on(z,c,axis,U):
    v=np.moveaxis(z,axis,-1)
    idx=r>=c
    v[idx]=v[idx]@U.T

def cx(z,c,control,target):
    v=np.moveaxis(z,[control,target],[1,2])
    idx=r>=c
    v[idx,1]=v[idx,1,::-1].copy()

def paired(z,c,axis,reverse):
    # Shift the negative-X arm, using a returning unused D=1 partner.
    on(z,c,axis,H)
    # On the left of the cut the control basis has not changed.
    # A swap may cross one site to the left. The endpoint basis is arbitrary
    # but fixed by the convention above, and is undone exactly in the inverse.
    v=np.moveaxis(z,axis,1)
    idx=np.flatnonzero(r>=c)
    for rail,(h,phase,rho) in enumerate([(-1,np.exp(1j*P),1),(1,1.,-1)]):
        s=v[:,1,:,:,rail,:]
        def exchange():
            idx2=(idx+h)%N
            old=s[idx,...,0].copy()
            s[idx,...,0]=phase*s[idx2,...,1]
            s[idx2,...,1]=np.conj(phase)*old
        if not reverse:
            s[idx]=s[idx,...,::-1].copy()
            exchange()
            s[idx]*=1j*rho
        else:
            s[idx]*=-1j*rho
            exchange()
            s[idx]=s[idx,...,::-1].copy()
    on(z,c,axis,H)

def V(z,reverse=False):
    y=z.copy()
    if not reverse:
        on(y,cuts[0],4,make)
        paired(y,cuts[1],2,False)
        cx(y,cuts[2],1,2)
        cx(y,cuts[3],2,3)
        paired(y,cuts[4],1,True)
        cx(y,cuts[5],2,1)
        on(y,cuts[5],1,H)
        on(y,cuts[6],4,make.T)
    else:
        on(y,cuts[6],4,make)
        on(y,cuts[5],1,H)
        cx(y,cuts[5],2,1)
        paired(y,cuts[4],1,False)
        cx(y,cuts[3],2,3)
        cx(y,cuts[2],1,2)
        paired(y,cuts[1],2,True)
        on(y,cuts[0],4,make.T)
    return y

def free(z,t=None):
    # Free Hamiltonian if t is omitted. Otherwise use its full exponential.
    d=E if t is None else np.exp(-1j*t*E)
    return np.fft.ifft(np.fft.fft(z,axis=0)*d.reshape(N,1,1,1,1,1),axis=0)

def kinetic(z):
    return V(free(V(z,True)))

def experiment():
    rng=np.random.default_rng(118)
    k=rng.uniform(-np.pi,np.pi,(320,2))
    for ks,kf in k:
        symbol(ks,kf)
    left=symbol(np.pi/2,np.pi/2)
    close(left,0.75)
    print("Both flags and conditional recovery on 320 momentum pairs passed.")
    print(f"At equal central momenta pi/2, first flag on L {left:.3f}, R {1-left:.3f}.")
    z=rng.normal(size=shape)+1j*rng.normal(size=shape)
    z/=np.linalg.norm(z)
    close(V(V(z),True),z)
    close(V(V(z,True)),z)
    diff=kinetic(z)-free(z)
    # A finite cyclic test also has a second, reverse interface at its seam.
    away=np.logical_and.reduce([np.abs(r-c)>10 for c in cuts])
    away &= np.abs(r)<N//2-10
    close(diff[away],0)
    assert np.linalg.norm(diff)>0.01
    assert np.linalg.norm(kinetic(free(z))-free(kinetic(z)))>0.01
    print("Cyclic unitary, local contact support and noncommutation with free energy passed.")
    for t in (75,120,200,320):
        envelope=np.where(abs(q-np.pi/2)<0.40,np.cos(np.pi*(q-np.pi/2)/0.80),0.)
        envelope/=np.linalg.norm(envelope)
        center=np.fft.ifft(envelope*(-1.)**np.arange(N),norm='ortho')
        x=np.zeros(shape,dtype=complex)
        x[:,:,0,0,0,0]=center[:,None]*H[:,0]
        target=np.zeros_like(x)
        target[:,:,0,0,0,0]=x[:,:,0,0,0,0]/np.sqrt(2)
        target[:,:,1,1,0,0]=target[:,:,0,0,0,0]
        initial=free(x,-t)
        exact=V(free(V(initial,True),2*t))
        want=free(target,t)
        close(np.linalg.norm(exact),1.)
        err=np.linalg.norm(exact-want)
        tail=(np.linalg.norm(initial[r>=-130])**2+
              np.linalg.norm(initial[r<-N//2+10])**2+
              np.linalg.norm(want[r<=130])**2+
              np.linalg.norm(want[r>=N//2-10])**2)
        bound=2*np.sqrt(2*tail)
        assert err<bound+1.e-11
        print(f"Flight +/- {t:3d}, state norm error {err:.7f}, endpoint bound {bound:.7f}.")
    # A noncomplementary time-delay example on an incident band at P=pi.
    ks=np.pi-np.array([np.pi/3,np.pi/2])
    kf=np.pi-ks
    filtered=(np.cos(np.pi/6*2*Js*(1-np.cos(ks)))**2+
              np.cos(np.pi/6*2*Jf*(1-np.cos(kf)))**2)/2
    close(filtered,[0.5,0.375])
    best=sum(np.mean(np.sqrt(t))**2 for t in (filtered,1-filtered))
    print(f"Uncompensated delay, equal two-mode best average squared fidelity {best:.9f}.")
    assert best<1

if __name__ == "__main__":
    assert __debug__
    experiment()
