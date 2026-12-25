"""Can two or three phase settings separate readable information from unknown phase?
Run from the extracted package with python -B Probe/rays.py. Synthetic inputs only."""
from check import cycle, unitary, rand, np, pi, sqrt

def readings(n, stem, u, x, z, phases):
    h=[]
    drives=[]
    for angle in phases:
        f,g,R,gamma=cycle(n,stem,u,x,angle,z)
        r=2*gamma/(R+2*gamma)
        T=(R+2*gamma)*gamma/R*(f-g+1/gamma)
        h.append((1-1/T)/r)
        drives.append(1/f)
    return np.array(h),r,np.array(drives)

three=[0,2*pi/3,4*pi/3]
two=[0,-pi/2]
def test(n,stem,u,x,z):
    mu=np.vdot(x,u@x)
    V=1-abs(mu)**2
    H,r,drives=readings(n,stem,u,x,z,two+three[1:])
    c=r/(1-r)
    tol=3e-8
    assert np.min(H)>-1-tol and np.max(H)<1+tol
    a=H[0]+1j*H[1]
    assert abs(a-mu)<=c*V+tol
    if r<1/3:
        G=1-abs(a)**2
        assert (1-2*c)*V-tol<=G<=(1+2*c)*V+tol
    B=2/3*(H[0]+H[2]+H[3])
    assert r/(1+r)*V-tol<=B<=c*V+tol
    if n==4 and stem==0 and z==2.5:
        assert max(abs((257-170*drives)/32-H))<1.e-12
    return r

if __name__=='__main__':
    counts=np.zeros(2,dtype=int)
    for k in range(400):
        m=2+k%5
        n=4+k%3
        stem=(k//3)%2
        z=(2.5,2.27,2.35,2.42)[k%4]
        if not stem and k%5==1:z=2.04
        u=unitary(m)
        x=unitary(m)[:,0]
        p=np.exp(2j*pi*rand.random())
        r=test(n,stem,p*u,x,z)
        test(n,stem,p*np.eye(m),x,z)
        counts[int(r>=1/3)]+=1
    print('400 random markers and 400 pure phases. Two-setting bound checked on',2*counts[0],'at r < 1/3.')
    print('All 800 three-setting tests passed. The remaining',2*counts[1],'are outside the two-setting guarantee.')
    x=np.ones(2)/sqrt(2)
    z=sqrt(2+sqrt(2+2*sqrt(2)))
    plain=np.exp(1j*pi/4)*np.eye(2)
    tagged=np.diag(np.exp(1j*(pi/4+np.array([-pi/3,pi/3]))))
    for z0 in (2.5,z):
        print('Square probe energy %.9f'%z0)
        data=[]
        for name,u in [('phase',plain),('tag',tagged)]:
            a,r,d=readings(4,0,u,x,z0,two+three[1:])
            V=1-abs(np.vdot(x,u@x))**2
            B=2/3*sum(a[[0,2,3]])
            print('%5s  variance %.3f  r %.8f  drives %.8f  %.8f  three-setting score %.6f'%
                  (name,abs(V),r,d[0],d[1],abs(B)))
            data.append((d[:2],B))
        diff=max(abs(data[0][0]-data[1][0]))
        assert data[1][1]>0.05
        if z0==z:
            assert abs(r-1/sqrt(2))<1.e-12 and diff<1.e-12
        else:
            assert diff>.01
    # A single setting cannot distinguish a bit flip from a chosen scalar phase.
    x=np.array([1.,0.])
    flip=np.array([[0.,1.],[1.,0.]])
    a,r,d=readings(4,0,flip,x,2.5,two)
    q=np.exp(1j*np.arccos(a[0]))*np.eye(2)
    _,_,e=readings(4,0,q,x,2.5,two)
    assert abs(d[0]-e[0])<1.e-12 and abs(d[1]-e[1])>.1
    print('Flip vs matched phase. First drives %.8f and %.8f. Second drives %.8f and %.8f.'%(d[0],e[0],d[1],e[1]))
