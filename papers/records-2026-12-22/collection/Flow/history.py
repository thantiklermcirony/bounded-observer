"""Physical compression of the earlier seed. Offline Python, NumPy, SciPy, Numba."""
import os
if __name__=="__main__":
    for t in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMBA_NUM_THREADS"):
        os.environ[t]="1"
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from math import sqrt,log
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"Departure"))
import evolve as e

Y=10600.
Y0=1.e6
Wp=3*e.B*Y+4*e.G*Y**2
Wc=3*e.C0*Y
Wn=4*e.N*Y**2
J=Wp+Wc+Wn
Wg=4*e.G*Y**2
Wb=Wp-Wg
H=sqrt(e.A/Y**2+e.C*Y+e.R*Y**2)

def stage(b,n=20,s=None,y0=Y0,y1=Y,method="LSODA",rtol=2.e-7,absorb=False):
    if s is None:
        s=e.seed(y0,b,n)
    d,p=e.matrix(b,e.W,n)
    arg=(b,e.W,d,p,e.opacity,absorb)
    sol=solve_ivp(e.rhs,(-log(y0),-log(y1)),s,args=arg,method=method,
                  rtol=rtol,atol=rtol*.001)
    assert sol.success
    return sol.y[:,-1]


def split(s,b,n):
    """Read adjusted enthalpy means and compensated offsets in basis.py order."""
    m=n+8
    P,dc,vc,db,vb,r,rp=s[:7]
    vp=(Wg*sqrt(3)*s[8]+Wb*vb)/Wp
    zp=(Wg*s[7]+Wb*db/3)/Wp-P
    zc=dc/3-P
    zn=s[m]-P
    vn=s[m+1]*sqrt(3)
    v=(Wp*vp+Wc*vc+Wn*vn)/J
    z=(Wp*zp+Wc*zc+Wn*zn)/J
    return np.array([z,vp-v,vc-v,v,zp-z,zc-z,s[m+2]])

def path(y):
    return 2/(y*(sqrt(e.R+e.C/y)+sqrt(e.R)))
chi=path(Y)-path(Y0)
even=[0,4,5,6]
odd=[1,2,3]
def waves(m=6,bmax=40,n=20):
    """No sky data. Interpolate six evolved frequency samples by wave operators."""
    j=np.arange(m)
    bs=np.sqrt(.5+.5*np.cos((j+.5)*np.pi/m))*bmax
    a=np.array([split(stage(float(b),n),b,n) for b in bs])
    u=chi*np.sin((j+.5)*np.pi/(2*m))
    A=bs[:,None]*u
    B=np.linalg.solve(np.cos(A)-1,a[:,even]-np.array([1.,0.,0.,0.]))
    C=np.linalg.solve(np.sin(A),a[:,odd])
    return u,B,C
def wout(bs,s):
    u,B,C=s
    U=np.zeros((len(bs),7))
    A=bs[:,None]*u
    U[:,even]=(np.cos(A)-1)@B+np.array([1.,0.,0.,0.])
    U[:,odd]=np.sin(A)@C
    return U

def join(v,b,n):
    """Enforce the energy constraint and clear all omitted degrees of freedom."""
    z,rp,rc,vv,ep,ec,q=v
    vp=vv+rp
    vc=vv+rc
    vn=vv-(Wp*rp+Wc*rc)/Wn
    en=-(Wp*ep+Wc*ec)/Wn
    P=-3*J*(z+H*vv/b)/(2*b*b+3*J)
    t=np.zeros(7+3*(n+1))
    t[:5]=P,3*(P+z+ec),vc,3*(P+z+ep),vp
    t[7]=P+z+ep
    t[8]=vp/sqrt(3.)
    t[n+8]=P+z+en
    t[n+9]=vn/sqrt(3.)
    t[n+10]=q
    assert abs(e.check(Y,b,n,t)[4])<1.e-11
    return t


