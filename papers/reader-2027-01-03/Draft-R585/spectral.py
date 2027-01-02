"""Local spectral checks. Decimal eigenvalue shifts, independent dense dynamics, no service calls."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from math import pi
import numpy as np

getcontext().prec=68
def coefficient(k):
    """Literal unique out-and-back path in each orientation."""
    result=F(0)
    for a in (0,1):
        w=F(1,2)
        for l in range(1,k+1):
            L=F(1,2*(2*l-a)*(2*l-a+1))
            w*=L if l==k else L*L
        result+=w
    return result

def entries(k,z,b):
    # Column order 00,10,01,11,...,0(D-1),1(D-1).
    d=2*k+1
    h=[D(0)]+[D(2*i)-D('.5') for i in range(1,d) for _ in range(2)]+[D(2*d-1)]
    a=[v+(-1)**i*b*z for i,v in enumerate(h)]
    c=([z,D('.5')]*d)[:-1]
    return a,c

def shift(k,z,b,i):
    # Newton's method for det(E-H). We bracket the result by a norm estimate
    # and check that reconstruction of every eigenvalue agrees with NumPy.
    a,c=entries(k,z,b)
    x=D(i)
    assert abs(z)*(1+b*b).sqrt()<D('.25')
    for _ in range(18):
        p,dp,q,dq=D(0),D(0),D(1),D(0)
        for v,e in zip(a,[D(0)]+c):
            p,dp,q,dq=q,dq,(x-v)*q-e*e*p,q+(x-v)*dq-e*e*dp
        dx=q/dq
        x-=dx
        if abs(dx)<D('1e-60'):
            assert abs(x-i)<D('.25')
            return x-i
    raise RuntimeError('eigenvalue root')

def tune(k,z):
    b=(D(1)/6).sqrt()
    def split(u):
        return (shift(k,z,u,2*k)-shift(k,z,u,2*k-1))/(z*z)
    for _ in range(12):
        y=split(b)
        if abs(y)<D('1e-50'):return b
        h=D('1e-22')
        b-=2*h*y/(split(b+h)-split(b-h))
    raise RuntimeError('field tuning')

def test(k,denom):
    z=D(1)/denom
    b=tune(k,z)
    a,c=entries(k,z,b)
    d=len(a)//2
    v=np.diag(np.array(a,float))
    w=np.diag(np.array(c,float),1)
    eig,R=np.linalg.eigh(v+w+w.T)
    shifts=[shift(k,z,b,j) for j in range(2*d)]
    assert np.max(abs(eig-np.arange(2*d)-np.array(shifts,float)))<1e-12
    assert all(abs(x+y)<D('1e-53') for x,y in zip(shifts,shifts[::-1]))
    assert abs(shifts[2*k]-shifts[2*k-1])<D('1e-48')
    gap=shifts[2*k]+shifts[2*k-1]
    assert gap>0
    # gap frequency times physical time 1 is an odd multiple of pi.
    m=2*int(1/(2*gap))+1
    assert m%2 and abs(m*gap-1)<=gap
    X=[]
    for label in [k,k+1]:
        for sign in [-1,1]:
            i=2*label-(sign<0)
            vec=np.zeros(2*d)
            vec[i+(sign<0)]=sign/np.sqrt(2)
            vec[2*label-1]=1/np.sqrt(2)
            X.append((i,abs(vec@R)**2))
    def response(t):
        values=[]
        for i,weights in X:
            phases=np.array([float((t*m*(D(j-i)+r))%2) for j,r in enumerate(shifts)])
            values.append(weights@np.exp(-1j*pi*phases))
        return (sum(values[:2])-sum(values[2:])).imag/4
    window=min(abs(response(D(j)/30)) for j in range(20,41))
    ratio=abs(response(D(1)))
    assert .8<window<.9 and .965<ratio<=1+1e-12
    return b,gap/z**(2*k),m,ratio,window

def random_controls():
    """Check the Riesz restriction and all-port+controller trace distances."""
    gen=np.random.default_rng(58532)
    cases=0
    for k in (2,3,4):
        d=2*k+1
        a,c=entries(k,D(0),D(0))
        h0=np.diag(np.array(a,float))
        h0+=np.diag(np.array(c,float),1)+np.diag(np.array(c,float),-1)
        for anc in (1,2,4):
            for z in (.009,.018,.04):
                h=gen.normal(size=(2*anc,2*anc))+1j*gen.normal(size=(2*anc,2*anc))
                h=h+h.conj().T
                h=h/np.linalg.norm(h,2)
                H=np.kron(h0,np.eye(anc))+z*np.kron(np.eye(d),h)
                vals,R=np.linalg.eigh(H)
                U=R*np.exp(-1j*vals*41.3)@R.conj().T
                psi=gen.normal(size=anc)+1j*gen.normal(size=anc)
                psi/=np.linalg.norm(psi)
                for sign in (-1,1):
                    K=[]
                    states=[]
                    for j in (k,k+1):
                        e=2*j-int(sign<0)
                        v=np.zeros(2*d)
                        v[2*j-1:2*j+1]=[1.,sign]
                        P=np.kron((v/np.sqrt(2))[:,None],np.eye(anc))
                        V=R[:,e*anc:(e+1)*anc]
                        Z=V.conj().T@P
                        X,s,Y=np.linalg.svd(Z,full_matrices=False)
                        W=V@X@Y
                        assert min(s)>.9 and np.linalg.norm(P-W,2)<=6*z
                        K.append(W.conj().T@(H-e*np.eye(len(H)))@W)
                        t=(U@P@psi).reshape(d,2*anc)
                        states.append(t.T@t.conj())
                    assert np.linalg.norm(K[0]-K[1],2)<=4*(8*z)**(2*k)
                    assert np.linalg.norm(states[0]-states[1],ord='nuc')/2<=24*z+4*41.3*(8*z)**(2*k)
                    cases+=1
    return cases

if __name__=="__main__":
    print("Interacting port and controller comparisons",random_controls())
    for k in (2,3,4):
        c=coefficient(k)
        print("k",k,"coefficient",c)
        print("1/z, b(z), splitting/(c*z^(2k)), odd gap/pi, fraction of TV at t=1, min sampled window")
        deviations=[]
        for n in (10,20,40,80,160):
            b,r,m,ratio,window=test(k,n)
            r*=D(c.denominator)/D(c.numerator)
            deviations.append(abs(float(r-1)))
            print(n,f"{b:.9f} {r:.9f} {m} {ratio:.7f} {window:.7f}")
        assert all(u>v for u,v in zip(deviations,deviations[1:])) and deviations[-1]<.012
    print("All checks passed")
