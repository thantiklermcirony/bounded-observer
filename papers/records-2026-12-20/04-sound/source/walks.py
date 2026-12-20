"""Microscopic, unitary, one-step translation invariant walks.
Positive displacement d has Fourier multiplier exp(-i k d).
Constructs only the frozen principal response. No gravitating current
is assumed to be a quantum walk.
"""
import numpy as np
import csv
import math
from scan import acoustic


def projector(a):
    return np.outer(a,a.conj())


def model(k,a,b,D):
    eye=np.eye(len(a))
    return D@(eye+np.expm1(-1j*k)*projector(a))@(eye+np.expm1(1j*k)*projector(b))


def circuit(z,a,b,D):
    # Conjugating the middle on-site gate by the shift of channel zero
    # is one layer of gates on disjoint sets of channel labels.
    def change(v):
        e=np.eye(len(v))[0]
        w=e-v
        return np.eye(len(v))-2*projector(w)/np.vdot(w,w)
    A,B=change(a),change(b)
    y=B.T@z
    y[0]=np.roll(y[0],-1)
    y=(A.T@B)@y
    y[0]=np.roll(y[0],1)
    return (D@A)@y


def cases():
    s=math.sqrt(2/7)
    theta=math.asin(s)/2
    x,y=math.cos(theta),math.sin(theta)
    yield 'pair',np.array([x,y]),np.array([x,-y]),np.eye(2),np.array([s,-s])
    trace,_,_,left,right=acoustic(.2,-.08,.9,8.)
    l,r=-left,right
    yield 'hidden',np.sqrt([r,0.,1-r]),np.sqrt([0.,l,1-l]),np.diag([1.,1.,-1.]),np.array([r,-l,-trace])


def check(name,a,b,D,expected):
    n=len(a)
    assert np.allclose(np.vdot(a,a),1) and np.allclose(np.vdot(b,b),1)
    grid=np.linspace(-np.pi,np.pi,1024,endpoint=False)
    mats=np.array([model(k,a,b,D) for k in grid])
    det=np.linalg.det(mats)
    det_err=max(abs(det-det[0]))
    assert det_err<1e-12
    assert np.max(abs(mats.conj().transpose(0,2,1)@mats-np.eye(n)))<1e-12
    kernel=np.fft.ifft(mats,axis=0)
    assert np.max(abs(kernel[2:-1]))<1e-12
    rng=np.random.default_rng(128)
    z=rng.normal(size=(n,1024))+1j*rng.normal(size=(n,1024))
    freqs=np.fft.fft(z).T
    output=np.einsum("kij,kj->ki",np.fft.ifftshift(mats,axes=0),freqs)
    err=np.max(abs(np.fft.ifft(output.T)-circuit(z,a,b,D)))
    assert err<1e-12
    print(name,"max determinant change",det_err,"max circuit error",err)
    rows=[]
    for k in [1.e-1,1.e-2,1.e-3,1.e-4,1.e-5]:
        eig=np.linalg.eigvals(model(k,a,b,D))
        speeds=sorted(-np.angle(eig[eig.real>0])/k,reverse=True)
        if n==3: speeds.append(float(-np.angle(-eig[eig.real<0][0])/k))
        err=max(abs(speeds-expected))
        assert abs(sum(speeds))<1e-8
        print(f" k={k:.0e}",*(f"{s:.10f}" for s in speeds),f"error {err:.3g}")
        for j,s in enumerate(speeds):
            rows.append(dict(case=name,k=k,band=j,measured=s,expected=expected[j]))
    assert err<1.e-8
    return rows


def low_pulse(name,a,b,D):
    # Independent real-space check of the three slopes. Launch near k=0.
    length=2048
    x=np.arange(length)-length//2
    times=400
    for j in range(len(a)):
        vec=np.eye(len(a))[j] if name=='hidden' else np.array([1.,(-1.)**j])/np.sqrt(2)
        z=vec[:,None]*np.exp(-.5*(x/50)**2)
        z/=np.linalg.norm(z)
        for _ in range(times): z=circuit(z,a,b,D)
        assert abs(np.linalg.norm(z)-1)<2e-12
        speed=np.sum(x*abs(z)**2)/times
        print(name,'packet',j,f"{speed:.9f}")
        yield speed


if __name__=='__main__':
    if not __debug__: raise RuntimeError("Enable assertions")
    rows=[]
    for name,a,b,D,expected in cases():
        rows+=check(name,a,b,D,expected)
        v=list(low_pulse(name,a,b,D))
        assert max(abs(v-expected))<5.e-4
    with open('bands.csv','w',newline='') as f:
        wr=csv.DictWriter(f,list(rows[0]))
        wr.writeheader()
        wr.writerows(rows)
    print("PASS  A third channel at eigenvalue -1 supplies the missing drift.")
