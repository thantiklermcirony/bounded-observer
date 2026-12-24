"""Explicit charge swap, coupled triplet preparation, closed four-dimensional block."""
import numpy as np
from fractions import Fraction as F
kron=np.kron
dag=lambda a:a.conj().T
ket=lambda i:np.eye(2,dtype=complex)[:,i]
def proj(u):return np.outer(u,u.conj())
close=lambda a,b:np.testing.assert_allclose(a,b,atol=1e-12,rtol=1e-12)
sx=np.array([[0,1],[1,0]],complex)
sy=np.array([[0,-1j],[1j,0]])
sz=np.diag([1.,-1.])
pauli=(sx,sy,sz)
Id=np.eye(2)
s=(kron(ket(0),ket(1))-kron(ket(1),ket(0)))/np.sqrt(2)
total=[kron(P,Id)+kron(Id,P) for P in pauli]
for X in total:close(X@s,0)
c=sum(X@X for X in total)
O=sum(kron(kron(P,Id),kron(P,Id)) for P in pauli)/np.sqrt(3)
v=kron(s,s); t=O@v
V=np.column_stack([v,t])
close(dag(V)@V,Id)
for X in total:
    close((kron(X,np.eye(4))+kron(np.eye(4),X))@V,0)
for C in (kron(c,np.eye(4)),kron(np.eye(4),c)):
    close(C@V,V@np.diag([0,8]))
B=np.array([[0,1],[1,-2/np.sqrt(3)]])
close(O@V,V@B)
# C is the addressed local charge block. Use the real charge spinors in a
# common spin basis. Spin is unchanged on the chosen real switching site.
for d in (4,3):
    if d==4:
        low=kron(ket(0),ket(1)); high=kron(ket(1),ket(0))
        charge=np.diag([-1,1])
        fixed=(3,-3)
        a,b=F(1),F(1)
    else:
        vacancy=np.kron(np.eye(3)[2],np.eye(3)[2])
        singlet=(kron(np.eye(3)[0],np.eye(3)[1])-kron(np.eye(3)[1],np.eye(3)[0]))/np.sqrt(2)
        low=kron(vacancy,singlet)
        high=kron(singlet,vacancy)
        q=np.diag([1,1,0])
        charge=kron(q,np.eye(3))+kron(np.eye(3),q)
        fixed=(2,-4) # 10 and 4 fixed active, minus the charge offset 8.
        for P in pauli:
            h=np.zeros((3,3),complex)
            h[:2,:2]=P
            X=kron(h,np.eye(3))+kron(np.eye(3),h)
            close(X@singlet,0);close(X@vacancy,0)
        a,b=F(2,9),F(2,3)
    T=np.outer(low,high.conj())+np.outer(high,low.conj())
    W=np.column_stack((low,high))
    close(T@W,W@sx)
    i=np.eye(len(charge))
    charges=(kron(charge,i)+fixed[0]*np.eye(len(low)),kron(i,charge)+fixed[1]*np.eye(len(low)))
    close(charges[0]@W,W@np.diag([2,4]))
    close(charges[1]@W,W@np.diag([-2,-4]))
    close(T@sum(charges)-sum(charges)@T,0)
    energies=[k*k/a+l*(l+2)/b for k in (2,4) for l in (0,2)]
    G,D,C,H=energies
    assert H+G==D+C
    print('d',d,'energies G B A AB',*energies,'ratio',(C-G)/(D-G))
    initial=np.ones(4)/2
    for tau in np.linspace(0,2.5,201):
        psi=np.exp(-1j*np.array(energies,float)*tau)*initial
        close(np.vdot(psi,kron(sx,Id)@psi),np.cos(float(C-G)*tau))
        close(np.vdot(psi,kron(Id,B)@psi),np.cos(float(D-G)*tau)-1/np.sqrt(3))
print('PASS invariant local transfer, charge and Casimir action, probe closure and 804 readings')
