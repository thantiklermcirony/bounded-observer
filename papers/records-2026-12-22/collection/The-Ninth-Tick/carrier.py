"""Closed finite-ring implementation of the loading and residence experiment.
The source and travelling command are definite independent of the payload.
The optional memory replacement is a reversible exchange with a side bit.
"""
from pathlib import Path
import math, numpy as np, json, sys
from lifetime import exact

# Arm indices 0..3,5..8. Optional idle slots 4 and 9 are always represented.
# The bus has incoming index -1 and first outgoing index 10.
def tick(old,bit,command,reversed_choice=False):
    # Indices are location, flag, independent side bit, unknown two-state payload.
    out=np.zeros_like(old)
    roots=1/math.sqrt(2)
    A=-old[3]
    B=-old[8]
    incoming=old[-1]
    if command is None:
        # The symmetric returning arm is fed back. The other leaves.
        out[0]=(A+B)/2+incoming*roots
        out[5]=(A+B)/2-incoming*roots
        out[10]=(A-B)*roots
    else:
        # Exchange external port and symmetric arm. XOR flag on both sides.
        # The antisymmetric arm remains in the two loops.
        a=np.roll(incoming,command,axis=0)
        out[0]=(A-B)/2+a*roots
        out[5]=(B-A)/2+a*roots
        out[10]=np.roll((A+B)*roots,command,axis=0)
    out[11:]=old[10:-1]
    for start in (0,5):
        out[start+1]=old[start]
        out[start+3]=old[start+2]
        for mem in (0,1):
            waits=bit if not start else mem^int(reversed_choice)
            u,v=start+1,start+4
            out[start+2,mem]=old[v if waits else u,mem]
            out[v,mem]=old[u if waits else v,mem]
    return out

def simulate(bit,mode,H,side,payload):
    size=H+18
    init=np.zeros((size,2,2,2),complex)
    # The blank flag and side bit travel with the excitation, including on exit.
    init[-1,0,side,:]=payload
    pulse=np.full(size,-1,dtype=int)
    pulse[-1]=0
    # A single local writing interaction precedes entry. Source located one
    # command link upstream. Its static bit is unchanged. Empty value is -1.
    pulse[-1]^=bit
    pulse=np.roll(pulse,1)
    z=tick(init,bit,int(pulse[0]))
    if mode=='flip':z=z[:,::-1].copy()
    if mode=='swap':z=z.swapaxes(1,2).copy()
    if mode=='restore':z=z.swapaxes(1,2).copy().swapaxes(1,2).copy()
    if mode=='rescue':z=z[:,::-1].copy()
    rev=mode in ('rescue','wrong_action')
    S=[]
    for t in range(H+1):
        assert abs(np.vdot(z,z).real-1)<1.e-11
        assert np.linalg.norm(z-(z@payload.conj())[...,None]*payload)<1.e-11
        if bit==0:assert np.linalg.norm(z[4])<1.e-12
        S.append(float(np.vdot(z[:10],z[:10]).real))
        pulse=np.roll(pulse,1)
        assert pulse[0]==-1
        z=tick(z,bit,None,rev)
    return np.array(S)

def tests():
    rng=np.random.default_rng(20261220)
    # Check orthogonality of every column, including initially occupied delay
    # slots. The unused side bit and payload just add multiplicity.
    for b in [0,1]:
        for c in [None,0,1]:
            for rev in [False,True]:
                E=np.eye(2*21).reshape(21,2,1,-1)
                M=tick(E,b,c,rev).reshape(42,42)
                assert np.max(abs(M.T@M-np.eye(42)))<1.e-13
    H=100
    wrong=np.array(list(map(float,exact(4,5,H))))
    v=rng.standard_normal(2)+1j*rng.standard_normal(2)
    v/=np.linalg.norm(v)
    answer={}
    for mode in ['intact','flip','swap','restore','wrong_action','rescue']:
        curves=[]
        for b in [0,1]:
            for side in [0,1]:
                vals=simulate(b,mode,H,side,v)
                match=mode in ('intact','restore','rescue') or (mode=='swap' and b==side)
                assert np.max(abs(vals-(1 if match else wrong)))<1.e-11
                curves.append(vals)
        k=np.mean(curves,axis=0)
        answer[mode]=[round(float(k[i]),10) for i in [3,4,24,100]]
    # Isometric transfer of a non-orthogonal cue. The maximum probability of
    # a successful timing choice equals the trace of the optimal sign test.
    cues=[]
    for angle in [0,math.pi/12,math.pi/6,math.pi/4,math.pi/2]:
        X=np.array([1.,0.])
        Y=np.array([math.cos(angle),math.sin(angle)])
        val,U=np.linalg.eigh(np.outer(X,X)-np.outer(Y,Y))
        predicted=.5*(1+math.sin(angle))
        opt=.5*((U[:,1]@X)**2+(U[:,0]@Y)**2)
        assert abs(opt-predicted)<1.e-13
        cues.append([round(angle,8),round(predicted,9),round(predicted+(1-predicted)*wrong[100],9)])
    return dict(orthogonality_tests=12,finite_closed_runs=24,
                columns=['S3','S4','S24','S100'],treatments=answer,
                cue_columns=['angle_rad','optimal_asymptotic','optimal_at_100'],cues=cues)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions.')
    p=Path(__file__).with_suffix('.json')
    v=tests()
    if '--record' in sys.argv:p.write_bytes((json.dumps(v,indent=2)+'\n').encode())
    else:assert v==json.loads(p.read_text(encoding='utf8'))
    print(v)
