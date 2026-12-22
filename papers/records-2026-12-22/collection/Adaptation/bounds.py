"""Rigorous finite-width comparison for two implementations, using 128-bit real balls."""
from flint import arb as F, ctx
ctx.prec=128
if not __debug__:raise RuntimeError("Enable assertions")
def line(text,*xs):
    print(text,*[x.str(12,radius=False) for x in xs])
pi=F.pi()
delta=pi/8
beta=pi/16
length=pi+2*beta+delta
pair=2*length
one=F(1)
# Spacelike initial line, T fixed, null pulse integral angle alpha. Twelve full pairs
# plus one extra read. The pulse sequence starts at v=1.
L=F(100)
assert 1+12*pair+pi+beta < L
T=F(10)**8
w=F('1e-5')
eQ=w+L**2/(8*T)+(L+w)/(2*T)
eP=(L+w)/(2*T)+(L+w)*w+L**3/(24*T)+(L**2/4+w*L/2+w*w/2)/T
eD=2*(eP+eQ)
assert eD<F('.004')
line('Cauchy Q error, P error, D error',eQ,eP,eD)
# Bound on geometric cost of all 12 full pairs, incident and interacting.
F2=12*length*3/4
lowsig=2*T*(F2-2*L*eQ)
highsig=(2*T+L+w)*(F2+2*L*eQ)
line('Cauchy sigma rise lower, upper',lowsig,highsig)
assert lowsig>F('7e9') and highsig<F('7.1e9')
# Characteristic strip. Rescaled receiver p=sqrt(a)P, incoming q=2aQ.
# Prove bootstrap by continuous dependence at first crossing of N.
w=F('0.0001')
S=F(14)
K=one
M=F('1.51')
N=F('1.001')
assert (w/4).exp()*(1+N/2)<M and K+w*M/2<N
C=M*(N+F(1)/2)+N/4
eQ=w*C
eP=w*(2*M*C+M/4)+N/2*(-S/2).exp()+w*C/4
eD=2*(eP+eQ)
assert eD<F('.005')
line('strip q error constant, q error, p error, D error', C,eQ,eP,eD)
# For A=t/e^s, sigma_s=A |q|^2. Coupled-boundary difference integrated over all s.
eSigma=w*N**2/2+2*w*C*(N+K)
assert eSigma<F('.003')
line('strip sigma rise error',eSigma)
for k in [1,4,8,12]:
    H=S+pair*k
    D=length*k*3/4
    # Clock ratio for ray starting at r=0 or inside an arbitrary r<=w.
    line('strip rounds '+str(k)+' H0 sigma0, rate ratio range', H,D,(-H-D-eSigma).exp(),(-H-D+eSigma+w/2).exp())
# Gate-angle robustness, exact reading before each answer; total extra L1 norm e.
assert eD+F('.005')<F('.01')
# Exact sign and loss examples with outward enclosures in paper.
for k in range(-4,5):
    s=(k*delta).sin()
    line('unit cue sum '+str(k),s)
assert (7*delta).sin()>F('.38') and (8*delta).sin().contains(0) and (9*delta).sin()<-F('.38')
print('Both finite-width bounds passed.')

# New two-block reader after the first replay, before the second.
mix=(1+F(2).sqrt()/2)/2
la,lb=(2*mix).sqrt(),(2*(1-mix)).sqrt()
M2=F('1.82')
C2=M2*(N+F(1)/2)+N/4
assert (w/4).exp()*(la+N/2)<M2
assert K+w*M2/2<N
p_err=w*(2*M2*C2+M2/4)+N/2*(-S/2).exp()+w*C2/4
score_err=2*(p_err+la*w*C2)
line('two block a, lambda 1, lambda 2, D error',mix,la,lb,score_err)
assert score_err<F('.005')
H2=2*pi+4*beta*la+6*delta
D2=3*pi/4+3*beta/(2*la)+5*delta/4
# (delta^2+9delta^2)/2 times 3/(2*6delta) = 5delta/4.
line('two block per pair H, sigma',H2,D2)
line('two block rate ratio after four',(-S-4*(H2+D2)-eSigma).exp(),(-S-4*(H2+D2)+eSigma+w/2).exp())
for k in [-4,-2,0,2,4]:
    assert abs(mix*(k*delta).sin()+(1-mix)*(-3*k*delta).sin()-k*one/4)<F('1e-25')
# An equal-stress Cauchy realization for 4 complete examples plus a fresh query.
# Reuse T and L, restrict to the shorter actual interval.
L=F(45)
w=F('.00001')
assert 1+4*H2+pi+la*beta<L
M=F('1.31')
assert M>la>lb
eQ=M*M*w+M*M*L**2/(8*T)+M*(L+w)/(2*T)
eP=M*(L+w)/(2*T)+M*eQ*(L+w)
assert 2*(eP+la*eQ)<F('.005')
line('two block Cauchy D error',2*(eP+la*eQ))
print('Two-block bounds passed.')
for n in range(1,65):
    weights=[]
    for j in range(1,n+1,2):
        angle=pi*j/(2*n)
        weights.append(((2-int(j==n))/(n**2*angle.sin()**2),(-1)**(j//2)*angle))
    assert abs(sum(v for v,u in weights)-1)<F('1e-28')
    for k in range(n+1):
        target=F(2*k-n)/n
        assert abs(sum(v*(u*(2*k-n)).sin() for v,u in weights)-target)<F('1e-28')
print('All 2144 grid values for lengths 1..64 passed.')
