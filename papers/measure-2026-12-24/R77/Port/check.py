"""A finite-strength two-component boundary readout. Real settings in units of Delta."""
import numpy as np
from flint import arb,acb,ctx
ctx.prec=180
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1.,-1.])
I=np.eye(2,dtype=complex)
zero=I*0
k=.00005
energies=(.25,.5,.75)
def network(e,a,lam,mode,z=-1,w=.01,d=1-.5j):
    # Outer doublet on resonance. Only a,b carry the +/- e detunings.
    t=lam*a
    if mode==0:
        l=1.
        v=1.
    elif mode==1:
        l=1/(1-a*a)
        v=1/(1+t*t)
    else:
        l=1/np.sqrt(1-a*a)
        v=1/np.sqrt(1+t*t)
    U=w*l*(I+z*a*X)
    D=d.conjugate()*v*(I-1j*z*t*X)
    return np.block([[zero,U,zero],[U,-e*Z,D],[zero,D.conj().T,-e*Z]])
def quadratures(H):
    # Solve the six coupled equations, with incoming unit vectors at the port.
    P=np.eye(6)[:,:2]
    u=I-2j*k*P.T@np.linalg.solve(H+1j*k*P@P.T,P)
    assert np.linalg.norm(u.conj().T@u-I)<1e-10
    out=[]
    for psi,phase in [(np.array([1.,0.]),1.),(np.array([1.,0.]),1j),(np.array([1.,1j])/np.sqrt(2),1j)]:
        p=np.linalg.norm((I+phase*u)@psi/2)**2
        other=np.linalg.norm((I-phase*u)@psi/2)**2
        assert abs(p+other-1)<1e-11
        out.append(p)
    return out
def response(e,p,z=-1):
    x,v,y=p
    return -e*2*(1-x)/(k*(2*v-1+1j*(2*y-1)))
def line(v):
    b=(v[0]-v[1])/(energies[1]**2-energies[0]**2)
    c=v[0]+energies[0]**2*b
    return c,b
def extract(off,on,z):
    c0,b0=line(off)
    c1,b1=line(on)
    U=c1*b0/(c0*b1)
    t=U.imag*z/(abs(U)+U.real)
    slope=(b1/b0).real
    a=np.sqrt(1-min(slope,1/slope))
    return slope,a,t/a,U

runs=0
for z in (-1,1):
    for lam in (-1.5,-1.,-.3,0.,.3,1.,1.5):
        for a in (.1,.25,.4,.5):
            for mode in range(3):
                L=[]
                for h in (0.,a):
                    p=[quadratures(network(e,h,lam,mode,z)) for e in energies]
                    vals=[response(e,row) for e,row in zip(energies,p)]
                    t=h*lam
                    o=(1-h*h)**([1,-1,0][mode])
                    r=(1+t*t)**(-[0,2,1][mode])
                    for e,val in zip(energies,vals):
                        expected=(1.25*r*(1+1j*z*t)**2-e*e)/(.0001*o)
                        assert abs(val/expected-1)<1e-10,(mode,z,a,e,val,expected)
                    c,b=line(vals)
                    assert abs((c-b*energies[2]**2)/vals[2]-1)<1e-10
                    L.append(vals)
                    runs+=3
                if mode!=2:
                    ratio,amp,found,U=extract(*L,z)
                    assert abs(amp-a)<1e-9 and abs(found-lam)<1e-9
                    assert abs(ratio-(1-a*a)**(2*mode-1))<1e-10
                else:
                    assert abs(line(L[0])[1]/line(L[1])[1]-1)<1e-10
print(runs,"six-state boundary solves. Both orientations, seven gains, four settings, three laws.")

from fractions import Fraction as F
def exactport(e,h,mode):
    e,h=F(e),F(h)
    a=F(5,4)/(1+h*h)**[0,2,1][mode]
    u=(1-h*h)**[1,-1,0][mode]/10000
    q=a*(1-h*h)-e*e
    r=-2*a*h
    zz=-e*u*q/(q*q+r*r)
    yy=e*u*r/(q*q+r*r)
    k0=F(1,20000)
    s=zz*zz+yy*yy
    d=s+k0*k0
    return s/d,F(1,2)+k0*zz/d,F(1,2)+k0*yy/d
def pad(x,err):
    return arb(x.numerator)/x.denominator+arb(0,err)

def boxread(e,ps,err):
    x,v,y=[pad(r,err) for r in ps]
    return -arb(e)*2*(1-x)/(arb(1)/20000*acb(2*v-1,2*y-1))
