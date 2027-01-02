"""R574. Exact first-return law, classical checks, and a scorer for counts.
Default run uses exact algebra and synthetic controls. No network or device access.
"""
import json,sys
from collections import Counter
from itertools import product
from math import sqrt,log,acos
from fractions import Fraction as F
from pathlib import Path
import numpy as np

ARMS={'full':F(0),'weak':F(1,32),'partial':F(1,2),'coherent':F(1)}
# Index by first detection tick 1,...,5, followed by the no-detection bin.
W3=(0,4,-8,1,1,1)
W5=(0,1,3,-4,-12,4)

def analytic(z):
    u,v,w=F(1,2),F(1,4),-z/2
    S=[]
    for j in range(5):
        S.append(u+v)
        u,v,w=v/2,u/2+v/4-w/2,z*(v-w)/2
    a,b,c,d,e=S
    probs=[1-a,a-b,b-c,c-d,d-e,e]
    assert all(x>=0 for x in probs) and sum(probs)==1
    determinant=a*(c*e-d*d)-b*(b*e-c*d)+c*(b*d-c*c)
    assert determinant==-z*(1+z)**3/512
    assert a*c-b*b==(1-5*z)*(1+z)/32
    assert sum(p*r for p,r in zip(probs,W3))==F(27,64)-15*z/8-9*z*z/8
    assert sum(p*r for p,r in zip(probs,W5))==z*(-1+5*z/4+z*z-z**3/2)
    return S,probs

def rotation(z):
    # Independent check using the literal two-qubit gate on the symmetric subspace.
    A=np.array([[1,-1j],[-1j,1]])/np.sqrt(2)
    V=np.array([[1,0,0],[0,1/np.sqrt(2),0],[0,1/np.sqrt(2),0],[0,0,1]])
    U=V.T@np.kron(A,A)@V
    assert np.allclose(U,U.T) and np.allclose(U@U.conj().T,np.eye(3))
    def evolve(rho,click):
        R=U@rho@U.conj().T
        if click:return np.diag([R[0,0],0,0])
        R[0,:]=0
        R[:,0]=0
        R[1,2]*=z
        R[2,1]*=z
        return R
    def word(start,bits):
        for bit in bits:start=evolve(start,bit)
        return np.trace(start).real
    probs=Counter()
    for bits in product([0,1],repeat=5):
        p=word(np.diag([1,0,0]),bits)
        probs[bits]=p
        assert abs(word(np.eye(3)/3,bits)-word(np.eye(3)/3,bits[::-1]))<1.e-13
    return probs

def classical_copy(z):
    # From the first 4 ticks only. Two-state symmetric killed block.
    S,_=analytic(z)
    a,b,c,d=[float(v) for v in S[:4]]
    coeff=np.linalg.solve([[a,b],[b,c]],[c,d])
    roots=np.sort(np.roots([1.,-coeff[1],-coeff[0]]))
    assert np.isreal(roots).all() and np.max(abs(roots))<1
    weights=np.linalg.solve([[1.,1.],roots],[a,b])
    assert min(weights)>0
    O=np.array([[1.,1.],[-1.,1.]])/np.sqrt(2)
    B=O@np.diag(roots)@O.T
    v=O@np.sqrt((1-roots)*weights)
    h=O@np.sqrt(weights/(1-roots))
    assert B.min()>0 and v.min()>0 and h.min()>0
    P=np.empty((3,3))
    P[0,0]=1-a
    P[0,1:]=h*v
    P[1:,0]=v/h
    P[1:,1:]=B*h[None,:]/h[:,None]
    mu=np.array([1.,*h**2])
    assert np.allclose(P.sum(1),1) and np.allclose(mu[:,None]*P,(mu[:,None]*P).T)
    K=P[1:,1:]
    trace=[P[0,1:]@np.linalg.matrix_power(K,i)@np.ones(2) for i in range(5)]
    assert np.max(np.abs(np.array(trace[:4])-np.array(S[:4],float)))<1.e-12
    return P,trace[4]-float(S[4])

