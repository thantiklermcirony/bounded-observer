"""Preset orthogonal states for the offline display. Compare two detectors."""
from tomography import table,design,extra
import numpy as np
import json

def screen():
    p=(48/73)**2
    q=1-p
    c,s=.6,.8
    d=c*(q*q*s**4+q*p*s*s+p*p*(s*s-c*c))/(q*s**3)
    C=np.array([[c,s],[s,-c]])
    u=np.array([1.,0.,0.,1.])
    w=np.array([d/2,c*c,-s*s,-d/2])
    S=np.kron(C,C)@(u[:,None]/np.linalg.norm(u)+np.array([1,-1])*w[:,None]/np.linalg.norm(w))/np.sqrt(2)
    np.testing.assert_allclose(S.T@S,np.eye(2),atol=1.e-14)
    screen=[]
    for f,g in [(3,3),(3,4)]:
        A=np.asarray(table(design+[extra],f,g),float)
        x=[]
        for a in S.T:
            X=np.outer(a,a)
            x.append(np.r_[1,np.diag(X)[:3],X[np.triu_indices(4,1)],np.zeros(6)])
        obs=(np.array(x)@A.T).reshape(2,9,2)
        obs=np.concatenate([obs,1-obs.sum(axis=2,keepdims=True)],axis=2)
        assert obs.min()>0
        tv=np.max(abs(obs[0]-obs[1]).sum(axis=1)/2)
        print('Stay controls',f,g,'largest TV distance %.7f'%tv)
        if f==g:assert tv<1e-13
        else:assert tv>.01
        screen.append(obs.round(12).tolist())
    flag=q**3*p*c*c*((np.kron(C,C)@S)[0])**2
    assert 0<flag.min() and flag.max()<np.asarray(screen[0])[:,:,1].min()
    print('Equal walks. Site flag probabilities %.7f %.7f'%tuple(flag))
    return [design+[extra],screen,flag.round(12).tolist(),S.T.round(12).tolist()]

if __name__=='__main__':
    data=screen()
    from pathlib import Path
    page=Path(__file__).with_name('index.html').read_text(encoding='utf8')
    saved=json.loads(page.split('const example=')[1].splitlines()[0])
    assert json.loads(json.dumps(data))==saved
    print('Inputs orthogonal. Embedded table and site flag checked.')
