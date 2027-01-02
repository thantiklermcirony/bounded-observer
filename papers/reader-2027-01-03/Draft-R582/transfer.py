"""Static bandwidth models. No network or hardware. NumPy plus standard library."""
from math import pi,sin,cos,log,ceil,comb,asin
import numpy as np
def prop(H,t):
    w,V=np.linalg.eigh(H)
    return (V*np.exp(-1j*w*t))@V.conj().T
def systems(n):
    # Order endpoints first, then remaining cells.
    r=2**(n-2);Id=np.eye(r)
    N=np.diag([x.bit_count() for x in range(4*r)])
    return N,Id
def best(n,m,p):
    N,A=systems(n)
    theta=2*asin(p**.5)
    phi=(m-.5)*theta-pi/2
    v=np.array([0.,np.exp(1j*phi),1.,0.])/2**.5
    P=np.outer(v,v.conj())+np.diag([0,0,0,1])
    assert np.linalg.norm(P@P-P)<1e-12
    H=m*N-np.kron(P,A)
    w=np.linalg.eigvalsh(H)
    assert abs(w[-1]-w[0]-(n*m-1))<1e-11
    U=prop(H,theta)
    r=len(A)
    V=np.diag(np.exp(-1j*theta*m*np.diag(N)[:r]))
    assert np.linalg.norm(U[:r,:r]-V)<1e-11
    assert np.linalg.norm(U[r:2*r,2*r:3*r]-p**.5*V)<1e-11
    assert np.linalg.norm(U[2*r:3*r,2*r:3*r]-
          np.exp(-1j*(m-.5)*theta)*cos(theta/2)*V)<1e-11
    assert np.linalg.norm(U[3*r:,2*r:3*r])<1e-11
    # Bell entanglement fidelity by tracing sender and spectators.
    fs=sum(abs(U[i*r,0]+U[(i+1)*r,2*r])**2 for i in (0,2))/4
    assert abs(fs-(1+p**.5)**2/4)<1e-11
def receive(n,m):
    N,A=systems(n);r=len(A)
    swap=np.eye(4)[[0,2,1,3]]
    R0=np.diag([1,(-1)**m,(-1)**m,1])@swap
    F=np.diag([(-1)**(j%2) for j in range(r)])
    P=(np.eye(4*r)-np.kron(R0,F))/2
    H=m*N-P
    w=np.linalg.eigvalsh(H)
    assert abs(w[-1]-w[0]-(n*m-int(n>2)))<1e-10
    obs=prop(H,pi)
    target=np.kron(swap,np.diag([(-1)**(m*j.bit_count()) for j in range(r)])@F)
    assert np.linalg.norm(obs-target)<1e-10
def tail(n,k,p):
    return sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(k,n+1))
def main():
    for n in range(2,6):
        for m in range(1,7):
            receive(n,m)
            for p in [0.,.01,.1,.37,.5,.75,.97,1.]:best(n,m,p)
    print('192 blank-receiver maps and 24 unknown-receiver unitaries checked')
    for m in range(1,7):
        x=5*pi/(2*(3*m-1))
        print('n=3, BT=5 pi, m=%d: maximum worst-case success %.10f'%(m,sin(min(x,pi/2))**2))
    p=sin(5*pi/16)**2
    k=ceil(log(.01)/log(p))
    print('%d successes per spectator, worst null probability %.10f, at one fewer %.10f'%(k,p**k,p**(k-1)))
    for L in range(1,150):
        c=next(j for j in range(1,L+2) if tail(L,j,p)<=.01)
        if tail(L,c,.95)**2>=.99:
            print('Threshold at least %d/%d for BOTH settings. Null <=%.10f power at .95 independent >=%.10f'%(c,L,tail(L,c,p),tail(L,c,.95)**2))
            break
    difference=(2**(9-3)-2**(9-4))/3**9
    print('Work from an inverted pair, n=3, m=2, log odds ln(2):',
          'one frequency unit times 32/19683 = %.10f'%difference)
if __name__=='__main__':main()
