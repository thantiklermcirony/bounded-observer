"""A single equilibrium source and a resonant pointer. No experimental input."""
import numpy as np
from scipy.linalg import expm
from flint import arb, acb, ctx
ctx.prec=192

phases=np.array([1,-1,1j,-1j])
m=np.arange(4)-1.5
h=np.arange(5)-2.
H=np.diag(h)
Z=np.eye(5)-.4*np.ones((5,5))
part=np.diag(Z,1)
assert np.max(abs(Z@Z-np.eye(5)))<1e-15
F=np.diag(np.r_[h,h+1])
raise_p=np.array([[0.,0.],[1.,0.]])
def close(x,y,tol=2e-11):
    assert np.max(abs(np.asarray(x)-y))<tol

# d is the energy offset in the physical pickup, in units of the pointer gap.
# A common gain may be absorbed into s. Both arrays are unknown to the fit.
def channels(lam,d,s,r,ref):
    J=(Z@H+H@Z-1j*lam*(Z@H-H@Z))/2
    D=J+d*Z
    close(D,D.conj().T)
    data=s*np.diag(D,1)
    control=ref*r*part
    close(data,s*part*(m+d-.5j*lam))
    return data,control

def experiment(data,control,temp_ratio,t):
    # temp_ratio = population of the upper state divided by the lower.
    w=temp_ratio**np.arange(5)
    w=w/w.sum()
    forward,backward=[],[]
    for c in phases:
        T=np.diag(data+c*control,1)
        V=np.kron(raise_p,T)
        G=F+V+V.conj().T
        close(F@G,G@F)
        U=expm(-1j*t*G)
        p=(abs(U[5:,:5])**2)@w
        q=(abs(U[:5,5:])**2)@w
        close(p[-1],0.)
        close(q[0],0.)
        alpha=np.sin(abs(data+c*control)*t)**2
        close(p[:-1],w[1:]*alpha)
        close(q[1:],w[:-1]*alpha)
        close(p[:-1],temp_ratio*q[1:])
        close((q[1:]-p[:-1]), (q[1:]+p[:-1])*(1-temp_ratio)/(1+temp_ratio))
        forward.append(p[:-1])
        backward.append(q[1:])
    return np.array(forward),np.array(backward),w

def infer(lines,t):
    rates=(np.arcsin(np.sqrt(lines))/t)**2
    z=(rates[0]-rates[1]+1j*(rates[2]-rates[3]))/4
    D=np.imag(z.conj()[:,None]*z[None,:])
    return z,D

def recover(z,D):
    p=2*D[0,1]/D[0,2]
    u=z[1]/(z[2]*p-z[1])
    return -2*u.imag, u.real-m[1]

def check(real):
    # Leave the last line out, including its pickup amplitude.
    z,D=real
    close(D[0,2]*D[1,3],4*D[0,1]*D[2,3])

s=np.array([1.,.9,1.1,.8])
r=np.array([.9,1.1,.8,1.])
phi=.6+.8j
t=.9
ratio=.8
d=.2
rng=np.random.default_rng(781)
n=0
for lam in [-2.,-1.,-.25,0.,.25,1.,2.]:
    for j in range(32):
        sy,ry=rng.uniform(.6,1.2,(2,4))
        off=rng.uniform(-1.,1.)
        u=np.exp(1j*rng.uniform(-3,3))
        w=rng.uniform(.4,1)
        e=.75
        data,control=channels(lam,off,sy,ry,u)
        assert e*max(abs(data)+abs(control))<np.pi/2
        a,b,pops=experiment(data,control,w,e)
        obs=infer(a/pops[1:],e)
        z,D=obs
        close(z,data*control.conj())
        check(obs)
        if lam:
            gain,shift=recover(z,D)
            close(gain,lam)
            close(shift,off)
        else:
            close(D,np.zeros((4,4)))
        n+=1
print(n,"ten-state autonomous systems. Energy conservation, both pointer directions, all contrast identities passed.")

