"""R344. Calibration and synthesis with a neutral probe.
Run python -B contact.py PATH_TO_R341 with NumPy. No sampled data.
"""
import numpy as np
from math import pi,cos,sin,acos,ceil,sqrt,gcd
if not __debug__:raise RuntimeError("Enable assertions.")
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1.,-1.]).astype(complex)
P=(X,Y,Z)
rng=np.random.default_rng(34407)
def near(a,b,tol=3e-8):
    assert np.max(abs(a-b))<tol,np.max(abs(a-b))
def rot(angle,axis=Z):return cos(angle)*I+1j*sin(angle)*axis
def random_basis():
    q,_=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))
    return q
def read(U):
    return np.array([np.trace((I+p)@U@(I+q)@U.conj().T).real/4
                     for p in P for q in P])

def recover(first,second,third,mixed):
    # The interpreter of these probabilities sees neither the bit nor its prior.
    variance=second-first**2
    k=np.argmax(variance)
    assert variance[k]>1.e-10
    s=(third[k]-first[k]*second[k])/variance[k]
    t=s*first[k]-second[k]
    a=(s-sqrt(s*s-4*t))/2
    b=s-a
    w=(b-first[k])/(b-a)
    left=(b*first-mixed[k])/((b-a)*w)
    right=(mixed[k]-a*first)/((b-a)*(1-w))
    return left,right,w

def channel(U0,U1,w):
    a,b=read(U0),read(U1)
    v=w*a+(1-w)*b
    v2=w*a**2+(1-w)*b**2
    v3=w*a**3+(1-w)*b**3
    cross=w*np.outer(a,a)+(1-w)*np.outer(b,b)
    f,g,r=recover(v,v2,v3,cross)
    if max(abs(f-a))>max(abs(f-b)):
        a,b,w=b,a,1-w
    near(f,a)
    near(g,b)
    near(r,w)

def along(U,axis):
    # Change the basis so a traceless Hermitian unit vector becomes Z.
    _,v=np.linalg.eigh(axis)
    v=v[:,::-1]
    return v.conj().T@U@v

def target(alpha,beta):
    # Combine contacts of equal projective angle into a controlled
    # rotation with angle beta in (0, pi/2].
    assert 0<alpha<=pi/2 and 0<beta<=pi/2
    if abs(alpha-beta)<1e-12:return 1,rot(alpha)
    k=max(2,ceil(beta/alpha))
    rest=beta-(k-2)*alpha
    assert 0<rest<=2*alpha+1e-12
    d=(cos(alpha)**2-cos(rest))/sin(alpha)**2
    assert abs(d)<=1+1e-10
    d=min(1.,max(-1.,d))
    n=d*Z+sqrt(1-d*d)*X
    pair=rot(alpha,n)@rot(alpha)
    axis=(pair-pair.conj().T)/(2j*sin(rest))
    result=along(pair,axis)
    near(result,rot(rest))
    return k,np.linalg.matrix_power(rot(alpha),k-2)@result

def test():
    n=0
    for alpha in (pi/121,pi/60,pi/7,pi/2,.0341,.251,.652,1.17):
        for w in (.131,.5,.873):
            left=random_basis()
            v=random_basis()
            right=left@v@rot(alpha)@v.conj().T*np.exp(1j*rng.uniform(-pi,pi))
            channel(left,right,w)
            n+=1
        for beta in (pi/121,.311,alpha,pi/2):
            k,built=target(alpha,beta)
            near(built,rot(beta))
            assert k*alpha+1e-10>=beta
            assert k<=2 or (k-1)*alpha<beta+1e-10
    print(n,"unknown pairs of conditional pointer channels recovered up to permutation.")
    print("32 projective targets reproduced by steering the same contact.")
    count=0
    axis=-.75*Z+sqrt(7)/4*X
    for period in range(2,121):
        for step in range(1,period):
            if gcd(step,period)!=1:continue
            theta=pi*step/period
            z=np.exp(2j*theta)
            echo=rot(theta,axis)@rot(theta)
            x=np.trace(echo).real/2
            beta=acos(x)
            u=np.exp(1j*beta)
            near(8*(2-u-u.conjugate()),2-z-z.conjugate())
            assert min(abs(u**(2*j)-1) for j in range(1,121))>1.e-8
            count+=1
    print(count,"distinct short-period angles. The second setting escaped all tested periods.")
    # Nontrivial failure under a short cycle. Double contact fixes the alignment.
    from flag import matrix_model,observe,signal,reference,infer,wanted
    models=[matrix_model(side,True) for side in (True,False)]
    for model in models:
        theta=pi/60
        echo=rot(theta,axis)@rot(theta)
        beta=acos(np.trace(echo).real/2)
        samples=observe(model,signal,reference,beta*np.arange(121))
        near(infer(samples),wanted(model,signal,reference),3e-6)
    print("Both ambiguous 60-cycle devices recovered with the doubled contact.")

if __name__=="__main__":test()
