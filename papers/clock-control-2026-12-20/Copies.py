"""Shared phase and charge tests. Only the last part is a wave simulation."""
from fractions import Fraction as F
from itertools import product
from math import comb
import numpy as np

assert __debug__
# Necessary inequalities from positivity of the two decoder columns.
g, r = F(187,100), F(742,100)
assert F(490**2,68900)<g*g and F(1745**2*68900,61750**2)<r*r
u=F(1905,2233)
k,h=F(3,10),F(1,16)
def linear(a,x,e):
    return (u*(k*(a-x+e)+(x+e)/(2*k))
            +(1-u)*(h*(F(25,26)-a+x+e)+(F(1,26)-x+e)/(2*h)))
z=linear(0,0,0)
A=linear(1,0,0)-z
C=linear(0,0,1)-z
assert linear(0,1,0)==z
assert (A,z,C)==(F(19,77),F(6273,116116),F(83,29))
cost=C/((1-A*g)/(g+r)-z)
assert 724<cost<725 and 0<A*g<1
print('Three-level necessary condition: m <=',cost,'< 725')
a,b=F(29,130),F(8,65)
assert (a/b)**2 < F(490**2,68900)
assert ((1-a)/b)**2 < F(1745**2*68900,61750**2)
assert 124<9*g*r<125 and 102<9*a*(1-a)/b**2<103
print('Span three: nonpositive pair covariances require m <=',9*g*r,
      'or',9*a*(1-a)/b**2,'for the displayed bit rates.')
# One common orientation draw from the phase response of this token.
amp=(1,2,2,1)
corr=[F(sum(v*w for v,w in zip(amp,amp[i:])),10) for i in range(4)]
assert corr==[1,F(4,5),F(2,5),F(1,10)]
var=F(2,13)**2*(1-corr[2])/2
assert var==F(30,4225)
print('Quadrature covariance',var,'and variance of mean of m identical bits')
for m in [1,2,32,103,125,725,1024]:
    ind=a*(1-a)/m
    print(' m=%4d   fresh %.8f   joint %.8f'%(m,ind,ind+(1-F(1,m))*var))
# Verify the collective angular momentum bound on all number subspaces up to k=9.
blocks=0
for size in range(1,10):
    strings=list(product((0,1),repeat=size))
    rows=[[i for i,s in enumerate(strings) if sum(s)==n] for n in range(size+1)]
    for s in range(size):
        d=np.array([[(i^j).bit_count()==1 for j in rows[s+1]] for i in rows[s]],float)
        norm=np.linalg.norm(d,2)
        assert abs(norm**2-(s+1)*(size-s))<1e-10
        blocks+=1
print('Verified',blocks,'raising blocks against explicit singular values.')
# Exact token compression into a nondegenerate ladder with a number-conserving unpacking.
poly=[1]
for m in range(1,65):
    poly=[sum(poly[max(0,i-2):i+1]) for i in range(len(poly)+2)]
    assert len(poly)==2*m+1 and sum(poly)==3**m
    assert sum(i*v for i,v in enumerate(poly))==m*3**m
    assert sum((i-m)**2*v for i,v in enumerate(poly))==2*m*3**(m-1)
print('Token compression: multiplicities, mean and variance passed through m=64.')
# Explicit joint effects by deleting entries connecting different total numbers.
# Input angles expressed relative to n. Independent validation by phase quadrature.
def kron(items):
    out=np.array([[1.]])
    for item in items:
        out=np.kron(out,item)
    return out