def restore(s,b,n,block):
    # Keep progressively more of the discarded initial data.
    t=join(split(s,b,n),b,n)
    if block=="all":
        slip=sqrt(3)*s[8]-s[4]
        entropy=s[7]-s[3]/3
        t[3]-=3*Wg*entropy/Wp
        t[4]-=Wg*slip/Wp
        t[7]+=Wb*entropy/Wp
        t[8]+=Wb*slip/(Wp*sqrt(3))
        t[5:7]=s[5:7]
        t[9:8+n]=s[9:8+n]
        t[11+n:]=s[11+n:]
    else:
        t[n+11:n+9+block]=s[n+11:n+9+block]
    assert abs(e.check(Y,b,n,t)[4])<1.e-11
    assert np.max(abs(split(t,b,n)-split(s,b,n)))<1.e-12
    return t


def acoustic(state,b,n):
    f=stage(b,n,state,Y,1100.,absorb=True)
    y=1100.
    d=e.matrix(b,e.W,n)[0]
    pi=1.6*y*y*(e.G*f[9]+e.N*f[10+n])/(d[1]*d[2])
    F=f[0]-(1.-3.*e.W/b**2)*pi
    return np.array([f[7]+F,sqrt(3)*f[8],.1*(f[9]-sqrt(6)*f[2*n+11])])


def moves(state,b,n):
    f=stage(b,n,state,Y,1500.,absorb=True,rtol=1.e-8)
    g=stage(b,n,f,1500.,e.ZOBS,method="DOP853",absorb=True,rtol=1.e-8)
    return e.check(e.ZOBS,b,n,g)[1:4]


def angular_error(a,ref):
    return np.max(abs(a-ref),axis=0)/np.max(abs(ref),axis=0)


def local_rows(bs,coef):
    return coef*np.column_stack([np.ones((len(bs),6)),np.sqrt(1-3*e.W/bs**2)])


