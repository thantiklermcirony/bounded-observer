"""R601. Off-list challenge to the six labels. Preset extra bias +1/12."""
from finite import Waves,Plane,PROBES,c,np,solve_ivp,here
from odd import POINTS
from fractions import Fraction as Q
from signs import read

def extra():
    # A fresh full eight-stream orbit. Retain the two radiation pencils.
    w=Waves(Q(0))
    q,p=w.unpack(w.initial)[3:5]
    w.w[:-2]=1+q[:-2,0]*q[:-2,1]*p[:-2]/12
    w.sw=np.sqrt(w.w)
    w.beta=Q(1,12)
    def stop(t,y):return w.unpack(y)[-1]-c
    stop.terminal=True
    z=solve_ivp(w.bg,(0,.5),w.initial,method='DOP853',events=stop,rtol=3e-14,atol=1e-15,
                dense_output=True,max_step=.011)
    assert z.success and z.status==1
    w.orbit,w.end,w.S=z.sol,z.t[-1],z.y[-1,-1]
    assert abs(stop(w.end,w.orbit(w.end)))<1e-14
    print('Seventh gas +1/12. Active time %.12f, homogeneous action %.12f'%(w.end,w.S))
    return w

def ratios(pairs):
    raw=[s/p for p,s in pairs]
    return np.array(raw[1:])/raw[0]

def decision(w,name,probes):
    observed=[]
    L=probes[0][0]
    data=read(name,L)
    for _,i,j in probes:
        r=2*np.pi*np.hypot(i,j)/L
        values=[]
        for N,angle,dt in [(12,0,.025),(17,np.arctan2(j,i),.012)]:
            plane=Plane(w,N,r,angle)
            v=plane.solve(dt)
            P,S=v[N],v[N+2]*np.exp(2j*angle)
            assert max(plane.checks)<3e-11 and abs(S.imag)+abs(P.imag)<1e-14
            values.append([P.real,S.real])
        assert np.max(abs(np.subtract(*values)))<1e-13
        observed.append(values[1])
    x=ratios(observed)
    print(L,'signed comparison values',*(f'{v:+.10g}' for v in x))
    y={k:ratios([row[2:4] for row in data[k]]) for k in data}
    bit=[k for k in data if np.all(x*y[k]>0)]
    print('Signs alone report',*[str(k) for k in bit])
    assert bit==[0]
    # If every input amplitude is distorted by at most e, true magnitude of
    # each four-factor ratio is within a factor ((1+e)/(1-e))**2 of observed.
    f=(1.01/.99)**2
    # Protect both a distorted candidate reading and a distorted seventh reading.
    def collides(a,b):
        return np.all(a*b>0) and np.all(np.maximum(a/b,b/a)<=f*f)
    assert [k for k in data if collides(x,y[k])]==[]
    assert all([k for k in data if collides(y[j],y[k])]==[j] for j in data)
    mismatch=max(np.maximum(y[0]/x,x/y[0]))
    print('Largest magnitude disagreement factor vs 0 = %.5f. No overlap at 1 percent.'%mismatch)

if __name__=='__main__':
    w=extra()
    decision(w,'finite.txt',PROBES)
    decision(w,'odd.txt',POINTS)