# Standard equilibrium rates do not see the relative phase. Even the complete
# probabilities admit an exact counterfeit if the reference has independent phases.
data,control=channels(1.,d,s,r,phi)
raw,rev,pops=experiment(data,control,ratio,t)
z,D=infer(raw/pops[1:],t)
close(recover(z,D),[1.,d])
for alt in (-1.,0.,.5,2.):
    trial,_=channels(alt,d,s,r,phi)
    unit=(trial/data)/abs(trial/data)
    mirror=trial*abs(data/trial)
    second=control*unit
    close(mirror,data*unit)
    for w in (.5,.8,1.):
        for tau in (.2,.9,3.,11.):
            orig=experiment(data,control,w,tau)
            false=experiment(mirror,second,w,tau)
            close(orig[0],false[0])
            close(orig[1],false[1])
print("48 reference drifts reproduce both directions exactly in the line model, checked numerically.")

# Two lines can match even with a shared phase and unknown real pickups.
# Equal moduli of both paths are required to match all four probabilities.
# Symmetric means -1/2, +1/2. The rival changes the effective energy origin.
def two_line(x,y):return np.array([-.5,.5])+x-1j*y
# cot Δθ=(x²+y²−.25)/y. Here x=0, y=.5 gives 0. Take x=.3, y=.4.
u,v=two_line(0.,.5),two_line(.3,.4)
turn=(v/u)/abs(v/u)
close(turn[0],turn[1])
for c in phases:
    close(abs(u+c),abs(v*abs(u/v)+c*turn[0]))
print("Two central lines admit gains 1 and 4/5 with the same complete pointer probabilities.")

# Five source levels. Interval test on the raw excitation probabilities.
def make_lines(lam,twist=False):
    # λ is rational, the common phase has cos=3/5, sin=4/5.
    j=acb(0,1)
    a,b=arb(4)/5,arb(9)/10
    q=[a**(k+1)/sum(a**n for n in range(5)) for k in range(4)]
    out=[]
    for k in range(4):
        c=acb(3,4)/5
        if twist and k==3:c*=acb(4,3)/5
        d0=-arb(2)/5*arb([10,9,11,8][k])/10*(arb(2*k-3)/2+arb(1)/5-j*lam/2)
        r0=-arb(2)/5*arb([9,11,8,10][k])/10*c
        assert b*(abs(d0)+abs(r0))<arb.pi()/2
        out.append([q[k]*(b*abs(d0+phase*r0)).sin()**2 for phase in (1,-1,j,-j)])
    return out,q,b

def fit(lines,q,b,err):
    # Work with intervals for raw unconditional joint probabilities.
    zs=[]
    for i,row in enumerate(lines):
        a=[((((x+arb(0,err))/q[i]).sqrt()).asin())**2/b**2 for x in row]
        zs.append(acb(a[0]-a[1],a[2]-a[3])/4)
    def det(i,k):return (zs[i].conjugate()*zs[k]).imag
    cross=det(0,2)*det(1,3)-4*det(0,1)*det(2,3)
    u=zs[1]/(zs[2]*2*det(0,1)/det(0,2)-zs[1])
    return -2*u.imag,u.real+arb(1)/2,cross
for g in (-1,1):
    lines,q,b=make_lines(g)
    a=experiment(*channels(g,d,s,r,phi),ratio,t)[0]
    close(a.T, np.array([[float(x) for x in row]for row in lines]))
    if g==1:
        print("Forward readings by final energy, references +1 -1 +i -i")
        for row in lines:print(" ".join(f"{float(x):.9f}" for x in row))
    for z in ('.000001','.00001','.0001'):
        lam,offset,cross=fit(lines,q,b,arb(z))
        assert abs(lam-g)<arb(".049") and abs(offset-arb(1)/5)<arb(".026")
        assert cross.contains(0) and abs(cross)<arb(".000025")
        print("Truth",g,"error",z,"gain",lam.str(7),"shift",offset.str(6),"holdout",cross.str(5))
lines,q,b=make_lines(1,True)
for z in ('.000001','.00001','.0001'):
    lam,offset,cross=fit(lines,q,b,arb(z))
    assert cross>arb(".00075")
    print("Drift on fourth line, error",z,"holdout",cross.str(5))

