"""R263. Two freely propagating distinguishable excitations with a first-contact register."""
import numpy as np

def coin(c):
    s = np.sqrt(1-c*c)
    return np.array([[c,s],[s,-c]])

def propagate(a,b,L,T,r=.915,p=.473,theta=-.74,spacetime=False):
    # Actual site coordinates x=-L-t+2i, y=L-t+2j. Last axis is input polarization.
    C = np.kron(coin(a),coin(b))
    state = np.eye(4)[:,None,None,:]
    G = np.zeros((4,4))
    discounted = np.zeros_like(G)
    Z = np.zeros((4,4),complex)
    Y = np.zeros(4,complex)
    for t in range(1,T+1):
        mix = np.einsum('ij,jxyk->ixyk',C,state)
        state = np.zeros((4,t+1,t+1,4))
        for h,(i,j) in enumerate(((1,1),(1,0),(0,1),(0,0))):
            state[h,i:i+t,j:j+t] = mix[h]
        if t >= L:
            j = np.arange(t-L+1)
            H = state[:,j+L,j,:]
            assert np.max(abs(H[[0,2,3]])) < 1e-14
            Y += (r*np.exp(1j*theta))**t * (np.exp(1j*p*(L-t+2*j)) @ H[1])
            g = H[1].T @ H[1]
            weight = np.exp((-t+1j*(L-t+2*j))/(2*L))
            Z += (H[1].T*weight) @ H[1]
            G += g
            discounted += r**(2*t)*g
            state[:,j+L,j,:] = 0
    A = state.reshape(-1,4)
    assert np.max(abs(G + A.T@A - np.eye(4))) < 1e-11
    return Z if spacetime else (Y,discounted,G)

def transfer(a,b,L,q,p):
    # Reorder directions to RL, LR, RR, LL. Eliminate RR and LL first.
    C = np.kron(coin(a),coin(b))[np.ix_([1,2,0,3],[1,2,0,3])]
    Q = np.asarray(q)[...,None,None]
    F = np.exp(1j*np.asarray(p)[...,None,None]*np.array([1,-1])[:,None])
    A = Q*F*C[2:,:]
    H = (Q*C[:2,2:]) @ np.linalg.inv(np.eye(2)-A[...,2:])
    M = Q*C[:2,:2] + H @ A[...,:2]
    x,y,w,h = (M[...,i,j] for i,j in ((0,0),(0,1),(1,0),(1,1)))
    d = 1+x*h-y*w
    delta = np.sqrt(d*d-4*x*h+0j)
    denom = np.where(abs(d+delta)>abs(d-delta),d+delta,d-delta)
    z = 2*x/denom
    assert np.max(abs(z)) <= np.max(abs(q))+1e-11
    t = y/(1-z*h)
    other = H[...,0,:]+(z*t)[...,None]*H[...,1,:]
    Y1 = np.stack((other[...,0],z,t,other[...,1]),axis=-1)
    return z[...,None]**(L-1)*Y1

def discounted_gram(a,b,L,r,n=256):
    k = 2*np.pi*np.arange(n)/n
    Y = transfer(a,b,L,r*np.exp(1j*k),k[:,None]).reshape(-1,4)
    return Y.conj().T@Y/n**2

def predicted(a,b,n=4096):
    def speeds(c):
        k = np.pi*(np.arange(n)+.5)/n
        return -c*np.cos(k)/np.sqrt(1-c*c*np.sin(k)**2)
    u,v = speeds(a),speeds(b)
    j = np.searchsorted(v,u)
    def sums(f):
        return np.r_[0,np.cumsum(f)][j]
    ans = np.zeros((4,4))
    for i in (-1,1):
        for h in (-1,1):
            w = 1+h*v/b
            val = np.dot(1+i*u/a, sums(w) - (1-u)/(1+u)*sums(w*(1+v)/(1-v)))/n**2
            proj = np.kron(np.eye(2)+i*coin(a),np.eye(2)+h*coin(b))/4
            ans += val*proj
    return ans


def limit(a,b,n=520,weighted=False):
    # Independent tensor quadrature, without using the triangular sum trick.
    def factors(c):
        k = np.pi*(np.arange(n)+.5)/n
        v = c*np.cos(k)/np.sqrt(1-(c*np.sin(k))**2)
        return v,(np.eye(2)+v[:,None,None]*coin(c)/c)/n
    u,A = factors(a)
    v,B = factors(b)
    u = u[:,None]
    K = 2*np.maximum(0,u-v)/((1+u)*(1-v))
    if weighted:
        Z = np.zeros_like(K,complex)
        np.divide(-1+.5j*(u+v),u-v,out=Z,where=u>v)
        K = K*np.exp(Z)
    return np.einsum('ab,aij,bkl->ikjl',K,A,B,optimize=True).reshape(4,4)

if __name__=="__main__":
    def err(x,y):
        return np.max(abs(x-y))
    np.set_printoptions(precision=7,suppress=True)
    print("Direct site propagation versus disk transfer. Entries bounded by reported tolerances.")
    for a,b,L in ((.5,.5,1),(.5,.5,6),(.6,.8,3),(.8,.6,5)):
        r = .915
        Y,G,H = propagate(a,b,L,104,r)
        y = transfer(a,b,L,r*np.exp(-.74j),.473)
        V = discounted_gram(a,b,L,r)
        B = predicted(a,b,80000)
        assert err(Y,y)<4e-6 and err(G,V)<8e-12
        assert err(B,limit(a,b,800))<2e-6
        print("a,b,L",a,b,L," |Y-y| < 4e-6   |G-V| < 8e-12")
        print("104 ticks",np.linalg.eigvalsh(H),"far lifetime",np.linalg.eigvalsh(B))
    def clean(x):
        return 0. if abs(x)<1e-12 else x
    print("Joint time and site test, complex matrix entries, max absolute errors")
    for a,b in ((.5,.5),(.6,.8)):
        B = limit(a,b,520,True)
        assert err(B,limit(a,b,800,True)) < 1e-11
        print("a,b",a,b,"predicted trace/4 %.8f%+.8fi"%(B.trace().real/4,clean(B.trace().imag/4)))
        for L in (2,4,8,16):
            Z = propagate(a,b,L,16*L,spacetime=True)
            print("L=%2d  error %.8f  trace/4 %.8f%+.8fi"%(L,err(Z,B),Z.trace().real/4,clean(Z.trace().imag/4)))
        assert err(Z,B)<.01
