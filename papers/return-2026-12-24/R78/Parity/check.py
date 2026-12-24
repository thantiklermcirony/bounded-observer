"""Interference tables. All model counts are probabilities over launches."""
import math
from itertools import product
from fractions import Fraction as F
from cmath import exp
import numpy as np
from scipy.linalg import expm

if not __debug__:
    raise RuntimeError("Enable assertions")

kron = np.kron
sign = (1,-1)
H = np.array([[1,1],[1,-1]]) / math.sqrt(2)
I = np.eye(2)


def close(a,b):
    np.testing.assert_allclose(a,b,atol=2e-12,rtol=2e-12)


def fill(x,y):
    return np.array([[x,-y.conjugate()],[y,x.conjugate()]],complex)


def unitary(v,theta):
    """Output order is final label t, then pointer s."""
    c,d=math.sqrt((1+v)/2),math.sqrt((1-v)/2)
    A=fill(c,d)
    B=fill(d*exp(1j*theta),c*exp(-1j*theta))
    W=np.zeros((4,4),complex)
    W[::2,:2]=A
    W[1::2,2:]=B
    U=kron(I,H)@W
    close(U.conj().T@U,np.eye(4))
    return U


def effects(v,theta):
    U=unitary(v,theta)
    E=np.zeros((2,2,2,2),complex)
    for t,s in product(range(2),repeat=2):
        x=U[2*t+s,::2]
        E[t,s]=np.outer(x.conj(),x)
    close(E.sum(axis=(0,1)),I)
    return E


def table(A,B,c,lossA=(1,1),lossB=(1,1)):
    rho=np.zeros((4,4),complex)
    rho[1:3,1:3]=[[.5,np.conj(c)],[c,.5]]
    assert np.linalg.eigvalsh(rho).min()>=-1e-13
    gap=rho-np.diag(np.diag(rho))
    out=np.zeros((2,2))
    for i,j,l,m in product(range(2), repeat=4):
        E=kron(A[i,j],B[l,m])
        out[i,l]+=sign[j]*sign[m]*np.trace(E@gap).real*lossA[i]*lossB[l]
    return out


def identify(M,N):
    def area(x):
        return np.linalg.det(np.stack([x@M,x@N]))
    u,v=area(np.array([1,0])),area(np.array([0,1]))
    w=(area(np.array([1,1]))-u-v)/2
    if not u*v>w*w:
        raise ValueError("Singular or indefinite.")
    r=w*np.sign(u)/math.sqrt(u*v)
    return math.sqrt((1-r)/(1+r))


def report(M,N):
    return identify(M,N),identify(M.T,N.T),int(np.sign(np.linalg.det(M)))


def recover_masks(M):
    # Tag bits may be lost after the controlled sign flip.
    C=np.array([[1,1],[1,-1]])
    obs=np.zeros((2,2))
    for i,j,m,n in product(range(2),repeat=4):
        obs[i,j]+=sign[m]**i*sign[n]**j*M[m,n]
    return C@obs@C/4


def exact():
    M=np.array([[F(1,10),F(1,50)],[F(1,50),F(1,10)]])
    N=np.array([[F(-3,200),F(-3,40)],[F(3,40),F(3,200)]])
    def area(A,B,i,j):
        (x,y),(u,v)=(i*Q[0]+j*Q[1] for Q in (A,B))
        return x*v-y*u
    for A,B,g in [(M,N,F(1)),(M.T,N.T,F(2,3))]:
        top,bot=area(A,B,1,-1),area(A,B,1,1)
        assert top==bot*g*g and bot
        print("Equal-efficiency difference over sum areas",str(top),str(bot),"gain squared",g*g)
    eps=F(1,10000)
    for A,B,lower,upper in [(M,N,F(994,1000),F(1006,1000)),(M.T,N.T,F(66,100),F(674,1000))]:
        vals=[]
        for i in (-1,1):
            rows=np.array([T[0]+i*T[1] for T in [A,B]])
            e=2*eps*sum(abs(x) for x in rows.ravel())+8*eps**2
            val=abs(area(A,B,1,i))
            vals.append((val-e,val+e))
        low,high=vals[0][0]/vals[1][1],vals[0][1]/vals[1][0]
        assert lower**2 < low and high < upper**2
        print(f"At table error 1e-4: {math.sqrt(float(low)):.8f} to {math.sqrt(float(high)):.8f} (endpoints to nearest).")
    # Column leakage in detector B can be arbitrary and invertible.
    return M.astype(float),N.astype(float)


