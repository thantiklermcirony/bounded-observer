"""R392. Ensemble bounds, arbitrary instrument examples, explicit resets."""
import math
from fractions import Fraction as F
import numpy as np

I=np.eye(2)
Z=np.diag([1.,-1.])
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])


def entropy(A):
    p=np.linalg.eigvalsh(A)
    assert min(p)>-1e-10 and abs(sum(p)-1)<1e-10
    p=p[p>1e-14]
    return -sum(p*np.log(p))


def witnesses(branches,effects,late):
    sigma=[a+b for a,b in branches]
    delta=[a-b for a,b in branches]
    err=np.mean([np.trace(a@F+b@E).real for (a,b),(E,F) in zip(branches,effects)])
    Y0,Y1=late
    g=sum(np.trace(delta[i]@(Y0+(-1)**i*Y1)).real/4 for i in range(2))
    chi=entropy(sum(sigma)/2)-sum(map(entropy,sigma))/2
    return g,max(0.,err),max(0.,chi)


def estimate(g,e):
    x=max(0.,g-.5-2*math.sqrt(e))
    assert x<=.5+1e-12
    return -math.log2((1+math.sqrt(max(0.,1-4*x*x)))/2)


def draw(rng,d):
    A=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    return np.linalg.qr(A)[0]


def checks():
    rng=np.random.default_rng(7392)
    for count in range(240):
        d=4
        # A compatible pair via a four-dimensional diagonal dilation. For
        # the second half compress a common projective pair from dimension 8.
        q=d if count<120 else 2*d
        W=draw(rng,q)[:,:d]
        signs=[np.kron(Z,I),np.kron(I,Z)]
        signs=[W.conj().T@np.kron(C,np.eye(q//d))@W for C in signs]
        effects=[((np.eye(d)+S)/2,(np.eye(d)-S)/2) for S in signs]
        branches=[]
        for E,Fp in effects:
            # Uniform input, prepare states on the respective branches.
            a=draw(rng,d)[:,0]
            b=draw(rng,d)[:,0]
            weights=[np.trace(E).real/d,np.trace(Fp).real/d]
            A,B=(np.outer(v,v.conj()) for v in (a,b))
            if count<120:
                A=E@A@E
                B=Fp@B@Fp
            branches.append((A*weights[0]/np.trace(A),B*weights[1]/np.trace(B)))
        late=[]
        for j in range(2):
            U=draw(rng,d)
            late.append(U@signs[j]@U.conj().T)
        g,e,c=witnesses(branches,effects,late)
        assert g<=.5+2*math.sqrt(e)+math.sqrt(c)+1e-10
        assert estimate(g,e)<=c/math.log(2)+1e-10
    print("120 sharp and 120 compressed compatible pairs passed both inequalities.")


def reset():
    # Read one of two copies. Write both with the reported eigenstate.
    probes=(Z,X)
    effects=[]
    branches=[]
    for i,S in enumerate(probes):
        p=(I+S)/2
        P=np.kron(p,I) if i==0 else np.kron(I,p)
        effects.append((P,np.eye(4)-P))
        branches.append(tuple(np.kron(w,w)/2 for w in (p,I-p)))
    late=[np.kron((Z+t*X)/math.sqrt(2),I) for t in [1,-1]]
    g,e,c=witnesses(branches,effects,late)
    assert abs(g-1/math.sqrt(2))<1e-12 and e==0 and abs(c/math.log(2)-.5)<1e-12
    print("Two-copy commuting reset. Motion %.8f, repeat error %.6f, choice leakage %.6f bits."%
          (g,e,c/math.log(2)))
    for t in [7*math.pi/4,math.pi/4]:
        U=math.cos(t/2)*I-1j*math.sin(t/2)*Y
        for i,b in enumerate(branches):
            for s,w in zip([1,-1],b):
                U2=np.kron(U,U)
                for j,(P,Q) in enumerate(effects):
                    score=np.trace(U2@(2*w)@U2.conj().T@(P-Q)).real*s
                    sense=((1,-1),(1,1)) if t>math.pi else ((1,1),(-1,1))
                    assert abs(score*sense[i][j]-g)<1e-12


def main():
    # q = (1+sqrt(2 sqrt(2)-2))/2.  q^46 < 1/8 by rational upper bounds.
    u=F(141421357,10**8)
    v=F(95508987,10**8)
    assert u*u>2 and 2*v>1 and (2*v-1)**2>2*u-2 and 8*v**46<1
    b=estimate(1/math.sqrt(2),0)
    print("Necessary reserve %.9f bits per transition, %.6f bits for 46."%(b,46*b))
    print("Rational upper certificate for 8 q^46 < 1:", float(8*v**46))
    for e in (0,.0001,.001,.002,.005):
        h=0 if e==0 else -e*math.log2(e)-(1-e)*math.log2(1-e)
        print("Repeat error %.4f, ideal motion, lower bound %.7f bits"%(e,estimate(1/math.sqrt(2),e)-h))
    reset()
    checks()


if __name__=='__main__':
    main()
