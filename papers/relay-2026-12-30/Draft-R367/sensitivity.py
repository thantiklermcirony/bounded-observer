"""R367. Differentiate forward, count-matched history tables, including absent edges."""
import numpy as np
import itertools
from scipy.linalg import expm,expm_frechet
from readback import sample,op,PAULI,dot

def basis(n):
    for i in range(n):
        for a in PAULI:yield op(n,{i:a})
    for i,j in itertools.combinations(range(n),2):
        for a,b in itertools.product(PAULI,repeat=2):yield op(n,{i:a,j:b})

def experiment(n,h,seed):
    rng=np.random.default_rng(seed)
    r=np.sqrt(7)
    d=len(h)
    V=list(basis(n))
    mats=np.array(V)
    # The same number of each kind of wait, randomly permuted.
    words=[rng.permutation([0,1]*6) for _ in range(42)]
    ids=rng.integers(0,4,size=(len(words),12))
    choices=np.array([np.eye(d)]+[op(n,{0:t}) for t in PAULI])
    def transitions(h,r,derive):
        ticks=[expm(-1j*t*h) for t in (1.,r)]
        if derive:
            deriv=[]
            for t,dr in zip([1.,r],[0,1]):
                a=-1j*t*h
                deriv.append(np.array([expm_frechet(a,-1j*t*v,compute_expm=False) for v in V]
                                      +[-1j*dr*h@expm(a)]))
        y,dy=[],[]
        for w,actions in zip(words,ids):
            u=np.eye(d)
            if derive:du=np.zeros((len(V)+1,d,d),complex)
            for k,c in zip(w,actions):
                g=ticks[k]@choices[c]
                if derive:du=g@du+(deriv[k]@choices[c])@u
                u=g@u
            y.append(u.ravel())
            if derive:dy.append(du.reshape(len(V)+1,-1))
        y=np.array(y)
        table=y.conj()@y.T/d
        if not derive:return table
        v=np.array(dy).transpose(1,0,2)
        a=y.conj()@v.transpose(0,2,1)/d
        return table,a+a.conj().transpose(0,2,1)
    table,grad=transitions(h,r,True)
    vec=rng.normal(size=len(grad))
    vec/=np.linalg.norm(vec)
    v=np.tensordot(vec[:-1],mats,1)
    dt=2e-6
    test=(transitions(h+dt*v,r+dt*vec[-1],False)-transitions(h-dt*v,r-dt*vec[-1],False))/(2*dt)
    assert np.max(abs(test-np.tensordot(vec,grad,1)))<1e-7
    jac=grad.reshape(len(grad),-1).T
    jac=np.vstack((jac.real,jac.imag))
    sv=np.linalg.svd(jac,compute_uv=False)
    null=3*(n-1)
    gauge=[]
    for u in V[3:3*n]:
        c=1j*(u@h-h@u)
        gauge.append([dot(p,c).real for p in V]+[0.])
    assert np.linalg.matrix_rank(gauge)==null
    assert np.max(abs(jac@np.array(gauge).T))<1e-9
    assert sv[-null]<1e-9 and sv[-null-1]>1e-4
    print('%d sites, %d real parameters, %d visible, %d hidden frame directions, least positive singular value %.5f'
          %(n,len(sv),len(sv)-null,null,sv[-null-1]))

def spectator():
    # An extra invisible qubit in normalized trace. One probe history
    # compares X U X with U for U = exp(-it Z tensor Z).
    # The overlap is cos(2t), so the leading change is second order.
    x,z=op(2,{0:PAULI[0]}),op(2,{0:PAULI[2],1:PAULI[2]})
    score=lambda t:dot(expm(-1j*t*z),x@expm(-1j*t*z)@x).real
    for t in [.1,.001,-.013]:
        assert abs(score(t)-np.cos(2*t))<1e-13
    t=1e-4
    assert abs((score(t)-score(-t))/(2*t))<1e-9
    assert abs((score(t)-2*score(0)+score(-t))/t**2+4)<1e-6
    print('Spectator control: zero slope, second derivative -4.')

def main():
    rng=np.random.default_rng(367367)
    for i,(n,e) in enumerate([(2,[(0,1)]),(3,[(0,1),(1,2)]),(4,[(0,1),(1,2),(2,3)]),
                              (4,[(0,1),(0,2),(0,3)])]):
        h,_,_=sample(n,e,rng)
        experiment(n,h,550+i)
    spectator()
if __name__=='__main__':main()
