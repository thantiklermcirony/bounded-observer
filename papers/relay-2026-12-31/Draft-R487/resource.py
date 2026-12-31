"""Energy-preserving readers. Independent direct circuit and block tests."""
from pathlib import Path
import sys
import numpy as np
from math import pi,sqrt,sin,cos
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Draft-R486'))
from clock import read


def visit(h,rng,mode):
    U=np.eye(2*h,dtype=complex)
    for j in range(1,h):
        b=pi/2 if mode=='edge' else pi/2*min(1,4*j/h,4*(1-j/h))
        if mode=='random':
            W=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
        else:
            W=np.array([[cos(b),-sin(b)],[sin(b),cos(b)]])
        sel=[j,h+j-1]
        U[np.ix_(sel,sel)]=W
    energy=np.r_[np.arange(h),np.arange(1,h+1)]
    assert np.max(abs(U*energy-U*energy[:,None]))<1e-12
    return U


def run(h,rng,mode):
    R=visit(h,rng,mode)
    blocks=R.reshape(2,h,2,h).transpose(0,2,1,3).reshape(4,h,h)
    sq=lambda X: np.vdot(X,X).real
    def comm(adj):
        return sum(sq(a@b-b@a) for a in blocks for b in
                   (blocks.conj().transpose(0,2,1) if adj else blocks))
    q=sq(blocks[2])/h
    p0=read(R,np.eye(h))
    assert abs(comm(False)/(8*h)-p0)<1e-11
    assert abs(comm(True)/(8*h)-p0)<1e-11
    assert q<=(h-1)*sqrt(p0)+1e-11
    for n in (1,2,4):
        tau=n*pi/8
        p=read(R,np.diag(np.exp(-1j*np.arange(h)*tau)))
        assert sqrt(p)<=sqrt(p0)+2*abs(sin(tau/2))*sqrt(q)+1e-10
        if mode=='edge':
            assert abs(p-((1-2/h)*sin(tau)**2+1.5/h))<1e-11
    if mode=='smooth':
        assert p0<=32*pi*pi/h**2 and p>=.5-2/h-1e-12
        print('h',h,'p0',format(p0,'.8f'),'h^2 p0',format(h*h*p0,'.6f'),'p4',format(p,'.6f'))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    rng=np.random.default_rng(731)
    for h in range(2,18):
        for j in range(4):
            run(h,rng,'random')
        run(h,rng,'edge')
    print('64 random energy-preserving devices and 16 exact edge examples passed.')
    for h in (8,16,32,64,128):
        run(h,rng,'smooth')
