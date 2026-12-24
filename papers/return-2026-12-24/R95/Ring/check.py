"""Memory ring inversion and explicit failure cases. Units G=c=1 with M factored out."""
import numpy as np
from numpy.polynomial.polynomial import polyval,polyder
pi=np.pi; rng=np.random.default_rng(951)
A=[(6,8),(7,8),(7,9)]; B=[(7,7),(6,9),(8,8)]
def source(i,j,m=.25):
    x,y=i/25,j/25
    ct=1-(x+y-(1-m*m)/2)/(x*y)
    assert abs(ct)<1
    p=np.array([x,0.,0.])
    q=y*np.array([ct,np.sqrt(1-ct*ct),0])
    return np.array([x,y,1-x-y]),np.array([p,q,-p-q])
def rotation():
    Q,R=np.linalg.qr(rng.normal(size=(3,3)))
    Q=Q@np.diag(np.sign(np.diag(R)))
    Q[:,2]*=np.linalg.det(Q)
    return Q
def measure(E,P,w):
    # Direct TT projection followed by two independent transverse readings.
    n=np.stack([w.real,w.imag,np.zeros(len(w))],axis=1)
    e=np.stack([-w.imag,w.real,np.zeros(len(w))],axis=1)
    z=np.array([0,0,1])
    out=np.empty(len(w),complex)
    for i,u in enumerate(n):
        F=P.T@np.diag(1/(E-P@u))@P
        proj=np.eye(3)-np.outer(u,u)
        T=proj@F@proj-proj*np.trace(proj@F)/2
        hplus=z@T@z; hcross=z@T@e[i]
        out[i]=4*w[i]*(hplus-1j*hcross)
    return out
def convert(a):
    return np.array([2*a.real,2*a.imag,1-abs(a)**2])/(1+abs(a)**2)
def solve(w,Y):
    W=w[:,None]**np.arange(7)
    M=np.column_stack([W,-Y[:,None]*W[:,:4]])
    X,_,rank,_=np.linalg.lstsq(M,Y*w**4,rcond=None)
    N=X[:7];D=np.r_[X[7:],1.]
    poles=np.roots(D[::-1])
    # Closest reciprocal-conjugate pair.
    _,i,j=min((abs(poles[i]*poles[j].conjugate()-1),i,j) for i in range(4) for j in range(i))
    photons=[]
    for b in np.delete(poles,[i,j]):
        a=1/b.conjugate()
        res=polyval(b,N)/polyval(b,polyder(D))
        energy=-res*(1+abs(a)**2)/(8*b*(b-a))
        photons.append((energy,convert(a)))
    return photons,np.linalg.cond(M),rank
def residual(pair,E,P):
    def one(k,i):
        v,p=pair[k]
        return max(abs(v-E[i]), np.linalg.norm(p-P[i]/E[i]))
    return min(max(one(0,k),one(1,1-k)) for k in range(2))
