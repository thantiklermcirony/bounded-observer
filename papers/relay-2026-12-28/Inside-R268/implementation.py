"""Same spectrum, opposite readout at the first hit. No phase-space approximation."""
from math import pi
import numpy as np

def coin(c):
    s=np.sqrt(1-c*c)
    return np.array([[c,s],[s,-c]])

def run(L,T,x,rot,init):
    B=np.diag(np.exp(1j*x*np.array([1.,-1.]))) if rot else np.eye(2)
    C=coin(.6)
    D=coin(.8)
    rows=[]
    for j in (1,0,-1):
        M=(np.diag([j==1,j==-1])*(np.cos(x))@C if j else
           1j*np.sin(x)*C[::-1])
        rows.append(np.kron(B@M@B.conj().T,D))
    f=init[:,None,None]
    tags=[]
    for t in range(1,T+1):
        z=np.zeros((4,2*t+1,t+1),complex)
        for dx,V in zip((2,1,0),rows):
            w=np.einsum('ij,jkl->ikl',V,f)
            for j in range(4):
                dy=1-j%2
                z[j,dx:dx+2*t-1,dy:dy+t]+=w[j]
        if t>=L:
            y=np.arange(t-L+1)
            r=2*(y+L)
            tags.append(z[:,r,y].copy())
            z[:,r,y]=0
        f=z
    tags=np.hstack(tags)
    assert abs(np.linalg.norm(f)**2+np.linalg.norm(tags)**2-1)<1e-12
    return tags

if __name__=='__main__':
    for rot in (False,True):
        c,d=[run(1,1,x,rot,np.eye(4)[3]) for x in (-pi/4,pi/4)]
        H=(np.linalg.norm(c)**2+np.linalg.norm(d)**2)/2
        neg=np.linalg.norm(c-d)**2/(4*H)
        assert abs(neg-int(rot))<1e-12 and abs(H-.2048)<1e-12
        print('Conjugated',rot,'hit %.6f   X negative given hit %.6f'%(H,neg))
    state=np.array([1,1j,1,-1j])/2
    print('L  record difference  upper bound')
    for L in (1,2,4,8,16,32):
        x=pi/(4*L)
        c=run(L,3*L,x,False,state)
        d=run(L,3*L,x,True,state)
        B=np.kron(np.diag(np.exp(1j*x*np.array([1.,-1.]))),np.eye(2))
        assert np.linalg.norm(B@run(L,3*L,x,False,B.conj().T@state)-d)<1e-12
        err=np.linalg.norm(c-d)
        assert err<=4*np.sin(x/2)+1e-12
        print('%2d   %.9f     %.9f'%(L,err,4*np.sin(x/2)))
