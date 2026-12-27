"""Fifteen bases. Exact fourth moments in the golden field."""
from sphere import *
def frames():
    t=(1+sqrt(5))/2
    U=np.cos(np.pi/5)*I-1j*np.sin(np.pi/5)*(s[2]+t*s[3])/sqrt(t+2)
    return [I]+[a@U for a in s]
def rotation(U):
    return np.array([[np.trace(a@U@b@dag(U)).real/2 for b in s[1:]] for a in s[1:]])
def exact():
    from fractions import Fraction as F
    class K:
        # a+b*t, t=(1+sqrt(5))/2
        def __init__(self,a,b=0):self.a=F(a);self.b=F(b)
        def __add__(self,v):return K(self.a+v.a,self.b+v.b)
        def __mul__(self,v):return K(self.a*v.a+self.b*v.b,self.a*v.b+self.b*v.a+self.b*v.b)
        def __eq__(self,v):return self.a==v.a and self.b==v.b
        def __float__(self):return float(self.a)+float(self.b)*(1+sqrt(5))/2
    R=[[K(-1,1),K(0,-1),K(1)],[K(0,1),K(1),K(-1,1)],[K(-1),K(-1,1),K(0,1)]]
    R=[[x*K(F(1,2)) for x in row] for row in R]
    r=[0,1,2]
    def mul(A,B):return [[sum((A[i][k]*B[k][j] for k in r),K(0)) for j in r] for i in r]
    E=[[K(int(i==j)) for j in r] for i in r]
    dirs=[]
    for l,U in enumerate(frames()):
        M=E if l==0 else [[x*K(1 if l==1 or i==l-2 else -1) for x in row] for i,row in enumerate(R)]
        assert mul([list(col) for col in zip(*M)],M)==E
        close(rotation(U),np.array(M,float))
        dirs.extend(zip(*M))
    from itertools import product
    for i,j,k,l in product(r,repeat=4):
        f=sum((x[i]*x[j]*x[k]*x[l] for x in dirs),K(0))
        assert f==K(int(i==j and k==l)+int(i==k and j==l)+int(i==l and j==k))
    print('Golden-field arithmetic. Five orthogonal frames. All 81 fourth moments exact.')
def operators():
    out=[[],[]]
    for U in frames():
        for step in (I,C,dag(C)):
            D=[np.kron((U@a@dag(U)).conj(),U@step@a@dag(step)@dag(U)) for a in s]
            out[int(step is not I)].append(D)
    return out
def replay():
    exact()
    sets=operators()
    for group in sets:
        def project(O):
            v=np.stack([o.ravel()/2 for o in O])
            return v.T@v.conj()
        blocks=[project(O) for O in group]
        for j,P in enumerate(blocks):
            for Q in blocks[:j]:assert norm(P-Q)>1.e-8
        for V in s[1:]+[C]:
            G=np.kron(V.conj(),V)
            for O in group:
                P=project([G@x@dag(G) for x in O])
                assert min(norm(P-Q) for Q in blocks)<1.e-10
    print('5 aligned, 10 crossed. Both lists closed under Pauli and cyclic relabeling.')
    rng=np.random.default_rng(27802)
    for _ in range(50):
        p=rng.random()
        psi=source(p)
        A0=rng.normal(size=(16,8))+1j*rng.normal(size=(16,8))
        q=np.linalg.qr(A0)[0].reshape(8,2,8)
        Q=sum(outer(np.kron(I,dag(k))@phi(I)) for k in q)
        check_effect(Q)
        H=dag(S)@Q@S
        J=sum(dag(t)@Q@t for t in T)/3
        c=np.trace(P2@Q).real/5
        close(H+3*J[:2,:2],np.eye(2))
        close(3*J[2,2]+5*c,2)
        k=np.array([sqrt(p),-sqrt(1-p)/3])
        a=score(H,k)+8*(1-p)*c/9
        b=score(J,np.r_[k,sqrt(2*(1-p))/3])+2*(1-p)*c/3
        for group,val in zip(sets,[a,b]):
            direct=np.mean([score(Q,np.kron(O,np.eye(4))@psi) for D in group for O in D[1:]])
            close(direct,val)
        Z=S@H@dag(S)+sum(t@J@dag(t) for t in T)+c*P2
        check_effect(Z)
        for j in range(5):
            d,v=angular(Z,psi,rot(rng),rot(rng))
            close(d,v*a+(1-v)*b)
    print('50 unstructured decoders, compression, reconstruction and 250 rotations matched.')
if __name__=='__main__':replay()