def bound(mode,err):
    seq=[]
    for h in (0.,.5):
        p=[exactport(e,h,mode) for e in energies]
        assert np.max(np.abs(np.array(p,float)-[quadratures(network(e,h,1.,mode)) for e in energies]))<1e-11
        print('arm',h,'probabilities at 1/4, 1/2, 3/4')
        for x in p:print('  %.8f  %.8f  %.8f'%tuple(x))
        seq.append([boxread(e,row,err) for e,row in zip(energies,p)])
    A,B=line(seq[0])
    C,D=line(seq[1])
    ratio=(D/B).real
    U=C*B/(D*A)
    t=-U.imag/(abs(U)+U.real)
    a=(1-(ratio if mode else 1/ratio)).sqrt()
    gain=t/a
    loss=abs((C-D*energies[2]**2-seq[1][2])/seq[1][2])
    print("Mode",mode,"ratio",ratio.str(6),"setting",a.str(6),"gain",gain.str(6),"max relative residual",loss.str(5))
    return ratio,a,gain,loss
for i in (0,1):
    slope,a,gain,loss=bound(i,arb('0.000010001'))
    assert abs(gain-1)<arb('.009') and abs(a-arb('.5'))<arb('.0012')
    assert loss<arb('.0012')
    assert (slope>1 if i==0 else slope<1)
# Exact failure when both controls are replaced by the balanced normalization.
for e in energies:
    assert np.max(np.abs(network(e,.5,1.,2)-network(e,.25,2.,2)))>1e-5
    assert np.max(np.abs(np.array(quadratures(network(e,.5,1.,2)))-quadratures(network(e,.25,2.,2))))<1e-12
print("Balanced normalization. Settings 1/2 and 1/4 with gains 1 and 2 are indistinguishable at the port.")

def commonread(a,lam,mode,z=-1):
    mu=.5
    H=network(0.,a,lam,mode,z)
    H[2:,2:]+=mu*np.eye(4)
    P=np.eye(6)[:,:2]
    u=I-2j*k*P.T@np.linalg.solve(H+1j*k*P@P.T,P)
    pv=[]
    for s in (1,-1):
        v=np.array([1.,s])/np.sqrt(2.)
        pv.append(np.linalg.norm((I+u)@v/2)**2)
    return np.array(pv)
def recover(ps,z):
    r=(ps[0]*(1-ps[1])/(ps[1]*(1-ps[0])))**.25
    return z*(r-1)/(r+1)
trials=0
for z in (-1,1):
    for lam in (-1.5,-1.,-.3,0.,.3,1.,1.5):
        for a in (.1,.25,.4,.5):
            for mode in range(3):
                p=commonread(a,lam,mode,z)
                got=recover(p,z)
                assert abs(got-a)<2e-10
                vals=[response(e,quadratures(network(e,a,lam,mode,z))) for e in energies]
                c,b=line(vals)
                found=z*c.imag/(abs(c)+c.real)/got
                assert abs(found-lam)<2e-10
                trials+=1
print(trials,"joint inversions. Two opposed detunings and one common setting, no probe-off readings.")
for a,lam in ((.5,1.),(.25,2.)):
    print("Balanced common setting, h and gain",a,lam,"readings %.8f %.8f"%tuple(commonread(a,lam,2)))
def exactboth(mode):
    mu=F(1,2)
    h=F(1,2)
    k0=F(1,20000)
    a=F(5,4)/(1+h*h)**[0,2,1][mode]
    u=(1-h*h)**[1,-1,0][mode]/10000
    base=mu*u/(1-h*h)/(a*(1+h*h)-mu*mu)
    pp=[]
    for sign in (1,-1):
        q=base*(1-sign*h)**2
        pp.append(q*q/(q*q+k0*k0))
    return pp
for mode in range(3):
    err=arb('.000010001')
    p=exactboth(mode)
    assert np.max(abs(np.array(p,float)-commonread(.5,1.,mode)))<1e-11
    r,t=[pad(n,err) for n in p]
    k4=(r*(1-t)/(t*(1-r))).sqrt().sqrt()
    a=(1-k4)/(1+k4)
    vals=[boxread(e,exactport(e,.5,mode),err) for e in energies]
    C,D=line(vals)
    gain=-C.imag/(abs(C)+C.real)/a
    loss=abs((C-D*energies[2]**2-vals[2])/vals[2])
    print('Joint',mode,'h',a.str(8),'gain',gain.str(8),'holdout',loss.str(6))
    assert abs(gain-1)<arb('.003') and abs(a-arb('.5'))<arb('.001')
    assert loss<arb('.0012')
