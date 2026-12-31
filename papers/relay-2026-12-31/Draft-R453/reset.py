"""Autonomous reset detector. Deterministic Python 3.11, NumPy, SciPy.
One jump operator in the (ready excited, ground) basis. The optional reverse
amplitude belongs to that SAME operator. The target Hamiltonian is cancelled.
No numerical time slicing or Monte Carlo histories.
"""
import os
for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key]="1"

from itertools import product
from math import pi, sqrt, exp
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import expm
from scipy.sparse import csr_matrix, eye, kron
from scipy.sparse.linalg import expm_multiply
from scipy.stats import poisson


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def close(x, y, label, tol=2e-10):
    check(np.max(abs(np.asarray(x)-y)) < tol, label)


def fourier_block(q):
    F = np.fft.fft(np.eye(q), axis=0, norm="ortho")
    return (F*(2*pi*np.arange(q))) @ F.conj().T


def model(q, J, R, reverse=0.):
    # S = diag(R,reverse), with 0 <= reverse < R. Its top eigenvector
    # is ready with zero jump expectation. For pure lowering reverse=0.
    check(0 <= reverse < R, "rate ordering")
    words = [v for n in range(J+1) for v in product(range(q-1),repeat=n)]
    ix = {w:i for i,w in enumerate(words)}
    d = len(words)
    launch = np.zeros(2*d, complex)
    launch[0] = 1.
    G = np.zeros((2*d,2*d),complex)
    Q = np.eye(2*d)-np.outer(launch,launch.conj())
    jump = np.kron([[0.,sqrt(reverse)],[sqrt(R),0.]],np.eye(d))
    used = set()
    for w in words:
        if len(w) == J:
            continue
        # Parent is ground on word w. Children are excited on the next layer.
        block = [d+ix[w]]+[ix[w+(j,)] for j in range(q-1)]
        check(used.isdisjoint(block),"overlap")
        used.update(block)
        G[np.ix_(block,block)] = fourier_block(q)
    count = np.array([len(w)+ground for ground in (0,1) for w in words])
    close(G,G.conj().T,"Hermitian")
    close(G@launch,0.,"idle launch")
    close(G*count,count[:,None]*G,"no-jump charge")
    if reverse == 0.:
        close(count[:,None]*jump-jump*count,jump,"raising charge")
    return G,Q,jump,launch,count


def nojump(system,a):
    G,Q,jump,_,_ = system
    return -1j*(G+a*Q)-.5*jump.conj().T@jump


def unobserved(system,a):
    # Row-major vectorization of K rho + rho K^* + jump rho jump^*.
    _,_,jump,launch,_ = system
    n = len(launch)
    K = csr_matrix(nojump(system,a))
    B = csr_matrix(jump)
    L = (kron(K,eye(n))+kron(eye(n),K.conj())+kron(B,B.conj())).tocsr()
    start = np.outer(launch,launch.conj()).ravel()
    rho = expm_multiply(L,start,traceA=L.diagonal().sum()).reshape(n,n)
    close(rho,rho.conj().T,"Hermitian evolution")
    close(np.trace(rho),1.,"trace one")
    check(np.linalg.eigvalsh(rho)[0] > -1e-10,"positive output")
    return rho


def true_path(system,a,post):
    # post contains all the waiting lengths AFTER each jump.
    _,_,jump,launch,_ = system
    K = nojump(system,a)
    idle = 1-sum(post)
    check(idle > -1e-14,"event order")
    v = expm(K*idle) @ launch
    for s in post:
        v = expm(K*s) @ (jump @ v)
    return v


def block_response(q,R,a,s):
    # Free Fourier response calculated independently of the assembled graph.
    j = np.arange(q)
    bare = np.mean(np.exp(-2j*pi*j[None,:]*(s+j[:,None]/q)),axis=1)
    # Pure-lowering exact response when the parent is undamped.
    K = -1j*(fourier_block(q)+a*np.eye(q))-.5*R*np.diag([0]+[1]*(q-1))
    v = expm(K*s)[:,0]
    return v,bare


def embed(v,n,q,J,ground):
    result = np.zeros(2*sum((q-1)**k for k in range(J+1)),complex)
    start = ground*len(result)//2 + sum((q-1)**k for k in range(n))
    result[start:start+len(v)] = v
    return result


