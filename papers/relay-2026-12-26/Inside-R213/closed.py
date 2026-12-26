"""Closed two-field finite differences. Fixed coordinate units, per transverse area."""
import numpy as np
from pulse import lab,transfer
s,I,T,M,nu,h=lab(2.,1.,1.,1.,1.,2.,.5)
a,b=transfer(nu,T,M,'sine')
times=np.array([0.,.25,.5,1.,2.,4.])
ref=abs(b)*2*abs(np.sin(h*times[1:]))
def experiment(N,amp,phase):
    dx=1/N
    dt=dx/2
    z=np.arange(-112*N,80*N)*dx
    def incoming(t):
        p=2*t+z
        x=np.sqrt(I*8/3)*np.sin(np.pi*np.clip(p,0,1))**2
        x[(p>=1)|(p<=0)]=0
        v=z-t-12
        f=np.minimum(np.clip((v+14)/3,0,1),np.clip(23-v,0,1))
        f=f**3*(10-15*f+6*f*f)
        y=amp*f*np.cos(s*(z-t)+phase)
        return x,y
    def energy(X,Y,x,y):
        def part(X,x,c):
            return dx/2*(np.sum(((X-x)/dt)**2)+(c/dx)**2*np.dot(np.roll(X,1)-X,np.roll(x,1)-x))
        return np.array([part(X,x,2),part(Y,y,1),dx*.25*np.sum((X*y)**2+(x*Y)**2)])
    def step(X,x,c2,Y):
        w=.5*dt*dt*(Y*Y)
        return (2*X+c2*(np.roll(X,1)-2*X+np.roll(X,-1)))/(1+w)-x
    x,y=incoming(-12.-dt)
    X,Y=incoming(-12.)
    before=energy(X,Y,x,y)
    samples=[]
    for j in range(-24*N,64*N):
        if len(samples)<len(times) and j==round(times[len(samples)]/dt):
            samples.append(Y[int(round((112+1.5+j*dt)*N))]/amp)
        xn=step(X,x,1.,Y)
        yn=step(Y,y,.25,X)
        x,X=X,xn
        y,Y=Y,yn
    after=energy(X,Y,x,y)
    diff=after-before
    assert abs(diff.sum())<1.e-8 and diff[1]>0 and diff[0]<0
    assert before[2]==0 and after[2]<amp**4
    return np.array(samples),diff
if __name__=='__main__':
    print('Analytic two-phase differential', ' '.join('%.7f'%x for x in ref))
    for N,amp in [(16,.04),(32,.04),(64,.04),(64,.02),(64,.01)]:
        A,D=experiment(N,amp,0.)
        B,F=experiment(N,amp,np.pi/2)
        obs=np.hypot(A[1:]-A[0],B[1:]-B[0])
        err=max(abs(obs-ref))
        print('N %2d seed %.3f peak %.7f  max error %.7f  total Y gain/seed^2 %.7f'%(
              N,amp,max(obs),err,(D[1]+F[1])/amp**2))
        assert max(obs)>3/64
    print('last differences', ' '.join('%.7f'%x for x in obs))
    assert err<.001
    print('Every run lost X energy and gained Y energy. Absolute total shift <1e-8.')
