"""R321 four-direction protocol from the time-domain curl with arbitrary common frame."""
import numpy as np
from math import pi,cos
assert __debug__

def D(x,i):return np.roll(x,-1,axis=i)-x
def adj(x,i):return np.roll(x,1,axis=i)-x

def K(a):
    c=D(a[1],0)-D(a[0],1)
    return np.stack((-adj(c,1),adj(c,0)))

def actual(L,q,H,T):
    x,y=np.indices((L,L))
    phase=q[0]*x+q[1]*y
    cell=np.cos(phase[None]+q[:,None,None]/2)*np.sqrt(2)/L
    inputs=H@np.array([[1.,0.,1.],[0.,1.,1.]])
    j=cell[:,:,:,None]*inputs[:,None,None,:]
    a=j.copy()
    y=np.zeros_like(j)
    for k in range(1,15):
        a=-K(a)*(T*T/((2*k-1)*2*k))
        y-=a
    return np.sum(j*y,axis=(0,1,2))

def projected(p,H,T):
    v=H@np.array([[1.,0.,1.],[0.,1.,1.]])
    w=np.linalg.norm(p)
    return (1-cos(T*w))*(p[0]*v[1]-p[1]*v[0])**2/w**2

def witness(results):
    def pair(i,j):
        a,b,c=results[i-1]
        p,q,r=results[j-1]
        return a*q+b*p-.5*(c-a-b)*(r-p-q)
    return pair(1,4)*pair(2,3)/(pair(1,3)*pair(2,4))

def test(L,H,g,show=False):
    data,additive,adjusted=[],[],[]
    for i,k in enumerate(([1,0],[0,1],[1,1],[1,2])):
        q=(2*pi/L)*np.array(k)
        p=2*np.sin(q/2)
        y=g[i]*actual(L,q,H,.5)
        v=g[i]*projected(p,H,.5)
        assert np.max(abs(y-v))<3e-13
        data.append(y)
        additive.append(g[i]*projected(q,H,.5))
        cn=np.sinc(q/(2*pi))
        adjusted.append(g[i]*actual(L,q,np.diag(cn)@H,.5))
        if show:print('  ',k,*('%.9f'%a for a in y))
    z=witness(data)
    assert abs(z-4*cos(pi/L)**2)<2e-9
    assert abs(witness(additive)-4)<2e-9
    assert abs(witness(adjusted)-4)<2e-9
    return z

if __name__=='__main__':
    T=np.array([[1.,.3],[-.2,1.1]])
    g=np.array([.8,1.2,1.1,.9])
    print('12 readings on a 6 by 6 torus. Time 0.5. Common shear and four gains.')
    test(6,T,g,True)
    print('L   forward curl    additive    frequency-adjusted')
    rng=np.random.default_rng(321)
    runs=0
    for L in (5,6,8,12,24,48):
        z=test(L,T,g)
        print('%2d  %.9f     4           4'%(L,z))
        for i in range(8):
            a=rng.uniform(0,2*pi)
            H=np.array([[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]])
            H=H@np.array([[rng.uniform(.5,2),rng.uniform(-1,1)],[0,rng.uniform(.5,2)]])
            test(L,H,rng.uniform(.2,2,4))
            runs+=1
    print(runs,'random common frame checks passed.')
    print('Conservative relative tolerance 3 percent on each pair score for L=6')
    print('intervals %.8f..%.8f   %.8f..%.8f'%(3*(97/103)**2,3*(103/97)**2,4*(97/103)**2,4*(103/97)**2))
