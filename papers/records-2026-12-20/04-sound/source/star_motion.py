"""Moving shells with a free outer surface, G=c=g=K=1.
Conserved particle label per shell. State rows R, U, Gamma, M omit centre.
No physical data and no damping. Coded for smooth, non-crossing shells only.
"""
from math import pi,sqrt,ceil
import numpy as np
import csv


def shoot(nc,J,outer):
    """Equally spaced initial areal faces. Set acceleration zero at each;
    given cell n on left, solve for next n before stepping outward."""
    d=outer/J
    n=nc
    m=0.
    gamma=1.
    cells=[]
    for j in range(1,J+1):
        R=d*j
        V=(4*pi/3)*d**3*(3*j*j-3*j+1)
        m+=V*n*(1+n)
        last=gamma
        if 2*m>=R: raise ArithmeticError("Trapped surface in shooting")
        gamma=sqrt(1-2*m/R)
        b=2*n*V/(last+gamma)
        a=.5*b*(1+2*n)
        cells.append([R,0.,gamma,m,b])
        A=4*pi*R**2
        theta=(m/R**2+A*n*n/R)/(gamma+a/R)
        pface=n*n-a*theta/A
        if pface<=0 or j==J: return pface,cells
        V2=(4*pi/3)*d**3*(3*j*j+3*j+1)
        lo,hi=0.,n
        for _ in range(52):
            y=(lo+hi)/2
            disc=1-2*(m+V2*y*(1+y))/(R+d)
            if disc<=0:
                hi=y
                continue
            anext=y*(1+2*y)*V2/(gamma+sqrt(disc))
            if y*y+anext*theta/A>pface: hi=y
            else: lo=y
        n=(lo+hi)/2


def equilibrium(J,nc=.2):
    lo,hi=.4,1.5
    assert shoot(nc,J,lo)[0]>0 and shoot(nc,J,hi)[0]<0
    for _ in range(53):
        r=(lo+hi)/2
        resid,_=shoot(nc,J,r)
        if resid>0: lo=r
        else: hi=r
    _,cells=shoot(nc,J,lo)
    assert len(cells)==J
    data=np.array(cells).T
    return data[:4].copy(),data[4].copy()


def initial_kick(y,b,speed=.02):
    """Recompute both constraints at fixed particle contents after the kick."""
    out=y.copy()
    R,U,G,M=out
    U[:]=-speed*R/R[-1]
    prior_m,prior_r,prior_G=0.,0.,1.
    for i,x in enumerate(R):
        V=4*pi*(x**3-prior_r**3)/3
        a=.5*b[i]
        d=a*a/V
        # z^2+2*M_i(z)/x=1+U_i^2, M_i(z)=M_left+a*(z+G_left)+d*(z+G_left)^2.
        A=1+2*d/x
        B=2*(a+2*d*prior_G)/x
        C=2*(prior_m+a*prior_G+d*prior_G**2)/x-1-U[i]**2
        z=-2*C/(B+sqrt(B*B-4*A*C))
        G[i]=z
        M[i]=prior_m+a*(z+prior_G)+d*(z+prior_G)**2
        prior_r,prior_G,prior_m=x,z,M[i]
    return out


