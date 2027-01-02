"""R594. Local cubic reader. Python 3.11 and numpy. Run with assertions."""
import itertools as it
from fractions import Fraction as F
from math import comb, pi, prod
import numpy as np

kron=np.kron
I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.])
Y=1j*X@Z
H2=(X+Z)/np.sqrt(2)
Pp,Pm=(I+X)/2,(I-X)/2
J=np.eye(4)
Fflip=kron(X,I)
C=kron(Z,Y)
blank=np.array([1.,0.])
corners=list(it.product((-1,1),repeat=3))
biases=[F(-1),F(-1,3),F(0),F(1,2),F(1)]
a=pi/2
g=.57

def close(x,y,tol=2e-11):
    assert np.max(np.abs(x-y))<tol

def odd(rho):
    b=(rho-rho.conj())/2
    return (b-Fflip@b@Fflip)/2

def gate(rho):
    D=odd(rho)
    e,v=np.linalg.eigh(D)
    q=(v@np.diag(np.where(abs(e)>1e-10,np.sign(e),0.))@v.conj().T)
    P=q@q
    A=kron(J-P,H2)+kron(P,Pp)
    B=kron(q,Pm)
    close(q.conj(),-q)
    close(Fflip@q@Fflip,-q)
    close(A.conj(),A)
    close(B.conj(),-B)
    close(A@B,0.)
    close(A@A+B@B,np.eye(8))
    close(np.trace(q@rho),abs(e).sum())
    return A,B,abs(e).sum()

def twirl(rho,b):
    # Keep the actual direction rather than reducing it to the two sign classes.
    out=np.zeros((32,32),complex)
    for rev,flip in it.product((0,1),repeat=2):
        r=rho.conj() if rev else rho
        if flip:r=Fflip@r@Fflip
        out+=kron(np.diag([(1+b*prod(p)*(-1)**(rev+flip))/8 for p in corners]),r)/4
    return out

def clock(L,A,B,s):
    c=g*np.sqrt(np.arange(1,L+1)*np.arange(L,0,-1))/L
    M=np.diag(c,1)+np.diag(c,-1)
    path=kron(M,np.eye(8,dtype=complex))
    path[:8,8:16]=path[8:16,:8]=c[0]*(A+s*B)
    return g*np.eye(len(path))-path

def checks():
    rng=np.random.default_rng(594)
    refs=[J/4,(J+C)/4,(J-C)/4,kron((I+Z)/2,I/2),kron(I/2,(I+Y)/2),
          kron((I+.6*Z)/2,(I-.7*Y)/2)]
    for r in range(1,5):
        for _ in range(4):
            V=rng.standard_normal((4,r))+1j*rng.standard_normal((4,r))
            refs.append(V@V.conj().T/np.vdot(V,V))
    for j,rho in enumerate(refs):
        A,B,k=gate(rho)
        if j<6:close(k,[0,1,1,0,0,.42][j])
        for b in map(float,biases):
            sigma1,sigma2=twirl(rho,b),twirl(rho,-b)
            p=.5+.25*abs(np.linalg.eigvalsh(sigma1-sigma2)).sum()
            close(p,(1+abs(b)*k)/2)
            sign=0.
            for v in corners:
                W=A+prod(v)*B
                z=np.trace(kron(J,Z)@W@kron(rho,np.outer(blank,blank))@W.conj().T)
                close(z,prod(v)*k)
                sign+=z*(1+b*prod(v))/8
            close(sign,b*k)
    print(len(refs)*len(biases),'input twirls and optimal record probabilities matched')
    print('reference contrast 0 without either mark, 0.42 product, 1 correlated with mixed marginals')
    for rho in [refs[0],refs[1],refs[7],refs[-1]]:
        A,B,k=gate(rho)
        # Use every stage and instrument sublevel.
        for L,s in it.product((1,2,5,8),(-1,1)):
            T=clock(L,A,B,s)
            e,V=np.linalg.eigh(T)
            close(e,np.repeat(np.linspace(0.,2*g,L+1),8))
            close((T@T)[:8,:8]-g*g*np.eye(8),g*g/L*np.eye(8))
            W=A+s*B
            hist=np.vstack([(np.eye(8) if j==0 else W)*np.sqrt(comb(L,j)/2**L)
                            for j in range(L+1)])
            close(T@hist,0.)
            close(hist.conj().T@hist,np.eye(8))
            for u in (-pi/2,-.78,0.,.39,pi/2,pi):
                U=V@np.diag(np.exp(-1j*e*u*L/g))@V.conj().T[:,:8]
                for j in range(L+1):
                    alpha=np.sqrt(comb(L,j))*(1j*np.sin(u))**j*np.cos(u)**(L-j)
                    close(U[8*j:8*j+8],np.exp(-1j*L*u)*alpha*(np.eye(8) if j==0 else W))
                close(1-np.vdot(U[:8],U[:8])/8,1-np.cos(u)**(2*L))
    print('32 clock Hamiltonians, 192 evolutions, spectra, variances and stationary histories matched')

