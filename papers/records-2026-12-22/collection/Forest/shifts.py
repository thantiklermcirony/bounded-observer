"""Cosine coefficients in real space and their effect on the matched readout."""
from transfer import root,RD,hh,coeff,chi,AS,NS,W
from scipy.interpolate import CubicSpline
import numpy as np
from project import rise

L=hh*RD
def decomposition(basis,c):
    # T = sum_j a_j(b) cos(j b chi/m), j=0,...,m
    return basis@np.column_stack(([1.,0.,0.]-np.sum(c,axis=1),c))
def powerterms(a):
    # T^2 = sum_j f_j(b) cos(j b chi/m), j=0,...,2m
    count=a.shape[-1]
    h=np.zeros(a.shape[:-1]+(2*count-1,))
    for i in range(count):
        for j in range(count):
            v=.5*a[...,i]*a[...,j]
            h[...,i+j]+=v
            h[...,abs(i-j)]+=v
    return h
def spline(b):
    a=np.loadtxt(root/'columns.txt')
    return CubicSpline(np.r_[0.,a[:,0]],np.vstack([np.zeros(3),a[:,1:]]))(b)
def check():
    direct=np.loadtxt(root/'transfer.txt')
    b=direct[:,0]
    print('one way and doubled shifts in Mpc/h %.8f %.8f'%(chi*L,2*chi*L))
    for j,c in enumerate(coeff):
        m=c.shape[1]
        amp=decomposition(spline(b),c)
        shift=np.arange(2*m+1)*(chi/m)
        cos=np.cos(b[:,None]*shift)
        T=(amp*cos[:,:m+1]).sum(axis=1)
        drift=np.max(abs(T-direct[:,5+4*j])/direct[:,1])
        sq=powerterms(amp)
        err=np.max(abs(T*T-np.sum(sq*cos,axis=1)))/np.max(T*T)
        assert drift<.0002 and err<1.e-12
        print('Cos%d max signed drift relative to Early %.7g   product error %.6g'%(m,drift,err))
        b1=(np.arange(4000)+.5)*.025
        k=b1/L
        r=np.arange(.25,150.001,.25)
        P=powerterms(decomposition(spline(b1),c))
        v=.025*AS*(b1/(RD*.05))**(NS-1)*(1-rise(b1,70,100))/(b1*k)
        w=P*v[:,None]
        def transform(t,a):return np.sin(t[:,None]*k)@a
        predicted=sum(.5*(transform(r+x*L,w[:,i])+transform(r-x*L,w[:,i])) for i,x in enumerate(shift))
        actual=transform(r,(w*np.cos(b1[:,None]*shift)).sum(axis=1))
        print('max error recovering r*xi %.4g'%max(abs(predicted-actual)))
        assert max(abs(predicted-actual))<1.e-10
        phase=(W/(np.sqrt(b*b+W)+b))*2*chi
        print('max cosine difference bound b>=.05 %.6g   b>=14 %.6g'%(max(phase),max(phase[b>=14])))
if __name__=='__main__':check()