def report():
    print("Y0=1e6 Y=10600. One unit of initial common curvature.")
    print("Wp Wc Wn J H chi  "+" ".join("%.9f"%x for x in (Wp,Wc,Wn,J,H,chi)))
    cap=e.A/(e.C*Y**3+e.R*Y**4)
    assert sinmax(8)<1/sqrt(1+cap)
    bs=np.arange(1.,41.)
    n=20
    data=[stage(b,n,method="Radau",rtol=2.e-8) for b in bs]
    u=np.array([split(s,b,n) for s,b in zip(data,bs)])
    print("b    common_z   Vp-V   Vc-V   V   zp-z   zc-z   nu2")
    for j in (0,2,4,7,9,11,13,15,19,23,29,39):
        print("%2d "%bs[j]+" ".join("% .6f"%x for x in u[j]))
    print("Componentwise max abs error versus direct histories. Upper frequency 40.")
    fits={m:waves(m) for m in (3,4,5,6,7)}
    for m,pack in fits.items():
        err=np.max(abs(wout(bs,pack)-u),axis=0)
        print("%d "%m+" ".join("%.3g"%x for x in err))
    print("z and v are the weighted means. Other velocity and curvature columns are differences.")
    print("Inverse rulers sampled at the six anchors and kernel distances in rulers")
    print(" ".join("%.8f"%x for x in 40*np.cos((np.arange(6)+.5)*np.pi/12)))
    print("u         A(z,ep,ec,q)                           C(vp,vc,v)")
    for delta,a,c in zip(*fits[6]):
        print(" ".join("% .8f"%x for x in (delta,*a,*c)))
    cand=wout(bs,fits[6])
    loc=local_rows(bs,cand)
    assert np.max(abs(cand-loc))<1.e-8
    assert np.max(abs(cand-u))<.0004
    print("Local stress correction max abs %.4g"%np.max(abs(cand-loc)))
    print("Sensitivity of the six-anchor reconstruction to n=28 and tighter tolerances")
    a=40*np.cos((np.arange(6)+.5)*np.pi/12)
    tighter=np.array([split(stage(b,28,method="Radau",rtol=2.e-8),b,28) for b in a])
    print("Max change on six anchor rows %.4g"%np.max(abs(wout(a,fits[6])-tighter)))
    print("Residuals on b=1..30, maxima over rows")
    check=np.max([abs(e.check(Y,b,n,s)[4]) for b,s in zip(bs[:30],data)],axis=0)
    print("Normalized constraint of incoming numerical history %.4g"%check)
    mismatch=np.array([abs(restore(s,b,n,"all")-s) for b,s in zip(bs[:30],data)])
    print("Max entry change repairing the incoming constraint %.4g"%np.max(mismatch))
    rd=np.array([s-join(split(s,b,n),b,n) for s,b in zip(data,bs)])[:30]
    print("Projected initial P, photon-baryon mismatch in V and z, r, r-prime")
    print(" ".join("%.4g"%x for x in
        [max(abs(rd[:,0])), max(abs(sqrt(3)*rd[:,8]-rd[:,4])),
        max(abs(rd[:,7]-rd[:,3]/3)),max(abs(rd[:,5])),max(abs(rd[:,6]))]))
    print("Discarded angular norm in g>=2, E>=2, nu>=3 (peak over b)")
    print(" ".join("%.4g"%max(np.linalg.norm(g,axis=1)) for g in
                   (rd[:,9:n+8],rd[:,2*n+11:],rd[:,n+11:2*n+9])))
    # Endpoints are measured via a common, damped forward transfer from 10600.
    fields={}
    for i,b in enumerate(bs[:30]):
        s=data[i]
        z=u[i]
        rows={"full":restore(s,b,n,"all"),"project":join(z,b,n),"plus nu3":restore(s,b,n,3),
              "plus all nu":restore(s,b,n,n),"wave6":join(cand[i],b,n),
              "local":join(loc[i],b,n),"seed":e.seed(Y,b,n)}
        for name,jj in [("no V",[3]),("no relative V",[1,2]),
                        ("no relative z",[4,5]),("no nu2",[6])]:
            red=z.copy()
            red[jj]=0
            rows[name]=join(red,b,n)
        z0=z.copy()
        z0[0]=1
        rows["z fixed to 1"]=join(z0,b,n)
        for tag,t in rows.items():
            val=acoustic(t,b,n)
            fields.setdefault(tag,[]).append(val)
    full=np.array(fields.pop("full"))
    print("Peak absolute reference temperature+F, photon speed and scattering quadrupole at y=1100")
    print(" ".join("%.6g"%x for x in np.max(abs(full),axis=0)))
    print("Max abs change divided by max abs reference in each channel on b=1..30")
    for tag,tab in fields.items():
        vals=angular_error(np.array(tab),full)
        print("%-16s "%tag+" ".join("%.5g"%x for x in vals))
        if tag=="wave6":
            assert max(vals)<.02
    print("Late maximum fractional differences in comoving density and both velocity powers")
    tab=np.loadtxt(Path(__file__).resolve().parent.parent/"Departure"/"motion.txt")
    hi=tab[tab[:,0]==Y0]
    assert len(hi)==8
    checks=[]
    for row in hi:
        b=row[1]*e.SV
        s=stage(float(b),n,method="Radau",rtol=2.e-8)
        z=split(s,b,n)
        alt=wout(np.array([b]),fits[6])[0]
        signals=[]
        for t in (restore(s,b,n,"all"),join(z,b,n),join(alt,b,n),restore(s,b,n,n)):
            v=moves(t,b,n)
            signals.append(2*np.pi**2/row[1]**3*e.AS*(b/e.RD/.05)**(e.NS-1)*v**2)
        checks.append(np.array(signals)/row[[3,4,6]]-1)
    for tag,res in zip(("full","project","wave6","plus all nu"),np.max(abs(np.array(checks)),axis=0)):
        print("%-16s "%tag+" ".join("%.5g"%x for x in res))
        if tag=="wave6":
            assert max(res)<.03
    print("All checks passed.")


def sinmax(m):
    return np.cos(np.pi/(4*m))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    report()
