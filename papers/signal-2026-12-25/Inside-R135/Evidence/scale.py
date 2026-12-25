"""Additional closure check using an atom-recoil scale.
Checks data consistency only under the specified extra calibrations."""
import runpy,io,contextlib
from pathlib import Path
from fractions import Fraction as F
from itertools import product
with contextlib.redirect_stdout(io.StringIO()):
    s=runpy.run_path(str(Path(__file__).with_name('check.py')))
vals,widths=(s['vals'],s['widths'])
hc=s['hc']
recoils={'Rb':('4.59135925890e-9','86.9091805291','65e-20','65e-10'),
         'Cs':('3.0023694721e-9','132.9054519585','12e-19','86e-10')}
base=s['h']*s['c']**2/s['q']
def pred(p,r,t,e,v,j,b4,y,A,full):
    # K in eV, wC*c^2. Full carbon binding supplied in m^-1.
    a=(2*p+e-r/t)/6
    rho=j/4
    b=(p+r+e)/6-rho*(1+e/3)
    H=hc*100*v
    neutral=12*base/(y*A)
    den=1+e-3*a
    assert den>0
    K=(neutral+full*hc-3*H)/den
    d=(a*K-H)/2
    assert K*(1+e)==neutral+full*hc+6*d
    N=(b-(1-rho)*a)*K+rho*b4+(1-rho)*H
    assert b*K+rho*(b4+2*d)==N+2*d
    return K,d,N,N/(100*hc)

def display(lab,X,S):
    k,d,n,nu=pred(*X)
    # Conservative rigorous enclosure by interval arithmetic with
    # separate monotonic terms for K and the coefficient of K.
    a=list(X);m=list(S)
    lo=[z-w for z,w in zip(a,m)]
    hi=[z+w for z,w in zip(a,m)]
    def ab(p,r,t,e,j):
        rho=j/4
        f=(2*p+e-r/t)/6
        return f,(p+r+e)/6-rho*(1+e/3)-(1-rho)*f
    # f and b-(1-rho)*f are multi-affine after substituting 1/T
    # except for the product R/T, which is still multi-affine.
    cs=[ab(*w) for w in product(*[(lo[i],hi[i]) for i in (0,1,2,3,5)])]
    fl,fh=min(z[0] for z in cs),max(z[0] for z in cs)
    gl,gh=min(z[1] for z in cs),max(z[1] for z in cs)
    Hlow,Hhigh=lo[4]*100*hc,hi[4]*100*hc
    kl=(12*base/(hi[7]*hi[8])+lo[9]*hc-3*Hhigh)/(1+hi[3]-3*fl)
    kh=(12*base/(lo[7]*lo[8])+hi[9]*hc-3*Hlow)/(1+lo[3]-3*fh)
    assert 0<kl<=k<=kh and fl>0 and gh<0
    dl,dh=(fl*kl-Hhigh)/2,(fh*kh-Hlow)/2
    nl=gl*kh+lo[5]*lo[6]/4+(1-hi[5]/4)*Hlow
    nh=gh*kl+hi[5]*hi[6]/4+(1-lo[5]/4)*Hhigh
    assert nl<=n<=nh and dl<=d<=dh
    print(lab,'bare carbon %.3f eV [%.3f, %.3f]'%(k,kl,kh))
    print('common d %+.6f eV [%+.6f, %+.6f]'%(d,dl,dh))
    print('HD+ from other inputs %.5f eV [%.5f, %.5f]'%(n,nl,nh))
    print('HD+ wavenumber %.3f /cm. Difference from D26 %+.6f eV'%(nu,n-vals[6]))
    print('fractional difference %+.1f ppm'%((n/vals[6]-1)*10**6))
    assert nl<vals[6]<nh and dl<0<dh
    return kl,kh

ranges=[]
for label,tab in recoils.items():
    y,A,dy,dA=map(F,tab)
    x=vals[:6]+(vals[7],y,A,F('83.083850e7'))
    u=widths[:6]+(widths[7],dy,dA,F('25e1'))
    ranges.append(display(label,x,u))
print('Overlap in inferred scale at stated sensitivity widths:',
      max(r[0] for r in ranges)<=min(r[1] for r in ranges))
print('External mass scale, corrections and atomic theory assumed. No statistical significance.')
