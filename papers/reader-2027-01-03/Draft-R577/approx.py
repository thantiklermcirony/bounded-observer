"""R577. Perturb exact contacts and compare the resulting spectral and signed bounds."""
import numpy as np
if not __debug__:
    raise RuntimeError("Enable assertions")
pi=np.pi
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
def norm(u):
    return np.linalg.norm(u,ord=2)
def dag(u):
    return u.conj().T
def rot(t,s):
    return np.cos(t)*I+1j*np.sin(t)*s
def parts(k):
    x,y,z=[rot(t,s) for t,s in zip(k,[X,Y,Z])]
    a,b=x@y@z,z@y@x
    A,B=(a+b)/2,(b-a)/2
    d=dag(-A-B@np.linalg.solve(I-A,B))
    R=-np.linalg.solve(I-dag(A),dag(B))
    J=np.vstack([R,I])/np.sqrt(1+norm(R)**2)
    v=np.block([[A,B@d],[-B,-A@d]])
    assert norm(v@J-J)<1e-10 and norm(dag(J)@J-I)<1e-10
    h=np.block([[I,I],[I,-I]])/np.sqrt(2)
    f=h@J
    G=[]
    for V,W in ((X,z@y@X@dag(z@y)),(x@Y@dag(x),z@Y@dag(z)),
                (x@y@Z@dag(x@y),Z)):
        G.append(dag(f[:2])@V@f[:2]+dag(f[2:])@W@f[2:])
    t=G[2]@G[0]@G[1]
    b=np.linalg.eigvalsh((t-dag(t))/(2j))[0]
    return d,b,R,J
def spectral(d):
    vals=[np.linalg.eigvals(rot(t,X)@d) for t in (0,2*pi/3,-2*pi/3)]
    return np.min(np.abs(np.array(vals)-1))
def bound(e):
    delta=.84*e
    s=2*delta/(1-delta)
    w=e+3*delta+delta/(1-delta)
    return .75+(.5+w)**2/4+(2+2*np.sqrt(2))*s+6*delta
for e in [.0001,.001,.005,.01]:
    assert bound(e)<13/16+15*e
    print("Chord %.4f. Direct rival bound %.8f. Rounded limit %.8f."%(e,bound(e),13/16+15*e))
rng=np.random.default_rng(11577)
for center in (0,pi/3,2*pi/3,4*pi/3,5*pi/3):
    count=0
    target=rot(-2*center,X)
    for scale in [.0001,.001,.005,.01]:
        for _ in range(32):
            k=np.array([center,pi/2,pi/2])+rng.uniform(-.2,.2,3)*scale
            d,b,R,J=parts(k)
            e=spectral(d)
            assert 0<e<=.01 and abs(norm(d-target)-e)<1e-10
            if center==0:
                p=(1-np.trace(d).real/2)/2
                assert p<=e*e/4+1e-12 and b<-(13/16+15*e)
            else:
                x,y,z=k
                q=np.hypot(np.sin(y)*np.cos(z),np.cos(y)*np.sin(z))
                assert q<=e/1.7
                dist=abs(y-pi/2)+abs(z-pi/2)
                assert dist<=.84*e
                d0,b0,R0,J0=parts([x,pi/2,pi/2])
                delta=.84*e
                s=2*delta/(1-delta)
                assert norm(R-R0)<=s and norm(J@dag(J)-J0@dag(J0))<=s
                assert abs(np.cos(2*x)+.5)<=e+3*delta+delta/(1-delta)
                assert abs(b-b0)<=(2+2*np.sqrt(2))*s+6*delta
                assert -b<=bound(e)
            count+=1
    print("x/pi %.6f. %d perturbed contacts verified."%(center/pi,count))
for theta in [2*pi/3,4*pi/3]:
    for _ in range(64):
        k=np.array([theta+pi,0.,0.])+rng.uniform(-.001,.001,3)
        d,b,_,_=parts(k)
        assert spectral(d)<.01 and b>0
print("128 near-axis contacts passed the sign exclusion.")
