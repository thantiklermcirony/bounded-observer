"""Rank-one band swap and a finite spatial window. Uses numerical quadrature."""
import numpy as np
from scipy.special import roots_legendre
from math import sqrt, pi, log
from cmath import sqrt as csqrt

a,B = .25,1.
E0 = .4  # total signed momentum of the example
lam = B/2


def nodes(lo,hi,n):
    x,w=roots_legendre(n)
    return (lo+hi)/2+x*((hi-lo)/2),w*((hi-lo)/2)


def cheb(n):
    # Smooth away the endpoint fractional powers in the amplitude integral.
    t,w=nodes(0,pi/2,n)
    u=pi/2*np.sin(t)**2
    du=w*pi*np.sin(t)*np.cos(t)
    return a+B*np.sin(u)**2,du*(4/pi)*np.cos(u)**2,du*B*np.sin(2*u)


def ideal():
    t,weights,_=cheb(640)
    assert abs(sum(weights)-1)<1e-12
    for z in [a-.7+.1j,a+.2+.08j,a+.5+.08j,a+B+.1j]:
        m=sum(weights/(z-t))
        analytic=(2/B)*(1-csqrt(1-B/(z-a)))
        assert abs(m-analytic)<2e-10
    for z in np.linspace(a+.1,a+.9,81):
        m=2/B*(1-csqrt(complex(1-B/(z-a),0.)))
        density=2/(pi*B)*sqrt((a+B-z)/(z-a))
        assert abs(m.imag+pi*density)<1e-10
        vec=np.sqrt(density/2)*np.ones(2)
        S=np.eye(2)-2j*pi*np.outer(vec,vec)/(1/lam-m)
        assert np.allclose(S,[[0,-1],[-1,0]],rtol=0,atol=1.e-12)
    print('Normalized spectral density, four resolvents and 81 exact-band swaps checked.')


def roots(t,K,kind):
    # Two inverse roots and absolute Jacobians, E_body(0)=1, slopes 1 and -1.
    h=K if kind=='parabola' else sqrt(1+K*K)
    result=[]
    for s in (1,-1):
        if kind=='parabola':
            b=1-s*h
            speed=np.sqrt(b*b+2*t)
            u=2*t/(speed+b)
            jac=1/speed
            assert np.allclose(u+.5*(K-s*u)**2-.5*K*K,t)
        else:
            D=t+h
            u=t*(2*h+t)/(2*(D-s*K))
            jac=(D-u)/(D-s*K)
            assert np.allclose(u+np.sqrt(1+(K-s*u)**2)-h,t)
        result.append((s*u,jac))
    return result


def window(K,T,kind,n):
    # Apply cos^2(pi x / 2T) on [-T,T]. Kernel is its Fourier transform / (2*pi).
    t,mass,dt=cheb(n)
    coords,weights=[],[]
    for k,jac in roots(t,K,kind):
        coords.append(k)
        weights.append(np.sqrt(mass*dt*jac/2))
    coords=np.concatenate(coords)
    weights=np.concatenate(weights)
    def form(k):
        vals=[]
        for part in np.array_split(np.asarray(k),max(1,len(k)//128)):
            u=T/pi*(part[:,None]-coords[None,:])
            kernel=T/(2*pi)*(np.sinc(u)+.5*(np.sinc(u-1)+np.sinc(u+1)))
            vals.append(kernel@weights)
        return np.concatenate(vals)
    def partial(t):
        return np.array([form(k)**2*jac for k,jac in roots(t,K,kind)])
    return partial


def miss(K,T,kind,n,limit,energies):
    model=window(K,T,kind,n)
    t,weights=nodes(0,limit,int(2*T*limit+6*n))
    rho=model(t).sum(axis=0)
    f,g=model(energies)
    # PV integral on [0,limit]. Report convergence on doubling interval and order.
    real=np.array([sum(weights*(rho-y)/(z-t))+y*log(z/(limit-z))
                   for z,y in zip(energies,f+g)])
    return ((1/lam-real)**2+pi*pi*(f-g)**2)/((1/lam-real)**2+pi*pi*(f+g)**2)


def main():
    ideal()
    energies=a+np.array([.2,.35,.5,.65,.8])
    for kind in ['shell','parabola']:
        print(kind,'K',E0,'| 5 energies | largest sampled miss and change on refinement')
        values=[]
        for T in (16,32,64,128):
            x=miss(E0,T,kind,128,6,energies)
            y=miss(E0,T,kind,256,12,energies)
            gap=max(abs(x-y))
            print(T,format(max(y),'.6g'), '< 1e-6' if gap<1e-6 else format(gap,'.3g'))
            assert gap<1e-6 and min(y)>=0
            values.append(max(y))
        assert values[-1]<values[0]/10
    print('Numerical finite-window examples only. Refinement is not an error certificate.')


if __name__=='__main__':
    main()