def trials():
    rng=np.random.default_rng(7801)
    for _ in range(480):
        v,u=rng.uniform(-.9,.9,2)
        phi=rng.uniform(-2.,2.)
        a,b=rng.uniform(.18,1.25,2)*rng.choice([-1,1],size=2)
        A,B=effects(v,a),effects(u,b)
        f,g=rng.uniform(.25,1.,(2,2))
        cs=rng.uniform(.2,.48,2)*np.exp(1j*np.array([phi,phi+rng.uniform(.6,2.1)]))
        M,N=[table(A,B,c,f,g) for c in cs]
        close(report(M,N),[abs(math.tan(a)),abs(math.tan(b)),np.sign(a*b)])
        close(recover_masks(M),M)
        L=np.array([[.72,.15],[.03,.41]])
        close(identify(M@L,N@L),abs(math.tan(a)))
        # Third launch is deliberately withheld from construction.
        C=table(A,B,.26+.08j,f,g)
        D=np.column_stack([M.ravel(),N.ravel()])
        close(D@np.linalg.lstsq(D,C.ravel(),rcond=None)[0],C.ravel())
    print("480 independently chosen instruments, unknown coherences, attenuations, masks and withheld phases passed.")


def examples():
    M,N=exact()
    gainA,gainB=1,2/3
    A=effects(1/math.sqrt(2), math.atan(gainA))
    B=effects(math.sqrt(.48),math.atan(gainB))
    for T,c in [(M,.4),(N,.3j)]:
        close(T,table(A,B,c))
    close(report(M,N),[1,2/3,1])
    L=np.array([[.75,.25],[.25,.75]])
    close(report(L@M,L@N),[.5,2/3,1])
    close(report(recover_masks(M),recover_masks(N)),[1,2/3,1])
    print("Tag flips at 25 percent. Unprotected answer 1/2. Before-error masks restore 1.")
    C=table(A,B,.26+.08j)
    close(C, .65*M+(4/15)*N)
    D=np.column_stack([M.ravel(),N.ravel()])
    drift=table(effects(1/math.sqrt(2),math.atan(2)),B,.26+.08j)
    residual=np.linalg.norm(D@np.linalg.lstsq(D,drift.ravel(),rcond=None)[0]-drift.ravel())
    assert residual>.019
    print(f"Held-out gain change. Distance to fitted plane {residual:.7f}.")
    # A single signed table is ambiguous: scaled a and b at A, reciprocal at B.
    for s in [.8,1,1.15]:
        for a,b in [(.5*s,.5/s),(.6/s,.4*s)]:
            assert a*a+b*b<=1
        AA=effects(math.sqrt(1-(.5*s)**2-(.5/s)**2),math.atan2(.5/s,.5*s))
        BB=effects(math.sqrt(1-(.6/s)**2-(.4*s)**2),math.atan2(.4*s,.6/s))
        close(table(AA,BB,.4),M)
    print("Three distinct pairs reproduce the same first signed table.")

def autonomous():
    Ua=unitary(1/math.sqrt(2),math.pi/4)
    Ub=unitary(math.sqrt(.48),math.atan(2/3))
    np.set_printoptions(precision=8,suppress=True)
    # Logical order A sA B sB dephasing bit. Each path A,B has one excitation.
    flip=np.array([[0,1],[1,0]],complex)
    ctrl=np.eye(4)
    ctrl[2:,2:]=flip.real
    D=32
    dephase=np.eye(D)
    dephase[16:,16:]=kron(np.eye(8),flip.real)
    mask=lambda m: ctrl if m else np.eye(4)
    read=np.diag([1,-1])
    corr=kron(kron(kron(I,read),kron(I,read)),I)
    for k,(p,c) in enumerate([(.8,.4),(.9,.3j)]):
        prep=np.eye(D,dtype=complex)
        # Blank rails |+,->, pointers empty. Rotate on complementarily occupied rails.
        prep[np.ix_([4,16],[4,16])]=fill(math.sqrt(p),c/math.sqrt(p))
        obs=np.zeros((2,2))
        for i,j,ref in product(range(2), repeat=3):
            gates=[prep,dephase if ref else np.eye(D),kron(kron(Ua,Ub),I),kron(kron(mask(i),mask(j)),I)]
            J=np.zeros((5*D,5*D),complex)
            for r,U in enumerate(gates):
                J[(r+1)*D:(r+2)*D,r*D:(r+1)*D]=math.sqrt((r+1)*(4-r))*U
            J=J+J.conj().T
            assert np.linalg.eigvalsh(J)[0]>=-4-1e-12
            time=(.91,1.13)[k]
            w=expm(-1j*time*J)[-D:,4]
            close(np.vdot(w,w),math.sin(time)**8)
            obs[i,j]+=(-1)**ref*np.vdot(w,corr@w).real
        T=H@obs@H/2
        close(T,math.sin(time)**8*table(effects(1/math.sqrt(2),math.pi/4),
                                         effects(math.sqrt(.48),math.atan(2/3)),c))
        print(f"Launch {k}. Readiness {math.sin(time)**8:.8f}. All four masks and both dephasing settings passed.")
        if k==0:
            first=T
        else:
            close(report(first,T),[1,2/3,1])
    print("16 fixed-Hamiltonian runs, dimension 160 per program. No conditioning on completion.")


if __name__=="__main__":
    examples()
    trials()
    autonomous()
