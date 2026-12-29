"""R367. Endpoint-only finite-time checks with synthetic records. Requires NumPy."""
from math import sin, sqrt, exp, log
import itertools as it
import numpy as np

X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1.,-1.]).astype(complex)
I=np.eye(2,dtype=complex)
PAULI=(X,Y,Z)
T=.45
CAP=1.10
NORM=2.
CYCLES=32
SHOTS=300000
ALPHA=.01
WORDS=('AA','AAAA','BB','BBBB','BBAA','BAAB')
rng=np.random.default_rng(367)

def site(n,j,M):
    A=np.ones((1,1))
    for k in range(n):
        A=np.kron(A,M if j==k else I)
    return A

def synth(a):
    return sum(np.array(v)[k]*site(len(a),j,P) for j,v in enumerate(a)
               for k,P in enumerate(PAULI))

def evolution(H,t):
    w,V=np.linalg.eigh(H)
    return (V*np.exp(-1j*t*w))@V.conj().T

def signed_maps(A,B,m):
    # Left and right are Z controls. For each selected endpoint, perform
    # an X echo on the opposite endpoint. The same code also gives ideal maps.
    out={}
    for key,P,Q in [('A',A,B),('B',B,A)]:
        if not m:
            U={(z,w):evolution(z*P,T) for z,w in it.product((1,-1),repeat=2)}
        else:
            U={}
            for z,w in it.product((1,-1),repeat=2):
                f=evolution(z*P+w*Q,T/(4*m))
                g=evolution(z*P-w*Q,T/(2*m))
                U[z,w]=np.linalg.matrix_power(f@g@f,m)
        # Opposite endpoint is maximally mixed. Off-diagonals of the
        # selected endpoint carry the signed Y read times its X prep sign.
        def signed(S,U=U):
            M=sum(U[1,w]@S@U[-1,w].conj().T for w in (1,-1))/2
            return .5j*(M-M.conj().T)
        out[key]=signed
    return out

def probes(maps,d):
    def run(w):
        S=np.eye(d)/d
        for k in w:
            S=maps[k](S)
        return np.trace(S).real
    return np.array([run(w) for w in WORDS])

def sinc(x):
    return sin(x)/x if x else 1.

def errors():
    sample=sqrt(2*log(2*len(WORDS)/ALPHA)/SHOTS)
    pulse=(NORM*T)**3*exp(NORM*T/CYCLES)/(3*CYCLES**2)
    return sample,pulse

def certify(means,radii):
    v=2*T*CAP
    assert 0<v<np.pi/2
    low=means-radii
    high=means+radii
    ls=[]
    for i in (0,2):
        if low[i]<=0: return 'inconclusive, weak second moment'
        var=high[i+1]-low[i]**2
        if var<0: return 'inconsistent interval'
        delta=var/(2*sinc(2*v)**2*low[i]**2)
        if delta>=.5: return 'inconclusive, distributed or noisy'
        ls.append((1-sqrt(1-2*delta))/2)
    mu=max(0.,low[4]-high[5])*sinc(v)**4/(high[0]*high[2])
    if mu>1+1e-9: return 'inconsistent interval'
    cap=ls[0]+ls[1]-2*ls[0]*ls[1]
    return ('tail caps %.6f %.6f, witness %.6f, different-site cap %.6f, '%(*ls,mu,cap)
            + ('SAME' if mu>cap else 'inconclusive'))

def model(a,b):
    a,b=np.array(a),np.array(b)
    A,B=synth(a),synth(b)
    d=len(A)
    assert max(np.linalg.norm(A,2),np.linalg.norm(B,2))<=CAP+1e-12
    assert max(np.linalg.norm(A+s*B,2) for s in (-1,1))<=NORM+1e-12
    qa,qb=(v*v for v in (a,b))
    qa,qb=qa.sum(1),qb.sum(1)
    comm=A@B-B@A
    cross=(np.cross(a,b)**2).sum()
    assert np.isclose(np.vdot(comm,comm).real/(4*d),cross,atol=1e-12)
    for M,q in [(A,qa),(B,qb)]:
        assert np.isclose(np.trace(M@M@M@M).real/d,3*q.sum()**2-2*q@q)
    ideal=probes(signed_maps(A,B,0),d)
    pulsed=probes(signed_maps(A,B,CYCLES),d)
    # Independent finite-gap expression in the eigenbasis of A.
    w,V=np.linalg.eigh(A)
    t,U=np.linalg.eigh(B)
    S=V.conj().T@(U*np.sin(2*T*t))@U.conj().T@V
    small=w[:,None]-w
    large=w[:,None]+w
    D=np.sum(abs(S)**2*np.cos(2*T*large)*np.sin(T*small)**2)/d
    assert abs(D-(ideal[4]-ideal[5]))<1e-11 and D<=(2*T)**4*cross+1e-10
    p,q=qa/qa.sum(),qb/qb.sum()
    return ideal,pulsed,(1-p.max(),1-q.max(),cross/(qa.sum()*qb.sum()))

def launch(name,a,b):
    ideal,pulsed,truth=model(a,b)
    sample,pulse=errors()
    radii=np.array([sample+2*len(w)*pulse for w in WORDS])
    assert np.all(abs(pulsed-ideal)<=radii-sample)
    plus=rng.binomial(SHOTS,np.clip((1+pulsed)/2,0,1))
    observed=2*plus/SHOTS-1
    print(name)
    print('  actual tails %.7f %.7f, normalized cross %.7f'%truth)
    print('  ideal',ideal.round(7))
    print('  max pulse deviation %.3g'%np.max(abs(pulsed-ideal)))
    print('  synthetic plus counts',*plus)
    decision=certify(observed,radii)
    print(' ',decision)
    return decision

if __name__=='__main__':
    sample,pulse=errors()
    print('Synthetic records only. NumPy generator seed 367.')
    print('Words',*WORDS)
    print('t %.2f, coefficient cap %.2f, generator cap %.1f, cycles %d'%(T,CAP,NORM,CYCLES))
    print('Shots %d per word, simultaneous confidence %.3f per six-word experiment'%(SHOTS,1-ALPHA))
    print('Sampling radius %.7f, per-step operator error %.7f'%(sample,pulse))
    print('Radii for 2 and 4 reads %.7f %.7f'%(sample+4*pulse,sample+8*pulse))
    x=np.array([1.,0.,0.])
    y=np.roll(x,1)
    z=np.roll(x,2)
    o=0*x
    assert launch('ideal shared site',[x],[z]).endswith('SAME')
    assert launch('small tails',[.98*x,.10*z,o],[.96*z,o,.12*y]).endswith('SAME')
    assert launch('commuting axes',[x],[x]).endswith('inconclusive')
    assert launch('separate main sites, shared noncommuting tail',
                  [.9*x,o,.10*x],[o,.9*z,.10*z]).endswith('inconclusive')
    assert 'distributed' in launch('two equal sites',[.5*x,.5*x],[.5*z,.5*z])
    # Alias if the time window is ignored.
    A=synth([.5*z,z])
    vals=np.sin(np.pi/2*np.linalg.eigvalsh(A))**2
    assert np.allclose(vals,.5)
    print('Outside window, squared sine is constant but A^2 eigenvalues',np.linalg.eigvalsh(A@A))
    print('Finite identities, echo bounds and controls passed.')
