"""R88. Exchange-only readout and coherent reset. NumPy, no external input."""
from fractions import Fraction as F
from math import sqrt,pi,asin,tan
from cmath import exp,phase
import numpy as np
I=np.eye
tensor=np.kron
def close(x,y):
    assert np.max(np.abs(x-y))<2e-11
def swap(n,i,j):
    a,b=1<<(n-i),1<<(n-j)
    return I(2**n,dtype=np.int64)[:,[x^a^b if bool(x&a)!=bool(x&b) else x for x in range(2**n)]]
def ss(n,i,j):
    return (I(2**n)-swap(n,i,j))/2
def act(states,op,ports):
    n=len(states).bit_length()-1
    assert len(states)==2**n and states.ndim==2
    ix=[p-1 for p in ports]
    order=ix+[p for p in range(n) if p not in ix]+[n]
    view=states.reshape([2]*n+[-1]).transpose(order)
    v=(op@view.reshape(len(op),-1)).reshape(view.shape)
    return v.transpose(np.argsort(order)).reshape(states.shape)
def normsq(z):return np.sum(np.abs(z)**2,axis=0)
# Spin zero and one of a single pair. Triplet order m=+1,0,-1.
s=np.array([0,1,-1,0])/sqrt(2)
tp=np.array([1,0,0,0])
tm=np.array([0,0,0,1])
tz=np.array([0,1,1,0])/sqrt(2)
basis=np.stack([s,tp,tz,tm],1)
ss0=tensor(s,s)
R0=(tensor(tp,tm)-tensor(tz,tz)+tensor(tm,tp))/sqrt(3)
code=np.stack([ss0,R0],1)
close(code.T@code,I(2))
# Six-term M, exact polynomial and eigenspace construction.
eye=I(16,dtype=np.int64)
M=sum(m*(eye+swap(4,i,j)) for i,j,m in [(1,2,1),(1,3,2),(2,3,2),(3,4,1)])
poly=(M-6*eye)@(M-8*eye)@(M-12*eye)@((M-8*eye)@(M-8*eye)-8*eye)
assert not poly.any()
assert not (M@swap(4,1,2)-swap(4,1,2)@M).any()
spec,O=np.linalg.eigh(M)
close(spec,np.sort([6]*2+[8]*3+[12]*5+[8-2*sqrt(2)]*3+[8+2*sqrt(2)]*3))
W=(O*np.exp(-1j*pi*(np.sqrt(spec+.25)+.5)))@O.T
close(W.conj().T@W,I(16))
r=exp(-4j*pi*sqrt(2));v=exp(-1j*pi*(1+sqrt(33)))
S=ss(2,1,2);T=I(4)-S
P=[tensor(a,b) for a in [S,T] for b in [S,T]]
for p in P:close(p@p,p)
win=np.stack([tensor(b,s) for b in basis.T],1)
win2=W@win
close(W@win2,win@np.diag([1,r,r,r]))
close(P[0]@win2[:,0],win2[:,0]);close(P[3]@win2[:,1:],win2[:,1:])
print('PASS exact polynomial and swap symmetry, 16-state spectrum, copy and second encounter')
# Naive and reordered local reset.
seed=np.stack([tensor(b,ss0) for b in basis.T],1)
A4=(1,2,3,4);B4=(3,4,5,6)
naive=act(act(act(seed,W,A4),W,B4),W,A4)
naive_pass=normsq(act(naive,S,(3,4)))
close(naive_pass,np.array([1,.25,.25,.25]))
AC=(1,2,5,6)
first=act(seed,W,AC)
triple=act(first,W,A4)
for j in (1,3,5):close(normsq(act(triple,S,(j,j+1))),np.array([1,0,0,0]))
close(act(triple,W,A4),first@np.diag([1,r,r,r]))
print('PASS naive reset probability 1/4 on all triplet basis states, reordered local reset exact')

