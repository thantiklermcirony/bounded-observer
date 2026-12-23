"""Outward-rounded trajectory enclosures and the two quantum readers."""
import itertools
import numpy as np
from flint import arb as A,ctx
from scipy.integrate import solve_ivp
from math import pi
ctx.prec=192
one=A(1)
R=A(13)/10
assert 3<A.pi()
assert (one/2).exp()<A(5)/3
assert (3*A(2).sqrt()).sinh()/(2*A(2).sqrt())<13
assert (A(3)/2*A(2).sqrt()).sinh()**2/2 < 9
assert 6-A(5)/3*13/4>0
def prod(a,b,n):
    return sum((a[i]*b[n-i] for i in range(n+1)),A(0))
def series(k,start,m,R):
    # u,p,b,h,w = displacement, velocity, exp(2s), S^2, SC.
    # L=integral of (p^2+b*h)/2. J=integral of ungated polynomial.
    u,p,b,h,w=([a] for a in start)
    z=[];l=[];L=[A(0)];J=[A(0)]
    for j in range(m):
        z.append(prod(u,u,j)/R**2)
        l.append(z[j]-prod(z,z,j))
        J.append(16*prod(l,l,j)/(j+1))
        L.append((prod(p,p,j)+prod(b,h,j))/(2*(j+1)))
        u.append(p[j]/(j+1))
        p.append(-prod(b,w,j)/(j+1))
        b.append(2*b[j]/(j+1))
        h.append(2*prod(w,p,j)/(j+1))
        w.append((p[j]-2*k*prod(h,p,j))/(j+1))
    return u,p,b,h,w,L,J
def at(c,x):
    r=c[-1]
    for y in c[-2::-1]:r=y+x*r
    return r
def solve(k,velocity=A(6),R=R):
    N=128
    dt=one/(4*N)
    m=16
    # Taylor coefficient of degree m enclosed everywhere on [0,1/4].
    coarse=series(k,[A(0,1.52),A(0,6.07),A(0,1.68),A(0,9.1),A(0,13.1)],m,R)
    point=[A(0),velocity,one,A(0),A(0)]
    accum=J=A(0)
    vals={}
    for j in range(N):
        a=series(k,point,m-1,R)
        for poly,box in zip(a,coarse): poly.append(box[-1])
        end=[at(c,dt) for c in a]
        accum+=end[5]
        if j+1 in (32,64,120,128): vals[j+1]=accum
        if end[0]<R:
            J+=end[6]
        elif point[0]>R: pass
        else:
            assert point[0]<R<end[0]
            lo,hi=A(0),dt
            for _ in range(38):
                mid=(lo+hi)/2
                x=at(a[0],mid)
                if x<R: lo=mid
                elif x>R: hi=mid
                else: break
            # Here f in [0,1], so root uncertainty costs at most this duration.
            assert hi-lo<A('1e-13')
            J+=at(a[6],lo)+A(0).union(hi-lo)
        if j+1==120: assert end[0]>R
        point=end[:5]
    assert J.rad()<A('1e-12')
    W=(one/4).exp()+2*(one/8).exp()+3
    d=(vals[128]-W*vals[64]+(2*W-4)*vals[32])/2**24
    assert d.rad()<A("1e-17")
    return J,d,point[0]
ks=[1,0,-1,-2]
table=[]
print("Arb 192 bits. 128 Taylor steps of order 15 plus an interval remainder.")
for k in ks:
    J,d,x=solve(k)
    table.append(J)
    print("q=%2d u(1/4) %s   integrated response %s   gravity contrast %s"%(k,x.str(10),J.str(13),d.str(11)))
    def rhs(s,Y):
        x,p,j=Y
        z=(x/1.3)**2
        v=np.sin(2*x)/2 if k==1 else x if not k else np.sinh(2*np.sqrt(-k)*x)/(2*np.sqrt(-k))
        return [p,-np.exp(2*s)*v,16*z*z*max(0,1-z)**2]
    diag=solve_ivp(rhs,[0,.25],[0.,6.,0.],method="DOP853",rtol=2e-13,atol=1e-15,max_step=.00075)
    assert diag.success and abs(float(J)-diag.y[-1,-1])<1e-11
print("Independent DOP853 responses agree within 1e-11.")

# The six decimal couplings are fixed for all four candidate laws.
g=[A(x) for x in ("4619.53170","1962.49820","1102.62029","3412.00917","1448.31324","2516.50878")]
J0=[A(x) for x in ("0.08889323411237","0.08923326778409","0.08969364061678","0.09031783725675")]
G=sum(g)
assert G<16000
pairs=list(itertools.combinations(range(4),2))
slopes=[]
for (i,j),g0 in zip(pairs,g):
    defect=max(abs(2*g0*(table[i]-J0[i])),abs(2*g0*(table[j]-J0[i])-A.pi()))
    assert defect<A('2e-8')
    slopes.append(float(g0))