if __name__=='__main__':
    w=np.exp(2j*pi*np.arange(11)/11)
    rotations=[rotation() for _ in range(100)]
    data=[]
    for i,j in A+B:
        E,Q=source(i,j)
        for R in rotations:
            P=Q@R
            y=measure(E,P,w)
            a=(P[:,0]+1j*P[:,1])/(E+P[:,2])
            v=sum(2*e/(1+abs(z)**2)*(w-z)*(1+z.conjugate()*w)**2/(1-z.conjugate()*w) for z,e in zip(a[:2],E[:2]))
            t=P[2,0]+1j*P[2,1]
            v+=(t-2*P[2,2]*w-t.conjugate()*w*w)**2/(2*E[2]*w-t.conjugate()*w*w-t)
            assert np.max(abs(v-y))<1e-8
            rec,cond,rank=solve(w,y)
            data.append([residual(rec,E,P),cond,rank])
    r,c,k=np.array(data).T
    print('600 direct TT vs rational ring identities, full rank',sum(k==11))
    for e in (1e-3,1e-6,1e-9):
        print('recover directions and energies within %.0e:'%e,int(sum(r<e)))
    print('condition percentiles 50/90/99:',*['%.3g'%x for x in np.percentile(c,[50,90,99])])
    # No conditioning cuts. Perturb both complex quadratures independently.
    for width in (360,180,60,15):
        angles=2*pi*np.arange(11)/11 if width==360 else np.linspace(-.5,.5,11)*width*pi/180
        w=np.exp(1j*angles)
        for sigma in (0.,1e-8,1e-5,1e-3):
            errors=[]
            for R in rotations:
                E,Q=source(6,9)
                P=Q@R
                v=measure(E,P,w)
                eps=(rng.normal(size=11)+1j*rng.normal(size=11))*sigma
                rec,_,_=solve(w,v+eps)
                errors.append(residual(rec,E,P))
            print('arc %3d deg, sigma %.0e, passes at 0.01 %3d/100, median %.2g'%(width,sigma,sum(t<.01 for t in errors),np.median(errors)))
    # Test the rank when both photons are exactly in the detector plane.
    E,Q=source(6,9)
    w=np.exp(2j*pi*(np.arange(11)+.217)/11)
    yy=measure(E,Q,w)
    _,_,rank=solve(w,yy)
    assert rank<11
    print('two photons exactly in ring plane, rank',rank)
    print('PASS aperture, scale and singularity controls')

    # Conservation reduces the degrees. Recover Y = w P/Q or Y = -2w+w²P/Q.
    rng=np.random.default_rng(952)
    for n0 in (7,9):
        w=np.exp(2j*pi*np.arange(n0)/n0)
        hold=np.exp(2j*pi*(np.arange(19)+.123)/19)
        k=n0-4
        W=w[:,None]**np.arange(5)
        for sigma in (0.,1e-8,1e-5,1e-3):
            errors=[];gains=[];pads=[];conds=[]
            for i,j in A+B:
                E,Q=source(i,j)
                for R in rotations:
                    P=Q@R
                    c=1 if n0==7 else np.exp(2j*pi*rng.random())*10.**rng.uniform(-1,1)
                    y=c*measure(E,P,w)
                    y+=abs(c)*sigma*(rng.normal(size=n0)+1j*rng.normal(size=n0))
                    f=y/w if n0==9 else (y/w+2)/w
                    M=np.column_stack([W[:,:k],-f[:,None]*W[:,:4]])
                    coeff=np.linalg.solve(M,f*w**4)
                    conds.append(np.linalg.cond(M))
                    T=coeff[:k];D=np.r_[coeff[k:],1.]
                    gain=-T[4]/2 if n0==9 else 1
                    gains.append(abs(gain/c-1))
                    N=np.r_[0.,T] if n0==9 else np.r_[0.,np.r_[0.,T,0.]-2*D]
                    pads.append(max(abs(polyval(hold,N)/polyval(hold,D)-c*measure(E,P,hold)))/abs(c))
                    poles=np.roots(D[::-1])
                    _,a,b=min((abs(poles[h]*poles[l].conjugate()-1),h,l) for h in range(4) for l in range(h))
                    photons=[]
                    for root in np.delete(poles,[a,b]):
                        r=1/root.conjugate()
                        res=polyval(root,N)/polyval(root,polyder(D))
                        energy=-res*(1+abs(r)**2)/(8*root*(root-r)*gain)
                        photons.append((energy,convert(r)))
                    errors.append(residual(photons,E,P))
            print('n',n0,'sigma %.0e'%sigma,'passes 1e-2 / 1e-6',sum(x<.01 for x in errors),sum(x<1e-6 for x in errors),'of 600. median condition %.3g'%np.median(conds))
            if not sigma:
                print('max photon error %.3g, relative complex gain error %.3g, held-out max %.3g'%(max(errors),max(gains),max(pads)))
                assert max(errors)<1e-5 and max(gains)<1e-5 and max(pads)<1e-5
    print('PASS 7 calibrated and 9 unknown-gain station inversions, 19 held-out directions per event')
