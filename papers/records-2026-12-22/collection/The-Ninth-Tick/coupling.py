"""Stress vertex from local conditional shifts, with independent on-shell targets."""
import numpy as np
from math import pi
from pathlib import Path
import sys,json
from itertools import combinations_with_replacement
from clockwalk import ax,ay,az,beta,I,rot,m
from binaryclock import W,v
alpha=[ax,ay,az]
Sigma=[-1j*alpha[(i+1)%3]@alpha[(i+2)%3] for i in range(3)]
p=np.array([.6,-.35,-1.])
r=np.array([.6,-.35,1.])
E=np.sqrt(p@p+m*m)
def modes(p):
    H=m*beta+sum(a*t for a,t in zip(alpha,p))
    w,U=np.linalg.eigh(H)
    assert np.max(abs(w[2:]-E))<1e-12
    return U[:,2:]

def continuum(H):
    # Symmetric stress, using independently diagonalized free spinors.
    total=np.r_[2*E,p+r]
    u=modes(r)
    z=modes(p)
    j=np.array([u.conj().T@a@z for a in [I]+alpha])
    X=(j[:,None]*total[None,:,None,None]+j[None,:]*total[:,None,None,None])/4
    assert np.max(abs(X[3]))<1.e-12
    # The real-space cosine contributes its positive-frequency half.
    return -np.einsum('ij,ijab->ab',H,X)/4

def adj(A):return A.conj().swapaxes(-1,-2)
def expi(A):
    t,V=np.linalg.eigh(A)
    return (V*np.exp(1j*t)[:,None,:])@adj(V)
def C(G):
    d,V=np.linalg.eigh(G)
    assert np.max(abs(d))<1.
    a=(V*np.sqrt((1+d)[:,None,:]/2))@adj(V)
    b=(V*np.sqrt((1-d)[:,None,:]/2))@adj(V)
    return np.concatenate((np.concatenate((a,-b),axis=-1),np.concatenate((b,a),axis=-1)),axis=1)

def op(f,J,step,k,direction):
    z=adj(J)@f
    if direction==2:z[:,:4]=np.roll(z[:,:4],step,axis=0)
    else:z[:,:4]*=np.exp(-1j*step*k)
    return J@z

def kick(f,G,j,h):
    plus=C(G);minus=C(-G)
    f=op(f,minus,-1,h*p[j],j)
    f=op(f,plus,1,h*p[j],j)
    if j==2:
        def K(C):
            d=(np.roll(C,-1,axis=0)-np.roll(C,1,axis=0))/(2*h)
            Y=C[:,:,:4]@adj(d[:,:,:4])
            return .5*(Y-adj(Y))
        f=expi(-1j*h*(K(plus)-K(minus)))@f
    return f

def base(P,h):
    return W(az,h*P[2])@W(ay,h*P[1])@W(ax,h*P[0])@rot(beta,v*h*m)

def packet(n,P):
    h=2*pi/n
    F=np.zeros((n,8,2),complex)
    F[:,:4]=np.exp(1j*np.arange(n)*h*P[2])[:,None,None]*(base(P,h)@modes(P))[None,:,:]
    return F

def run(n,H,spin=True):
    h=2*pi/n
    z=h*np.arange(n)
    g=np.cos(2*z)
    F=packet(n,p)
    for j in range(3):
        G=-H[0,j+1]*I-.5*H[0,0]*alpha[j]-.5*sum(H[l+1,j+1]*alpha[l] for l in range(3))
        if np.any(G): F=kick(F,v*g[:,None,None]*G,j,h)
    V=-m*.5*H[0,0]*g[:,None,None]*beta
    if spin:
        D=(np.roll(g,-1)-np.roll(g,1))/(2*h)
        V=V-.25*D[:,None,None]*(H[0,1]*Sigma[1]-H[0,2]*Sigma[0])
    F[:,:4]=expi(-v*h*V)@F[:,:4]
    assert np.max(abs((adj(F)@F).mean(axis=0)-np.eye(2)))<1e-11
    return (adj(packet(n,r))@F).mean(axis=0)

def test():
    rows=[]
    eps=1.e-4
    for n in (16,32,64,128,256):
        vals=[]
        longitudinal=[]
        for i,j in combinations_with_replacement(range(4),2):
            H=np.zeros((4,4))
            H[i,j]=H[j,i]=1.
            target=continuum(H)
            def estimate(spin):
                return 1j*(run(n,H*eps,spin)-run(n,-H*eps,spin))/(2*eps*v*(2*pi/n))
            vals.append(np.linalg.norm(estimate(True)-target,2))
            if j==3:longitudinal.append(vals[-1])
            if (i,j)==(0,1):wrong=np.linalg.norm(estimate(False)-target,2)
        rows.append([n,*[round(float(t),8) for t in [max(vals),max(longitudinal),wrong]]])
    print(rows)
    assert rows[-1][1]<.03 and rows[-1][3]>.12
    assert all(a[1]>b[1] for a,b in zip(rows,rows[1:]))
    return dict(measurements=50,columns=['n','worst_error_10','longitudinal_residue',
        '01_error_without_spin_term'],errors=rows)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions.')
    q=Path(__file__).with_suffix('.json')
    t=test()
    if '--record' in sys.argv:q.write_bytes((json.dumps(t,indent=2)+'\n').encode())
    else:
        r=json.loads(q.read_text(encoding='utf8'))
        assert np.allclose(t.pop('errors'),r.pop('errors'),rtol=0,atol=2.e-7) and t==r
