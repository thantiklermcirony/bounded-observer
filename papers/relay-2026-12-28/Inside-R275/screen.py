"""Finite replay of contraction, extrapolation and trace-loop bounds."""
import numpy as np
from scipy.linalg import expm

def adj(a): return a.conj().T
def op(a): return np.linalg.norm(a, 2)
def tr(a): return np.trace(a)/len(a)
def hs(a): return np.linalg.norm(a, "fro")/np.sqrt(len(a))
def L1(a): return np.linalg.svd(a, compute_uv=False).mean()
def close(a,b):
    assert np.allclose(a,b,rtol=2e-9,atol=2e-12), (a,b)
def le(a,b):
    assert a <= b+3e-12+2e-9*abs(b), (a,b)
def effect(d):
    p=1/d
    return np.log(d-1)*(np.diag([1]+[0]*(d-1))-p*np.eye(d))

def bounds(k):
    # These four coherent path lengths suffice for the short overlap test.
    powers=[np.linalg.matrix_power(k,i) for i in range(4)]
    R=np.array([[tr(adj(x)@y) for y in powers] for x in powers])
    G=R[:3,:3]-R[1:,1:]
    w,V=np.linalg.eigh(np.eye(len(k))-k@adj(k))
    le(0,w.min())
    root=(V*np.sqrt(np.maximum(w,0)))@adj(V)
    a,b,c=[x@root for x in powers[:3]]
    grams=[a,b,c]
    close(G,[[tr(adj(x)@y) for y in grams] for x in grams])
    def value(v):
        r=np.vdot(v,G@v).real
        le(0,r)
        return max(0.,r)
    u=value([1,-1,0])+value([0,-1,1])
    v=2*np.sqrt(value([0,1,0])*value([1,-2,1]))
    # Direct computation is more accurate for very small signals.
    direct=hs(a-b)**2+hs(c-b)**2+2*hs(b)*hs(a-2*b+c)
    le(abs(u+v-direct),2e-7)
    # The small Gram eigenvalues can be below machine precision.
    # Use an isometric factor from the purification to verify the exact inequality.
    vec=np.column_stack([x.ravel() for x in grams])/np.sqrt(len(k))
    _,R=np.linalg.qr(vec)
    close(adj(R)@R,G)
    gram=L1(R@np.diag([1,-2,1])@adj(R))*3
    le(gram,direct)
    return gram,direct

def check(inst,Q):
    d=len(Q)
    I=np.eye(d)
    W=op(Q)
    def T(x):return sum(k@x@adj(k) for k in inst)
    le(op(sum(adj(k)@k for k in inst)),1)
    X=[I]
    for _ in range(8):X.append(T(X[-1]))
    M=np.array([tr(Q@x).real for x in X])
    D=X[3]-3*X[2]+3*X[1]-I
    defects=[X[j+3]-3*X[j+2]+3*X[j+1]-X[j] for j in range(6)]
    for r in defects:le(L1(r),L1(D))
    close(X[8]-6*X[4]+8*X[2]-3*I,
          sum(i*r for i,r in zip([3,9,10,6,3,1],defects)))
    le(abs(M[8]-6*M[4]+8*M[2]),32*W*L1(D))
    if len(inst)==1:
        g,e=bounds(inst[0])
        le(L1(D),g)
        le(g,e)
    return M,X,L1(D)

def random_checks():
    rng=np.random.default_rng(275)
    def mat(r,c):return rng.standard_normal((r,c))+1j*rng.standard_normal((r,c))
    count=0
    for d in (3,4,7,11):
        Q=effect(d)
        W=op(Q)
        for i in range(32):
            multi=mat(3*d,d)
            multi/=op(multi)
            check(np.split(multi,3),Q)
            k=mat(d,d)
            k/=op(k)
            check([k],Q)
            a=mat(d,d)
            H=-adj(a)@a
            b=mat(d,d)
            scale=10**rng.uniform(-3,1)
            A=(H/op(H)+(b-adj(b))/op(b))*scale
            K=expm(A/8)
            M,X,_=check([K],Q)
            q=tr(Q@(A+adj(A))).real
            B=hs(A)
            R=W*op(A)*B**2
            le(abs(M[8]-q),2*W*B**2)
            le(abs(M[8]-q-8*M[4]+16*M[2]),3*R)
            le(abs(q-8*M[2]+2*M[4]),R/2)
            le(abs(M[8]-6*M[4]+8*M[2]),5*R/2)
            s=tr(X[-1]).real
            le(abs(M[8]/s-q)*s,2*W*B**2+(1-s)*abs(q))
            for n in (1,2,5,19):
                k=expm(A/n)
                # Minimize the phase for the step, independent of the other tests.
                k*=np.exp(-1j*np.angle(tr(k)))
                b=hs(k-np.eye(d))
                close(b**2,1+hs(k)**2-2*abs(tr(k)))
                le(n*b,B)
                le(abs(M[8]-n*tr(Q@k@adj(k)).real),2*n*(n-1)*W*b*b)
                count+=1
    print("128 three-Kraus operations, 128 general and 128 exponential single branches")
    print(count,"finite repeat checks. Analytic bounds and short-loop checks passed.")
    print("Small-loss test of coefficient 32")
    for s in (0.1,0.01,0.001):
        # X_j = diag((1-s)^j,1,1), use the exact polynomial to avoid cancellation.
        k=np.diag([np.sqrt(1-s),1.,1.])
        M,_,_=check([k],effect(3))
        ratio=(2-s)**3*(3+(1-s)**2)
        close(abs(M[8]-6*M[4]+8*M[2]),op(effect(3))*s**3*ratio/3)
        print("%.3f  %.6f"%(s,ratio))

if __name__=="__main__":random_checks()
