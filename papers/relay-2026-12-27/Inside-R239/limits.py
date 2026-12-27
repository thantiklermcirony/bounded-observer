"""R239 Flat launch and recovery check. Run python -B limits.py."""
import numpy as np
from math import cosh, sqrt

C = .75
f = np.array([.8,.6])
n = np.array([2.,3.])
R = f[:,None]/(sqrt(2)*n)
c = sqrt(C-np.sum(R**2)/4)


def experiment(m):
    # Sideways diamonds for v = sqrt(t) phi, keeping a t=1 neighborhood.
    h = .375/m
    t = 1+h*np.arange(-2*m-4,2*m+5)
    th = np.stack((2*t+.25*np.sin(4*t),-t+.2*np.cos(5*t)),1)
    rate = np.stack((2+np.cos(4*t),-1-np.sin(5*t)),1)
    w = R*np.exp(1j*n*th[:,:,None])
    wz = w*(1j*n*rate[:,:,None])*np.array([-1,1])[None,:,None]
    v = np.column_stack([c*np.sqrt(t)*np.log(t),w.reshape(len(t),-1)])
    vz = np.column_stack([0*t,wz.reshape(len(t),-1)])
    a = 2*m+4
    sample = slice(a-1,a+2)

    def step(x):
        return np.roll(x,1,axis=0)+np.roll(x,-1,axis=0)+(.5*h/t[:,None])**2*x

    def side(sign):
        old,x = v,.5*step(v)+sign*h*vz
        out = [x[sample]]
        for _ in range(2*m+1):
            old,x = x,step(x)-old
            out.append(x[sample])
        return out

    data = np.array(side(-1)[::-1]+[v[sample]]+side(1))
    # Forward with half time step. Guard cells keep rolls off tested cone.
    x = data[:,1]
    dx = (data[:,2]-data[:,0])/(2*h)
    k = h/2
    def rhs(x,s):
        return ((np.roll(x,-1,0)-2*x+np.roll(x,1,0))/h**2-.25*x/s**2)

    old = x-k*dx+.5*k*k*rhs(x,1)
    b = 2*m+2
    err = np.zeros(2)
    for j in range(2*m+1):
        if j%2==0:
            p = a+j//2
            diff = (x[b+1]-x[b-1])/(2*h)
            err = np.maximum(err,[max(abs(x[b]-v[p])),max(abs(diff-vz[p]))])
        old,x = x,2*x-old+k*k*rhs(x,1+j*k)
    return err


if __name__ == "__main__":
    assert np.allclose(np.sum((R*n)**2,axis=1),f**2)
    print("m   scaled trace max error    scaled z derivative max error")
    for m in (32,64,128,256):
        err = experiment(m)
        print(f"{m:3d}   {err[0]:.8g}             {err[1]:.8g}")
        if m>32:
            assert np.min(old/err) > 3.5
        old = err
    print(f"Volterra bound at T=1: {cosh(.5)-1:.9f}")
