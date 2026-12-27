"""R242 two-branch matter law. Exact coefficients and clocked Einstein tests."""
import sympy as s
from math import exp, sqrt, log

def zero(p):
    assert s.cancel(s.together(p))==0, s.factor(p)
A,Q,D,T,H,l,k,y,P,L,U,a=s.symbols("A Q D T H lambda kappa y P L U a",positive=True)
mu=1-l
B=mu+l*A
c=l*A/B
# Blank with P = |grad sqrt(A)|^2, k = 8 pi G.
W=s.sqrt(B)
Psi=-(2*k*H*W.diff(A)+4*A*P*W.diff(A,2))/W
Rod=3*(k*H-P)/A
zero(Psi+c*c*Rod/3+c*(1-c)*k*H/A)
zero(A*s.diff(c,A)-c*(1-c))

# One material-polarized twist in an orthonormal balanced frame.
# E,Z = norms of the two signal gradients, x,y1 = tilt components.
x,y1,E,Z,v,V,ang=s.symbols('x y1 E Z v V angle',positive=True)
M=s.diag(1/A-x*x+y1*y1,1/A)
C=s.diag(E,-Z)
J=s.Matrix([[x*s.sqrt(E),-y1*s.sqrt(Z)],[0,0]])
G=M.row_join(-J).col_join((-J.T).row_join(T*s.eye(2)-C))
vac={x:0,y1:0}
ds=s.expand(G.det())
db=M.det()
for i,j,h in [(x,x,a+l*T+mu*T/v),(y1,y1,-a-l*T-mu*T*v),(x,y1,0)]:
    zero(ds.diff(i).subs(vac))
    zero(db.diff(i).subs(vac))
    u= -a*M.trace().diff(i,j)/2-l*T*A*db.diff(i,j)/2-mu*A*ds.diff(i,j).subs(vac)/(2*V)
    zero(u.subs({E:T-v*V,Z:V/v-T})-h)

# Differentiate the unreduced aligned action with respect to the four
# inverse metric entries and trace reverse before imposing isotropy.
p,q,m,n=s.symbols("p q m n",positive=True)
b=s.sqrt(m*n)
V0=s.sqrt((T-p*E)*(T+q*Z))
lag=-a*(m+n)/2-T*b+(l+mu*b)*(T-V0)
uu=[p,q,m,n]
sign=[1,-1,-1,-1]
stress=[f*(2*lag.diff(u)-lag/u) for u,f in zip(uu,sign)]
trace=sum(u*t*f for u,t,f in zip(uu,stress,sign))
base={p:1,q:1,m:1/A,n:1/A}
def aligned(expr):
    return expr.subs(base).subs({E:T-v*V,Z:V/v-T})
curv=[k*aligned(t-f*trace/(2*u)) for u,t,f in zip(uu,stress,sign)]
K=(1/v+v)/2
S=(1/v-v)/2
sig=k*B*T*S/A
rho=(a+T+B*T*(K-1))/(B*T*S)
Lam=k*l*(T-V)
for val,pred in zip(curv,[sig+Lam,sig-Lam,A*rho*sig,A*rho*sig]):zero(val-pred)
d=(1-v)/(1+v)
G=(a+l*T+mu*T*K)/(mu*T*S)
zero(rho-mu/B*G-c*d)
zero(Lam.subs(V,T*(K-S*ang))/sig-c*(ang-d))
print("Exact blank potentials, rod twist and 4D stress variation passed.")

# Homogeneous solution. L = p0^2/B^2, U = k0^2, K,S as functions of v.
acc=2*k*D*(H+B*T*(K-1))
od=(acc+k*y*y/A+2*k*D*B*T*S)/(2*Q)
Dd=2*D*(od-Q/(4*A))
vd=v*(1-v*v)*Dd/(2*D)+v**3*l*Q*L/(B*T*D)
def time(expr):
    return (Q*expr.diff(A)+acc*expr.diff(Q)+Dd*expr.diff(D)
            +vd*expr.diff(v)-2*l*Q*L/B*expr.diff(L))
Vactual=v*(T+U/D)
uval=D*T*(1/v**2-1)-L
zero((time(od)+acc/(4*A)+k*y*y/(2*A*A)+k*D*l*(T-Vactual)).subs(U,uval))
zero((time(v**(-2)-1-(L+U)/(D*T))).subs(U,uval))
Lval=D*T*(1/v**2-1)*(1+ang)/2
zero(Vactual.subs(U,uval).subs(L,Lval)-T*(K-S*ang))
logAyy=(A/y)*time(Q/y)
zero(logAyy-A*acc/y**2)
Ayyy=(A/y)*time(A*A*acc/y**2+A*Q**2/y**2)
slope=Ayyy.subs(L,Lval).diff(ang)
zero(slope + (A/y)**3*Q*(1-v*v)*D*k*l*T*S)
I=-2*slope/((1-v*v)*(A*Q/y)*logAyy)
zero(I-c/rho.subs(a,H-T))
zero((I*G-c*(1+I*(G-d))).subs(a,H-T))
print("Einstein evolution, conservation, signal orientation and clock derivative identities passed.")