def qasm(z):
    # OpenQASM 2.0. One persistent flag per port test, and fresh dephasing flags.
    width=7 if z==1 else 11
    lines=['OPENQASM 2.0;','include "qelib1.inc";',f'qreg q[{width}];','creg c[5];']
    for j in range(5):
        lines+=['rx(pi/2) q[0];','rx(pi/2) q[1];','x q[0];','x q[1];',
                f'ccx q[0],q[1],q[{2+j}];','x q[0];','x q[1];']
        if j<4 and z!=1:
            aux=7+j
            cx=f'ccx q[0],q[1],q[{aux}];'
            if z==0:lines.append(cx)
            else:
                angle=acos(float(z))
                lines += [f'ry({angle:.17f}) q[{aux}];',cx,f'ry({-angle:.17f}) q[{aux}];',cx]
    lines += [f'measure q[{2+j}] -> c[{j}];' for j in range(5)]
    return '\n'.join(lines)+'\n'

def distribution(records):
    out=[0]*6
    if not isinstance(records,dict):raise ValueError('Expected counts keyed by five bits c4 through c0')
    for key,n in records.items():
        if not isinstance(key,str) or len(key)!=5 or set(key)-set('01'):raise ValueError(key)
        if type(n)!=int or n<0:raise ValueError('Use nonnegative integer raw counts')
        out[key[::-1].index('1') if '1' in key else 5]+=n
    if sum(out)==0:raise ValueError('No shots')
    return out

def score(records):
    counts=distribution(records)
    n=sum(counts)
    print('first click on ticks 1..5 or no click',counts,'shots',n)
    for label,W in [('W3',W3),('W5',W5)]:
        observed=sum(c*r for c,r in zip(counts,W))/n
        # Eight prespecified one-sided comparisons across the four circuit settings.
        upper=observed+(max(W)-min(W))*sqrt(log(8/.01)/(2*n))
        print(label,'mean % .8f upper % .8f'% (observed,upper),
              'negative at family level .01' if upper<0 else 'unresolved')

def verify():
    for k in range(101):
        z=F(k,100)
        S,p=analytic(z)
        if k:assert min(sum(x*y for x,y in zip(p,W)) for W in [W3,W5])<0
    for name,z in ARMS.items():
        S,p=analytic(z)
        words=rotation(float(z))
        assert abs(sum(words.values())-1)<1.e-13
        for j in range(5):
            assert abs(float(S[j])-sum(w for bits,w in words.items() if not any(bits[:j+1])))<1.e-13
        print(name,'z',z,'first-click populations',*(str(v) for v in p))
        print('  scores',*(str(sum(x*y for x,y in zip(p,W))) for W in [W3,W5]))
        path=Path(__file__).resolve().parent/'circuits'/f'{name}.qasm'
        assert path.read_text(encoding='utf8')==qasm(z)
    for z in (F(0),F(1,1000),F(1,100),F(1,32)):
        P,gap=classical_copy(z)
        if z:assert gap>1e-5
        assert abs(float(z*(1+z)**2/(16*(1-5*z)))-gap)<1.e-12
        print('four-tick copy z',z,'minimum P %.7f fifth survival gap %.7f'%(P.min(),gap))
    assert distribution({'00001':39,'10000':12,'00000':7,'11000':5})==[39,0,0,5,12,7]
    print('Scorer check with synthetic coherent-arm exact proportions')
    _,p=analytic(F(1))
    n=4096
    assert all((v*n).denominator==1 for v in p)
    score({format(bit,'05b'):int(n*v) for bit,v in zip([1,2,4,8,16,0],p)})

if __name__=='__main__':
    if len(sys.argv)==1:verify()
    elif len(sys.argv)==2:
        score(json.loads(Path(sys.argv[1]).read_text(encoding='utf8')))
    else:raise SystemExit('Usage: monitor.py [one_raw_counts.json]')
