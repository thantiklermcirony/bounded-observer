"""Two waiting times. Independent projected eigensystem and evolution checks.
Run with NumPy and a modest number of BLAS threads.
"""
import sys, json, math
from pathlib import Path
import numpy as np
from clockwalk import I,ax,ay,az,beta,start,m,ky,kz,rot
v=1/3
w=math.sqrt(1-v*v)

def W(H,k):
    return (1-v*v*(1-np.cos(k)))*I-1j*v*(np.sin(k)*H+w*(1-np.cos(k))*beta)

def make(n,offset):
    x=np.arange(n)*(2*np.pi/n)
    p=.5+.35*np.cos(x)
    cumulative=np.r_[0,np.cumsum(p)]
    bits=np.diff(np.floor(cumulative+offset+1.e-11)).astype(int)
    assert np.max(abs(np.cumsum(bits-p)))<1.0000001
    return x,1+bits,1+.5*bits

def smooth(n):
    h=2*np.pi/n
    x=h*np.arange(n)
    T=1.5+.35*np.cos(x)
    B=.5*(1+T)
    P=np.fft.ifft(np.fft.fftfreq(n,d=1/n)[:,None]*np.fft.fft(np.eye(n),axis=0),axis=0)
    H=np.kron(P,ax)+np.kron(np.eye(n),ky*ay+kz*az)+np.kron(np.diag(m*B),beta)
    root=np.sqrt(T).repeat(4)
    E,V=np.linalg.eigh(H/root[:,None]/root[None,:])
    c=V.conj().T@(start(x).ravel()*root)
    return (V@(c*np.exp(-1j*np.pi*E))/root).reshape(n,4),nearest(E)

def nearest(E):
    E=np.sort(E)
    return np.r_[E[E<0][-4:],E[E>0][:4]]

def spatial(n):
    h=2*np.pi/n
    post=W(az,h*kz)@W(ay,h*ky)
    # Spatial leg P0 + e^{-ik_x}Pplus + e^{ik_x}Pminus.
    center=I*(1-v*v)-1j*v*w*beta
    e=v*v*I+1j*v*w*beta
    return tuple(post@p for p in (center,(e+v*ax)/2,(e-v*ax)/2))

def micro(n,offset,reference):
    h=2*np.pi/n
    dt=v*h
    x,N,B=make(n,offset)
    indices=np.flatnonzero(N==2)
    a=start(x)
    q=a[indices].copy()
    base=np.linalg.norm(a)**2+np.linalg.norm(q)**2
    # a is the release slot. q is the extra slot of each long site.
    c=np.cos(m*dt*B)[:,None]
    s=-1j*np.sin(m*dt*B)[:,None]
    X,Y,Z=spatial(n)
    for _ in range(3*n//2):
        u=c*a+s*(a@beta.T)
        new=u@X.T+np.roll(u,1,axis=0)@Y.T+np.roll(u,-1,axis=0)@Z.T
        old=q
        q=new[indices].copy()
        new[indices]=old
        a=new
    assert abs((np.linalg.norm(a)**2+np.linalg.norm(q)**2)/base-1)<2.e-11
    target=reference[::len(reference)//n]
    return float(np.sqrt((np.linalg.norm(a-target)**2+
                 np.linalg.norm(q-target[indices])**2)/base))

def bands(n,offset):
    # Independent construction by Fourier synthesis, then a slot permutation.
    h=2*np.pi/n
    dt=v*h
    _,N,B=make(n,offset)
    rows=np.flatnonzero(N==2)
    si=np.zeros((4*n,4*n),complex)
    kicks=np.zeros_like(si)
    for j in range(n):
        sl=slice(4*j,4*j+4)
        k=2*np.pi*j/n
        si[sl,sl]=W(az,h*kz)@W(ay,h*ky)@W(ax,k)
        kicks[sl,sl]=rot(beta,dt*m*B[j])
    F=np.kron(np.fft.fft(np.eye(n),norm='ortho'),I)
    U=F.conj().T@si@F@kicks
    full=np.eye(4*int(sum(N)),dtype=complex)
    full[:4*n,:4*n]=U
    S=np.arange(len(full))
    i=(4*rows[:,None]+np.arange(4)).ravel()
    S[i]=np.arange(4*n,len(full))
    S[4*n:]=i
    full=full[S]
    assert np.linalg.norm(full.conj().T@full-np.eye(len(full)))<1.e-10
    E=-np.angle(np.linalg.eigvals(full))/dt
    return nearest(E)

def material_residual():
    # Alternating mass, constant unit waiting time. Direct counterexample to
    # dropping W from the rough mass perturbation in the trial equation.
    b=.25
    mu=1.1
    M=1.
    rows=[]
    gamma=np.exp(-2j*math.asin(v))
    for n in (32,128,512,2048):
        d=v*2*np.pi/n
        A=np.array([[1+gamma,1-gamma],[1-gamma,1+gamma]])/2
        U=A@np.diag(np.exp(-1j*mu*d*np.array([M+b,M-b])))
        expected=np.exp(-1j*mu*M*d)
        def err(g):
            f=np.ones(2)+1j*d*mu*b*g*np.array([1,-1])/(gamma-1)
            return np.linalg.norm(U@f-expected*f)/(np.sqrt(2)*d)
        rows.append([n,round(float(err(1)),10),round(float(err(gamma)),10)])
    assert abs(rows[-1][1]-2*mu*b*v)<.0005
    assert rows[-1][2]<.0004
    return rows

def check():
    ref,energy=smooth(256)
    coarser,second=smooth(128)
    assert np.max(abs(coarser-ref[::2]))<1.e-10
    assert np.max(abs(energy-second))<1.e-10
    rows=[]
    for n in (16,32,64,128,256):
        e=[round(micro(n,a,ref),10) for a in (.1,.6)]
        sp=round(float(max(abs(bands(n,.1)-energy))),10) if n<=128 else None
        rows.append([n,*e,sp])
    assert all(r[i]>s[i] for r,s in zip(rows,rows[1:]) for i in (1,2))
    assert rows[-1][1]<.07 and rows[-1][2]<.07
    assert rows[-2][-1]<.1
    return dict(columns=['n','L2_error_offset_0.1','L2_error_offset_0.6',
                'max_error_8_nearest_zero_offset_0.1'],errors=rows,
                target_energies=[round(float(x),9) for x in energy],
                rough_mass_columns=['n','incomplete_residual_over_dt','corrected_over_dt'],
                rough_mass=material_residual())

if __name__=='__main__':
    if not __debug__:raise SystemExit("Enable assertions.")
    p=Path(__file__).with_suffix('.json')
    d=check()
    print(d)
    if '--record' in sys.argv:p.write_bytes((json.dumps(d,indent=2)+'\n').encode())
    else:
        saved=json.loads(p.read_text(encoding='utf8'))
        for key in ('errors','target_energies','rough_mass'):
            assert np.allclose(np.array(d.pop(key),float),np.array(saved.pop(key),float),
                               equal_nan=True,rtol=0.,atol=2.e-8)
        assert d==saved
