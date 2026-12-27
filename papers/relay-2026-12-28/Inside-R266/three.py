"""Transport a single finite-range clock between three coins."""
import numpy as np

coins=np.array([.6,.8,.9])
gamma=coins/np.sqrt(1-coins**2)
eta=-.15
H=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
I=np.eye(2)
def turn(k,n,h):
    a=np.exp(1j*n*k)
    return np.cos(h)*I+1j*np.sin(h)*np.array([[0,a],[a.conjugate(),0]])

def transported(k,h,eta):
    C=eta*gamma[0]*gamma[1]
    V=turn(k,1,h*(1-C/2))
    for n in [3,-1]:
        V=turn(k,n,-h*C/4)@V
    for n in [1,-1]:
        V=H@turn(k,n,h*eta*(gamma[0]+gamma[1])/2)@H@V
    assert np.linalg.norm(V.conj().T@V-I)<1e-12
    return V

def rates(k,c,eta):
    s=np.sqrt(1-c*c)
    U=np.diag(np.exp(1j*np.array([k,-k])))@np.array([[c,s],[s,-c]])
    vals=[]
    for h in (1.e-5,-1.e-5):
        d=np.linalg.eigvals(transported(k,h,eta)@U)
        vals.append(d[np.argsort(d.real)])
    return abs(np.angle(vals[0]/vals[1])/2e-5)

def check(v,eta):
    p=v/np.sqrt(1-v*v)
    result=[]
    for c,g in zip(coins,gamma):
        x=p/g
        k=np.arccos(x)
        y=1+eta*p*p-eta*(g-gamma[0])*(g-gamma[1])*x*x
        y=abs(y)/np.sqrt(1+p*p)
        for a in (k,-k,np.pi-k,np.pi+k):
            assert np.max(abs(rates(a,c,eta)-y))<1e-8
        result.append(y)
    assert abs(result[1]-result[0])<1e-12
    return np.array(result)

if __name__=='__main__':
    print("Clock generator degree 3. Coins .6 .8 .9. Unit rest calibration.")
    print("Speed   stay rate   counterexample on three coins")
    for v in (0.,.1,.2,.3,.4,.5):
        d=check(v,0.)
        assert np.max(abs(d-np.sqrt(1-v*v)))<1e-12
        y=check(v,eta)
        if v>0:
            assert y[1]<y[2]<d[0]<1
        print("%.2f    %.9f   %.9f %.9f %.9f"%(v,d[0],*y))
    print("288 band responses checked from finite step eigenvalues.")
    print("Five nonzero shells suffice in the exact degree-three model.")
    for n in range(2,51):
        a,b,c=gamma
        assert (b-a)*(c**n-a**n)>(c-a)*(b**n-a**n)
    print("Positive secant gap for powers 2 to 50.")
