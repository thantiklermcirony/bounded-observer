"""Theory and simulated counts only. Standard quantum probabilities throughout."""
from math import sqrt, hypot, log, floor
from fractions import Fraction as F
import numpy as np
from score import SIGNS, assess
I,X,Y,Z=np.array([np.eye(2),[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
signs=(-1,1)
def proj(m,s):return (I+s*m)/2
def ket(t,h):return np.sqrt([(1+h*t)/2,(1-h*t)/2])
def check(x,y):
    assert np.allclose(x,y,atol=2e-12,rtol=0),(x,y)
def state(a,b,g):
    # Trace the orthogonal source label from a coherent four-body pure state.
    psi=np.array([np.kron(np.kron(ket(a,h),ket(b,h)),ket(g,h)) for h in signs])/sqrt(2)
    return psi.T@psi.conj()
def prob(r,E,s,y):
    t=np.trace(r@np.kron(E,np.kron(proj(Z,s),proj(Z,y))))
    assert abs(t.imag)<1e-12 and t.real>=-1e-13
    return max(0,t.real)
def solve(a,b,g):
    r=state(a,b,g)
    c=sqrt(1-a*a)
    h,B,k=g*a,g*b,g*b*c
    A=B+k
    t=min(1,h/A) if A else 1
    u=h if A<=h else (A+h*h/A)/2
    l=max(0,A-u)
    dual=u*I+l*X
    for S in (h*Z,B*I+k*X):
        for s in signs:
            assert np.linalg.eigvalsh(dual+s*S).min()>-1e-12
    E=[((1+t*t)*I-(1-t*t)*X+2*s*t*Z)/4 for s in signs]+[(1-t*t)*(I+X)/2]
    check(sum(E),I)
    assert np.linalg.eigvalsh(E).min()>-1e-13
    win=sum(prob(r,e,s,[-1,1,s][i]) for i,e in enumerate(E) for s in signs)
    check(win,(1+u)/2)
    D=hypot(h,k)
    def late(x,z):return sum(prob(r,proj(s*x*X+z*Z,y),s,y) for s in signs for y in signs)
    best=late(k/D,h/D) if D else late(0,1)
    check(best,(1+D)/2)
    H=[2*sum(y*r.reshape(2,4,2,4)[:,(1-s)+(1-y)//2,:,(1-s)+(1-y)//2] for y in signs) for s in signs]
    for s,v in zip(signs,H):check(v,(h*Z+s*(B*I+k*X))/2)
    check(sum(abs(np.linalg.eigvalsh(v)).sum() for v in H)/2,D)
    if a*b*g==0 or a==1 or b==1:check(best,win)
    else:assert best>win+1e-12
    return win,best,late(.6,.8),r
grid=[0,.1,.25,.5,.6,.85,.99,1]
for a in grid:
    for b in grid:
        for g in grid:solve(a,b,g)
print('Independent trace, dual and boundary checks:',len(grid)**3,'source settings')
w,d,p,r=solve(.6,.6,.6)
check(w,float(F(89,125)))
check(p-w,float(F(23,1250)))
print('Best early %.9f, best late %.9f, fixed simple late %.9f'%(w,d,p))
print('Minimum depolarizing visibility to beat ideal early with best late: %.9f'%((2*w-1)/(2*d-1)))
rng=np.random.default_rng(100025)
def simulate(r,p,N):
    trial={}
    for label,Q in zip('XYZ',[X,Y,Z]):
        table=[prob(r,proj(Q,a),s,y) for a,s,y in SIGNS]
        check(sum(table),1)
        trial[label]=rng.multinomial(N,table).tolist()
    trial['late']=rng.multinomial(N,[1-p,p]).tolist()
    return assess(trial)
for name,q,rate,N,passed in [('ideal',r,p,1000000,True),('small',r,p,1000,False),
    ('classical copies',state(1,1,1),1,1000000,False),('mixed',np.eye(8)/8,.5,1000000,False)]:
    out=simulate(q,rate,N)
    assert (out['margin']>0)==passed
    print('Synthetic %-16s %7d per arm  early <= %.6f  late >= %.6f  margin %+.6f'%(name,N,*out.values()))
penalty=(1+sqrt(3))*sqrt(2*log(3200))/2+sqrt(log(200)/2)
N=floor((penalty/.0016)**2)+1
assert penalty/sqrt(N)<.0016<=penalty/sqrt(N-1)
print('Equal-arm size for confidence penalty alone below 0.0016:',N)
for bad in (-1,0,1.2,True):
    try:assess(dict(X=[bad]*8,Y=[1]*8,Z=[1]*8,late=[1,1]))
    except ValueError:pass
    else:raise AssertionError('invalid count accepted')
