"""Exact small spin systems and analytical bounds for the large-spin theorem."""
from math import pi, sin, sqrt
from itertools import product
import numpy as np


def arrays(shape, s):
    d = int(2*s+1)
    axes = list(product(*(range(l) for l in shape)))
    n = len(axes)
    eta = np.array([(-1)**sum(j) for j in axes])
    m = np.arange(-s, s+1)
    up = np.diag(np.sqrt(s*(s+1)-m[:-1]*(m[:-1]+1)), -1)
    small = [(up+up.T)/2, (up-up.T)/2j, np.diag(m)]
    operators = [np.array([np.kron(np.eye(d**i), np.kron(x, np.eye(d**(n-1-i))))
                          for i in range(n)]) for x in small]
    bonds = []
    for i, c in enumerate(axes):
        for k, l in enumerate(shape):
            y = list(c)
            y[k] = (y[k]+1) % l
            bonds.append((i, axes.index(tuple(y))))
    lap = np.zeros((n,n))
    h = np.zeros((d**n,d**n))
    for i,j in bonds:
        v = np.eye(n)[i]-np.eye(n)[j]
        lap += np.outer(v,v)
        for op in operators:
            h += (op[i]@op[j]).real
    return n,eta,np.array(axes),operators,lap,h


def magnet(v, ops):
    return np.einsum('i,ijk->jk',v,ops)


def small_system(shape,s,pin):
    n,eta,axes,ops,lap,H = arrays(shape,s)
    X,Y,Z = ops
    a = s*(s+1)
    maxp = 4*len(shape)
    Zstag = magnet(eta,Z)
    Hp = H-pin*Zstag
    d,U = np.linalg.eigh(Hp)
    d -= d[0]
    assert d[1]>1.e-6
    v = U[:,0]
    m = v@Zstag@v/n
    assert 0<m<=s
    vals,modes=np.linalg.eigh(lap)
    # Finite-temperature isothermal susceptibilities in all three directions.
    beta = 1.3
    prob=np.exp(-beta*d)
    prob/=prob.sum()
    delta=d[None,:]-d[:,None]
    mask=abs(delta)>1.e-10
    mass=prob[:,None]-prob[None,:]
    kap=np.where(mask,0.,beta*(prob[:,None]+prob[None,:])/2)
    np.divide(mass,delta,out=kap,where=mask)
    total_var=0.
    for k,op in enumerate(ops):
        for p,f in zip(vals,modes.T):
            L=U.T@magnet(f*eta,op)@U
            L-=np.eye(len(L))*(L.diagonal()@prob)
            weight=abs(L)**2
            var=prob@weight.sum(axis=1)
            total_var+=var
            chi=(kap*weight).sum()
            F=(mass*delta*weight).sum()
            assert p*chi<=1+1.e-9
            assert F<=a*(maxp-p)+pin*s+1.e-9
            assert var<=chi/beta+.5*sqrt(max(chi*F,0))+1.e-9
            if p<1.e-9 and k<2:
                assert abs(pin*chi-prob@np.diag(U.T@Zstag@U)/n)<1.e-9
    assert abs(total_var/n+(prob@np.diag(U.T@Zstag@U)/n)**2-a)<1.e-9
    # Direct check of the partition function comparison on one real vector per axis.
    for j,op in enumerate(ops):
        b=.12*np.sin(np.arange(n)+j)
        test=Hp-magnet((lap@b)*eta,op)
        change=np.linalg.eigvalsh(test)-np.linalg.eigvalsh(Hp)[0]+.5*(b@lap@b)
        assert np.exp(-beta*change).sum()<=np.exp(-beta*d).sum()+1.e-9
    # Ground-state paired transitions for every real mode except the two ends.
    for p,f in zip(vals[1:-1],modes.T[1:-1]):
        q=maxp-p
        u=U[:,1:].T@magnet(f*eta,X)@v
        z=U[:,1:].T@magnet(f,Y)@v
        omega=d[1:]
        x=u*np.sqrt(2*p/omega)
        y=z*np.sqrt(2*q/omega)
        w=omega/sqrt(a*p*q)
        cx=np.vdot(x,x).real
        cy=np.vdot(y,y).real
        assert max(cx,cy)<=1+1.e-9
        assert abs(np.vdot(x,w*y).imag-m/sqrt(a))<1.e-9
        cx2=np.linalg.norm(w*x)**2
        cy2=np.linalg.norm(w*y)**2
        assert cx2<=1+pin*s/(a*q)+1.e-9
        assert cy2<=1+pin*s/(a*p)+1.e-9
        assert cx*cy2>=m**2/a-1.e-9
        spread=((w-1)**2*(abs(x)**2+abs(y)**2)).sum()
        assert spread<=4*(1-m/sqrt(a))+pin*s/a*(1/p+1/q)+1.e-9
    # Local source at the origin, full many-body evolution without a mode-selective drive.
    p=4*sin(pi/shape[0])**2
    q=maxp-p
    spatial=np.cos(2*pi*axes[:,0]/shape[0])
    A=magnet(eta*spatial,X)
    u=U[:,1:].T@A@v/np.linalg.norm(spatial)
    g=.003
    ev,V=np.linalg.eigh(Hp-g*X[0])
    left=(V.T@v)
    results=[]
    for angle in (pi/2,pi,2*pi):
        t=angle/sqrt(a*p*q)
        response=2*(abs(u)**2/d[1:]*(1-np.cos(t*d[1:]))).sum()
        state=V@(np.exp(-1j*ev*t)*left)
        read=np.vdot(state,A@state).real/g
        error=4/3*g**2*t**3*s**4*n
        assert abs(response-read)<=error+1.e-8
        results.append(p*read)
    print("%s S=%g Hilbert=%d m/S=%.5f scaled point responses %s"%
          ("x".join(map(str,shape)),s,len(d),m/s," ".join("%.5f"%r for r in results)))
    return 3*n,n-2


