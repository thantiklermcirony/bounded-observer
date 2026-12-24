"""R115 finite direct records. Exact algebra and a numerical pair of launches."""
from fractions import Fraction as Q
from math import comb, exp
from cmath import exp as cexp, sqrt

if not __debug__:
    raise RuntimeError("Enable assertions")


def algebra():
    # Coefficient after subtracting h(w) times the volume observation.
    for a in (Q(0),Q(1,12),Q(607,1920),Q(2,3)):
        theta=a+Q(1,6)
        D=a-theta/3
        beta=a/theta-D/(3*theta)
        assert beta==Q(1,9)+2*a/(3*theta)>0
    # Integrate the constant and first Taylor terms of the causal kernel.
    for n in range(6):
        integral=sum(Q((-1)**j*comb(n,j),3+j) for j in range(n+1))
        assert integral==Q(2,(n+1)*(n+2)*(n+3))
    # Far and near leading columns in the scaled distance (w-x)/delta.
    def moment(a,p):
        # Test profile (v-a)^4(a+1-v)^4 on [a,a+1].
        return sum(Q((-1)**j*comb(4,j)*comb(p,k)*a**(p-k),5+j+k)
                   for j in range(5) for k in range(p+1))
    det=moment(3,3)*moment(1,2)-moment(1,3)*moment(3,2)
    assert det>0
    print("Exact slope, integrated kernel and positive two-column factor",det)
    # Trace identity and nonzero diagonal of the material response.
    for theta in (Q(2,5),Q(1,2),Q(11,20)):
        V=Q(6)
        for u,us,S in ((Q(1,1000),-Q(1,5000),Q(1,20)),(Q(1,1300),0,Q(1,21))):
            k=Q(3,2)
            z=theta**2-3*k*u/V
            dtheta=(k*(S+3*(u+us)/(2*V))-theta**2)/theta
            assert 2*theta*dtheta-3*k*(us-u)/V==-2*z+2*k*S
            assert -3*k/(2*V*theta**3)<0
    print("Derivative-free trace and nonzero input multiplier passed")


# The gas perturbation uses two overlapping smooth functions per interval.
# This numerical choice is tested independently of the proof's localized pair.
M=.001
G=.0005
marks=(.05,.115)
eta=12.
energy=89/6000
eps=.0001
width=4
zeros=(0.,)*width
theta0=309/640
launch=(theta0**2-4.5*M/6,607/1920-theta0/3,1/12-theta0/3,
        0.,1/3,1/3,.15,0.,1.,0.,1.)+zeros


def inputs(s):
    V=6*exp(s)
    gas=G*exp(-s/3)
    u=M-G+gas+M/8192*(sum(max(1-s/w,0.)**2 for w in marks)-2)
    b=[]
    for a,w in zip((0.,)+marks,marks):
        x=(s-a)/(w-a)
        g=exp(4-1/(x*(1-x))) if 0.<x<1. else 0.
        b.extend((g*(1-x),g*x))
    weights=[]
    for w in marks:
        f=max(1-s/w,0.)**2
        weights.extend((3*f/w,12*f/(w*w)))
    return V,u,b,weights


