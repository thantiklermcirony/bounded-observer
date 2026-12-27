"""Infer an orbit, calibration and interaction witnesses from passive occupation counts."""
import os
for name in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):os.environ[name]="1"
import numpy as np
from math import sqrt
from passive import adj,check,launch,transmitted,lift,annihilator
from swap import swaps

def fock_records(U,c,T,rho,G):
    # Full Fock propagation. Access to rows is used solely to simulate the counters.
    columns=launch(U,c,T)
    V=np.linalg.matrix_power(U,T)
    a=annihilator(int(np.log2(len(U))),0)
    D=sum(1<<(2*j) for j in range(T))
    gap=1<<(2*T)
    A=(1+c)/2
    eta=2*(1-A)/A
    ref=columns[D::gap]
    check(ref,A**T*V)
    hole=[]
    promote=[]
    aseq=[]
    for i in range(T):
        v=np.linalg.matrix_power(U,i)
        ai=adj(v)@a@v
        aseq.append(ai)
        h=(-1)**i*columns[(D^(1<<(2*i)))::gap]
        check(h,(-1)**T*sqrt(eta)*A**T*V@adj(ai))
        hole.append(h)
    for j in range(T):
        row=[]
        for i in range(T):
            mask=D^(1<<(2*i))
            sign=(-1)**(i+(mask&((1<<(2*j+1))-1)).bit_count())
            p=sign*columns[(mask^(1<<(2*j+1)))::gap]
            aa=adj(aseq[i])@aseq[j]
            if i<j:aa=-aseq[j]@adj(aseq[i])
            if i==j:aa=aa-np.eye(len(U))/2
            check(p,eta*A**T*V@aa)
            row.append(p)
        promote.append(row)
    norm=np.trace(transmitted(columns,G)@rho).real
    assert norm>1e-9
    def weight(x):
        return np.trace(G@x@rho@adj(x)).real/norm
    def hole_read(b):
        # b indexes a readout BRA. Its conjugate is the record ket.
        return weight(sum(t*h for t,h in zip(b,hole)))
    def promotion_read(j,b,r,s):
        return weight(r*ref+s*sum(t*h for t,h in zip(b,promote[j])))
    return hole_read,promotion_read

def probe(T,hole,read,tol=1e-9):
    # Infer the one-hole Gram matrix by polarization. Every input below is unit norm.
    H=np.zeros((T,T),complex)
    basis=np.eye(T)
    for i,u in enumerate(basis):
        H[i,i]=hole(u)
        for j,v in enumerate(basis[:i]):
            half=(H[i,i]+H[j,j])/2
            H[j,i]=(hole((v+u)/sqrt(2))-half)-1j*(hole((v+1j*u)/sqrt(2))-half)
            H[i,j]=H[j,i].conjugate()
    for m in range(1,T):
        if np.linalg.eigvalsh(H[:m+1,:m+1])[0]<tol:break
    else:return None
    b=np.zeros(T,complex)
    b[:m+1]=np.linalg.eigh(H[:m+1,:m+1])[1][:,0]
    assert min(abs(b[0]),abs(b[m]))>tol
    assert abs(hole(b))<tol
    p0=read(0,b,1,0)
    assert p0>tol
    gains=[]
    residual=[]
    for j in range(m):
        p=read(j,b,0,1)
        avg=(p0+p)/2
        x=read(j,b,1/sqrt(2),1/sqrt(2))-avg
        y=read(j,b,1/sqrt(2),1j/sqrt(2))-avg
        lam=(x-1j*y)/p0
        gains.append(lam)
        delta=p/p0-abs(lam)**2
        check(read(j,b,-lam/sqrt(1+abs(lam)**2),1/sqrt(1+abs(lam)**2)),
              delta*p0/(1+abs(lam)**2))
        residual.append(delta)
    eta=-2*gains[0]/b[0]
    assert abs(eta.imag)<tol and eta.real>0
    if max(abs(np.array(residual)))>tol:return m,eta.real,np.array(residual),None
    moments=[1.+0j]
    for j in range(1,m):
        moments.append((-gains[j]/eta-b[j]/2-sum(b[i]*moments[j-i] for i in range(1,j)))/b[0])
    # Conjugating the measured relation gives the annihilator recurrence.
    coeff=b[:m+1].conj()
    for j in range(2*m+2):
        moments.append(-np.dot(coeff[:m],moments[-m:])/coeff[m])
    return m,eta.real,np.array(residual),np.array(moments)

def main():
    rng=np.random.default_rng(6273)
    tests=0
    for n in range(1,5):
        for j in range(4):
            k=2**n
            z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            W=np.linalg.qr(z)[0]
            U=lift(W)
            if n==3 and j==3:
                # A non-quadratic change of basis fixing the accessible endpoint.
                D=np.diag([1-2*(r&6==6) for r in range(k)])
                U=D@U@D
            rho=np.diag(rng.uniform(.2,1,k))
            rho/=rho.trace()
            F=np.diag(rng.uniform(.2,1,k))
            c=rng.uniform(.2,.8)
            m,eta,res,mom=probe(n+1,*fock_records(U,c,n+1,rho,F))
            check(eta,2*(1-c)/(1+c))
            check(mom,np.array([np.linalg.matrix_power(W,j)[0,0] for j in range(len(mom))]),2e-8)
            assert m==n and max(abs(res))<1.e-9
            tests+=1
    print(tests,'complex unitary tests. Size, strength, all scalar residuals and future moments passed.')
    print('Includes one nonlinear change of hidden basis fixing the port.')
    for name,U in zip(('ordinary','fermionic'),swaps()):
        m,eta,res,mom=probe(3,*fock_records(U,.6,3,np.eye(4)/4,np.eye(4)))
        assert m==2
        check(eta,.5)
        check(res[1],.125 if name=='ordinary' else 0.)
        print(name,'orbit',m,'gain',round(eta,6),'test residual',round(abs(res[1]),6))
    # Small controlled phase. Orbit dimension outruns a two-mode free sector.
    U=np.diag([1.,1.,1.,np.exp(1j*.41)])@swaps()[1]
    assert probe(3,*fock_records(U,.3,3,np.eye(4)/4,np.eye(4))) is None
    print('3 independent orbit vectors exclude a free sector on dimension 4.')
if __name__=='__main__':main()