def bounds():
    s=512
    a=s*(s+1)
    b=1-1.5*sqrt(13/a)*(1+sqrt(.5))
    eta=1/1024
    residue=b/(1+eta)
    spread=4*(1-sqrt(b))+2*eta
    upper=2*pi*pi*spread
    lower=2*residue-pi*pi*spread/2
    pulse=pi**3*s/(3*6**1.5*256**2)
    print("Uniform lower m^2/a %.9f lower p*chi %.9f upper spread %.9f"%(b,residue,spread))
    print("At pi lower %.9f at 2*pi upper %.9f pi pulse allowance %.9f"%(lower,upper,pulse))
    assert residue>.981 and spread<.0382 and lower>1.773 and upper<.754
    assert pulse<.0055 and lower-pulse>1.76 and upper+8*pulse<.80
    print("Theorem constants only, no diagonalization of large-spin cubes.")
    print("Side     h           p_min          t_pi      lower raw contrast at pi")
    for l in (4,6,8,12,16,32,64,128,256,512,1024):
        h=2*s/l**5.5
        n=l**3
        p=4*sin(pi/l)**2
        q=12-p
        M=12*a+h*s
        t=pi/sqrt(a*p*q)
        g=1/(256*l**2)
        assert h*s/(a*p)<eta
        assert 1.5*sqrt(M)/a*(1+sqrt(2*s/h)/n)<=1-b
        assert p*4/3*g*g*t**3*s**4*n<=pulse
        assert 1.76*g/p>=1.76/(1024*pi**2)
        print("%4d   %.6g  %.8f   %.8f    %.9f"%(l,h,p,t,1.76*g/p))
    for l in (4,6,8,12,16,32,64):
        x=4*np.sin(np.pi*np.arange(l)/l)**2
        p=(x[:,None,None]+x[None,:,None]+x[None,None,:]).ravel()[1:]
        assert np.sum(1/p)/l**3<=.75+pi**2/(48*l)<1


if __name__=="__main__":
    assert __debug__
    print("Small systems for identity checks only. The size-2 directions have parallel bonds.")
    cases=[((4,),.5,.15),((6,),.5,.2),((8,),.5,.13),((4,),1.,.22),
           ((4,),1.5,.3),((2,2),1.,.17),((2,2,2),.5,.14)]
    results=[small_system(*row) for row in cases]
    print("%d thermal mode checks, %d paired modes, 21 finite-drive readings."%
          (sum(i for i,j in results),sum(j for i,j in results)))
    bounds()
    print("Analytical envelope and small finite checks passed. No physical observations.")
