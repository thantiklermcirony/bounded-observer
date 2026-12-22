"""Finite contacts. The independent variable inside a pulse is scaled log magnetic field.
Coherent amplitudes are evolved, without postselecting a clock or meter.
"""
from pathlib import Path
from functools import lru_cache
import json,math
import numpy as np
from scipy.interpolate import CubicHermiteSpline
from scipy.integrate import solve_ivp
K0=6520000
DY=.00075
WIDTH=1.e-8
YS=.12+np.arange(-2,2)*DY
def traces(name='tracks.txt'):
    data={}
    for row in Path(name).read_text().splitlines():
        spec,path=json.loads(row)
        data[tuple(spec)]=CubicHermiteSpline(*path,extrapolate=False)
    return data
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
I=np.eye(2)
free=np.kron(Z,I)
pointer=np.kron(I,X)
xx=np.kron(X,Y)
yy=np.kron(Y,Y)
def contact(track,at,k=K0,b=WIDTH,axis=0,step=.15):
    G=xx if axis==0 else yy
    # Two incoming basis states, columns with the scalar free phase removed.
    phase=k*float(track(at-b))
    z=np.zeros((4,2),complex)
    z[0,0]=np.exp(-1j*phase)
    z[2,1]=np.exp(1j*phase)
    def rhs(s,vec):
        H=k*b*float(track(at+b*s,1))*free+(np.pi/4)*math.cos(np.pi*s/2)**2*G
        return (-1j*H@vec.reshape(4,2)).ravel()
    sol=solve_ivp(rhs,(-1,1),z.ravel(),method='DOP853',rtol=1.e-11,atol=2.e-13,max_step=step)
    assert sol.success
    u=sol.y.T.reshape(-1,4,2)
    def op(o):return np.swapaxes(u.conj(),-1,-2)@(o@u)
    assert np.max(abs(op(np.eye(4))-I))<1.e-9
    for o in (free,xx,yy):
        m=op(o)
        assert np.max(abs(m[:,0,1]))<1e-10 and np.max(abs(m.trace(axis1=1,axis2=2)))<1e-10
    m=op(pointer)[-1]
    assert np.max(abs(np.diag(m)))<1.e-10 and abs(m[0,1])<=1.+2.e-11
    return m[0,1]
def bank(track,k=K0,b=WIDTH,h=DY,shift=0.,verify=False):
    events=.12+np.arange(-2,2)*h
    events[-1]+=shift
    assert k%2==0 and min(np.diff(events))>10*b
    a=np.array([contact(track,t,k,b) for t in events])
    if verify:
        for val,t in zip(a,events):
            assert abs(val-1j*contact(track,t,k,b,1,.05))<3.e-10
    return a
def main():
    print('cut j chi0 slope0 first_second_diff next_second_diff third_diff min_visibility max_visibility max_phase_shift')
    for spec,track in traces().items():
        n,j,mag,mass,tol=spec
        if spec[2:]!=(.001,.001,2.e-11):continue
        a=bank(track,verify=True)
        angle=2*K0*track(YS)
        print(n,j,*[f'{x:.10f}' for x in (track(.12),track(.12,1),*np.diff(angle,n=2),np.diff(angle,n=3)[0],
                                    min(abs(a)),max(abs(a)),max(abs(np.angle(a*np.exp(-1j*angle)))))])
if __name__=='__main__':main()
