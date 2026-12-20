"""Compare independent radial mode solvers and check the face-order effect."""
import csv
from pathlib import Path
import numpy as np
from pulsation import solve
from star_motion import equilibrium,initial_kick
from shell_modes import data


def order():
    (R,U,g,m),b=initial_setup()
    j=15
    k=j+1
    th=data(R,g,m,b)[1]
    V=4*np.pi/3*(R[k]**3-R[j]**3)
    n=b[k]*(g[j]+g[k])/(2*V)
    alln=b*(g+np.r_[1.,g[:-1]])/(2*(4*np.pi/3)*np.diff(R**3,prepend=0.))
    a=b*(1+2*alln)/2
    A=4*np.pi*R*R
    dn=(b[k]*th[k]/2-n*A[k])/V
    predicted=-(2*A[j]*n+b[k]*th[j])*dn/(a[j]+a[k])
    def changed(e):
        dr=np.eye(len(R))[k]*e
        return data(R+dr,g+dr*th,m,b)[1][j]
    assert predicted>0
    deriv=changed(1.e-23j).imag/1.e-23
    print("Adjacent face derivative, analytical and complex step",predicted,deriv)
    assert abs(deriv/predicted-1)<1.e-10
    for e in (1.e-4,5.e-5,2.5e-5):
        print("Centred step",e,(changed(e)-changed(-e))/(2*e))
    # Add a non-diagonal variation preserving total mass using two rows.
    c=a+np.r_[a[1:],0.]
    d=A*(alln**2-np.r_[alln[1:]**2,0.])
    T=np.diag(th)
    T[j,k]+=1/c[j]
    T[k,k]-=1/c[k]
    assert abs(T[j,k])>0 and max(abs(c@T-d))<1.e-12
    print("Nonlocal alternative has total variation defect",max(abs(c@T-d)))


def initial_setup():
    y,b=equilibrium(32)
    return initial_kick(y,b),b


def modes():
    with Path('shell_modes.csv').open() as f:
        records=list(csv.DictReader(f))
    assert len(records)==18
    results=[]
    for r in records:
        nc,J=float(r['nc']),int(r['J'])
        w=float(r['omega2_surface'])
        R,M,N,v,c=solve(nc,J)
        relative=abs(w/c-1)
        assert w*c>0
        if J==1024:
            print("Density, shell, continuum, relative",nc,w,c,relative)
            assert relative<.00005
        results.append(dict(nc=nc,J=J,shell=w,reference=c,relative_error=relative,
                            radius_shell=r['R'],radius_reference=R,mass_shell=r['M'],mass_reference=M))
    with Path('paired.csv').open('w',newline='') as f:
        wr=csv.DictWriter(f,list(results[0]))
        wr.writeheader()
        wr.writerows(results)


if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    order()
    modes()
    print("PASS   Signs and finest-grid agreement for three model stars.")