# Every requested one-pair singlet phase is implemented by two identical positive contacts.
schedule=[]
def K(q):
    assert abs(abs(q)-1)<1e-10
    angle=(-phase(q))%(2*pi)
    if abs(q-1)<1e-11:return I(4)
    k=1/tan(angle/4)
    assert k>0
    single=T+((k-1j)/(k+1j))*S
    close(single@single,T+q*S)
    schedule.append(k)
    return single@single
close(tensor(K(r),I(4))@W@win2,r*win)
schedule.clear()
z=r.conjugate()
echo=W@tensor(I(4),K(z))@W
close(echo,z*P[0]+v*P[1]+r*P[2]+P[3])
common=r*v/z
full=tensor(K(r/z),K(v/z))@echo
delta=pi*(8*sqrt(2)+sqrt(33)+1-18)
close(full,common*(I(16)+(exp(1j*delta)-1)*P[3]))
assert F(1414213,10**6)**2<2<F(1414214,10**6)**2
assert F(5744562,10**6)**2<33<F(5744563,10**6)**2
assert F(1,2)<9*(8*F(1414213,10**6)+F(5744562,10**6)-17)
assert 9*(8*F(1414214,10**6)+F(5744563,10**6)-17)<1
print(f'PASS W phase W on every column, controlled angle/pi {delta/pi:.9f}')
schedule=schedule*18
alpha=9*delta
h=1/tan(alpha/2)**2
beta=2*asin(sqrt(2/3*(1-h)))
phi=2*asin(sqrt(2/3))
def local(q,i,j):
    return act(I(16),K(q),(i,j))
def cross(angle):return local(exp(-1j*angle),1,3)
V=cross(beta)
Vi=cross(-beta)
L=cross(phi)
Li=cross(-phi)
A=code.T@V@code
Z=np.diag([1,exp(1j*alpha)])
D=Z@A.conj().T@Z@A
N=-1j*exp(-1j*alpha)*D
close(N,N.conj().T);close(N@N,I(2));close(np.trace(N),0)
a,b=code.T@L@ss0
close(abs(a),1/sqrt(2));close(abs(b),1/sqrt(2))
xi=pi/2-phase(a.conjugate()*N[0,1]*b)
R=local(exp(-1j*xi),1,2)@L
Ri=Li@local(exp(1j*xi),1,2)
close(Ri@R,I(16))
X=code.T@Ri@code@N@code.T@R@code
close(X@X,I(2));close(X,X.conj().T);close(np.diag(X),0)
corr=K(r*1j*exp(1j*alpha))
print(f'PASS logical reflection, beta={beta:.9f}, xi={xi:.9f}, balanced amplitudes')
print('Gates in this construction:',38,'writers and',2*len(schedule),'finite positive contacts')
print(f'Momentum ratio range {min(schedule):.8f} to {max(schedule):.8f}')
ext=(5,6,7,8)
def cycle(seed):
    u=act(seed,W,A4)
    u=act(u,R,ext)
    u=act(u,V,ext)
    for _ in range(9):u=act(u,full,B4)
    u=act(u,Vi,ext)
    for _ in range(9):u=act(u,full,B4)
    u=act(u,Ri,ext)
    u=act(u,W,A4)
    return act(u,corr,(1,2))
