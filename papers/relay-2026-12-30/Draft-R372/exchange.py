"""R372. Static five-qubit energy transfer. NumPy only. Synthetic data."""
import os
for key in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from math import sqrt,pi,sin,cos,log

def kron(*ops):
    v=ops[0]
    for w in ops[1:]: v=np.kron(v,w)
    return v

def comm(a,b):return a@b-b@a
def check(a,b):
    assert np.max(abs(a-b))<2e-11

def evolve(A):
    w,V=np.linalg.eigh(A)
    return lambda t:(V*np.exp(-1j*t*w))@V.conj().T

def mean(psi,O):
    return np.vdot(psi,O@psi).real

I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])
n=(I-Z)/2
r0,r1=I
plus=(r0+r1)/sqrt(2)
empty,r01,r10,full=np.eye(4)
bond=(r01+r10)/sqrt(2)
anti=(r01-r10)/sqrt(2)
number=kron(n,I)+kron(I,n)
bare=2.5*number
hop=-(kron(X,X)+kron(Y,Y))/2
contact=-3*kron(n,n)
bind=hop+contact
E=bare+bind
d=np.eye(4)
II=np.eye(32)
S=np.eye(16).reshape(4,4,4,4).transpose(1,0,2,3).reshape(16,16)
h=sqrt(3)/2
W=h*(II+kron(S,I))
F=h*kron(d,d,I-X)
FY=kron(d,d,Y)
FZ=kron(d,d,Z)
def A(B):return kron(B,d,I)
def B(C):return kron(d,C,I)
def couple(C):return -kron(kron(C,d)-kron(d,C),Z)/2
common=A(E)+B(E)+W+F
H=common+couple(E)
U=evolve(H)
for j,w in zip((0.,1.5,2.,3.5),(empty,bond,full,anti)):
    check(E@w,j*w)
check(2*mean(bond,E)-mean(full,E)-mean(empty,E),1.)
for O in (I,X,Y,Z):
    for D in (kron(O,I),kron(I,O)):
        check(mean(anti,D),mean(bond,D))
check(S@S,np.eye(16))
check(comm(A(E)+B(E),H),np.zeros_like(H))
check(comm(A(number)+B(number),H),np.zeros_like(H))
assert np.linalg.eigvalsh(H).min()>-1e-10
print('Dimer levels 0,1.5,2,3.5. Dissociation gap 1. Shared H dimension',len(H))
print('Conserved total matter energy and total occupation. Equal one-site marginals checked.')

def response(k,t):
    w=sqrt(3+k*k)
    r=k/w
    return (cos(k*t)*cos(w*t)+r*sin(k*t)*sin(w*t),
            sqrt(3)/w*sin(k*t)*sin(w*t),
            -sin(k*t)*cos(w*t)-r*cos(k*t)*sin(w*t))

def embedding(u,v):
    return np.column_stack([kron(a,b,w) for a,b in ((u,v),(v,u)) for w in (r0,r1)])

cases=[('bond only',anti,bond),('double',full,empty),('single',bond,empty)]
def run():
    models={'energy':E,'bare':bare,'count':number,'binding':bind,
            'offset':E+.5*(np.outer(anti,anti)+np.outer(bond,bond))}
    rng=np.random.default_rng(372)
    shots=30000
    radius=sqrt(2*log(6/.01)/shots)
    print('Probe time 0.25, shots per transfer',shots,'simultaneous 99%% radius %.7f'%radius)
    print('Minimum absolute slope wrt k >= %.7f'%(cos((2.5+sqrt(9.25))/4)/4))
    bands=[]
    predictions=[]
    for label,u,v in cases:
        L=embedding(u,v)
        Ea,Eb=mean(u,E),mean(v,E)
        gap=Ea-Eb
        k=gap/2
        scale=Ea+Eb+2*h
        block=h*(kron(X,I)-kron(I,X))-k*kron(Z,Z)
        check(H@L,L@(block+scale*np.eye(4)))
        start=kron(u,v,plus)
        zd=L@kron(Z,I)@L.T
        for t in np.linspace(0,pi,23):
            out=U(t)@start
            check(mean(out,H),mean(start,H))
            obs=np.array([mean(out,O) for O in (zd,FZ,FY)])
            check(obs,np.array(response(k,t)))
            check(mean(out,A(E)),(Ea+Eb+gap*obs[0])/2)
            if label=='bond only':
                for O in (A(number),B(number)):
                    check(O@out,out)
        print(label,'energy %.2f = bare %.2f + binding %.2f'%
              (gap,mean(u,bare)-mean(v,bare),mean(u,bind)-mean(v,bind)))
        if abs(k-1)<1e-10:
            check(U(pi)@L,-np.exp(-1j*scale*pi)*L@kron(X,X))
            check(U(pi)@start,-np.exp(-1j*scale*pi)*kron(v,u,plus))
            yd=L@kron(Y,I)@L.T
            flip=np.outer(u,v)+np.outer(v,u)
            phase=1j*(np.outer(v,u)-np.outer(u,v))
            check(kron(phase,flip,I)@L,L@kron(Y,I))
            for sign,field,w in ((1,r0,r0),(-1,r1,r1)):
                write=L@kron(w,plus)
                read=L@kron(plus,field)
                check(mean(U(pi/2)@write,FY),sign)
                check(mean(U(pi/2)@read,yd),sign)
            print('  coherent swap and both directions of midpoint readout passed')
            if label=='bond only':
                print('  t/pi   E_A     E_B      exchange    field    coupling     Z_field')
                for f in (0.,.25,.5,.75,1.):
                    out=U(f*pi)@start
                    data=[mean(out,O) for O in (A(E),B(E),W,F,couple(E),FZ)]
                    print('  %.2f   '%f+' '.join('%9.6f'%(0 if abs(x)<1e-12 else x) for x in data))
        vals=[]
        for C in models.values():
            rival=common+couple(C)
            new=evolve(rival)(.25)@start
            q=(mean(u,C)-mean(v,C))/2
            check(mean(new,FY),response(q,.25)[2])
            vals.append(mean(new,FY))
        predictions.append(vals)
        hits=rng.binomial(shots,(1+vals[0])/2)
        estimate=2*hits/shots-1
        bands.append((estimate-radius,estimate+radius))
        print('  Y predictions:',*['%.7f'%(0 if abs(x)<1e-12 else x) for x in vals])
        print('  plus count',hits,'interval [%.7f, %.7f]'%bands[-1])
    print('Y columns:',*models)
    fits=[all(a<=v<=b for (a,b),v in zip(bands,col)) for col in zip(*predictions)]
    assert fits==[True,False,False,False,False]
    print('Inside all three synthetic intervals:',*[n for n,b in zip(models,fits) if b])
    print('All operator and finite-time checks passed.')

if __name__=='__main__':run()