def step(x,axis,k):
    return np.roll(x,-k,axis=axis)

def bonds(x,A,B):
    # Field shape [N,N,N,stage,reference times meter]. L=1.
    z=x
    out=(2+g)*x
    for i in range(3):
        out-=(step(x,i,1)+step(x,i,-1))/(2*pi)
        out-=(1/3-1/pi)*(step(x,i,2)+2*x+step(x,i,-2))/4
        z=(step(z,i,1)-step(z,i,-1))/(2j)
    out-=g*(x[:,:,:,::-1]@A.T+z[:,:,:,::-1]@B.T)
    return out

def rotate(x,perm,d):
    r=x.transpose((*perm,3,4))
    for i,v in enumerate(d):
        if v==-1:r=np.take(r,(-np.arange(len(x)))%len(x),axis=i)
    return r@kron(Fflip,I).T if prod(d)<0 else r

def lattice():
    rng=np.random.default_rng(1594)
    A,B,_=gate((J+C)/4)
    def op(x):return bonds(x,A,B)
    def rand():
        x=rng.normal(size=(4,4,4,2,8))+1j*rng.normal(size=(4,4,4,2,8))
        return x/np.linalg.norm(x)
    x,y=rand(),rand()
    h=op(x)
    close(np.vdot(y,h),np.vdot(op(y),x))
    close(h.conj(),op(x.conj()))
    for i in range(3):close(step(h,i,1),op(step(x,i,1)))
    for perm,d in it.product(it.permutations(range(3)),corners):
        close(rotate(h,perm,d),op(rotate(x,perm,d)))
    print('real-space Hamiltonian checked under 48 cube symmetries, translations and time reversal')
    idx=np.indices((4,4,4))
    for v in corners:
        wave=np.exp(1j*a*sum(idx[i]*v[i] for i in range(3)))/8
        r=np.array([1,1j,0,0])/np.sqrt(2)
        psi=wave[...,None,None]*kron(blank,kron(r,blank)).reshape(2,8)
        close(np.vdot(psi,op(psi)),2+g)
        close(np.vdot(op(psi),op(psi))-(2+g)**2,g*g)
        for pm in (-1,1):
            t=pm*pi/(2*g)
            term=psi.copy()
            total=psi.copy()
            for k in range(1,36):
                term=(-1j*t/k)*(op(term)-(2+g)*term)
                total+=term
            close(total,1j*pm*wave[...,None,None]*kron(X@blank,kron(r,blank if prod(v)>0 else X@blank)).reshape(2,8))
    print('16 direct lattice evolutions of 1024 amplitudes matched the complete returned momentum and tag record')
    for N in (4,8,12,16):
        for q in it.product(range(N),repeat=3):
            w=np.asarray(q)*2*pi/N
            c=np.cos(w)
            energy=2-sum(c/pi+(1/3-1/pi)*c*c)
            T=clock(1,A,B,np.prod(np.sin(w)))
            assert min(np.linalg.eigvalsh(T))>=-1e-10 and energy>=1-1e-10
            if np.max(abs(c))<1e-10:
                close(energy,2.)
                close(a*np.sin(w)*(1/pi+2*(1/3-1/pi)*c),np.sin(w)/2)
    print('6400 momentum blocks checked for positive energy and shell kinematics')
    for d in np.linspace(.001,.4,40):
        s=np.cos(a*d)**3
        for sign in (-1,1):
            e,V=np.linalg.eigh(clock(1,A,B,s*sign))
            U=V@np.diag(np.exp(-1j*e*pi/(2*g)))@V.conj().T
            z=U@kron(blank,kron(r,blank))
            miss=np.vdot(z[:8],z[:8]).real
            wrong=np.linalg.norm(z[8+int(sign>0)::2])**2
            y=np.sin(pi*s/2)
            close(miss,(1-y*y)/2)
            close(wrong,(1-y)**2/4)
            h=1.5*(a*d)**2
            assert miss<=pi**2*h*h/8+1e-12 and wrong<=pi**4*h**4/256+1e-12
    print('80 detuned readings matched the missed-flag and wrong-answer bounds')

