"""Deterministic minimax fits to eight public phase traces. See Experiment.md."""
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
root=Path(__file__).parent

def load(name):
    x,y,e=np.loadtxt(root/(name+'.csv'),delimiter=',',skiprows=1).T
    assert min(e)>0 and len(x)==len(y)==len(e)
    return x,y,e

def design(x,d):
    return np.array([np.ones(len(x))]+[f(j*x) for j in range(1,d+1) for f in (np.cos,np.sin)]).T

def solve(A,y,w,slack):
    # minimize r >=0 with |Ac-y| <= slack + r*w.
    n=len(y)
    mat=np.vstack([np.c_[A,-w],np.c_[-A,-w]])
    rhs=np.r_[y+slack,-y+slack]
    sol=linprog(np.r_[np.zeros(A.shape[1]),1],A_ub=mat,b_ub=rhs,
        bounds=[(None,None)]*A.shape[1]+[(0,None)],method='highs',
        options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
    assert sol.success
    c,r=sol.x[:-1],sol.x[-1]
    assert np.max(abs(A@c-y)-slack-r*w)<2e-8
    # A signed combination of observations annihilating every fitted harmonic.
    g=sol.ineqlin.marginals
    v=g[:n]-g[n:]
    assert max(abs(A.T@v))<1e-7
    assert abs(v)@w<=1+1e-7
    assert abs(v@y-abs(v)@slack-r)<1e-7
    return r,c,v

def folds(x,y,e):
    r=0.
    for i,t in enumerate(x):
        which=abs(np.exp(1j*x)-np.exp(1j*t))<1e-10
        r=max(r,np.max(abs(y[which]-y[i])/(e[which]+e[i])))
    return r

def study(name,L):
    x,y,e=load(name)
    A=design(x,L)
    r0=folds(x,y,e)
    r,c,v=solve(A,y,e,0*e)
    short=solve(A[:,:-2],y,e,0*e)[0]
    two,three=[solve(A,y,np.ones(len(e)),j*e)[0] for j in (2,3)]
    short3=solve(A[:,:-2],y,np.ones(len(e)),3*e)[0]
    assert short+1e-7>=r>=r0-1e-7 and two+1e-7>=three
    if name=='Bao60':
        N=len(x)
        assert max(abs(x-np.arange(N)*2*np.pi/N))<2e-12
        s=np.fft.fft(y)/N
        check=abs(s[61])/np.mean(e)
        assert abs(r-check)<1e-7
        print(f"Bao60 Fourier of phase means. |c60|={abs(s[60]):.8f} |c61|={abs(s[61]):.8f}, one Nyquist bin.")
    print(f"{name:14} {len(x):3} {r0:8.4f} {short:9.4f} {r:8.4f} {two:9.6f} {three:9.6f} {short3:10.6f}")
    return name,L,x,y,e,r,c,v

if __name__=='__main__':
    print("Trace            n    repeat    L-less        L    L+2bar    L+3bar  less+3bar")
    for path in sorted(root.glob('MQC*.csv')):
        study(path.stem,int(path.stem[5]))
    study('Bao60',60)
    print("repeat, L-less and L in multiples of printed uncertainties.")
    print("Last three columns in absolute signal units after individual bar allowances.")
    print("All primal and dual consistency checks passed. No independence assumption.")
