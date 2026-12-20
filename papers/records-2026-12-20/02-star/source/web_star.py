"""Radial finite network: construct equilibrium, round particle counts, solve again.
Python 3.10+, standard library only. No stellar reference solution is imported.
One coordinate shell is represented by a single aggregate cell. The data
indicate a possible time-symmetric state, not a physical evolution simulation.
"""
from math import pi, sqrt, fsum, isfinite


def design(nc,steps):
    # Center-out sweep of the discrete Euler equations and constant chemical
    # potential. h is the initial radial mesh, rescaled at infinity.
    h=1/steps
    psi=chi=1.
    B=C=0.
    raw=[]
    for i in range(8*steps):
        r=h*(i+.5)
        n=((1+2*nc)*psi/chi-1)/2
        if n<=0: break
        volume=(4*pi/3)*h**3*(3*i*i+3*i+1)
        rho=n+n*n
        raw.append(n*psi**6*volume)
        B+=.5*volume*psi**5*rho
        C+=.5*volume*chi*psi**4*(rho+6*n*n)
        rate=h/(r*(r+h))
        psi-=rate*B
        chi+=rate*C
    else: raise ArithmeticError("No surface")
    psi_inf=psi-B/r
    assert psi_inf>0
    H=h*psi_inf**2
    unit=H**2    # resolution in dimensionless lengths
    quantum=unit**2  # mass increment in dimensionless units
    k=[round(x/quantum) for x in raw]
    assert k[-1]>0
    return H,unit,k


def linear(diag,lower,b):
    # Symmetric positive definite tridiagonal solve
    d=diag.copy()
    x=b.copy()
    for i in range(1,len(d)):
        t=lower[i-1]/d[i-1]
        d[i]-=t*lower[i-1]
        x[i]-=t*x[i-1]
    x[-1]/=d[-1]
    for i in range(len(d)-2,-1,-1):
        x[i]=(x[i]-lower[i]*x[i+1])/d[i]
    return x


def field(H,masses,adj=True):
    # Only H and the source configuration used here. Last link goes to infinity.
    n=len(masses)
    r=[(i+.5)*H for i in range(n)]
    volume=[4*pi*H**3*(3*i*i+3*i+1)/3 for i in range(n)]
    c=[4*pi*r[i]*r[i+1]/H for i in range(n-1)]+[4*pi*r[-1]]
    lower=[-x for x in c[:-1]]
    d=[x+y for x,y in zip(c,[0.]+c[:-1])]
    w=[0.]*n
    for count in range(26):
        rhs=[]
        diag=[]
        for i,(m,v) in enumerate(zip(masses,volume)):
            z=1+w[i]
            J=m*m/v
            value=2*pi*(m/z+J/z**7)
            change=2*pi*(m/z**2+7*J/z**8)
            L=c[i]*(w[i]-(w[i+1] if i+1<n else 0.))
            if i: L+=c[i-1]*(w[i]-w[i-1])
            rhs.append(value-L)
            diag.append(d[i]+change)
        step=linear(diag,lower,rhs)
        w=[a+b for a,b in zip(w,step)]
        if max(map(abs,step))<3.e-13: break
    else: raise ArithmeticError("Newton did not converge")
    ps=[1+x for x in w]
    mass=c[-1]*w[-1]/(2*pi)
    ns=[m/(v*z**6) for m,v,z in zip(masses,volume,ps)]
    direct=fsum(m*(1+x)/z for m,x,z in zip(masses,ns,ps))
    assert abs(mass-direct)<1.e-9
    if not adj: return mass
    chi=linear(diag,lower,[0.]*(n-1)+[c[-1]])
    lapse=[x/z for x,z in zip(chi,ps)]
    return dict(ps=ps,chi=chi,N=lapse,density=ns,M=mass,flux_error=abs(mass-direct))


def network(nc,steps,perturb=False,details=False):
    H,unit,k=design(nc,steps)
    m=[a*unit**2 for a in k]
    model=field(H,m)
    ps,N,ns=model["ps"],model["N"],model["density"]
    size=len(k)
    r_surface=H*size
    mass=model["M"]
    # Outermost vacuum profile is harmonic. Reconstruct χ and ψ at the last face.
    face_psi=1+mass/(2*r_surface)
    face_chi=1+(model["chi"][-1]-1)*(size-.5)/size
    serial=[round(H*x*x/unit) for x in ps]
    counts=[]; angle=[]; rates=[]; surface_radii=[]
    for i,x in enumerate(ps):
        # Interpolate as a function of inverse radius on the face.
        y=x+(ps[i+1]-x)*(.5*(i+1.5)/(i+1)) if i+1<size else face_psi
        dial=round(H*y*y/unit)
        ring=round(2*pi*(i+1)*dial)
        total=round(4*pi*((i+1)*dial)**2)
        opened=total-k[i]
        assert 0<opened<=total
        counts.append(opened)
        angle.append(ring*unit/(2*pi))
        rates.append(k[i]/total)
        surface_radii.append(sqrt(opened*unit**2/(4*pi)))
    # qutrit open alternatives carry one bit each. Empty, unused positions
    # beyond the nominal face count are inert and do not contribute.
    chem=[a*(1+2*b) for a,b in zip(N,ns)]
    out=dict(R=surface_radii[-1],M=mass,Ns=face_chi/face_psi,Nc=N[0],
             proper=sum(serial)*unit,baryons=fsum(m),shells=size,
             geomR=face_psi**2*r_surface,ring=angle[-1],
             peak_block=max(rates),max_ruler_error=max(abs(a/b-1) for a,b in zip(surface_radii,angle)),
             flux_error=model["flux_error"],chemical_spread=max(chem)-min(chem),
             surface_bits=counts[-1],k_total=sum(k),H=H,unit=unit)
    if perturb:
        # Separately re-solve for a small transfer of mass into one shell.
        i=size//3
        eps=max(1,round(m[i]*1.e-3/unit**2))*unit**2
        plus=m.copy(); minus=m.copy()
        plus[i]+=eps; minus[i]-=eps
        out["marginal_fd"]=(field(H,plus,False)-field(H,minus,False))/(2*eps)
        out["marginal_pred"]=chem[i]
        assert abs(out["marginal_fd"]-chem[i])<1.e-6
    if details:
        out["cells"]=[dict(j=i+1,k=k[i],proper_density=ns[i],local_scale=ps[i],N=N[i],
                     radial_ticks=serial[i],bits=counts[i],radius_by_cut=surface_radii[i],
                     radius_by_ring=angle[i],chemical=chem[i]) for i in range(size)]
    return out


if __name__=="__main__":
    if not __debug__: raise RuntimeError("Use assertions")
    for steps in (32,64,128,256,512):
        q=network(.2,steps,perturb=True)
        print("input",steps, "shells",q["shells"],f"M={q['M']:.9f} R={q['R']:.9f} "
            f"proper={q['proper']:.9f} max cut/ring discrepancy={q['max_ruler_error']:.7g} "
            f"chemical spread={q['chemical_spread']:.3g} marginal error={q['marginal_fd']-q['marginal_pred']:.3g}")
