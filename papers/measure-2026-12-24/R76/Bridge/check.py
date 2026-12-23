"""Check the UHL bridge with exact odds and independently evolved probes."""
from fractions import Fraction as F
from math import atanh,log
import numpy as np
from scipy.linalg import expm
def eadd(z,w):return (z+w)/(1+z*w)
L=F(-3,5)
for j in range(2001):
    t=F(j,500)
    p=t*t/(1+t*t)
    z=1-2*p
    c=(1-4*t*t)/(1+4*t*t)
    assert c==eadd(z,L)
    if j:
        assert abs(atanh(float(c))-atanh(float(z))+log(2))<1e-10
    a=F(j+2,2100)
    b=F(4001-j,4100)
    r=(a+b)/2
    x=(a-b*c)/2
    v=(a+b*c)/2
    assert (r-v)*(1+z)==4*(r-x)*(1-z)
    assert x+v==a and (v-x)/(2*r-v-x)==c
print("2001 exact strengths including zero. Interior rapidity shift verified.")
Y=np.array([[0.,-1j],[1j,0.]])
X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.])
I=np.eye(2)
M1=np.kron(Y,I)
M2=M1+np.kron(I,Y)
def launch(K,t):
    H=np.array([[0.,.7,0.],[.7,.2,1.],[0.,1.,-.35]])
    A=np.kron(H,np.eye(4)).astype(complex)
    A[-4:,-8:-4]=K
    A[-8:-4,-4:]=K.conj().T
    return expm(-1j*t*A)[-4:,0]
def obs(psi,M):return np.vdot(psi,M@psi).real
def check(g,t,mode):
    def hop(M):
        if mode==0:return np.linalg.inv(np.eye(4)+1j*g*M)
        if mode==1:return np.eye(4)-1j*g*M
        if mode==2:return expm(-1j*g*M)
        if mode==3:return np.linalg.matrix_power(np.linalg.inv(np.eye(4)+1j*g*M/2),2)
    v=launch(hop(M1),t+.37)
    z=obs(v,np.kron(Z,I))/obs(v,np.eye(4))
    u=launch(hop(M2),t)
    r=obs(u,np.eye(4))
    x=obs(u,np.kron(X,X))
    y=obs(u,np.kron(Z,Z))
    assert abs(x+y-obs(launch(np.eye(4),t),np.eye(4)))<2e-12
    assert 2*r-x-y>1e-9
    return (y-x)/(2*r-x-y)-eadd(z,L)
for mode in range(4):
    defects=[abs(check(j/20,t,mode)) for j in range(1,21) for t in (.7,1.2,2.1,3.5)]
    if mode<2:assert max(defects)<1e-10
    else:assert max(defects)>.08
    print(["Feedback","Bare","Exponential","Two pieces"][mode], "80 trials, maximum absolute UHL residual %.8f"%max(defects))

# Reference curves for the offline demo. Scaled time g T=9*pi+offset.
from scipy.linalg import eigh_tridiagonal
from pathlib import Path
import json,sys
def demo():
    N=324
    times=9*np.pi+np.arange(-16,17)/20
    arr=[]
    for power in (-.5,.5):
        group=[]
        for j in range(41):
            w=np.sqrt(np.arange(1,N+1)*np.arange(N,0,-1))/18
            w[-1]*=(1+4*j/(100-j))**power
            t,v=eigh_tridiagonal(np.zeros(N+1),w)
            p=abs((v[0]*v[-1])@np.exp(-1j*t[:,None]*times))**2
            if not j:
                assert np.max(abs(p-np.sin(times/18)**(2*N)))<1e-11
            if j==20 and power<0:
                assert abs(p[16]-.82688960928474)<1e-11
            group.append(p.round(10).tolist())
        arr.append(group)
    return arr
path=Path(__file__).resolve().parents[1]/"Demo"/"curves.js"
head="const curves="
tail=";\nif(typeof module!=='undefined')module.exports=curves;"
arr=demo()
if '--generate' in sys.argv:
    path.parent.mkdir(exist_ok=True)
    with path.open('x',encoding='utf8') as file:
        file.write(head+json.dumps(arr,separators=(',',':'))+tail+'\n')
else:
    ref=path.read_text(encoding='utf8').strip()
    assert ref.startswith(head) and ref.endswith(tail)
    assert np.max(abs(np.array(json.loads(ref[len(head):-len(tail)]))-arr))<2e-9
print("Offline clock curves, 2706 probabilities, ideal 325-rank calculation.")
