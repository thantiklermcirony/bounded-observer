"""R481. Explicit adversary and decoders, numerical cross-check only."""
import numpy as np
from math import pi,ceil
from itertools import combinations

def adj(a):return a.conj().T

def kill(angles):
    w=np.ones(1)
    for a,b in combinations(angles,2):
        d=abs(np.angle(np.exp(1j*(a-b))))
        if abs(d-pi)<1e-12:u=np.array([.5,.5])
        else:
            j=ceil(pi/d)
            u=np.zeros(j+1)
            u[[0,j-1,j]]=np.sin([d,-j*d,(j-1)*d])
            assert min(u)>-1e-12
            u=np.maximum(0,u)
            u=u/u.sum()
        w=np.convolve(w,u)
    v=np.exp(1j*np.outer(angles,np.arange(len(w))))
    assert np.max(abs((v*w)@adj(v)-np.eye(len(angles))))<1e-11
    return w

def compare(rng,d,lens):
    dim=sum(lens)
    J=np.linalg.qr(rng.normal(size=(dim,d))+1j*rng.normal(size=(dim,d)))[0]
    angles=np.array([0.13,0.93,2.78,4.52][:len(lens)])
    w=kill(angles)
    f=p=g=0.
    decoder=[]
    for sl in np.split(np.arange(dim),np.cumsum(lens)[:-1]):
        b=J[sl]
        u,s,v=np.linalg.svd(b,full_matrices=False)
        e=adj(b)@b
        t=np.linalg.eigvalsh(e)
        assert min(t)>-1e-13
        left=adj(v)@adj(u)
        assert np.max(abs(adj(left@b)@(left@b)-e))<1e-12
        f+=sum(np.sqrt(np.where(t>1e-13,t,0)))**2/d**2
        h=(s[-1] if len(sl)>=d else 0)
        filt=h*np.linalg.pinv(b)
        assert np.linalg.norm(filt,2)<1+1e-12
        assert abs(h**2-t[0])<1e-12
        p+=t[0]
        if d==2:g+=(t[1]-t[0])/8
        decoder.append((sl,left,filt))
    if d==2:
        assert abs(4*(.5+g)+p-3)<1e-12
        assert (1+p)/2-1e-11<=f<=(1+np.sqrt(max(0,p*(2-p))))/2+1e-11
    for a in [0,1,5,23,99]:
        launch=np.exp(1j*a*np.repeat(angles,lens))[:,None]*J
        prob=score=0.
        for sl,left,filt in decoder:
            t=launch[sl]
            score+=abs(np.trace(left@t))**2/d**2
            k=filt@t
            assert np.max(abs(k-np.eye(d)*k[0,0]))<1e-12
            prob+=abs(k[0,0])**2
        assert abs(prob-p)<1e-11 and abs(score-f)<1e-11
    return p,f,len(w)

def clock():
    checks=0
    for v in [0,.2,.99,1]:
        for dt in [0,0.001,.23,2.7,pi]:
            for n in (1,2,9,26,256):
                L=dt*(n-1)
                times=dt*np.arange(n)
                if L<=pi:
                    rot=np.exp(-1j*L/2)
                    z=np.exp(1j*times)*rot
                    assert abs(min((1+v*z.real)/2)-(1+v*np.cos(L/2))/2)<1e-12
                    assert abs((z[0]+z[-1])/2-np.cos(L/2))<1e-12
                else:
                    w=kill([0,dt])
                    assert len(w)<=n and abs(w@np.exp(1j*times[:len(w)]))<1e-12
                endpoint=min(L,pi/2)
                z=np.exp(1j*np.array([-endpoint,endpoint]))
                assert abs(z.mean()-np.cos(endpoint))<1e-12
                checks+=1
    print("Known phase and uncertain phase comparisons",checks)

def main():
    rng=np.random.default_rng(1481)
    for d,lens in [(2,[1,1,1,1]),(2,[1,2,1]),(2,[2,2,3]),(3,[1,3,4]),(4,[2,3,4,5])]:
        for j in range(10):
            p,f,width=compare(rng,d,lens)
            if not j:print("d",d,"blocks",lens,"ticks",width,"p and F",round(p+0.,7),round(f,7))
    print("50 launches, 250 age tests, explicit finite dephasing and both decoders")
    clock()

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    main()
