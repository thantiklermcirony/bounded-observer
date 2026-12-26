"""Closed-path phase diagnostic from the two upper experimental traces of Fig. 2."""
import hashlib,sys
from pathlib import Path
import numpy as np
from math import pi
from scipy.linalg import expm
def extract(d):
    data,L,_=d
    def tick(x,y):
        assert any(abs(i[0]-x)<.002 and abs(i[1]-y)<.002 for i in L)
    for x in [72.6944,178.04844]:
        for y in (158.27195,140.8581,123.44415):tick(x,y)
    for x in [73.5274751,178.8815897]:
        for j in range(4):tick(x+j*31.293885,246.8556)
    pts=[r[:2] for r in data if r[4]=='(0.906, 0.247, 0.455)' and .85<r[2]<1 and 120<r[1]<160]
    # Graphics include clipped continuation outside the viewport.
    # The second trace starts when the marker sequence returns to the second origin.
    n=next(i for i in range(1,len(pts)) if pts[i][0]<pts[i-1][0])
    rows=[]
    for j in range(142):
        p,q=pts[j],pts[n+j]
        t=(p[0]-73.5274751)/312.93885
        assert abs(t-(q[0]-178.8815897)/312.93885)<.000003
        assert abs(t-j/430.08)<.000003
        assert p[0]<176.124 and q[0]<281.478
        rows.append([t,(158.27195-p[1])/34.82780,(158.27195-q[1])/34.82780])
    return 'time_us,zero_right,pi_right\n'+''.join('%.9f,%.6f,%.6f\n'%tuple(row) for row in rows)

def source(path):
    import pdfplumber
    digest=hashlib.sha256(path.read_bytes()).hexdigest()
    assert digest=='84ffdb49ea8a06b9e16d595991529a404ae71b7d2d2c00bcc9d7f0320397072e'
    def rec(i):
        return [round((i['x0']+i['x1'])/2,7),round((i['top']+i['bottom'])/2,7),
                round(i['width'],7),round(i['height'],7),str(i['non_stroking_color'])]
    with pdfplumber.open(path,pages=[4]) as doc:
        p=doc.pages[0]
        assert p.page_number==4
        d=[[rec(i) for i in a if i['x0']<300] for a in [p.curves,p.lines,p.rects]]
        assert extract(d)==Path('Fig2.csv').read_text(encoding='utf8')
if len(sys.argv)>1:
    assert sys.argv[1]=='--pdf'
    source(Path(sys.argv[2]))
def transit(time,h,phi):
    A,B,C,D=h
    row=np.array([[A,B],[C,D*np.exp(1j*phi)]])*2*pi
    l,V=np.linalg.eigh(row@row.T.conj())
    return abs((V[1]*V[0].conj())@np.cos(np.outer(np.sqrt(np.maximum(0,l)),time)))**2
def direct(t,h,phi):
    a,b,c,d=h
    row=np.array([[a,b],[c,d*np.exp(1j*phi)]])*2*pi
    H=np.block([[np.zeros((2,2)),row],[row.conj().T,np.zeros((2,2))]])
    return abs(expm(-1j*t*H)[1,0])**2
def rms(x):return np.mean(x*x)**.5
t,zero,neg=np.loadtxt("Fig2.csv",delimiter=',',skiprows=1).T
assert len(t)==142 and np.max(abs(t-np.arange(len(t))/430.08))<.000003
for name,obs,h,phase in [('first',zero,[11.879,11.792,11.587,11.734],0.),
                         ('second',neg,[11.781,11.884,11.736,11.238],pi)]:
    pred=transit(t,h,phase)
    opp=transit(t,h,pi-phase)
    j=np.argmin(abs(t-1/(4*np.mean(h))))
    assert j==9
    for phi in (0.,.68,2.79,pi):
        eq=[direct(r,h,phi) for r in t]
        assert np.max(abs(transit(t,h,phi)-eq))<1.e-11
    print("%s panel t=%.6f ns: plot %.6f, assigned %.6f, flipped %.6f"%(
          name,1000*t[j],obs[j],pred[j],opp[j]))
    print(" full RMSE %.6f vs %.6f, late half %.6f vs %.6f"%(
          rms(obs-pred),rms(obs-opp),rms(obs[71:]-pred[71:]),rms(obs[71:]-opp[71:])))
    print(" worst assigned miss %.6f at %.4f ns"%(max(abs(pred-obs)),1e3*t[np.argmax(abs(pred-obs))]))
    grid=np.linspace(pi/2,pi,1025) if phase==0 else np.linspace(0,pi/2,1025)
    values=np.array([transit(t[j:j+1],h,x)[0] for x in grid])
    pad=t[j]*2*pi*h[3]*(grid[1]-grid[0])/2+1.e-10
    high=values.max()+pad
    low=values.min()-pad
    margin=max(low-obs[j],obs[j]-high)
    print(" wrong cosine half range padded [%.6f, %.6f], discrepancy >= %.6f"%(
          max(0,low),min(1,high),margin))
    assert margin>.35
    assert rms(obs-pred)<rms(obs-opp)
print("All 284 plotted populations retained. 1136 four-level exponential comparisons passed.")
