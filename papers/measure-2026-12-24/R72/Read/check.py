"""R72. Charge-conserving preparation, readout, late retention and counterexamples."""
from flint import arb as A,ctx
import numpy as np
from math import pi
ctx.prec=192
p=A.pi()
one=A(1)
V=2**112
M=2**88
eta=one/2**67
d=A(2**44)
G=255*800*p
assert G<641000
a=one/2048
b=one/128
D=A(31)/128
delta=(one-eta)/4-D
assert (one-eta)-4*D>one/33
assert 66*d/V<one/100
assert (2*p+6/100+12/(p*10000))/(2*p).sqrt()<3
# All late times. Nonstationary packet bound with two integrations by parts.
tail=(1+eta)*p*(one*3/2).sqrt()*(1/a.sqrt()+1/b.sqrt())*3/(d*d.sqrt()*(1-eta)*delta)
# Early control timing and deliberate omission of the prompt phase.
sigma=p/(2*d)+eta
timing=p*((1+eta)*sigma*(2*p/a**2+2*p/b**2)/4+2*eta)
prompt=G*264*(A(606)/130)**4*a**5/5
gate=tail+timing+prompt
r71=A("3.74e-5")
read=A("3.44e-5")
total=gate+r71+read
assert sigma<A("1e-13")
print("Arb 192. Clock spread upper",sigma.str(10))
print("Switch and prompt amplitude budgets",timing.str(10),prompt.str(10))
print("All-future return amplitude budget",tail.str(10))
print("Joint two-copy and reset failure below",(total**2).str(11))
print("With additional 1e-5 operator error per gate",((total+A("2e-5"))**2).str(11))
assert tail<A('1.14e-15') and timing<A('1.86e-6') and prompt<A('4.44e-7')
assert total**2<A("5.50e-9")
assert (total+A("2e-5"))**2<A("1e-8")
# Force and energy checks.
force=p*(1+eta)*(2*p/a**2+2*p/b**2)/4
load=5*G+2*p/a
print("Clock momentum drift / V below",(force/V).str(9),"register energy / V below",(load/V).str(9))
assert force/V<A('4.01e-27')<eta/100 and load/V<A('6.20e-28')<eta/100
assert 5*G/M+2*p/(a*M)<A("1e-19")
# Every actual charge species has a complementary spectator charge.
for bit in [0,1]:
    s=np.array([bit,1-bit])
    r=1-s
    assert np.array_equal(s+r,[1,1]) and r@r==1
for x in range(-5,6):
    for y in range(-5,6):
        h=(x-1)**2+y**2
        k=x*x+(y-1)**2
        assert (h==k)==(x==y)
        if x==y: assert h>=1
# Retain exact integer weights in the inaccessible-charge bounds.
N=256
c=np.array([1],dtype=object)
for _ in range(8): c=np.convolve(c,np.ones(32,dtype=object))
assert len(c)==249
Z2=sum(v*v for v in c)
weights=[A(v*v)/Z2 for v in c]
c=np.pad(np.array(c,dtype=float),(0,7))/np.sqrt(float(Z2))
assert abs(c@c-1)<1e-14
intervals=[(295,314),(450,480),(662,707),(952,1018)]
examples=[(314,952),(662,975),(295,451),(450,684),(467,662),(313,450),(314,450),(314,450)]
floors=[5750,14601,12132,1276,437,213,93,94]
for j,(l,h) in enumerate(examples):
    assert any(x<=l<=y and X<=h<=Y and x<X for x,y in intervals for X,Y in intervals)
    t=2*p*(h-l)/1250
    prob=A(0)
    for z in (0,1):
        I=[n for n in range(249) if n>>j&1==z]
        mass=sum(weights[n] for n in I)
        re=sum(weights[n]*(n*t).cos() for n in I)
        im=sum(weights[n]*(n*t).sin() for n in I)
        prob+=(mass-(mass**2-re**2-im**2).sqrt())/2
    assert prob-r71>A(floors[j])/100000>A(".00091")
    print("Missing bit",j,"micro-readings",l,h,"binary average failure lower",(prob-r71).str(9))
# Direct matrices on the orthogonal input and output subspaces.
e=np.eye(N)
v=(e[0]-c)/np.linalg.norm(e[0]-c)
prep=e-2*np.outer(v,v)
assert np.max(abs(prep[:,0]-c))<1e-14 and np.max(abs(prep@prep-e))<1e-13
fourier=np.fft.ifft(e,axis=0,norm="ortho")
assert np.max(abs(fourier.conj().T@fourier-e))<1e-13
Q=np.vstack([fourier.conj().T,-e])/np.sqrt(2)
assert np.max(abs(Q.conj().T@Q-e))<1e-13
# Each column Q_m is an orthonormal difference vector (input mode minus output word).
def apply(pulse,psi):
    return psi+(np.exp(-1j*pi*pulse)-1)*Q@(Q.conj().T@psi)
starts=np.r_[fourier.conj().T,np.zeros((N,N))]
ends=np.r_[np.zeros((N,N)),e]
assert np.max(abs(apply(1,starts)-ends))<1e-13
assert np.max(abs(apply(1,ends)-starts))<1e-13
assert abs(np.linalg.norm(apply(.5,starts)[:N])**2-N/2)<1e-10
# Decoder acts by choosing which two-copy word accompanies output m.
r=[(294,315),(449,481),(661,708),(951,1019)]
def dist(x,lo,hi):
    return min(max(lo-x+u,0,x-u-hi) for u in (-1250,0,1250))
dec=[min(range(4),key=lambda j:dist(m*1250/N,*r[j])) for m in range(N)]
words=[(0,m,dec[m],dec[m]) for m in range(N)]
assert len(set(words))==N
tests=[(j,x) for j,(lo,hi) in enumerate(r) for x in np.linspace(lo-6,hi+6,101)]
inputs=c[:,None]*np.exp(-2j*pi*np.arange(256)[:,None]*np.array([x for _,x in tests])[None,:]/1250)
phys=apply(1,np.r_[inputs,np.zeros_like(inputs)])
assert np.max(abs(phys[:N]))<1e-13
assert np.max(abs(phys[N:]-np.fft.ifft(inputs,axis=0,norm="ortho")))<1e-13
for i,(j,_) in enumerate(tests):
    correct=[m for m,word in enumerate(words) if word[2:]==(j,j)]
    assert np.linalg.norm(phys[N+np.array(correct),i])**2>1-1e-9
print("Preparation reflection, 256 forward and reverse transfers, half-pulse, 404 label trials passed.")