# Use the scalar Y as integration variable. Integrate away from and towards
# the reference event. Only area samples are used by the finite differences.
def evolve(b,end,steps=64):
    ell0=1.5*(1+b)
    kz2=3-ell0
    def rhs(state):
        A,q,o=state
        D=exp(2*o)/sqrt(A)
        B=.5*(1+A)
        v=1/sqrt(1+(ell0/(B*B)+kz2)/D)
        K=(1/v+v)/2
        S=(1/v-v)/2
        Qd=2*D*(2+B*(K-1))
        Od=(Qd+.16/A+2*D*B*S)/(2*q)
        assert A>0 and q>0 and 0<v<1
        return [A/0.4*x for x in (q,Qd,Od)]
    h=end/steps
    def add(s,d,m):
        return [a+m*h*b for a,b in zip(s,d)]
    state=[1.,2.,0.]
    for _ in range(steps):
        a=rhs(state)
        b=rhs(add(state,a,.5))
        e=rhs(add(state,b,.5))
        d=rhs(add(state,e,1.))
        state=add(state,[i+2*j+2*l+m for i,j,l,m in zip(a,b,e,d)],1/6)
    return state[0]
exact=-8.7890625
v0=1/2
g=17/3
d0=1/3
prev=None
for m in (32,64,128,256,512,1024,2048):
    h=1/m
    areas={(sign,i):evolve(sign/2,h*i) for sign in (-1,1) for i in (-2,-1,1,2)}
    diff={i:areas[1,i]-areas[-1,i] for i in (-2,-1,1,2)}
    cubic=(diff[2]-2*diff[1]+2*diff[-1]-diff[-2])/(2*h**3)
    slope=sum(areas[s,1]-areas[s,-1] for s in (-1,1))/(4*h)
    curv=sum(log(areas[s,1])+log(areas[s,-1]) for s in (-1,1))/(2*h*h)
    ratio=-2*cubic/((1-v0**2)*slope*curv)
    infer=ratio*g/(1+ratio*(g-d0))
    print("Clock step 1/%3d. Paired cubic %.6f, inferred transverse speed squared %.7f."%(m,cubic,infer))
    if prev is not None:assert abs(cubic-exact)<prev/3
    prev=abs(cubic-exact)
assert abs(infer-.5)<.0001 and abs(cubic-exact)<.002

# Finite-time inverse test. Generate an actual homogeneous crossing with a
# nonzero flux, record A, v and f at equal Y increments, then infer lambda
# without supplying H, P, clock flux y or kappa to the inverse routine.
def trial(samples):
    def observe(state):
        A,q,o,f=state
        D=exp(2*o)/sqrt(A)
        B=1+.5*(A-1)
        v=1/sqrt(1+(2.25/(B*B)+.75)/D)
        return A,v,f
    def rhs(state):
        A,q,o,f=state
        D=exp(2*o)/sqrt(A)
        B=1+.5*(A-1)
        v=observe(state)[1]
        K=(1/v+v)/2
        S=(1/v-v)/2
        Qd=2*D*(2+B*(K-1))
        Od=(Qd+.16/A+2*D*B*S)/(2*q)
        return [A/0.4*x for x in (q,Qd,Od,1.5*v/B)]
    h=1/(16*samples)
    def add(s,d,m):
        return [a+m*h*b for a,b in zip(s,d)]
    state=[1.,2.,0.,0.]
    readings=[observe(state)]
    for _ in range(samples):
        a=rhs(state)
        b=rhs(add(state,a,.5))
        e=rhs(add(state,b,.5))
        d=rhs(add(state,e,1.))
        state=add(state,[i+2*j+2*l+m for i,j,l,m in zip(a,b,e,d)],1/6)
        readings.append(observe(state))
    return readings

def estimate(obs):
    def ratio(xs):
        h=len(xs)//2
        return sum(xs[h:])/sum(xs[:h])
    data=ratio([(n[2]-s[2])*(1/s[1]+1/n[1]) for s,n in zip(obs,obs[1:])])
    def model(lam):
        r=[a/(1+lam*(a-1)) for a,_,_ in obs]
        return ratio([i+j for i,j in zip(r,r[1:])])
    def solve(b):
        lo,hi=0.,1.
        assert model(lo)>b>model(hi)
        for _ in range(60):
            m=(lo+hi)/2
            if model(m)<b:hi=m
            else:lo=m
        return (lo+hi)/2
    return model(0.),data,solve(data),solve(data+.001),solve(data-.001)
prev=None
for n in [8,16,32,64,128,256]:
    obs=trial(n)
    lim,r,inferred,lo,hi=estimate(obs)
    if prev is not None:assert abs(inferred-.5)<prev/3
    prev=abs(inferred-.5)
    print("Two windows, %3d steps. Area ratio %.7f, observed %.7f, lambda %.8f."%(n,lim,r,inferred))
print("Discrete inversion for ratio +/- 0.001 and fixed areas [%.7f, %.7f]."%(lo,hi))
assert lo<.5<hi and abs(inferred-.5)<2.e-6