# Two resonant gaps, arbitrary common vertex rephasings, unknown line gains.
# Direct ten and eighteen state evolutions remain separate from interval tests.
def triangle_from_controls(a,b):
    return a[:-1]*a[1:]*b.conj()
def invariants(T):
    chain=T[:-1].conj()*T[1:]
    K=chain.real/chain.imag
    return K, np.diff(K,n=4)
def two_gaps(lam,shift,mesh,ratio,do_noise=False):
    n=9
    basis=np.arange(n)-(n-1)/2
    H=np.diag(basis)
    Z=np.eye(n)-np.ones((n,n))*2/n
    close(Z@Z,np.eye(n))
    D=(Z@H+H@Z-1j*lam*(Z@H-H@Z))/2+shift*Z
    weight=ratio**np.arange(n)
    weight/=sum(weight)
    theta=np.exp(1j*mesh)
    c_list=[]
    for gap in (1,2):
        z=np.diag(Z,gap)
        nl=n-gap
        pickup=rng.uniform(.8,1.,nl)*np.diag(D,gap)
        ref=rng.uniform(.7,1.,nl)*z*theta[gap:]/theta[:-gap]*np.exp(1j*rng.uniform(-3.,3.))
        if do_noise and gap==2:
            ref[-1]*=.8+.6j
        bg=np.diag(np.r_[basis,basis+gap])
        shots=[]
        twice=[]
        for c in phases:
            contact=np.kron(raise_p,np.diag(pickup+c*ref,gap))
            G=bg+contact+contact.conj().T
            close(bg@G,G@bg)
            U=expm(-1j*G)
            forward=(abs(U[n:,:n])**2)@weight
            reverse=(abs(U[:n,n:])**2)@weight
            close(forward[:nl],ratio**gap*reverse[gap:])
            shots.append(forward[:nl])
            U2=expm(-2j*G)
            twice.append((abs(U2[n:,:n])**2@weight)[:nl])
        assert max(abs(pickup)+abs(ref))<np.pi/2
        zfit,_=infer(np.array(shots)/weight[gap:],1.)
        close(zfit, pickup*ref.conj())
        zsecond,_=infer(1-np.array(twice)/(4*np.array(shots)),1.)
        close(zsecond,zfit,5e-10)
        c_list.append(zfit)
    return triangle_from_controls(*c_list)
count=0
for lam0 in (-1.5,-1.,-.5,0.,.5,1.,1.5):
    for j in range(8):
        shift=rng.uniform(-1,1)
        T=two_gaps(lam0,shift,rng.uniform(-4,4,9),rng.uniform(.5,1))
        if lam0:
            K,diff=invariants(T)
            u=np.arange(6)-2.5+shift
            poly=u**4+5*(lam0**2-1)*u**2/4+(4-lam0**2+4*lam0**4)/16
            close(K,poly/(3*lam0*(1+lam0**2)/4),5e-8)
            close(diff*lam0*(1+lam0**2),np.array([32.,32.]),1e-7)
        else:
            close((T[:-1].conj()*T[1:]).imag,np.zeros(6))
        count+=1
print(count,"eighteen-state models. Bare-energy conservation, doubled timing and repeated fourth differences passed.")