inputs=np.stack([tensor(tensor(b,s),d) for b in basis.T for d in code.T],1)
ideal=np.zeros((8,8),complex);ideal[:2,:2]=I(2)
ideal[2:,2:]=tensor(I(3),X)
out=cycle(inputs)
g=common**18*r*1j*exp(1j*alpha)
close(out,g*inputs@ideal)
close(cycle(out),g*g*inputs)
close(normsq(act(out,S,(3,4))),np.ones(8))
for p in [(5,6),(7,8)]:close(normsq(act(out[:,::2],S,p)),np.array([1,0,0,0]))
print('PASS complete 256-amplitude isometry on all eight input-code columns')
print('PASS independent sector flags at both external pairs, clean work pair and coherent double-run undo')
# If a local flag is copied to an inaccessible classical register, the two sectors decohere.
initial=(inputs[:,0]+inputs[:,2])/sqrt(2)
after=cycle(initial[:,None])
branches=[cycle(act(after,P0,(5,6))) for P0 in [S,T]]
rho=sum(b@b.conj().T for b in branches)
close(rho,(np.outer(inputs[:,0],inputs[:,0])+np.outer(inputs[:,2],inputs[:,2]))/2)
close(initial@rho@initial,.5)
print('PASS retained independent measurement removes cross-sector coherence, return fidelity 1/2')
# Continuous positive angular weights. Seven angular encounters instead of 160.
def angular(d,e,f):
    op=sum(w*(eye+swap(4,i,j)) for i,j,w in [(1,2,e),(3,4,f),(1,3,d),(1,4,d),(2,3,d),(2,4,d)])
    values,vecs=np.linalg.eigh(op)
    expected=sorted([6*d]+[6*d+2*f]*3+[6*d+2*e]*3+
                    [2*d+2*(e+f)]+[4*d+2*(e+f)]*3+[8*d+2*(e+f)]*5)
    close(values,np.array(expected))
    assert 1.99999<min(values) and max(values)<9025
    result=(vecs*np.exp(-1j*pi*(np.sqrt(values+.25)+.5)))@vecs.T
    close(result.conj().T@result,I(16))
    return result

d=616;Fsum=16387/8
# Exact square bounds, including the positivity of x,y and both weights.
assert F(6079,100)**2 < F(14785,4) < F(6080,100)**2
assert 15**2 < 4*(F(14785,4)+F(16387,8))-(90+F(6080,100))**2
assert 4*(F(14785,4)+F(16387,8))-(90+F(6079,100))**2 < 16**2
assert (90+F(6079,100)-16)/2>F(6080,100)
for j,b in enumerate([2,4,8]):
    assert F(1,4)+d*b+2*F(16387,8)==[73,81,95][j]**2

A=sqrt(14785/4)
h0=A+90
g0=sqrt(4*(A*A+Fsum)-h0*h0)
x,y=(h0+g0)/2,(h0-g0)/2
e,f=(x*x-A*A)/2,(y*y-A*A)/2
close(e+f,Fsum)
G=angular(d,e,f)
p0=lambda nu:exp(-1j*pi*(nu+.5))
close(G,p0(A)*P[0]+p0(y)*P[1]+p0(x)*P[2]+p0(73)*P[3])
print(f'PASS positive angular controlled gate d={d} e={e:.9f} f={f:.9f}')
def z0(psi,onblank=False):
    ell=(-psi/pi)%2
    if onblank:
        ans=angular(1,((2.5+ell)**2-6.25)/2,0)
        close(ans@win,-win@np.diag([1]+[exp(1j*psi)]*3))
    else:
        w=((2.5+ell)**2-2.25)/4
        ans=angular(1,w,w)
        close(ans@code,-code@np.diag([1,exp(1j*psi)]))
    return ans

Rlo=z0(phi)
Rhi=z0(-phi)
Qct=z0(pi*(y-A))
Qc=z0(pi*(x-A+4*sqrt(2)),True)
crossport=(5,7,6,8)
def short(st):
    w=act(st,W,A4)
    w=act(w,Rlo,crossport)
    w=act(w,G,B4)
    w=act(w,Qct,ext)
    w=act(w,W,A4)
    w=act(w,Qc,A4)
    return act(w,Rhi,crossport)
clocal=swap(4,2,3)@Rlo@swap(4,2,3)
flat=code.T@clocal@code
Flogical=flat.conj().T@np.diag([1,-1])@flat
close(np.diag(Flogical),0)
close(Flogical@Flogical,I(2))
ideal[2:,2:]=tensor(I(3),Flogical)
out2=short(inputs)
close(out2,p0(A)*inputs@ideal)
close(short(out2),p0(A)**2*inputs)
for p in [(5,6),(7,8)]:close(normsq(act(out2[:,::2],S,p)),np.array([1,0,0,0]))
print('PASS seven angular encounters on all eight code columns, both separate flags, double-run undo')
# Five angular gates, removing the work pair entirely on blank CD inputs.
# J_AC acts before any CD mixing and uses the singlet already present at C.
direct_ports=(1,2,5,6)
direct=act(inputs[:,::2],z0(pi*(x-A),True),direct_ports)
for unit,ports in ((Rlo,crossport),(G,direct_ports),(Qct,ext),(Rhi,crossport)):
    direct=act(direct,unit,ports)