def solve(law,c,mesh,check=False):
    # Evolve z, two trace-free rates, log stretch, 1/b^2, F, scalar
    # momentum, normalized waves k=0 and k=1, and four normalized readings.
    def rhs(y,data,audit=False):
        z,da,db,h,B,F,m,x0,v0,x1,v1=y[:11]
        V,u,b,q=data
        u+=sum(x*y for x,y in zip(b,c))
        r=1/sqrt(z+4.5*u/V)
        L=.25*cexp(-2*h)
        W=B*energy*eps*x1*x1
        K=energy*((1-eps)*v0*v0+eps*v1*v1)
        P=m/(1+law*L*W)
        A=L*(.2+F/96)
        T=A+(F+law*L*P*P)*W
        vel=r*P-1
        if audit:
            # Test along the real trajectory at full step boundaries only.
            ha,hb,hc=1/(3*r)+da,1/(3*r)+db,1/(3*r)-da-db
            rho=u/V+.5*(m*P+F*(K+W+1/(96*(V*F)**2)+L/96)+.2*L)
            assert abs(ha*hb+hb*hc+hc*ha-1.5*rho)<2e-11
            assert min(ha.real,hb.real,hc.real)>0 and abs(h)<.2
        return (-2*z+3*T, -da+r*(3*A-T)/2, -db+r*(3*F*W-T)/2,
                1/3+r*da, -2*B*(1/3+r*db), -r*P*F,
                -m-r*F*(1/(96*(V*F)**2)+K-L/96-W)/2,
                r*v0,vel*v0,r*v1,vel*v1-r*B*(1-law*L*P*P/F)*x1,
                r*q[0],h*r*q[1],r*q[2],h*r*q[3])
    y=launch
    for a,w in zip((0.,)+marks,marks):
        ds=(w-a)/mesh
        for n in range(mesh):
            s=a+n*ds
            def at(z,f):
                return tuple(x+t*f*ds for x,t in zip(y,z))
            u=rhs(y,inputs(s),check)
            mid=inputs(s+ds/2)
            v=rhs(at(u,.5),mid)
            t=rhs(at(v,.5),mid)
            l=rhs(at(t,1.),inputs(s+ds))
            y=tuple(x+ds*(p+2*q+2*r+s)/6 for x,p,q,r,s in zip(y,u,v,t,l))
    if check:
        rhs(y,inputs(marks[-1]),True)
    return y[-width:]


def shifted(c,j):
    z=list(c)
    z[j]+=1.e-16j
    return z


def fit():
    mesh=192
    target=solve(0.,zeros,mesh,True)
    trial=solve(eta,zeros,mesh,True)
    columns=[[x.imag/1.e-16 for x in solve(eta,shifted(zeros,j),mesh)]
             for j in range(width)]
    assert all(v==0. for c in columns[2:] for v in c[:2])
    coeff=[]
    for k in (0,2):
        a,b=columns[k:k+2]
        det=a[k]*b[k+1]-a[k+1]*b[k]
        assert det>0
        print("Numerical diagonal block",1+k//2,"determinant",f"{det:.6e}")
        gap=[(t-y).real-sum(u*v[m] for u,v in zip(coeff,columns))
             for m,(t,y) in enumerate(zip(target,trial))]
        coeff.extend(((gap[k]*b[k+1]-gap[k+1]*b[k])/det,
                      (gap[k+1]*a[k]-gap[k]*a[k+1])/det))
    print("Linear correction amplitudes",*(f"{v:.5e}" for v in coeff))
    for mesh in (384,768):
        ref=solve(0.,zeros,mesh,True)
        initial=solve(eta,zeros,mesh,True)
        corrected=solve(eta,coeff,mesh,True)
        before=max(abs(t-x) for t,x in zip(ref,initial))
        after=max(abs(t-x) for t,x in zip(ref,corrected))
        print("Steps per interval",mesh,"initial max gap",f"{before:.2e}",
              "corrected max gap < 1e-13")
        assert before>8.3e-11 and after<1.e-13
    return coeff


def gas_check(c):
    # Conservative global bounds on (1-x)g, xg and their first two derivatives.
    # For t=1/(x(1-x)) >= 4, t^j exp(4-t) <= 4^j when 0<=j<=4.
    for a,w,l,r in zip((0.,)+marks,marks,c[::2],c[1::2]):
        d=w-a
        z=max(abs(l),abs(r))
        v=(16*z+abs(l-r))/d
        acc=(416*z+32*abs(l-r))/(d*d)
        g=G*(1-marks[-1]/3)
        assert z+v<g*2/3 and v<g/3
        assert z+acc<g*8/9 and acc+v<4*g/9
    print("Gas margin check passed for the numerical correction")


if __name__=="__main__":
    algebra()
    gas_check(fit())
    print("The continuum existence argument is separate from this numerical replay.")
    print("PASS")
