"""Internal finite-register tests for R577. Python 3 with NumPy, assertions enabled.
The active spin starts maximally mixed, equivalent to tracing out the Bell record.
No earlier source files and no quantum hardware are used.
"""
import numpy as np
from itertools import product
def kron(*ms):
    r=ms[0]
    for v in ms[1:]: r=np.kron(r,v)
    return r
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1]).astype(complex)
plus=np.array([1,1])/np.sqrt(2)
def proj(P,s):
    return (I+s*P)/2
def sigma(i,j,k):
    A=proj(X,i)@proj(Y,j)@proj(Z,k)
    return kron(np.array([[0,1],[0,0]]),A)+kron(np.array([[0,0],[1,0]]),A.conj().T)
def C(D):
    return kron(proj(X,1),I)+kron(proj(X,-1),D)
tags=list(product((-1,1),repeat=3))
marks={r:kron(np.roll(np.eye(3),r[0],axis=0),sigma(*r)) for r in tags}
def pulse(D,sign):
    return sum(m*(r[1] if sign else 1) for r,m in marks.items())@kron(np.eye(3),C(D))
start=kron(np.eye(3)[:,:1],plus[:,None],I)
om=np.exp(2j*np.pi/3)

def close(a,b,tol=8e-13):
    assert np.max(np.abs(a-b))<tol
def unitary(a):
    close(a.conj().T@a,np.eye(len(a)))
def outward(n):
    return np.roll(np.eye(3),n,axis=0)
