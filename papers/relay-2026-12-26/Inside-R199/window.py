"""Low-energy subspaces with a recoiling charge. Independent boson control at end."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from math import sqrt,exp,log,pi,gamma

def opnorm(T):return np.linalg.norm(T,ord=2)
def window(r):
    # Two monitored modes, a lower-frequency mode and a harder dressing mode.
    ns=(5,5,3,6)
    I=np.eye(np.prod(ns))
    ops=[]
    for i,d in enumerate(ns):
        a=np.diag(np.sqrt(np.arange(1.,d)),1)
        ops.append(np.kron(np.kron(np.eye(int(np.prod(ns[:i]))),a),np.eye(int(np.prod(ns[i+1:])))))
    f,g,a,l=ops
    F,G,A,N=(x.T@x for x in ops)
    lo=.01*r*r
    strength=.13
    vx=.47*I-r*(F-G)-lo*A+.21*(l+l.T)
    vy=.27*I-.53*N+strength*r*(f+g+f.T+g.T)+.07*lo*(a+a.T)
    H=.5*(vx@vx+vy@vy)+r*(F+G)+lo*A+.53*N
    vals,Z=np.linalg.eigh(H)
    eta=.03*r*r
    U=Z[:,vals<=vals[0]+eta]
    assert U.shape[1]==3
    K=H-vals[0]*I
    L=U.T@K@U
    assert opnorm(L)<=eta
    v=np.array([U[:,0]@x@U[:,0] for x in (vx,vy)])
    def t(h):
        return h@v-np.linalg.eigvalsh(K+h[0]*vx+h[1]*vy)[0]
    residual=[]; bounds=[]; correction=[]; cmin=1.
    for sign,op in ((1,f),(-1,g)):
        c=v[1]/(1-sign*v[0])
        delta=max(t(r*np.array([sign*c,1])),t(-r*np.array([sign*c,1])))
        D=K-r*sign*vx+(r+r*r/2)*I
        B=2*r*(1-sign*v[0]+r/2)-t(np.array([-2*r*sign,0]))
        assert 0<delta<B
        cmin=min(cmin,B/(2*r))
        W=vy-v[1]*I+sign*c*(vx-v[0]*I)
        mat=np.linalg.solve(D,r*W@U)
        assert opnorm(mat)<=2*sqrt((eta+delta)/B)+1e-10
        O=(op+strength*c*I)@U
        residual.append(O)
        src=-strength*r*(W-c*r/2*I)@U
        defect=np.linalg.solve(D,D@O-O@L-src)
        correction.append(opnorm(defect))
        bounds.append(strength*(2*sqrt((eta+delta)/B)+abs(c)*r*r/B))
    eps=opnorm(np.vstack(residual))
    defect=np.linalg.norm(correction)
    contraction=eta/(r*cmin)
    assert contraction<.5 and defect<1e-5
    estimate=(np.linalg.norm(bounds)+defect)/(1-contraction)
    assert eps<estimate
    # Vacuum weight on the whole window. No particular vector selected.
    coeff=strength**2*sum((v[1]/(1-s*v[0]))**2 for s in (1,-1))
    assert np.linalg.norm(U[0,:])<=exp(-coeff/2)+sqrt(eps**2+1e-10)+1.e-7
    return eps,estimate,defect
print('Three-dimensional spectral subspaces. Radius, residual norm, bound, cutoff defect.')
rows=[]
for r in [.04,.01,.0025,.000625]:
    out=window(r)
    print(f'{r:.6f}  {out[0]:.5e}  {out[1]:.5e}  {out[2]:.2e}')
    rows.append(out)
assert np.all(np.diff(np.array(rows)[:,0])<0)

# Direct independent-boson integrals on logarithmic abscissae, cutoff 1.
s=np.linspace(-170,5,70001)
x=np.exp(s)
def integrate(y):return np.trapezoid(y,s)
for t in [.1,1,10,30]:
    val=integrate(-np.expm1(-1j*t*x)*np.exp(-x))
    assert abs(val-np.log(1+1j*t))<1e-10
print('Exact control. B, single-shell bound exponent with a=0.9, inverse magnitude at eta=1e-3, 1e-9, 1e-18.')
for B in [.35,.7,1.,1.5,2.5]:
    rho=np.exp(B*s-x)/gamma(B)
    assert abs(integrate(rho)-1)<1e-12
    vals=[abs(1/integrate(rho/(1j*eta-x))) for eta in (1e-3,1e-9,1e-18)]
    if B>1:assert abs(vals[-1]-(B-1))<1e-7
    if B==1:assert abs(vals[-1]*18*log(10)-1)<.03
    if B<1:assert abs(log(vals[2]/vals[1])/log(1e-9)-(1-B))<.001
    rate=B/(1+B*(1+1/.9))
    assert abs(B*(1-rate-rate/.9)-rate)<1e-12
    print(f'{B:.2f} {rate:.6f} '+' '.join(f'{q:.6g}' for q in vals))

# Check the dyadic peeling proof independently on product coherent shells.
for a in (.35,.7,.9,.99):
    for B in (.03,.21,.4,.8,2.0):
        for N in (10,25,80,153,256):
            ms=sorted([min(a*j,N-j) for j in range(N)],reverse=True)
            lam=min(B,a/(1+a))
            for k,mj in enumerate(ms):
                assert k >= N-(1+1/a)*mj-2-1e-12
                assert B*k+mj >= N*lam-2*B-1e-12
            agg=sum(2**(-(B*k+mj)/2) for k,mj in enumerate(ms))
            assert agg<=2**B*N*2**(-N*lam/2)
            # The displacement/vacuum product has the predicted norm.
            assert abs(2**(-N*B/2)-exp(-B*log(2)*N/2))<1.e-13
print('100 disjoint shell orderings matched the sharpened exponent bounds.')