def product_path(q,J,R,a,post):
    """Factorized amplitudes. The exact formula here applies to lowering only."""
    n = len(post)
    check(1<=n<=J,"selected counts")
    child = np.ones(1,complex)
    ideal = np.ones(1,complex)
    cost = 0.
    for s in post:
        exact,bare = block_response(q,R,a,s)
        residual = child*exact[0]
        child = np.kron(child,exact[1:])
        ideal = np.kron(ideal,bare[1:])
        cost += abs(bare[0])+R/(2*sqrt(q))
    actual = R**(n/2)*exp(-R*(1-sum(post))/2)*(
        embed(child,n,q,J,0)+embed(residual,n-1,q,J,1))
    approx = R**(n/2)*np.exp(-R/2-1j*a*sum(post))*embed(ideal,n,q,J,0)
    return actual,approx,cost*R**(n/2)


def two_level():
    # 2x2 damped oscillator, including critical and overdamped choices.
    tests = 0
    for R,a,s in product((.8,4*pi,15.),(-7.,0.,8.),(.04,.5,.91,1.)):
        v,bare = block_response(2,R,a,s)
        omega = np.sqrt(complex(pi**2-(R/4)**2))
        sinc = s*np.sinc(omega*s/pi)
        y = np.array([np.cos(omega*s)+R/4*sinc,1j*pi*sinc])
        close(v,np.exp((-1j*(a+pi)-R/4)*s)*y,"damped oscillator")
        close(bare,np.exp(-1j*pi*s)*np.array([np.cos(pi*s),1j*np.sin(pi*s)]),
              "two Fourier coordinates")
        tests += 1
    return tests


def quadrature(q,R,nodes):
    # Independent J=2 check using the two post-jump integration simplex.
    # Durations after each jump are integrated. After event 3 the leaf
    # is ground, so integration of that last duration is elementary.
    z,w = leggauss(nodes)
    z,w = (1+z)/2,w/2
    K = -1j*fourier_block(q)-.5*R*np.diag([0]+[1]*(q-1))
    E,V = np.linalg.eig(K)
    coeff = np.linalg.solve(V,np.eye(q)[:,0])

    def normsq(t):
        x = (np.exp(t[:,None]*E)*coeff) @ V.T
        return np.sum(abs(x)**2,axis=1),np.sum(abs(x[:,1:])**2,axis=1)

    after_one,child_one = normsq(z)
    one = R*np.dot(w,np.exp(-R*(1-z))*after_one)
    s = (1-z[:,None])*z
    remaining = 1-z[:,None]-s
    after_two,child_two = normsq(s.ravel())
    weights = R**2*((1-z)*w*child_one)[:,None]*w
    two = np.sum(weights*np.exp(-R*remaining)*after_two.reshape(s.shape))
    three = np.sum(weights*(-np.expm1(-R*remaining))*child_two.reshape(s.shape))
    return np.array([exp(-R),one,two,three])


def count_law():
    R = 1.4
    print("Lowering, R=1.4, memory depth J=2, unit duration.")
    print(" q     p(0)        p(1)        p(2)        p(3)       p(>=2)")
    for q in (2,3,5,8):
        system = model(q,2,R)
        charge = system[-1]
        ref = unobserved(system,0.)
        prob = np.bincount(charge,weights=ref.diagonal().real)
        close(prob,quadrature(q,R,48),"count simplex")
        close(prob,quadrature(q,R,36),"quadrature refinement")
        close(prob[0],exp(-R),"exact survival")
        close(ref*(charge[:,None]-charge),0.,"no cross-count coherence")
        for k in range(1,4):
            check(sum(prob[k:]) <= poisson.sf(k-1,R)+1e-10,"Poisson tail")
        for a in (-12.,7.):
            close(ref,unobserved(system,a),"offset invariance for lowering")
        check(prob[3] > .001,"three emissions accessible")
        print(f"{q:2d}  "+"  ".join(f"{x:10.7f}" for x in [*prob,sum(prob[2:])]))
    print(f"Poisson bound on p(>=2) {poisson.sf(1,R):.7f}")
    print("All three offsets agree for the entire lowering density.")