close(direct,p0(A)*(inputs@ideal)[:,::2])
print('PASS five angular encounters with no work pair, blank archive only')

# Use the one-coordinate residual bound from R86 with no momentum-dependent spin gate.
# Unit packet norm. dwidth=5, k=100, lower support 95, upper 105, rho=7/10.
a0=F(133,2);v0=F(57,4);b0=a0+v0
assert 95-v0==b0
sigma=10**4
assert 2*F(22,7)/5<F(13,10)
L1=[7*F(13,10)**j for j in range(5)]
Dk=[105*q+j*L1[j-1] for j,q in enumerate(L1)]
ibp=lambda a:F(2,5)*sum(c*a[4-j]/v0**(4+j) for j,c in enumerate([1,10,45,105,105]))
c0=ibp(L1);c1=ibp(Dk)
assert 377**2<v0*sigma
tail=F(9025+4*30+2*12,1)/(2*a0*a0*sigma)
kin=7*(3*(b0*c0+c1)/(7*377*sigma**3)+2*c0/(3*v0*377*sigma**4))
# Coarse far-tail bound. 2K=210, sqrt(7*R)>1 suffices.
far=7*F(2,5)*sum(c*L1[4-i]*F(2**(4+i),210**i) for i,c in enumerate([1,10,45,105,105]))/(210*sigma)**3
eps=6*(tail+kin)+4*far
assert eps<F(63,100000)
assert (5*(tail+kin)+3*far)**2<F(28,10**8)
print(f'PASS finite pulse separation L=20000, conservative effect error {float(eps):.9f}')
# New wall constants for these angular interactions. Apply R88 Room method.
Ltime=20000;Rwall=1260*Ltime;deltaWall=740*Ltime
assert 95*Rwall>2*9025 and 3*105*4==1260
# Coefficients of p_± and radial derivatives through 4 k-derivatives are <106.
from math import factorial
for i in range(5):
    assert F(9025*factorial(i),2*Rwall*95**(i+1))<F(1,10)
    assert F(9025,2*Rwall)+F(9025*factorial(i),2*Rwall**2*95**(i+1))<F(1,10)
trav=2*F(2,5)*742*sum(c*F(23,10)**(4-i)*2**(4+i) for i,c in enumerate([1,10,45,105,105]))/Rwall**2
rest=F(2,5)*7*9025**2/95
assert trav+rest<2500000
assert 5000**2<Rwall
wall=7*F(9*Ltime,2)*(F(3,2*deltaWall)+F(3,deltaWall**2))*F(2500000,5000*Rwall)
A=142500;B=1050000;minpos=665000
c1=F(3,2)*(F(1,A)+F(1,B))
c2=F(6,A*A)+F(6,B*B)+F(9,2*A*B)
comm=7*(105*c1+c2/2+F(9025,2*minpos**2))
band=comm/((100000-F(7*105**2,2))*(1-tail-kin-far))
assert wall<F(13,10**7) and comm<F(9,1000) and band<F(15,10**8)
assert eps+wall+band<F(63,100000)
assert 256*(1+2000*Ltime*448//3)**7<10**71
print(f'PASS walls and finite energy band, combined probability error envelope {float(eps+wall+band):.9f} (rounded display)')

# Two complete passes through the same spins, with fourteen incoming packets.
dw2=14*F(17*Ltime,2)*(F(3,4*deltaWall)+F(3,4*deltaWall**2))*F(2500000,7000*2*Rwall)
band2=2*comm/((200000-F(14*105**2,2))*(1-2*(tail+kin+far)))
assert 7000**2<2*Rwall and 2*eps+dw2+band2<F(125,100000)
assert 256*(1+4000*Ltime*633//3)**14<10**146
print(f'PASS fourteen-packet coherent undo, probability envelope {float(2*eps+dw2+band2):.9f} (rounded display)')