def joint(m):
    phase=np.arange(2*m+9)*2*np.pi/(2*m+9)
    law=abs(np.exp(1j*np.outer(phase,np.arange(4)))@np.array(amp))**2/(10*len(phase))
    f=np.array([[1,2],[2,4]])/5
    numbers=np.array([j+i.bit_count() for j in range(4) for i in range(2**m)])
    match=numbers[:,None]==numbers[None,:]
    outcomes=np.array(list(product((0,1),repeat=m)))
    ef=np.array([match*kron([np.ones((4,4))]+[f if b else np.eye(2)-f for b in word])
                 for word in outcomes])
    assert np.min(np.linalg.eigvalsh(ef))>-1e-12
    assert np.max(abs(ef.sum(0)-np.eye(len(numbers))))<1e-12
    # Isometry from inserting the blank. No claim of efficient synthesis.
    vals,vec=np.linalg.eigh(ef)
    roots=(vec*np.sqrt(np.maximum(0,vals))[:,None,:])@vec.transpose(0,2,1)
    vv=roots.reshape(-1,len(numbers))
    assert np.max(abs(vv.T@vv-np.eye(len(numbers))))<2e-12
    assert np.max(abs(roots*(1-match)))<1e-7
    for i in range(19):
        t=np.pi*np.ones(m)/2 if i==0 else (np.arange(m)+1)*i*0.379
        p=float(a)+2/13*np.cos(t[:,None]-phase)
        w=law@np.prod(np.where(outcomes[:,:,None],p,1-p),axis=1).T
        for phi in (0.,1.731):
            v=kron([np.array(amp)/np.sqrt(10)]+[np.array([5,np.exp(1j*x)])/np.sqrt(26)
                                                    for x in t]).ravel()*np.exp(1j*phi*numbers)
            y=np.real(np.einsum('i,bij,j->b',v.conj(),ef,v))
            assert np.max(abs(y-w))<1e-12
            assert np.max(abs(y@outcomes-(float(a)+float(b)*np.cos(t))))<1e-12
            if m>1 and i==0:
                joint11=y@(outcomes[:,0]*outcomes[:,1])
                assert abs(joint11-float(a*a)-float(var))<1e-12
    # The missing fourth harmonic produces a parity contrast for four outputs.
    if m==4:
        p=np.arange(8)*np.pi/4
        fresh=(2*(float(a)+float(b)*np.cos(p))-1)**4
        shared=law@((2*(float(a)+2/13*np.cos(p[None,:]-phase[:,None]))-1)**4)
        alt=(-1.)**np.arange(8)/8
        assert abs(alt@shared)<1e-13 and abs(alt@fresh-2*float(b)**4)<1e-13
for m in range(1,5):
    joint(m)
print('All collective effects through m=4: positivity, completeness, dilation, rotations,')
print('marginals, joint probabilities, quadrature covariance and fourth harmonic passed.')

# Autonomous dilation with one bit. Read the clock register at finite time.
def clock_test():
    length=16
    tok=np.array(amp)/np.sqrt(10)
    f=np.array([[1.,2.],[2.,4.]])/5
    numbers=np.array([j+i for j in range(4) for i in range(2)])
    eff=np.kron(np.ones((4,4)),f)*(numbers[:,None]==numbers[None,:])
    d,v=np.linalg.eigh(eff)
    d=np.clip(d,0,1)
    no=(v*np.sqrt(1-d))@v.T
    yes=(v*np.sqrt(d))@v.T
    unit=np.block([[no,-yes],[yes,no]])
    assert np.max(abs(unit.T@unit-np.eye(16)))<1e-12
    dial=np.arange(length)
    fourier=np.exp(2j*np.pi*np.outer(dial,dial)/length)/np.sqrt(length)
    freq=2*np.pi*dial/length
    diag=np.eye(16*length)
    for j in range(4,12):
        diag[16*j:16*j+16,16*j:16*j+16]=unit
    basis=diag@np.kron(fourier,np.eye(16))
    energies=np.repeat(freq,16)
    H=(basis*energies)@basis.conj().T
    lab=np.tile(numbers,length*2)
    assert np.max(abs(H*(lab[:,None]-lab[None,:])))<2e-7
    initial=np.zeros(length*16,complex)
    for angle in np.arange(9)*2*np.pi/9:
        initial[:8]=np.kron(tok,np.array([5,np.exp(1j*angle)])/np.sqrt(26))
        coeff=basis.conj().T@initial
        assert abs(np.vdot(initial,H@initial)-freq.mean())<1e-12
        ideal=float(a)+float(b)*np.cos(angle)
        for t in np.arange(0,16.01,.25):
            y=basis@(coeff*np.exp(-1j*t*energies))
            p=abs(y.reshape(length,2,8))**2
            ticks=p.sum(axis=(1,2))
            assert max(abs(p[:,1].sum(axis=1)-ticks*ideal*((dial>=4)&(dial<12))))<1e-12
            if t.is_integer():
                assert abs(ticks[int(t)%length]-1)<1e-12
            if t==length:
                assert max(abs(y-initial))<1e-12