print("6 fixed pairs. Sum of couplings",G.str(12),"maximum relevant polar error below 2e-8 rad.")
M=2**88; V=M*2**24
eta=one/2**67
L=A.pi()/2**44
assert A.pi()**2/3/L**2/M**2/2+3*L**2 < 36*one/M
r=(6/A(M).sqrt()+(400*eta+400000*one/M)/8)*A(3).exp()
assert r<A('7e-12')
assert (one+eta)*16000*13*A(2).sqrt()<400000
assert (22*A(2).sqrt()+6*66/A(2).sqrt())<400
assert 2+6*3*(1+eta)+2*(1+eta)<24
dstate=(G/4)*((1+eta)*13*r+eta)
error=(dstate+A(3).sqrt()*A('1e-8'))**2
assert error<A('1.25e-13') and dstate<A('3.36e-7')
print("Uniform sqrt relative energy",r.str(11),"pointer norm error",dstate.str(10))
print("Joint read error upper",error.str(10))
energy=2*r*(12+2*r)/2+2*r*(6+2*r)+3*G/M
assert energy<2e-10
rate=4*eta+((1+eta)**2*energy+26*3*eta)/2**24
W=(one/4).exp()+2*(one/8).exp()+3
geometry=rate*(one/4+W/8+(2*W-4)/16)
assert geometry<A("3e-17")
print("Worst mean geometric three-time difference from classical",geometry.str(10))
unc=A.pi()/(2*V*one/2**68)+eta
assert unc<A('1e-13')
print("Material clock rms deviation upper",unc.str(10))

# Independent enumeration of all 64 ideal six-test outcomes.
for true in range(4):
    prob=np.array([np.cos(s*(float(table[true])-float(J0[i])))**2 for s,(i,j) in zip(slopes,pairs)])
    total=err=0.
    for mask in range(64):
        pr=1.
        for j in range(6):
            pr*=prob[j] if not (mask>>j&1) else 1-prob[j]
        champ=0
        for j in (1,2,3):
            if mask>>pairs.index((champ,j))&1: champ=j
        total+=pr
        if champ!=true: err+=pr
    assert abs(total-1)<1e-12 and err<1e-12
print("All 256 label and six-test combinations checked for the ideal decoder.")

# Unknown launch speed. The same curvature, source and kinetic normalization are used.
print("Unknown central speed in [5.94, 6.06]. Two radial responses, one register.")
xmax=A('1.515')
assert xmax<A.pi()/2
assert (2*xmax*A(2).sqrt()).sinh()/(2*A(2).sqrt())<13
assert (xmax*A(2).sqrt()).sinh()**2/2 <9
assert A('5.94')-A(5)/3*13/4>0
ranges=[(294,315),(449,481),(661,708),(951,1019)]
band=[]
for k,limits in zip(ks,ranges):
    row=[]
    for speed in [A("6.06"),A("5.94")]:
        big=solve(k,speed,R)[0]
        little=solve(k,speed,R/2)[0]
        diff=big/2-little
        assert limits[0]<10**6*diff<limits[1]
        row.append((big,diff))
    assert row[0][0]<A('.0896')<row[1][0]
    print("q=%2d raw range %.9f..%.9f   compensated millionths of s %.6f..%.6f"%
          (k,float(row[0][0]),float(row[1][0]),float(row[0][1]*10**6),float(row[1][1]*10**6)))
    band.append([r0[1] for r0 in row])
assert min(y[0]-x[1] for x,y in zip(ranges,ranges[1:]))>=134
# Period 1/800. Windowed QFT. Power coefficients are exact integers.
coef=np.array([1],dtype=object)
for _ in range(8):coef=np.convolve(coef,np.ones(32,dtype=object))
Z2=sum(i*i for i in coef)
assert len(coef)==249 and sum(coef)==32**8 and Z2*249>=32**16
assert (A.pi()*800*60/10**6).sin()>A('.15')
amp=32**8/A(Z2).sqrt()/(32*A('.15'))**8
GG=A.pi()*800*255
assert GG<641000
assert (one+eta)*GG*33*A(2).sqrt()<31*10**6
assert A("6.06")*3*(1+eta)+2*(1+eta)+2<24
assert one/(A(3*M).sqrt()*A('5.94'))<A("1e-14")
assert (1-A('1e-14')).rsqrt()<A('1.001')
rr=(6/A(M).sqrt()+(400*eta+31*10**6*one/M)/8)*A(3).exp()
ds=GG/4*((1+eta)*34*rr+eta)
assert rr<A("7e-12")
P=(ds+amp)**2
print("Sine tail amplitude",amp.str(10),"state error",ds.str(10),"combined failure bound",P.str(10))
assert P<A("5.14e-9") and ds<A("3.74e-5") and amp<A("3.44e-5")
rate2=4*eta+((1+eta)**2*(3*rr*(13+3*rr)/2+3*rr*(6+3*rr)+3*GG/M)+27*3*eta)/2**24
geometry2=rate2*(one/4+W/8+(2*W-4)/16)
assert geometry2<A("2.52e-17")
print("Robust apparatus mean three-time comparison error upper",geometry2.str(10))
# Exact ideal read probability evaluated by the DFT at sample phase values.
kets=np.zeros(256)
kets[:249]=np.array(coef,dtype=float)/np.sqrt(float(Z2))
assert abs(kets@kets-1)<1e-14
centres=np.arange(256)*1250/256
lo,hi=np.array(ranges).T
dist=np.min([np.maximum(0,np.maximum(lo-t[:,None],t[:,None]-hi))
            for t in (centres-1250,centres,centres+1250)],axis=0)
outcome=np.argmin(dist,axis=1)
worst=0.
for row,(x0,x1) in enumerate(ranges):
    for phase in np.linspace(x0-6,x1+6,101):
        ph=np.exp(-2j*np.pi*np.arange(256)*phase/1250)
        psi=np.fft.ifft(kets*ph,norm="ortho")
        err=float(np.sum(abs(psi[outcome!=row])**2))
        worst=max(worst,err)
assert worst<float(amp)**2
print("404 independent discrete Fourier diagnostics passed. Sample worst ideal error %.3g"%worst)