def paths():
    rows = 0
    print("Selected paths, q=4, J=3, R=1.4, a=7. Unnormalized amplitudes.")
    print(" jumps   ||true||   ||comparison||   ||difference||   norm bound")
    for q,J in ((2,3),(4,3),(6,2)):
        for reverse in (0.,.39):
            R=1.4
            system=model(q,J,R,reverse)
            for post in ([.22],[.01],[.17,.24],[.04,.11,.43]):
                if len(post)>J:
                    continue
                base=true_path(system,0.,post)
                for a in (-12.,0.,7.):
                    v=true_path(system,a,post)
                    exact,approx,limit=product_path(q,J,R,a,post)
                    if reverse==0.:
                        close(v,exact,"exact lowered product")
                        close(v,np.exp(-1j*a*sum(post))*base,"global offset phase")
                    error=np.linalg.norm(v-approx)
                    check(error<=limit+1e-10,"telescoping estimate")
                    n=len(post)
                    # Only the ready layer of length n can contain a component
                    # which advanced after all n jumps. Test the sharper
                    # Fourier-Bessel estimate on that projection separately.
                    mask=(system[-1]==n)&(np.arange(len(v))<len(v)//2)
                    sharp=n*R**(n/2)*(R-reverse)*(1+R/2)/(2*q)
                    check(np.linalg.norm((v-approx)[mask])<=sharp+1e-10,
                          "top layer estimate")
                    check(max(np.linalg.norm(v),np.linalg.norm(approx))<=R**(n/2)+1e-10,
                          "jump contraction")
                    if q==4 and a==7. and reverse==0. and sum(post)>.02:
                        print(f"{n:5d}    {np.linalg.norm(v):.7f}     "
                              f"{np.linalg.norm(approx):.7f}        {error:.7f}      {limit:.7f}")
                    rows+=1
    print(rows,"selected path and offset comparisons passed.")


def block_error():
    R=1.4
    print("Parent propagation before projection. R=1.4, reverse=0.")
    print(" q   largest error over 17 delays   q times error   q times bound")
    for q in (4,8,16,32,64,128):
        K=-1j*fourier_block(q)-.5*R*np.diag([0]+[1]*(q-1))
        initial=np.eye(q,dtype=complex)[:,0]
        states=expm_multiply(K,initial,start=0.,stop=1.,num=17,traceA=np.trace(K))
        phases=np.exp(-2j*pi*np.outer(np.linspace(0.,1.,17),np.arange(q)))
        scalar=np.exp(-.5*R*np.linspace(0.,1.,17))
        comp=scalar[:,None]*np.fft.fft(phases,axis=1)/q
        err=np.linalg.norm(states-comp,axis=1).max()
        limit=R*(1+R/2)/2
        check(q*err <= limit+1e-9,"unprojected Fourier-Bessel comparison")
        print(f"{q:3d}          {err:.8f}              {q*err:.7f}       {limit:.7f}")


def reverse_test():
    # A single coherent exchange. The reverse matrix element allows return
    # to the initial ray, so exact offset independence need not extend here.
    R,q,J=1.4,4,3
    system=model(q,J,R,.39)
    G,Q,jump,start,_=system
    S=jump.conj().T@jump
    close(S@start,R*start,"maximizer eigenvector")
    close(np.vdot(start,jump@start),0.,"centered")
    check(np.linalg.norm(G@S-S@G)>1.,"noncommuting damping")
    close(true_path(system,0.,[]),exp(-R/2)*start,"no-jump branch")
    print("Reverse entry in same jump, squared modulus 0.39. R=1.4, q=4, J=3.")
    print(" offset   departure    two-jump return density at post lengths 0.17,0.24")
    dep=[]
    for a in (-12.,0.,7.,20.):
        rho=unobserved(system,a)
        y=np.trace(Q@rho).real
        back=abs(true_path(system,a,[.17,.24])[0])**2
        check(0.<y<1-exp(-R) and back>1e-8,"return to launch")
        dep.append(y)
        print(f" {a:6.1f}   {y:.8f}            {back:.8f}")
    check(np.ptp(dep)>1e-6,"nontrivial offset dependence")


if __name__=="__main__":
    print("Autonomous reset laboratory. Synthetic checks.")
    print(two_level(),"damped two-level closed forms passed.")
    count_law()
    paths()
    block_error()
    reverse_test()
    print("All checks passed. Quadrature and finite examples are numerical only.")
