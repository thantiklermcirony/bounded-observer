"""Two force-free histories and the price of interpolating between them. Synthetic."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as Q
from math import pi, sin, cos, sqrt, isqrt
import numpy as np
getcontext().prec=78
r,y,P=D(8),D('.75'),D('1.5')
def layers(rows):
    K,b0,R0=D(1),D(0),r
    result=[(D(0),r,D(1),D(0),D(0))]
    for R,k in rows:
        R,k=D(R),D(k)
        b=1-R0/R+R0/R*b0
        a=r/R
        result.append((b/(a*K*K),R,K,b,k))
        K,b0,R0=K*k,b*k*k,R
    return result
def f(U,data):
    z,R,K,b,k=data
    a=r/R
    x=y+U/r
    h=(b+a*K*K*x*x).sqrt()
    H=(b+a*K*K*y*y).sqrt()
    return R*(1-k)*(h-H),(1-k)*K*K*x/h
def solve(A,B):
    M=[x+[v] for x,v in zip(A,B)]
    for j in range(len(A)):
        i=max(range(j,len(A)),key=lambda v:abs(M[v][j]))
        M[i],M[j]=M[j],M[i]
        s=M[j][j]
        M[j]=[v/s for v in M[j]]
        for i in range(len(A)):
            if i!=j:
                s=M[i][j]
                M[i]=[x-s*y for x,y in zip(M[i],M[j])]
    return [row[-1] for row in M]
def balance(layer,t):
    n=len(t)
    return (-1)**n*f(P,layer)[0]+2*sum((-1)**i*f(q,layer)[0] for i,q in enumerate(t))
def cuts(rows):
    n=len(rows)
    t=[P*D(str(sin((i+1)*pi/(2*n+2))**2)) for i in range(n)]
    for _ in range(32):
        B=[-balance(layer,t) for layer in rows]
        A=[[2*(-1)**i*f(q,layer)[1] for i,q in enumerate(t)] for layer in rows]
        dt=solve(A,B)
        t=[x+z for x,z in zip(t,dt)]
        assert 0<t[0] and t[-1]<P and sorted(t)==t
        if max(map(abs,dt))<D('1e-40'): break
    assert max(abs(balance(layer,t)) for layer in rows)<D('1e-42')
    return t
rows=layers([(12,'.9'),(18,0)])
t=cuts(rows)
print('Three matched cuts:',' '.join('%.12f'%x for x in t))
for layer in rows:
    print("Radius %d  deposits at boundaries"%layer[1],
          ' '.join('%.10f'%f(v,layer)[0] for v in t+[P]),
          ' first affine %.10f'%(f(P,layer)[0]*t[0]/P))
    assert abs(balance(layer,t))<D('1e-60')
for N in range(2,9):
    rr=layers([(8+4*i,'.97' if i+1<N else '0') for i in range(1,N)])
    tt=cuts(rr)
    print('N %d   first cut %.9f   last cut %.9f   imbalances below 1e-42'%(N,tt[0],tt[-1]))
# A rational contraction test encloses the matching cuts, with no use of the solver above.
scale=10**32
def rt(x):
    k=isqrt((x*scale*scale)//1)
    return Q(k,scale),Q(k+1,scale)
layers_q=[(Q(8),Q(0),Q(1),Q(1)),(Q(6,5),Q(1,3),Q(2,3),Q(1)),
          (Q(18),Q(1,3)+Q(18,100),Q(36,100),Q(9,10)**2)]
u=[Q('.207451570799'),Q('.725059530727'),Q('1.267607959928')]
def level(j,p):
    c,b,a,l=layers_q[j]
    return rt(b+a*(Q(3,4)+Q(p)/8)**2)
def deposit(j,p,e):
    return layers_q[j][0]*(level(j,p)[e]-level(j,0)[1-e])
def speed(j,p,e):
    c,b,a,l=layers_q[j]
    return c*a*(Q(3,4)+Q(p)/8)/8/level(j,p)[1-e]
def lin(w,z):
    return (sum(min(a*x,a*y) for a,(x,y) in zip(w,z)),
            sum(max(a*x,a*y) for a,(x,y) in zip(w,z)))
q=Q('1e-7')
B=[lin([2,-2,2,-1],[(deposit(j,a,0),deposit(j,a,1)) for a in u+[Q('1.5')]]) for j in range(3)]
err=[[(speed(j,x-q,0),speed(j,x+q,1)) for x in u] for j in range(3)]
ai=np.linalg.inv(np.array([[float(2*(-1)**i*speed(j,x,0)) for i,x in enumerate(u)] for j in range(3)]))
for j in range(3):
    w=[Q(round(float(z)*1e8),10**8) for z in ai[j]]
    residual=max(map(abs,lin(w,B)))
    jac=sum(max(abs((i==j)-2*(-1)**i*v)
                for v in lin(w,[row[i] for row in err])) for i in range(3))
    assert residual<q/2 and jac<Q(1,2)
print('Three exact cuts certified within 1e-7 around printed centers.')
for j,h in [(1,Q('.004')),(2,Q('.035'))]:
    lo,hi=deposit(j,u[0]-q,0),deposit(j,u[0]+q,1)
    assert lo>4*h
    aff=deposit(j,Q(3,2),0)*(u[0]-q)*Q(2,3)
    if j==2:
        assert hi<Q('.151') and aff>Q('.161')
    print('Gate',j,'first packet exceeds four widths; affine minus true approximately %.6f'%(aff-hi))
assert deposit(2,u[1]-q,0)-deposit(2,u[0]+q,1)>Q('.07')
# Closed inversion from one balanced order and one total deposit.
from random import Random
rng=Random(4431)
for run in range(250):
    a=D(rng.randrange(25,89))/100
    G=D(rng.randrange(50,150))/100
    y0=D(rng.randrange(50,86))/100
    P0=r*(1-y0)/G*D(rng.randrange(25,90))/100
    def receive(q):
        def lapse(v): return (1-a+a*(y0+G*P0*v/r)**2).sqrt()
        return r/(a*G)*(lapse(q)-lapse(0))
    low,high=D(0),D('.5')
    for _ in range(210):
        beta=(low+high)/2
        if receive(beta+D('.5'))-receive(beta)<receive(1)/2:low=beta
        else:high=beta
    shift=D('.25')-beta
    h=a.sqrt()*receive(1)/P0
    M=shift/2+3*h*h/(32*shift)
    ell=(1-h*h)*(M*M/(h*h)-D('.25'))
    recovered=r/P0*((1-a)/(a*ell)).sqrt()
    assert shift>0 and abs(recovered-G)<D('1e-50')
    assert abs((M-D('.5'))*P0*recovered/r-y0)<D('1e-50')
print('250 inverse recoveries of coupling and initial lapse passed.')
# Pulse, pressure and clock changes through the three shells.
for step in range(2001):
    s=D(step)/2000
    E=P*s**2*(3-2*s)
    L=6*P*s*(1-s)/50
    x0=(D(17)/24).sqrt()
    y1=y+E/r
    x=x0+f(E,rows[1])[0]/D('1.2')
    y2=D('.9')*x
    z0=(D(1)/3+D('.54')*x0*x0).sqrt()
    z=z0+f(E,rows[2])[0]/18
    w=z0-D(2)/18
    L1=L*(y1/x)**2
    L2=D('.9')*L1*(y2/z)**2
    def stress(v,b,p,q):
        ratio=(1/(v*b)-1)/4+(q/b-p/v)/(2*(v-b))
        assert 0<b<v<=1 and abs(ratio)<1
    stress(D(1),y1,0,L)
    stress(x,y2,L1,D('.9')*L1)
    stress(z,w,L2,0)
    assert abs(12*(1-x*x)-8*(1-y1*y1))<D('1e-57')
    assert abs(18*(1-z*z)-12*(1-y2*y2))<D('1e-57')
    assert abs(f(E,rows[2])[1]-D('.9')*y1*y2/(x*z))<D('1e-57')
print('2001 pressure, mass-matching and power-transfer samples passed.')
def step5(x):
    t=np.clip(x,0.,1.)
    return t**3*(10-15*t+6*t**2)
def bump(x):
    t=np.clip(x,0.,1.)
    return 30*t*t*(1-t)**2
def phase(load,width,Bfirst,veto=False):
    u=v=angle=0.
    for k,amount in enumerate(np.diff([0]+load)):
        if (k%2==0)==Bfirst:
            # V changes with U fixed. The gate force vanishes.
            assert u<=width or u>=2*width
            v+=amount
        else:
            # U changes with V fixed.
            assert (v<=width or v>=2*width) and (not veto or v<.153 or .159<v)
            trigger=step5(v/width-1)
            if veto:trigger*=1-step5((v-.153)/.006)
            angle+=pi*(step5((u+amount)/width-1)-step5(u/width-1))*trigger
            u+=amount
    return angle
src=np.array([1,0,0,0],complex)
bell=np.array([0,1,1,0],complex)/sqrt(2)
h=(src-bell)/sqrt(2)
H=np.outer(h,h.conj())
def ket(angle):
    U=np.eye(4)+(np.exp(-1j*angle)-1)*H
    assert np.max(abs(U@U.conj().T-np.eye(4)))<2e-14
    return U@src
for j,width in [(1,.004),(2,.035)]:
    loads=[float(f(q,rows[j])[0]) for q in t+[P]]
    for sign in (0,1):
        v=ket(phase(loads,width,sign))
        assert np.linalg.norm(v-[src,bell][sign])<1e-12
    if j==2:
        alt=[loads[-1]*float(q/P) for q in t+[P]]
        assert np.linalg.norm(ket(phase(loads,width,1,True))-bell)<1e-12
        assert np.linalg.norm(ket(phase(alt,width,1,True))-src)<1e-12
    print('Radius %d exact order test on local qubit pair passed.'%rows[j][1])
print('Far veto separates actual and endpoint-matched affine histories.')
for phase0 in np.linspace(0,2*pi,257):
    v=ket(phase0)
    probability=abs(np.vdot(bell,v))**2
    assert abs(probability-2*abs(np.linalg.det(v.reshape(2,2))))<1e-13
    assert abs(probability-sin(phase0/2)**2)<1e-13
# Test the integrated force-noise equality on the full swept strip.
u0=.035
s,w=np.polynomial.legendre.leggauss(8)
m=bump((s+1)/2)
norm=np.sum(m*w)/2
assert abs(norm-1)<1e-13
print('257 intermediate phase and entanglement checks. Integrated force spread %.10f.'%(pi*norm**2/2))

# The omitted scalar phase is restored for the centered connection and its forces.
C=H-np.eye(4)/2
assert np.linalg.norm(C@C-np.eye(4)/4)<1e-14
for p0 in np.linspace(0,2*pi,257):
    psi=ket(p0)*np.exp(1j*p0/2)
    assert abs(np.vdot(psi,C@psi))<1e-14
    assert abs(np.linalg.norm(C@psi)-.5)<1e-14
    assert np.linalg.norm(psi-cos(p0/2)*src-1j*sin(p0/2)*bell)<1e-14
print('257 centered-connection states give zero mean and 0.5 standard deviation of the generator.')
# Numerically integrate sampled convex interpolants between the two equal-dose routes.
# Use the first segment, parameterized by u/h. Afterwards the first gate is complete.
for j,width in [(1,.004),(2,.035)]:
    u1=float(f(t[0],rows[j])[0])/width
    for frac in np.linspace(0,1,25):
        # A and B fractions of the first incoming packet.
        A=1-frac
        pts={0.,u1}
        for dose in (A,frac):
            if dose:
                pts.update(v/dose for v in (1.,2.) if v/dose<u1)
        vals=sorted(pts)
        answer=0.
        for l,r0 in zip(vals,vals[1:]):
            turns=(l+r0)/2+(r0-l)*s/2
            answer+=(r0-l)/2*np.sum(w*bump(A*turns-1)*step5(frac*turns-1)*A)
        # If U has not passed 2h by the end of segment 1, V has.
        answer+=1-step5(A*u1-1)
        assert -1e-12<=answer<=1+1e-12
        if frac==0: assert abs(answer)<1e-12
        if frac==.5: assert abs(answer-.5)<1e-12
        if frac==1: assert abs(answer-1)<1e-12
print('50 interpolated histories checked, including half-rotation at equal mixing.')