clock_test()
print('Autonomous dial: 256 states, 9 phases, 65 times per phase, closed return passed.')

# Flat calibration. Radial 3+1 waves with reciprocal terms and two readers.
# Evolve r times each field or time derivative. Index pairs are field, momentum.
# Only u's canonical momentum j differs from the ordinary time derivative.
def flat(n,sign=1,back=True,off=False):
    dx=1/n
    dt=dx/4
    size=6*n//5-1
    r=dx*np.arange(1,size+1)
    def bump(x):
        return np.maximum(1-x*x,0)**6
    spot=bump(r/.04)
    def rhs(t,y):
        a=y[::2]
        lap=-2*a
        lap[:,1:]+=a[:,:-1]
        lap[:,:-1]+=a[:,1:]
        lap*=n*n
        out=np.empty_like(y)
        out[::2]=y[1::2]
        out[1::2]=lap
        p,q,u,w,v,z,l=a
        j=y[5]
        # comparison pulses on for .04 each, integral of gain exactly .025
        f1=float(scale)*bump((t-.31)/.02)
        f2=float(scale)*bump((t-.39)/.02)
        drive=sign*1e8*bump((t-.055)/.045)*spot*r
        transfer=0 if off else bump((t-.215)/.035)*spot*(p-q-u)
        out[1]+=drive-p-transfer
        out[3]+=drive-4*q+transfer
        if back:
            out[4]-=f1*(w+v)+f2*(z+l)
        out[5]+=transfer
        out[7]+=f1*j
        out[9]+=f1*j-v
        out[11]+=f2*j
        out[13]+=f2*j-l
        return out
    y=np.zeros((14,size))
    def flux(x):
        return 4*np.pi*dx*(x@r)
    for it in range(4*n):
        t=it*dt
        k1=rhs(t,y)
        k2=rhs(t+dt/2,y+(dt/2)*k1)
        k3=rhs(t+dt/2,y+(dt/2)*k2)
        k4=rhs(t+dt,y+dt*k3)
        y+=(dt/6)*(k1+2*(k2+k3)+k4)
        if it+1==n:
            first=flux(y[5])
            if off:
                assert first==0
            else:
                assert first*sign>0
    if off:
        assert np.max(abs(y[4:]))==0
        return
    assert abs(flux(y[5])/first-1)<2e-10
    result=[first]
    for i in (6,10):
        charge=flux(y[i+1])
        assert abs(charge/first-1/40)<1e-9
        read=y[i]-y[i+2]
        centre=n*(4*read[0]-read[1]/2)/3
        ratio=8*np.pi*centre/charge
        assert .7<ratio<1.2
        result.extend((charge/first,ratio))
    # Disturbance check on the outgoing store profile, without dividing by
    # the small point value of u at the origin.
    return np.array(result),y[5]
area=sum(F(comb(6,i)*(-1)**i,2*i+1) for i in range(7))*2
scale=F(1,40)/(F(1,50)*area)
print('Flat radial simulation at time 1. Fixed metric, prescribed initial drive.')
print(' n      Q store         Q1/Q      local1    Q2/Q      local2')
profiles=[]
for n in (200,400,800):
    row,j=flat(n)
    profiles.append(row)
    print('%4d   % .8e   %.6f  %.6f  %.6f  %.6f'%(n,*row))
x,y,z=profiles
assert np.max(abs((z-y)/z))<.005
assert np.linalg.norm((z-y)/z)<np.linalg.norm((y-x)/z)
rev,_=flat(400,-1)
assert np.max(abs(rev/y-np.array([-1,1,1,1,1])))<1e-11
flat(200,off=True)
_,with_back=flat(200)
_,without=flat(200,back=False)
reaction=np.linalg.norm(with_back-without)/np.linalg.norm(without)
assert reaction>1e-8
print('Reversing input reversed charges. Disabling load gave zero in all store and reader fields.')
print('Relative profile change with return coupling at n=200: %.6e'%reaction)

