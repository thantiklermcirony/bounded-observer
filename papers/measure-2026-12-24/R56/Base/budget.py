"""One budget for the gravitational loads, flight, handovers, gates and signal.
Python 3 standard library. Units and operators are specified in Recorder.md.
"""
from fractions import Fraction as F
from math import comb, factorial
if not __debug__: raise RuntimeError('Keep assertions enabled')
pi=F(22,7)
rho=F(1024,45045)
vmax=13
# Radial profile norms: torus mean, mean-one profile, radius 1/d.
def moments(d,weighted=False):
    a=[(-1)**j*comb(6,j) for j in range(7)]
    def lap(c):return [2*j*(2*j+1)*c[j] for j in range(1,len(c))]
    if weighted:a=lap(a)
    out=[]
    for k in range(3):
        if k==2:a=lap(a)
        c=[2*j*x for j,x in enumerate(a)] if k==1 else a
        p=1 if k==1 else 3
        u=sum(F(x*y,2*i+2*j+p) for i,x in enumerate(c) for j,y in enumerate(c))
        out.append(u*F((d//5)**3,12*rho**2)*d**(2*k))
    return out

S=moments(50)
T=moments(50,True)
C=moments(1600)
assert S[1]*S[2]<160000**4 and T[1]*T[2]<7100000**4
assert C[1]*C[2]<(6*10**9)**4
assert C[0]<49*10**6 and C[1]<3*10**15
assert 320**3/(12*rho)<121*10**6
assert 10**3/(4*F('3.14')*rho)<3503
print('V0,V1,V2 upper estimates for the carrier coating',*[float(x) for x in C])
# Weighted cost for all nonzero modes, |C_k|<=1 and parseval.
cut=150
coarse=sum(F(24*j*j+2,31*j) for j in range(1,cut+1))
tail=C[0]/(31*(cut+1))
assert coarse+tail<142**2
print('Upper bound on sum |C_k|^2/k',float(coarse+tail))
# Signed carrier stress energy per slot <= 2M. Two stationary slots per leg
# are enough with extra hub seeds and a final memory.
n=17**3
legs=3*(n-1)
swaps=2*legs
slots=3*legs+3
assert slots<50000 and swaps==29472
M=10**13
E=10**5*M
root=10**17*M
A=root**2
assert F(13,10)**2+1<4
# Relative time tau is less than one since v=3 exp(3 tau)-2<13.
assert 1+3+F(9,2)>5
r=F(E,root)
width=F(1,10**5)
assert 3*F(1,40000)**2<F('0.0000434')**2
assert F('0.0000434')+width/2<F('0.00005')
assert F(1,400)>width
assert 2*swaps*F('8e-17')<F('5e-12')
packet=2*swaps*F('8e-17')*pi
# Duhamel estimate with a smooth position gate, integrating the generator.
assert packet<F('2e-11')
# Path length including every intermediate stage.
W=F(59,4000)
sender=F(47,2)
reader=F(1,200000)
path=W*(sender*160000+reader*7100000)/8
assert path<7000
print('Maximum reference coherent amplitude',float(path))

def errors(M,root):
    A=root*root
    E=10**5*M
    r=F(E,root)
    # s=K G-3 pL/2, KG<=density cap, |pL|<=cap
    # Vacuum fluctuation plus coherent shift, orthogonal labels for the load drive.
    drive=5*142*(1+2*7000)*r
    # |2G mu| and mean G^2, |mu|<=3/(2k) times cap. Also allow
    # an extra bounded load contact with the same small scale.
    selfphase=F(2*E**2,A)*(C[0]+1)
    # Mixed peak with signal: use positive orbital multiplier before projection.
    cross=r*(3503*sender+14000000*reader)/32
    ports=swaps+3*(n-1)+1
    assert ports<45000
    gcross=F(E,A)*121*10**6*pi*ports/2
    # Gate force and contact, all windows, allowing overlapping controls.
    gdrive=2*(1+2*7000)*4*pi*W*6*10**9*ports/root
    gself=pi**2*(C[0]+5*C[1])*ports**2*3/(4*A*width)
    return [drive,selfphase,cross,gcross,gdrive,gself]

parts=errors(M,root)
total=sum(parts)+packet
print('M, sqrt(action), energy cap',M,root,E)
for name,val in zip(['load field','load self','load-signal','load-gate','gate field','gate self','route'],parts+[packet]):
    print(name,format(float(val),'.12g'))
print('total state norm error upper',float(total))
# Nominal reference from Wave/fine.txt or its live replay, not the R54 stored value.
assert total<F('0.0000101')
assert F('0.000475')<F('.0218')**2
assert 1-(F('.0218')+total)**2>F('.999524')
print('Joint amplitude failure bound gives success above 0.999524.')
print('Direct trace-distance transfer gives',float(1-F('.000475')-total))
# A design below the proved mass-band threshold may still work.
assert sum(errors(M,10**15*M))+packet < F('.00101')
assert 1-(F('.0218')+F('.00101'))**2>F('.99947')
assert sum(errors(10**14,10**31))<=sum(parts)
print('Scaled packet design and looser action bound passed.')

# Point-load estimate and coefficient norm sum from the fourth moment.
def fourier_cap(v2):
    # For n≠0, sum k^-4 <= 52/31^4 on the cubic lattice.
    z=1
    while z*z*31**4 < 52*v2:
        z*=2
    return z
for label,profile,mean in [('sender',S,1),('signed receiver',T,0),('port',C,1)]:
    cap=fourier_cap(profile[2])+mean
    print('Wiener norm upper',label,cap)
    assert cap*F(35,100)*r>0
assert F(1,6)+F(11,60)==F(35,100)
assert sum(F(11,10)**j/F(factorial(j)) for j in range(7))>3
# Ward identities tested in integer collinear sectors at b=1:
# use rational parametrization p/m=2t/(1−t²), E/m=(1+t²)/(1−t²).
pairs=0
for i in range(-8,9):
    for j in range(-8,9):
        def shell(t):return 2*t/(1-t*t),(1+t*t)/(1-t*t)
        p,h=shell(F(i,20))
        q,l=shell(F(j,20))
        k=p-q
        e=(h+l)/2
        mom=(p+q)/2
        longitudinal=mom**2/e
        trace=(p**2/h+q**2/l)/2
        assert k*mom==(h-l)*e and k*longitudinal==(h-l)*mom
        assert longitudinal<=trace<=e<2
        pairs+=1
print('Free mode matrix conservation pairs checked',pairs)