def rates(y,b,diagnostics=False,drop=False,eta=0.):
    R,U,G,M=y
    width=np.diff(R,prepend=0.)
    V=4*pi/3*np.diff(R**3,prepend=0.)
    avg=(G+np.r_[1.,G[:-1]])/2
    if np.any(width<=0) or np.any(G<=0): raise ArithmeticError("Shell crossing or nonpositive Gamma")
    n=b*avg/V
    p=n*n
    A=4*pi*R**2
    a=b*(1+2*n)/2
    ar=np.r_[a[1:],0.]
    pr=np.r_[p[1:],0.]
    face=(ar*p+a*pr)/(a+ar)
    theta=A*(p-pr)/(a+ar)
    N=1/(1+2*np.sqrt(face))
    dR=N*U
    dU=N*(G*theta-M/R**2-A*face/R)
    dG=theta*dR
    dM=-A*face*dR if not drop else np.zeros_like(R)
    if eta:
        # For the countermodel only. A transfer at each pair of faces
        # cancels from total mass. Factor out U before division, so the
        # acceleration remains smooth even at a turning point.
        if drop: raise ValueError('Use one control at a time')
        w=eta*A*face*N*U**2
        out=eta*A*face*N*U*np.r_[U[1:],0.]
        incoming=np.r_[0.,w[:-1]]
        gc=(out-incoming)/(a+ar)
        mc=(a*out+ar*incoming)/(a+ar)
        dG+=U*gc
        dM+=U*mc
        dU+=G*gc+mc/R
    if diagnostics:
        return dict(R=R[-1],U=U[-1],M=M[-1],centre=n[0],inner_clock=1/(1+2*n[0]),
                    proper=sum(width/avg),peak_U=max(abs(U)),
                    shell_error=max(abs(np.diff(M,prepend=0.)-V*n*(1+n))),
                    geometric_error=max(abs(G**2-1-U**2+2*M/R)),
                    min_width=min(width),max_compactness=max(2*M/R),min_gamma=min(G))
    return np.stack((dR,dU,dG,dM))


def step(y,b,h,drop=False,eta=0.):
    a=rates(y,b,drop=drop,eta=eta)
    c=rates(y+h*a/2,b,drop=drop,eta=eta)
    d=rates(y+h*c/2,b,drop=drop,eta=eta)
    e=rates(y+h*d,b,drop=drop,eta=eta)
    return y+h*(a+2*c+2*d+e)/6


def motion(J,T=8.,samples=160,cfl=.36,speed=.02,drop=False):
    rest,b=equilibrium(J)
    y=initial_kick(rest,b,speed)
    count=ceil(T/samples*J/(cfl*rest[0,-1]))
    h=T/(count*samples)
    rows=[]
    for k in range(samples+1):
        s=rates(y,b,True)
        rows.append(dict(J=J,t=k*T/samples,**s))
        if k==samples: break
        for _ in range(count): y=step(y,b,h,drop=drop)
    return rest,rows


def write_results():
    series=[]
    differences=[]
    for J in (16,32,64,128):
        rest,rows=motion(J)
        series.extend(rows)
        a=rows[0]
        low=min(rows,key=lambda d:d["R"])
        high=max(rows,key=lambda d:d["R"])
        print(f"J={J} rest R={rest[0,-1]:.10f} M={rest[3,-1]:.10f} kicked M={a['M']:.10f}")
        print("  radius min, time, max, time, final",*(f"{v:.9f}" for v in [low["R"],low["t"],high["R"],high["t"],rows[-1]["R"]]))
        print("  max sampled",*(k+"="+format(max(abs(r[k]) for r in rows),".4g") for k in ("shell_error","geometric_error","max_compactness")))
        assert max(abs(r["M"]-a["M"]) for r in rows)<1.e-13
        assert low['R'] < a['R'] < rows[-1]['R'] and 3 < low['t'] < 5
        assert max(max(r['shell_error'],r['geometric_error']) for r in rows)<1.e-9
        if J>=32:
            diff=max(abs(x["R"]-y["R"]) for x,y in zip(rows,last))
            print("  max sampled radius difference vs previous",diff)
            differences.append(diff)
        last=rows
    assert all(x>y>0 for x,y in zip(differences,differences[1:]))
    with open("shells.csv","w",newline="") as f:
        w=csv.DictWriter(f,list(series[0]))
        w.writeheader()
        w.writerows(series)
    for drop in (True,False):
        _,rows=motion(64,T=1.,samples=20,drop=drop)
        print("Work term",not drop,"at t=1",rows[-1])
        if drop: assert rows[-1]['geometric_error']>1.e-4 and rows[-1]['shell_error']>1.e-7
        else: assert rows[-1]['geometric_error']<1.e-9 and rows[-1]['shell_error']<1.e-9
    rest,rows=motion(64,T=1.,samples=20,speed=0.)
    print("No kick. Max radius drift",max(abs(r['R']-rest[0,-1]) for r in rows))
    assert max(abs(r['R']-rest[0,-1]) for r in rows)<1.e-11
    print("PASS")


if __name__=="__main__":
    if not __debug__: raise RuntimeError("Enable assertions")
    write_results()
