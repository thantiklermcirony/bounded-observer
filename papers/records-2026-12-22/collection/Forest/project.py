"""Forward correlation with fixed flux law and alternative projections."""
from transfer import A,C,R,W,RD,AS,NS,hh,Z,root
import numpy as np
from scipy.special import j0
from scipy.integrate import quad
from scipy.interpolate import CubicSpline,RectBivariateSpline

def ap(z=Z):
    def fid(y):return np.sqrt(.315*y**3+7.963e-5*y**4+1-.315-7.963e-5)
    def model(y):return np.sqrt((A+C*y**3+R*y**4)/(A+C+R))
    chi=quad(lambda y:1/model(y),1,1+z)[0]
    theta=np.sqrt(W/(A+C+R))*chi
    return fid(1+z)/model(1+z),chi*np.sinc(theta/np.pi)/quad(lambda y:1/fid(y),1,1+z)[0]
def rise(x,lo,hi):
    v=np.clip((x-lo)/(hi-lo),0.,1.)
    return v**3*(10+v*(-15+6*v))

def envelope(b,key):
    if key=='band':return rise(b,14,18)*(1-rise(b,32,38))
    if key=='full':return np.ones_like(b)
    if key=='below':return 1-rise(b,14,18)
    if key=='above':return rise(b,32,38)
    if key=='outside':return 1-envelope(b,'band')
    return 1-rise(b,32,float(key))

def simpson(n):
    assert n%2==0
    x=np.linspace(0,100,n+1)
    wt=np.repeat(x[1]/3,n+1)
    wt[1::2]*=4
    wt[2:-1:2]*=2
    return x,wt

class Projection:
    def __init__(self,data,n=512,dr=1,geometry=True,thin=False):
        self.data=data
        self.ar,self.at=ap() if geometry else (1.,1.)
        a,w=simpson(n)
        b=np.hypot(a[:,None],a[None,:])
        self.b=b
        self.k=k=b/(hh*RD)
        den=np.where(b>0,b,1)
        self.mu2=(a[:,None]/den)**2
        self.kp=kp=a[:,None]/(hh*RD)
        kt=a[None,:]/(hh*RD)
        rp=self.rp=np.arange(0,300.01,dr)
        rt=self.rt=np.arange(0,200.01,dr)
        self.Par=np.cos(self.ar*rp[:,None]*kp.T)
        self.Tr=j0(self.at*kt.T*rt[None,:])
        area=w[:,None]*w[None,:]*a[None,:]/den**3
        self.power=area*AS*(den/(.05*RD))**(NS-1)*(1-rise(b,70,100))
        self.cell=np.sinc(2*kp*self.ar/np.pi)*np.sinc(2*kt*self.at/np.pi)
        self.scale=((1+data.z)/(1+Z))**3.8
        raw=np.loadtxt(root/'transfer.txt')
        if thin:raw=raw[1::2]
        q=raw[:,0]
        self.raw=raw
        self.x=np.minimum(100,b)
        self.density=self.field(1)
    def field(self,col):
        t=self.raw[:,col::4]
        return CubicSpline(np.r_[0.,self.raw[:,0]],np.vstack([np.zeros(3),t]))(self.x)
    def transform(self,source):
        grid=self.Par@source@self.Tr
        return RectBivariateSpline(self.rp,self.rt,grid).ev(self.data.p,self.data.t)*self.scale
    def sources(self,sigma=2.,hcd=1.,length=6.51,beta=1.743,baryon=False,
                vel=False,tilt=0.,window=True,metal=0.,edge=(70,100)):
        ff=.1078*(self.field(3) if baryon else self.density)
        m2=self.mu2[:,:,None]
        v=self.field(2)/.96625 if vel else self.density
        ff+=.1078*beta*m2*v
        ff+=.0563*hcd*np.exp(-length*self.kp[:,:,None])*(1+.625*m2)*self.density
        if metal:
            ff=ff.astype(complex)
            for wave,bias in [(1190.42,.00450),(1193.29,.00305),(1260.42,.00402),(1206.50,.00979)]:
                dr=2997.92458*(1+Z)*np.log(1215.67/wave)/np.sqrt((A+C*(1+Z)**3+R*(1+Z)**4)/(A+C+R))
                ff+=metal*bias*np.exp(1j*self.kp[:,:,None]*dr)*(1+.5*m2)*self.density
        base=self.power*np.exp(-.5*(sigma*self.k)**2)
        if tilt:base*=np.maximum(self.b/24.,.001)**tilt
        if window:base*=self.cell
        if edge!=(70,100):base*=1-rise(self.b,*edge)
        return base[:,:,None]*np.abs(ff)**2
    def apply(self,keys=('full',),**kw):
        src=self.sources(**kw)
        a=self.transform(src[:,:,0])
        columns=[a]
        for key in keys:
            w=envelope(self.b,key)
            for j in [1,2]:
                columns.append(a+self.transform(w*(src[:,:,j]-src[:,:,0])))
        out=self.data.D@np.column_stack(columns)
        return {key:out[:,[0,1+2*j,2+2*j]] for j,key in enumerate(keys)}