# Interval test of all 60 raw thermal excitation probabilities. The final line
# of the gap-2 arm supplies the held-out triangle; lock all settings first.
def triangle_box(lam,eps,drift=False,unknown_population=False):
    i=acb(0,1)
    rr=arb(9)/10
    w=[rr**j/sum(rr**l for l in range(9)) for j in range(9)]
    theta=[(acb(4,3)/5)**(j*j) for j in range(9)]
    C=[]
    for g in (1,2):
        lines=[]
        for j in range(9-g):
            s=arb(9+((2*j+g)%3))/10
            r=arb(9+((j+g)%3))/10
            d=arb(j-4)+arb(1+g)/2-i*lam*g/2
            phi=(acb(3,4)/5)**g * theta[j+g]/theta[j]
            if g==2: phi*=i
            if drift and j==6 and g==2: phi*=acb(4,3)/5
            data=-arb(2)/9*s*d
            ref=-arb(2)/9*r*phi
            assert abs(data)+abs(ref)<arb.pi()/2
            q=[]
            for c in (1,-1,i,-i):
                p=w[j+g]*(abs(data+c*ref).sin())**2
                val=(p+arb(0,eps))/w[j+g]
                if unknown_population:
                    p2=w[j+g]*(2*abs(data+c*ref)).sin()**2
                    val=1-(p2+arb(0,eps))/(4*(p+arb(0,eps)))
                assert val>0 and val<1
                q.append(val.sqrt().asin()**2)
            lines.append(acb(q[0]-q[1],q[2]-q[3])/4)
        C.append(lines)
    T=[C[0][j]*C[0][j+1]*C[1][j].conjugate() for j in range(7)]
    R=[T[j].conjugate()*T[j+1] for j in range(6)]
    K=[z.real/z.imag for z in R]
    diff=[K[j+4]-4*K[j+3]+6*K[j+2]-4*K[j+1]+K[j] for j in range(2)]
    return K,diff
for x in ('0','.0000001','.000001','.00001'):
    K0,diff0=triangle_box(1,arb(x))
    K1,diff1=triangle_box(1,arb(x),True)
    if x=='0':print("K =",[k.str(9) for k in K0])
    if x=='.000001':
        assert abs(diff0[0]-16)<arb('.204') and diff0[1]>13 and diff1[1]<-36
        lo,hi=arb('.993'),arb('1.007')
        assert diff0[0]*lo*(1+lo**2)<32 and diff0[0]*hi*(1+hi**2)>32
    print("Raw error",x,"first",diff0[0].str(5),"repeat",diff0[1].str(5),"drift",diff1[1].str(5))
for x in ("0",".0000001",".000001"):
    _,diff=triangle_box(1,arb(x),False,True)
    if x==".0000001":assert abs(diff[0]-16)<arb('.248') and abs(diff[1]-16)<arb('.867')
    print("Doubled timing, raw error",x,"first",diff[0].str(6),"repeat",diff[1].str(6))

# An independent thermal check of the full operator before resonant selection.
# It requires exact knowledge of the phase of the reference.
for n in range(2,10):
    for j in range(8):
        def basis():
            return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
        Q,P=basis(),basis()
        levels=np.linspace(-1.,1.,n)
        G=Q@np.diag(levels)@Q.conj().T
        sign=P@np.diag((-1.)**np.arange(n))@P.conj().T
        even=(G+sign@G@sign)/2
        odd=(G-sign@G@sign)/2
        offset=rng.normal()
        gain=rng.uniform(-2,2)
        scale=rng.uniform(.5,2)
        D=scale*(sign@G+G@sign-1j*gain*(sign@G-G@sign))/2+offset*sign
        v1,v2=[np.trace(A@A).real/n for A in (even,odd)]
        deriv=-np.trace(G@sign@D)/n
        close(deriv,-scale*v1+1j*scale*gain*v2)
        beta=min(v1,v2)**.5/4
        X=expm(-beta*G)
        rho=X/np.trace(X)
        W=np.trace(rho@(sign@G@sign-G)).real/2
        U=np.trace(rho@G).real
        C=np.trace(rho@sign@D)
        C0=np.trace(sign@D)/n
        assert W>0 and U+W<0
        close(C.imag*(U+W)/((C.real-C0.real)*W),gain,2e-8)
        # Compare the four raw second moments for the proposed pointer.
        v=[]
        for c in phases:
            V=D+c*sign
            Gtot=np.block([[G,V.conj().T],[V,G+np.eye(n)]])
            v.append(np.trace(rho@(Gtot@Gtot)[:n,:n]).real)
        close((v[0]-v[1]+1j*(v[2]-v[3]))/4,C)
print("64 arbitrary finite thermal sources. Mean flip work and second-moment inversions passed.")
