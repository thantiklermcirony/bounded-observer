"""R198. Same Hamiltonian throughout. Coherent histories and angle-selective detection."""
from math import ceil, log, sqrt, exp
import numpy as np

v=np.array([.45,-.30,.24])
area=.025
r0,r1=.02,.2
span=log(r1/r0)
r=r0*np.exp((np.arange(8)+.5)*span/8)
curvature=.024
eta=.0002
dt=.10
N=round(18/(eta*dt))
K=[];V=[]
for c in v:
    for sign in (1,-1):
        K.extend(r*(1-sign*c+curvature*r))
        V.extend(r*np.sqrt((v@v-c*c)*area*span/len(r)))
K,V=np.array(K),np.array(V)
# Define the one Hamiltonian. Frequencies are relative to the desired probe energy.
H=np.diag(np.r_[V@(V/K),K])
H[0,1:]=V
H[1:,0]=V
b=np.eye(len(H))[0]
f,U=np.linalg.eigh(H)
exact=1j*eta*np.linalg.solve(1j*eta*np.eye(len(H))-H,b)
expected=abs(V/(1j*eta-K))**2
assert np.max(abs(abs(exact[1:]/exact[0])**2-expected))<2e-13
# Centroid of an exponential in one cell.
def filter_state(H,step,n,direct=False):
    w,Q=np.linalg.eigh(H)
    offset=1/eta-step/np.expm1(eta*step)
    if direct:
        times=step*np.arange(n)
        a=np.exp(-1j*np.outer(w,times+offset))@(-np.expm1(-eta*step)*np.exp(-eta*times))
    else:
        z=-(eta+1j*w)*step
        a=np.exp(-1j*w*offset)*(-np.expm1(-eta*step))*np.expm1(z*n)/np.expm1(z)
    return Q@(a*Q[0].conj())
short=filter_state(H,dt,300,True)
assert np.linalg.norm(short-filter_state(H,dt,300))<1.e-13
state=filter_state(H,dt,N)
err=exp(-eta*dt*N)+dt**2*np.linalg.norm(H@H@b)/8
assert np.linalg.norm(state-exact)<err<3.e-5
def bins(x):
    return np.r_[abs(x[0])**2,(abs(x[1:])**2).reshape(6,-1).sum(axis=1)]
p=bins(state)
assert 0<p.sum()<=1 and (p>0).all()
print("Fixed 49-state model. %d weighted ages. Horizon %.0f. Amplitude bound %.8f."%(N,N*dt,err))
print("Port %.7f. Bright probability %.7f. Other outputs %.7f."%(p[0],p.sum(),1-p.sum()))
trials=10**8
# Hypothetical integer counts near the expected frequencies. No observed data.
x=np.rint(trials*p)/trials
tol=sqrt(log(2*len(p)/.05)/(2*trials))
low=np.maximum(0,np.sqrt(np.maximum(0,x-tol))-err)
high=np.minimum(1,np.sqrt(x+tol)+err)
assert (low>0).all()
assert (low<=np.sqrt(bins(exact))).all() and (high>=np.sqrt(bins(exact))).all()
h=curvature*r1+eta/r0
print("Forward and backward coefficients. Velocity estimate and synthetic interval.")
def chi(z):return (z-1)/(z+1)
for d,c in enumerate(v):
    i,j=2*d+1,2*d+2
    g=p[i:j+1]/(p[0]*area*span)
    for l,sign in [(i,1),(j,-1)]:
        true=(v@v-c*c)/(1-sign*c)**2
        # Exact leading coefficient lies within the multiplicative band.
        D=1-sign*c
        a=low[l]**2/(high[0]**2*area*span)
        A=high[l]**2/(low[0]**2*area*span)
        assert a*((D-h)/D)**2<=true<=A*((D+h)/D)**2
    estimate=chi(sqrt(p[i]/p[j]))
    lo=chi(low[i]/high[j])-h
    hi=chi(high[i]/low[j])+h
    assert lo<c<hi
    print("%+.2f   %.6f %.6f   %+.6f   [%+.6f,%+.6f]"%(c,*g,estimate,lo,hi))
# Exchange opposite directions. Same scalar return, opposite inferred velocity.
perm=np.r_[0,np.arange(1,len(H)).reshape(3,2,-1)[:,::-1].ravel()]
J=H[perm][:,perm]
for z in (.1j,.02+.001j,-.05+.003j,.0002j):
    A=np.linalg.solve(z*np.eye(len(H))-H,b)
    B=np.linalg.solve(z*np.eye(len(H))-J,b)
    assert np.max(abs(A[perm]-B))<1.e-8
assert np.max(abs(p-bins(filter_state(J,dt,N))[np.r_[0,2,1,4,3,6,5]]))<1.e-9
print("Opposite-velocity twin. Equal scalar returns, exchanged detector bins.")
