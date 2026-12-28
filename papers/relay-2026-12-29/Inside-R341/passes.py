"""A one-qubit synthesis and a lower witness. See Experiment.md."""
from phase import root,load,solve,design
import numpy as np

def factor(p):
    # Causal outer factor from the log Fourier series. Check the result
    # as a polynomial after truncation, independent of convergence heuristics.
    n=len(p)-1
    a=np.zeros(32768,complex)
    a[:n+1]=p
    if n:a[-n:]=p[1:][::-1].conj()
    values=np.fft.ifft(a)*len(a)
    assert max(abs(values.imag))<1e-12 and min(values.real)>.01
    l=np.fft.fft(np.log(values.real))/len(a)
    l[0]*=.5
    l[len(a)//2:]=0
    b=(np.fft.fft(np.exp(np.fft.ifft(l)*len(l)))/len(l))[:n+1]
    res=np.array([np.vdot(b[:n+1-j],b[j:]) for j in range(n+1)])
    assert sum(abs(res-p))<1e-10
    return b

def compile_curve(c):
    p=np.r_[complex(c[0]),(c[1::2]-1j*c[2::2])/2]
    r=-p.copy()
    r[0]+=1
    v=np.column_stack([factor(p),factor(r)])
    ops=[]
    # v_j(z)=(I-Q_j + z Q_j) v_{j-1}(z). Strip the last gate.
    for n in reversed(range(1,len(v))):
        assert np.linalg.norm(v[-1])>1e-11
        a=v[-1]/np.linalg.norm(v[-1])
        Q=np.outer(a,a.conj())
        ops.append(Q)
        assert np.linalg.norm(Q@v[0])<1e-9
        v=v[:-1]@(np.eye(2)-Q).T + v[1:]@Q.T
    assert abs(np.linalg.norm(v)-1)<1e-8
    return v[0]/np.linalg.norm(v), ops[::-1]

def run(u,ops,x):
    z=np.exp(1j*x)
    b=np.broadcast_to(u,(len(x),2)).copy()
    for Q in ops:
        b+=(z-1)[:,None]*(b@Q.T)
    assert max(abs(np.sum(abs(b)**2,axis=1)-1))<1e-9
    return abs(b[:,0])**2

def test(name,N,save=False):
    x,y,e=load(name)
    # Three times each printed uncertainty separately. Other radii in phase.txt.
    d=N
    while True:
        lower,_,dual=solve(design(x,d-1),y,e,0*e)
        if lower>3:break
        d-=1
        assert d>0
    r,c,_=solve(design(x,d),y,e,0*e)
    top=solve(design(x,d)[:,[0,-2,-1]],y,e,0*e)[0]
    assert r<3 and lower>3
    # No reliance on a vanishing floating residual: bound coefficients
    # for any hypothetical probability curve by 1 for DC, 2 otherwise.
    residual=design(x,d-1).T@dual
    certificate=(dual@y-2*np.linalg.norm(residual,1))/(abs(dual)@e)
    assert certificate>3 and abs(lower-certificate)<1e-5
    u,ops=compile_curve(c)
    calc=run(u,ops,x)
    assert max(abs(calc-design(x,d)@c))<1e-8 and max(abs(calc-y)/e)<3
    grid=np.arange(2048)*np.pi/1024
    g=run(u,ops,grid)
    assert max(abs(g-design(grid,d)@c))<1e-8
    # Compare two isolated phase calls at pi, using the minus-output order probability.
    peaks=[(0.,0,0)]
    gates=[np.eye(2)-2*Q for Q in ops]
    for i,G in enumerate(gates):
        for j,H in enumerate(gates[:i]):
            a=(G@H-H@G)/2
            peaks.append((np.vdot(a,a).real/2,j+1,i+1))
    best,j,i=max(peaks)
    print(f"{name:14} {N:3} {d:4} {certificate:9.4f} {r:8.4f} {top:9.4f}  {best:9.6f}  {j:2},{i:2}")
    if save:
        np.savetxt(name+'-dual.csv',dual,delimiter=',',fmt='%.17g')
    return (x,y,e,calc,d,c,u,ops,dual)

if __name__=='__main__':
    print("Trace            L dmin  lower@d-1 upper@d   d alone  max order   gates")
    for path in sorted(root.glob('MQC*.csv')):
        test(path.stem,int(path.stem[5]))
    test('Bao60',60)
    print("Three-bar deterministic envelope. Fits at printed angles and 2048 reference phases.")
    print("Order tests are predictions for the fitted one-qubit schedules only. 0,0 means no pair.")
