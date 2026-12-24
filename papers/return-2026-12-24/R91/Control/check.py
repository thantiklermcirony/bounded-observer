"""Construct the real and complex generator bases from the R89 saturated path."""
from math import sqrt
import numpy as np
def dag(m):return m.conj().T
def bracket(x,y):return x@y-y@x
def equal(x,y):assert np.linalg.norm(x-y)<1e-9
def verify(d):
    I=np.eye(d,dtype=complex)
    w=np.sqrt(np.arange(1,d)*np.arange(d-1,0,-1))/2
    up=np.diag(w,1)
    H=up+up.T
    gauge=np.diag(1j**np.arange(d))
    A=dag(gauge)@(-1j*H)@gauge
    equal(A,up-up.T)
    def L(i,j):
        e=np.outer(I[i],I[j])
        return e-e.T
    def S(i,j):
        e=1j*np.outer(I[i],I[j])
        return e+e.T
    F=I.copy()
    F[0,0]=-1
    link=(A-F@A@F)/(2*w[0])
    rest=A.copy()
    gen=[]
    for i in range(d-1):
        equal(link,L(i,i+1))
        gen.append(link)
        rest-=link*w[i]
        if i+2<d:
            far=bracket(link,rest)/w[i+1]
            equal(far,L(i,i+2))
            link=-bracket(link,far)
    equal(rest,0*A)
    real={}
    for j in range(1,d):
        real[j-1,j]=gen[j-1]
        for i in reversed(range(j-1)):
            real[i,j]=bracket(gen[i],real[i+1,j])
            equal(real[i,j],L(i,j))
    phase=I.copy()
    phase[0,0]=1j
    parts=[phase@A@dag(phase)-A,F@A@F-A]
    mix=(parts[0]-parts[1]/2)/w[0]
    equal(mix,S(0,1))
    extra={(0,1):mix}
    for j in range(2,d):
        extra[0,j]=bracket(L(j,1),mix)
        for i in range(1,j):
            extra[i,j]=bracket(L(i,0),extra[0,j])
    for (i,j),m in extra.items():equal(m,S(i,j))
    diag=[bracket(real[0,j],extra[0,j])/2 for j in range(1,d)]
    allm=np.stack([*real.values(),*extra.values(),*diag]).reshape(-1,d*d)
    dim=np.linalg.matrix_rank(np.hstack([allm.real,allm.imag]))
    assert dim==d*d-1
    assert len(real)==d*(d-1)//2
    eigen,U=np.linalg.eigh(1j*A)
    assert abs(eigen[0]+(d-1)/2)<1e-10
    assert abs(abs(U[:,0]@U[:,-1])-1)<1e-10
    for angle in [0,.01,.07,.2,.5,1.2,np.pi/2,np.pi]:
        row=(I[0]+np.exp(1j*angle)*I[1])/sqrt(2)
        a=np.sqrt(max(0,1-abs(row@row)**2))
        target=(I[0]+1j*I[1])/sqrt(2)
        contrast=abs(abs(row@target)**2-abs(row@target.conj())**2)
        best=np.linalg.eigvalsh(np.outer(row,row.conj()).real)[-1]
        assert abs(a-contrast)<5e-8 and abs((2*best-1)**2+contrast**2-1)<1e-10
    print('d=%2d real skew %3d    full traceless %3d    with central flow %3d'%(d,len(real),dim,dim+1))
for d in [2,3,4,5,8,17]:
    verify(d)
print('Path extraction, generator ranks, paired energies and contrast identity passed')