# Autonomous quantized homogeneous modes. Piecewise-constant propagation through
# the midpoint approximation of each spatial profile, flux normalized outside.
def scatter(q,p1,p2,k,n,width):
    p=np.array([p1,p2])
    cost=float(np.sum((p+q)**2-p*p))
    if k*k<=cost:
        return None
    kr=np.sqrt(k*k-cost)
    M=np.eye(2)
    # u'' = -K(x)^2 u. Use exact interval transfer, then match travelling waves.
    for i in range(n):
        x=(i+.5)/n
        z=np.clip(2*x-np.arange(2),0,1)
        gate=z*z*(3-2*z)
        local=np.sqrt(k*k-np.sum((p+gate*q)**2-p*p))
        a=local*width/n
        c,s=np.cos(a),np.sin(a)
        M=np.array([[c,s/local],[-local*s,c]])@M
    r,t=np.linalg.solve(np.column_stack([M@[1,-1j*k],[-1,-1j*kr]]),-M@[1,1j*k])
    assert abs(abs(r)**2+(kr/k)*abs(t)**2-1)<1e-10
    return abs(r)**2

print('Clock scattering. Reflection probabilities over 54 endpoint and midpoint cases.')
for width in (0.025,0.25,2.0):
    for n in (64,256):
        rates=[]
        for q,x,y,k in product((1.,1.5,2.),(-.25,0,.25),(-.25,0,.25),(10.,11.)):
            r=scatter(q,x,y,k,n,width)
            assert r is not None and r<1/1296
            assert min(x+q,y+q)>=.75
            assert abs(r-scatter(-q,-x,-y,k,n,width))<1e-12
            rates.append(r)
        print(' width %.3f  slices %3d  max R %.6e'%(width,n,max(rates)))
    if width==.025:
        assert max(rates)>.0005
assert scatter(2,.25,.25,3,256,1) is None
assert scatter(1,-.25,-.25,1,256,1) is None
print('Checked both charge signs, flux conservation and two closed output channels.')

# Spatial check. Irregular weighted graphs, nonuniform clocks, zero mode vs other modes.
rng=np.random.default_rng(176)
print('Spatial modes, two unit gains. Sudden change of a common gate, unit path weights.')
for L in (2,4,8,16,32,64):
    edges=np.diff(np.eye(L),axis=0)
    g=np.ones(2)
    M=np.eye(3)
    M[0,1:]=-g
    A=M.T@M
    amp2=2**3/np.linalg.det(np.eye(3)+A)
    assert abs(amp2-2/3)<1e-14 and abs(np.linalg.det(A)-1)<1e-14
    freq=np.sqrt(np.maximum(0,np.linalg.eigvalsh(edges.T@edges)[1:]))
    excess=freq.sum()*(np.trace(A)+np.trace(np.linalg.inv(A))-6)/4
    assert abs(excess-(1/np.tan(np.pi/(4*L))-1))<1e-10
    print(' sites=%2d   vacuum probability %.6e   excess %.6f'%(L,amp2**(L-1),excess))
    for t in range(20):
        gain=rng.uniform(size=(L,2))
        p=rng.normal(size=(L,3))
        x=rng.normal(size=(L,3))
        weight=rng.uniform(.2,2.,size=L-1)
        def energy(pos):
            d=edges@pos
            return (weight@((d[:,0]-((gain[:-1]+gain[1:])*d[:,1:]).sum(1)/2)**2
                            +(d[:,1:]**2).sum(1)))/2
        assert abs(energy(x)-energy(x+rng.normal(size=(1,3))))<1e-10
        shifted=p[:,1:]+p[:,:1]*gain
        assert np.allclose(shifted.sum(0)-p[:,1:].sum(0),(gain*p[:,:1]).sum(0))
        late=p[:,1:]+p[:,:1]*g
        assert np.allclose(late.sum(0),p[:,1:].sum(0)+g*p[:,0].sum())
        assert (late.sum(0)**2).sum()<=L*(late**2).sum()+1e-10
print('120 nonuniform gate and graph checks. Covered and partial charge identities passed.')
