"""Numerical controls for the clock cusp. The lower bound is analytical.
Python 3 with NumPy. Run without flags to check clock.json or --record to write.
"""
import json, math, sys
from pathlib import Path
import numpy as np

def marginal(psi,keep):
    """Reduced density matrix of a pure tensor, with specified retained axes."""
    d=math.prod(psi.shape[i] for i in keep)
    m=psi.transpose(tuple(keep)+tuple(i for i in range(psi.ndim) if i not in keep)).reshape(d,-1)
    return m@m.conj().T

def entropy(rho):
    vals=np.linalg.eigvalsh(rho)
    assert np.min(vals)>-1e-11 and abs(vals.sum()-1)<1e-11
    vals=vals[vals>1e-14]
    return -float(vals@np.log2(vals))

def binary(x):
    if x==0 or x==1:return 0.
    return -x*math.log2(x)-(1-x)*math.log2(1-x)

def damp(rho,eta):
    """First leg is the channel qubit. Leave the ancillary leg unchanged."""
    dim=len(rho)//2
    a,b,c,d=rho.reshape(2,dim,2,dim).transpose(0,2,1,3).reshape(4,dim,dim)
    return np.block([[a+(1-eta)*d,math.sqrt(eta)*b],
                     [math.sqrt(eta)*c,eta*d]])

def check(a,b,W):
    s=a+b
    assert min(a,b)>=0 and 0<s<=1
    # Axis order of psi is A,B,A',B'. The old gap is encoded by W.
    logical=np.stack([math.sqrt(1-s)*W[0],math.sqrt(s)*W[1]])
    psi=np.zeros((2,2,*W.shape[1:]),complex)
    psi[0,0]=logical[0]
    psi[1,0]=math.sqrt(a)*W[1]
    psi[0,1]=math.sqrt(b)*W[1]
    gap=np.zeros((2,2,2))
    gap[1,0,0]=math.sqrt(a)
    gap[0,1,0]=math.sqrt(1-s)
    gap[0,0,1]=math.sqrt(b)
    assert np.max(abs(marginal(psi,(0,1))-marginal(gap,(0,2))))<2e-12
    # S is the less populated physical leg and E its chosen ancilla.
    small,large=(0,1) if a<=b else (1,0)
    env=small+2
    m,M=min(a,b),max(a,b)
    hs=entropy(marginal(psi,[small]))
    hl=entropy(marginal(psi,[large]))
    assert abs(hs-binary(m))<2e-12 and abs(hl-binary(M))<2e-12
    assert hs<=hl+2e-12
    rhoSE=marginal(psi,(small,env))
    rhoLE=marginal(psi,(large,env))
    rhoRE=marginal(logical,(0,env-1))
    for x,y in [(damp(rhoRE,m/s),rhoSE),(damp(rhoRE,M/s),rhoLE),
                (damp(rhoLE,m/M),rhoSE),(damp(damp(rhoRE,M/s),m/M),rhoSE)]:
        assert np.max(abs(x-y))<2e-12
    ss=entropy(rhoSE)
    sl=entropy(rhoLE)
    condS,condL=ss-hs,sl-hl
    assert condS>=condL-2e-11
    assert condS+condL>=-2e-11
    assert condS>=-2e-11
    if a==b:assert abs(condS-condL)<2e-11
    aa=entropy(marginal(psi,(0,2)))
    bb=entropy(marginal(psi,(1,3)))
    assert max(abs(aa-ss),abs(aa-bb))<2e-11
    return aa

def run():
    rng=np.random.default_rng(89121)
    dims=[(1,2),(2,1),(2,2),(2,3),(3,2),(3,3),(4,4)]
    bank=[]
    for x,y in dims:
        for _ in range(16):
            V=rng.normal(size=(x*y,2))+1j*rng.normal(size=(x*y,2))
            V=np.linalg.qr(V,mode='reduced')[0]
            assert np.max(abs(V.conj().T@V-np.eye(2)))<2e-12
            bank.append(V.T.reshape(2,x,y))
    # Controlled two-qubit encoder. Images occupy orthogonal parity sectors.
    for t in np.linspace(0,np.pi/2,9):
        for u in np.linspace(0,np.pi/2,9):
            W=np.zeros((2,2,2),complex)
            W[0,0,0]=math.cos(t)
            W[0,1,1]=1j*math.sin(t)
            W[1,0,1]=math.cos(u)
            W[1,1,0]=np.exp(.31j)*math.sin(u)
            assert np.max(abs(W.reshape(2,4)@W.reshape(2,4).conj().T-np.eye(2)))<2e-12
            bank.append(W)
    rows=[]
    T=[-.25,-.20,-.125,-.05,-.01,-.001,0.,.001,.01,.05,.125,.2,.25]
    for t in T:
        a,b=.25+t,.25-t
        vals=np.array([check(a,b,W) for W in bank])
        # Trivial cuts (1,2) and (2,1) attain S(A) and S(B), respectively.
        assert np.max(abs(vals[:16]-binary(a)))<2e-11
        assert np.max(abs(vals[16:32]-binary(b)))<2e-11
        predicted=binary(.25-abs(t))
        assert abs(predicted-min(vals))<2e-11
        rows.append([t,round(binary(a),10),round(binary(b),10),round(predicted,10),
                     max(0.,round(float(min(vals)),10)),round(float(max(vals)),10)])
    for row,rev in zip(rows,rows[::-1]):
        assert row[1]==rev[2] and row[3:5]==rev[3:5]
    extra=0
    # Generic a,b also include either population above one half.
    for _ in range(128):
        a,b=rng.dirichlet([.65,.65,.65])[:2]
        for i in rng.choice(len(bank),4,replace=False):
            goal=binary(min(a,b))
            assert check(a,b,bank[i])>=goal-2e-11
            extra+=1
    slopes=[]
    for h in [1e-2,1e-3,1e-4,1e-5,1e-6]:
        plus=binary(min(.25+h,.25-h))
        minus=binary(min(.25-h,.25+h))
        left=(binary(.25)-minus)/h
        right=(plus-binary(.25))/h
        assert plus==minus
        assert max(abs(left-math.log2(3)),abs(right+math.log2(3))) < 4*h
        slopes.append([h,round(left,9),round(right,9)])
    return dict(units='bits',seed=89121,random_isometries=16*len(dims),
                dimensions=[list(v) for v in dims],controlled_isometries=81,
                matched_path_tests=len(T)*len(bank),extra_tests=extra,
                total_tests=len(T)*len(bank)+extra,
                matrix_tolerance=2e-12,entropy_tolerance=2e-11,
                columns=['t','S_A','S_B','analytical_minimum','sample_minimum','sample_maximum'],
                cuts=rows,slope_columns=['h','left','right'],secants=slopes,
                exact_right_slope_rounded=round(-math.log2(3),12))

if __name__=='__main__':
    if not __debug__:raise SystemExit('Keep assertions enabled')
    result=run()
    path=Path(__file__).with_suffix('.json')
    if sys.argv[1:]==['--record']:
        path.write_bytes((json.dumps(result,indent=2)+'\n').encode('utf-8'))
    else:
        assert len(sys.argv)==1 and result==json.loads(path.read_text(encoding='utf-8'))
    print(result)