p0,p1=(proj(Z,s) for s in [1,-1])
# Program 0 alone undoes the known conditional X-step on the lower branch.
undo=kron(np.eye(3),p0,I)+sum(kron(outward(-s),p1,proj(X,s)) for s in [-1,1])
unitary(undo)
# Exact algebra in binary64. The scaled real and imaginary integer entries in
# each of the 48 coefficient paths remain far below the exact integer bound.
def check_ingress():
    J=kron(np.eye(3)[:,:1],np.ones((2,1)),I)
    roots=[proj(X,s) for s in (1,-1)]
    def integral(a):
        assert np.array_equal(a,a.round())
        assert np.max(abs(a))<2**30
        return a
    letter={}
    for signed in [0,1]:
        base=sum(m*(r[1] if signed else 1) for r,m in marks.items())
        for bit in [0,1]:
            letter[signed,bit]=integral(16*base@kron(np.eye(3),roots[bit],I))
    for o in range(3):
        seed=kron(outward(o),np.eye(4))@J
        target=J[:4]
        for prog in (0,1):
            poly=[np.zeros((4,2),complex) for _ in range(4)]
            for bits in product((0,1),repeat=3):
                q=seed
                for signed,bit in zip((1,prog,prog),bits):
                    q=integral(letter[signed,bit]@q)
                q=integral((2*undo if prog==0 else 2*np.eye(12))@q)
                poly[sum(bits)]+=q[4*o:4*(o+1)]
            coeff=[1,0,1,0] if prog==0 else [1,2,1,0]
            for got,num in zip(poly,coeff):
                want=(2*16**3*num//(2 if prog==0 else 4))*target@Y
                assert np.array_equal(got,want)
    print('Exact signed path polynomials matched for both programmes and all 3 origins.')
    print('    corrected 100 coefficients [1/2, 0, 1/2], 111 coefficients [1/4, 1/2, 1/4].')
check_ingress()
swap=np.eye(4)[[0,2,1,3]]
sing=np.array([0,1,-1,0])[:,None]/np.sqrt(2)

close(swap@sing,-sing)
def marked(D):
    return sum(kron(a@kron(np.eye(3),C(D)),swap if b<0 else np.eye(4))
               for (_,b,_),a in marks.items())
def prob(J):
    return np.sum(abs(J)**2)/2
def randu(rng):
    a=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
    u,_,v=np.linalg.svd(a)
    return u@v
# Drive the physical SWAP gate with memory. No scalar sign gate here.
def experiment(z,origin=0):
    D=z*I
    S=marked(D)
    E=kron(pulse(D,False),np.eye(4))
    unitary(S); unitary(E)
    J=kron(kron(outward(origin),np.eye(4))@start,sing)
    site=slice(origin*16,(origin+1)*16)
    twice=S@S@J
    three=S@twice
    p2,p3=prob(twice[site]),prob(three[site])
    close(p2,abs(1-z)**2/4)
    close(p3,abs(1+z)**4/16)
    # Uniform coherent three-value programme, and a real rank-one readout.
    u=np.ones((3,1))/np.sqrt(3)
    P=u@u.T
    schedule=kron(p0a,E)+kron(np.eye(3)-p0a,S)
    R=kron(p0a,undo,np.eye(4))+kron(np.eye(3)-p0a,np.eye(48))
    unitary(schedule); unitary(R)
    state=R@schedule@schedule@kron(u,S@J)
    amplitude=(kron(u.T,np.eye(48))@state)[site]
    close(amplitude,((1+z+z**2)/3)*J[site]@Y)
    close(state.conj().T@state,I)
    # Independent complete readout of the programme and origin projector.
    effect=kron(P,np.eye(3)[[origin]].T@np.eye(3)[[origin]],np.eye(16))
    close(state.conj().T@effect@state,prob(amplitude)*I)
    q=prob(amplitude)
    # Clocked outcome when no exchange sector is prepared, using all trials.
    pmix=sum(prob((S@S@kron(kron(outward(origin),np.eye(4))@start,
                             np.eye(4)[:,t:t+1]))[site])/4 for t in range(4))
    close(pmix,p2/4)
    return p2,pmix,p3,q
p0a=np.diag([1,0,0])
for z,txt in [(1,'0'),(om,'120'),(om**2,'240'),(-1,'180')]:
    table=np.array([experiment(z,o) for o in range(3)])
    close(table,table[0])
    print('Delay %3s deg. 2 signed %.6f, mixed %.6f, 3 signed %.6f, coherent %.6f'%
          (txt,*table[0]))
for t in np.linspace(0,2*np.pi,65):
    experiment(np.exp(1j*t))
print('65 phase points and translation checks matched.')
# Conditional spin reflections triggered solely by signed projector sectors.
# On the singlet they synthesize a quadrature on site 1 without a separate arm.
def reflection(P):
    return kron(proj(P,1),np.eye(4))+kron(proj(P,-1),swap)
rot=reflection(Z)@reflection(Y)@reflection(X)
unitary(rot)
close(rot@kron(I,sing),-1j*kron(I,sing))
X01=np.zeros((3,3),complex);X01[:2,:2]=X
Y01=np.zeros((3,3),complex);Y01[:2,:2]=Y
det=kron(np.diag([1,0,1]),np.eye(16))+kron(np.diag([0,1,0]),I,rot)
unitary(det)
rng=np.random.default_rng(577)
for trial in range(96):
    D=randu(rng)
    G=randu(rng)
    close(kron(G,G)@sing,np.linalg.det(G)*sing)
    W=marked(D);unitary(W)
    psi=W@W@kron(start,sing)
    form=psi.reshape(3,2,2,4,2)
    blocks=np.einsum('absuv,cbruv->acsr',form,form.conj())/2
    M=Z@D@Z
    close(blocks[0,0],(I-(M+M.conj().T)/2)/4)
    close(blocks[0,1],(M.conj().T-M)/16)
    def ex(v,O):
        s=np.trace(v.conj().T@O@v)/2
        close(s.imag,0)
        return s.real
    ans=I.copy()
    for P in [I,X,Y,Z]:
        a=ex(psi,kron(p0a,I,P,np.eye(4)))
        b=ex(det@psi,kron(X01,I,P,np.eye(4)))
        close(b,ex(psi,kron(Y01,I,P,np.eye(4))))
        ans-=2*(a-1j*b)*P
    close(Z@ans@Z,D)
print('96 arbitrary unitary reconstructions matched, tracing out branch and conserved record.')
print('96 independent common basis changes left the exchange flag in its original ray.')
# Disallow recombination in the same two-tick configuration.
def dephase(D):
    J=marked(D)@marked(D)@kron(start,sing)
    return [v@v.conj().T/2 for v in J.reshape(3,16,2)]
close(np.array(dephase(om*I)),np.array(dephase(om.conjugate()*I)))
# Two-query limit and coherent three-query controls.
assert abs(abs((1+om)/2)-.5)<1e-13
for eta in np.linspace(0,1,129):
    assert abs((1-eta)+eta*om)>=.5-1e-13
for z in [1,om]:
    E=pulse(z*I,False);S=pulse(z*I,True)
    R=(undo@E@E@S@start)[:4]
    T=(S@S@S@start)[:4]
    incoherent=(prob(R)+2*prob(T))/3
    # If the final programme test is retained after full label dephasing,
    # it passes only one third of this site probability.
    close(incoherent,1 if z==1 else 1/8)
    print('Dephased programme. Site alone %.6f, site and programme %.6f'%
          (incoherent,incoherent/3))

# All fixed programme prefixes through length 10, coefficient by coefficient.
# Each scaled overlap is an integral polynomial in z divided by 2**(n-1).
def fixed_words():
    J=kron(np.eye(3)[:,:1],np.ones((2,1)),I)
    nodes=[('',np.array([J]))]
    four={ '00':[1,0,0], '01':[.5,.5,0], '10':[.5,0,.5], '11':[.25,.5,.25] }
    poly={s:[sum(m*(r[1] if s else 1) for r,m in marks.items())@
                 kron(np.eye(3),proj(X,k),I) for k in (1,-1)] for s in [0,1]}
    count=0
    for n in range(1,11):
        new=[]
        for pat,q in nodes:
            for s in [0,1]:
                p=pat+str(s)
                y=np.zeros((n+1,12,2),complex)
                y[:-1]+=poly[s][0]@q
                y[1:]+=poly[s][1]@q
                assert np.all(y[-1]==0)
                cross=y.sum(axis=0).conj().T@y[:-1]/2
                a=cross[:,0,0]
                assert np.array_equal(cross,a[:,None,None]*I)
                assert np.all(a.imag==0)
                c=a.real*2**(n-1)
                assert np.array_equal(c,np.round(c)) and c.sum()==2**(n-1)
                r=[int(c[j::3].sum()) for j in range(3)]
                u,v=r[0]-r[2],r[1]-r[2]
                assert u*u+v*v-u*v>=1
                if n==3: assert np.array_equal(a,four[p[:2]])
                new.append((p,y))
                count+=1
        nodes=new
    print('%d fixed words through length 10 obeyed the exact dyadic bound.'%count)
    print('Every three-tick programme matched the prefix table.')
fixed_words()

print('No device data. The checks use specified unitary couplings.')
