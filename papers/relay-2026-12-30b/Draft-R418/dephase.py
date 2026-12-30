"""R418. Independent and shared waits with identical one-copy marginals."""
import numpy as np

def check(E,p,g,T):
    m=len(p)
    v=np.sqrt(p)
    H=np.diag(E)+g*np.outer(v,v)
    lam,S=np.linalg.eigh(H)
    u=S.T@v
    w=u**2
    D=lam[:,None]-lam[None,:]
    gap=np.min(np.diff(lam))
    assert gap>0
    sigma=np.outer(u,u)*np.exp(-.5j*T*D)*np.sinc(T*D/(2*np.pi))
    # The entries of the two-copy density operator have the same single marginals.
    # Under a shared wait the summed frequencies determine which entries remain.
    energies=np.add.outer(lam,lam).ravel()
    delta=energies[:,None]-energies[None,:]
    vector=np.kron(u,u)
    common=np.outer(vector,vector)*np.exp(-.5j*T*delta)*np.sinc(T*delta/(2*np.pi))
    independent=np.kron(sigma,sigma)
    answers=[]
    for rho in [common,independent]:
        z=rho.reshape(m,m,m,m)
        assert np.linalg.norm(np.einsum('abcb->ac',z)-sigma)<1e-10
        assert np.linalg.norm(np.einsum('abad->bd',z)-sigma)<1e-10
        answers.append(np.einsum('abba',z).real)
    assert abs(answers[0]-1)<1e-10
    assert abs(answers[1]-np.trace(sigma@sigma).real)<1e-10
    eig=np.linalg.eigvalsh(sigma)
    assert eig[0]>-1e-12
    for k in range(2,9):
        error=(eig**k).sum()-(w**k).sum()
        assert -1e-11<error<=2*k*(k-1)*(1-w@w)/(gap*T)**2+1e-11
    return [*answers,w@w]

if __name__=='__main__':
    print('Shared swap, independent swap, ideal dephased swap. Uniform width 40, bias 7.')
    for E in [np.array([0,1,4,10,12,17]),np.array([0,1,8,11,13,17])]:
        for x in [E,17-E]:
            print('%.9f %.9f %.9f'%tuple(check(x,np.ones(6)/6,7,40)))
    rng=np.random.default_rng(418)
    for m in range(2,9):
        for i in range(50):
            p=rng.uniform(.1,1,m)
            check(rng.choice(50,m,replace=False),p/p.sum(),rng.uniform(-9,9),rng.uniform(.1,200))
    print('350 additional jointly sampled examples, cycle orders 2 through 8.')