def sampling():
    counts=[]
    for b in biases:
        weights=[6*(1+b*prod(v)) for v in corners]
        assert sum(weights)==48 and all(w.denominator==1 for w in weights)
        for i,j in it.product(range(3),repeat=2):
            assert sum(v[i]*w for v,w in zip(corners,weights))==0
            assert sum(v[i]*v[j]*w for v,w in zip(corners,weights))==48*int(i==j)
        counts.append(int(sum(w for v,w in zip(corners,weights) if prod(v)>0)))
    assert counts==[0,16,24,36,48]
    print('48-particle zero-momentum populations, plus counts',counts)
    for n in range(49):
        p=F(sum(max(comb(K,r)*comb(48-K,n-r) for K in counts) for r in range(n+1)),5*comb(48,n))
        assert (p==1)==(n>=41)
        if n in [1,8,16,24,32,40,41]:print('tags',n,'five-way equal-prior success %.10f'%float(p))
    print('zero-error identification for all five iff 41 or more tag signs are read')

def station():
    N=4
    k=N**3
    coords=np.array(list(it.product(range(N),repeat=3)))
    waves=np.exp(1j*a*coords@np.array(corners).T)/np.sqrt(k)
    signs=np.array([prod(v) for v in corners])
    odd=(waves*signs)@waves.conj().T/8
    rng=np.random.default_rng(385)
    for _ in range(80):
        ids=rng.permutation(k)[:rng.integers(1,k+1)]
        n=np.bincount((coords[ids]%2)@np.array([1,2,4]),minlength=8)
        vis=np.sum(np.sqrt(n*n[::-1]))/k
        close(abs(np.linalg.eigvalsh(odd[np.ix_(ids,ids)])).sum(),vis)
        assert vis<=len(ids)/k+1e-12
    print('80 spatial masks matched the parity-pair bound')
    H0=2*np.eye(k)
    for i in range(3):
        T=np.roll(np.eye(k).reshape((N,N,N,k)),1,axis=i).reshape(k,k)
        B=(T+T.T)/2
        H0-=B/pi+(1/3-1/pi)*B@B
    close(H0@waves,2*waves)
    ids=np.where(np.max(coords,axis=1)<2)[0]
    R=np.diag(np.isin(np.arange(k),ids)*1.)
    K=k*R@odd@R
    close(K@K,R)
    close(K@waves,R@(waves*signs))
    f=8/k
    # Work in reference sector Q=+1 and station position 0. Other positions translate.
    W=np.eye(2*k)-kron(R-K,Pm)
    close(W@W,np.eye(2*k))
    item=kron(kron(waves,blank[:,None]),blank[:,None])
    control=kron(np.eye(k),kron(X,I))-kron(R-K,kron(X,Pm))
    close(control@control,np.eye(4*k))
    C0=kron(H0,np.eye(4))
    def obs(U,speed):
        close(U.conj().T@U,np.eye(8))
        vec=U.reshape(k,2,2,8)
        prob=(abs(vec[:,:,1,:])**2).sum((0,1))
        E=(U.conj()*(C0@U)).sum(0).real
        if speed is not None:
            Ec=speed*(1-(U.conj()*(control@U)).sum(0).real)
            close(E+Ec,np.full(8,2+speed),tol=1e-9)
        recoil=1-(abs(np.einsum('xi,xuji->uji',waves.conj(),vec))**2).sum((0,1))
        for arr in [prob,E,recoil]:
            for s in [-1,1]:close(arr[signs==s],arr[signs==s][0])
        close(prob[signs==1],0)
        close(recoil[signs==1],0)
        close(E[signs==1],2)
        return prob[0],recoil[0],E[0]-2
    lim=obs(control@item,None)
    close(np.array(lim),np.array([f,2*f*(1-f),-(1-3/pi)*f]))
    print('station strength | opposite hit | momentum changed | source energy change')
    for speed in [2,8,32,128]:
        E,V=np.linalg.eigh(C0-speed*control)
        for t in (-pi/(2*speed),pi/(2*speed)):
            u=V@(np.exp(-1j*t*E)[:,None]*(V.conj().T@item))
            hit,recoil,de=obs(u,speed)
            assert hit>=f*(1-np.sqrt(2)/speed)**2
        print('%3d %.9f %.9f %+.9f'%(speed,hit,recoil,de))
    print('lim %.9f %.9f %+.9f'%lim)
    # Translation-invariant initial heavy station. Test momentum
    # pairing by joint FFT of the exact evolved state for one input.
    data=u[:,0].reshape(N,N,N,2,2)
    joint=np.empty((N,N,N,N,N,N,2,2),complex)
    for j,y in enumerate(coords):
        joint[tuple(y)]=waves[j,0]*np.roll(data,tuple(y),axis=(0,1,2))
    power=(abs(np.fft.fftn(joint,axes=range(6),norm='ortho'))**2).sum((6,7)).reshape(k,k)
    ok=np.all((coords[:,None,:]+coords[None,:,:]-corners[0])%N==0,axis=2)
    close(power[~ok].sum(),0)
    close(power[1:].sum(),recoil)
    print('joint lattice Fourier transform confirmed the compensating station momentum')
    # Give the station its own kinetic energy. Use fixed total momentum v.
    alpha=1/6
    v=corners[0]
    Tmat=[np.roll(np.eye(k).reshape(N,N,N,k),1,axis=i).reshape(k,k) for i in range(3)]
    D=alpha*sum(np.eye(k)-(np.exp(1j*a*v[i])*Tmat[i]+np.exp(-1j*a*v[i])*Tmat[i].T)/2 for i in range(3))
    close(D@waves[:,0],0)
    D0=kron(D,np.eye(4))
    z=control@item[:,0]
    close(np.vdot(z,D0@z),3*alpha*f)
    print('mobile station | opposite hit | kinetic energy gained | source energy change')
    for speed in (4,16,64,256):
        L=C0+D0-speed*control
        e,V=np.linalg.eigh(L)
        for t in (-pi/(2*speed),pi/(2*speed)):
            z=V@(np.exp(-1j*t*e)*(V.conj().T@item[:,0]))
            close(np.vdot(z,L@z),2.,tol=2e-9)
            hit=np.linalg.norm(z[1::2])**2
            gain=np.vdot(z,D0@z).real
            de=np.vdot(z,C0@z).real-2
            assert hit>=f*(1-np.sqrt(2)*(1+6*alpha)/speed)**2 and gain>0
        print('%3d %.9f %+.9f %+.9f'%(speed,hit,gain,de))
    print('lim %.9f %+.9f %+.9f'%(f,3*alpha*f,lim[2]))
    data=z.reshape(N,N,N,2,2)
    for j,y in enumerate(coords):
        joint[tuple(y)]=waves[j,0]*np.roll(data,tuple(y),axis=(0,1,2))
    power=(abs(np.fft.fftn(joint,axes=range(6),norm='ortho'))**2).sum((6,7)).reshape(k,k)
    close(power[~ok].sum(),0)
    close(power.sum(1)@(alpha*(1-np.cos(coords*2*pi/N)).sum(1)),gain)
    print('joint Fourier energy matched relative-frame kinetic operator')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('keep assertions enabled')
    checks()
    lattice()
    sampling()
    station()
