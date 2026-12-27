"""Exact check of a number-conserving adaptive reader. Integer Gaussian amplitudes.
An ideal measurement uses rows (1,z) and (1,-z), divided by sqrt(2).
The phase z is changed by the previous outcomes. Compare full effects on every
number block, including all off-diagonal matrix elements, not just probabilities.
"""
import itertools
import numpy as np
from fractions import Fraction


def test(n,w):
    words = np.array([b for b in itertools.product(range(2), repeat=n) if sum(b)<=w])
    m = len(words)
    charges = words.sum(axis=1)
    assert set(words[charges==w,:w].sum(axis=1)) == set(range(w+1))
    eye = np.eye(w+1, dtype=complex)
    initial = np.tile(eye[0],(m,1))
    total = np.zeros((m,m),complex)
    def read(t,path,amp):
        if t == n:
            direct = np.ones(m,complex)
            for l in range(n):
                z = (1j)**((2*l+int(path[:l] or '0',2))%4)
                direct[words[:,l]==1] *= z*(-1)**int(path[l])
            ideal = direct.conj()[:,None]*direct[None,:]
            actual = amp.conj() @ amp.T
            assert np.array_equal(actual,ideal*(charges[:,None]==charges[None,:]))
            total[:] += actual
            return
        # Separate by total incoming charge. The two amplitudes inside each
        # fixed charge space interfere. Only the counter survives each step.
        z = (1j)**((2*t+int(path or '0',2))%4)
        for sign,digit in [(1,'0'),(-1,'1')]:
            new = np.zeros_like(amp)
            for b in (0,1):
                idx = words[:,t]==b
                if b:
                    assert np.all(amp[idx,-1]==0)
                new[idx,b:] += amp[idx,:w+1-b]*(sign*z)**b
            read(t+1,path+digit,new)
    read(0,"",initial)
    assert np.array_equal(total,np.eye(m)*2**n)
    print("packets",n,"weight through",w,"words",m,"transcripts",2**n,
          "all matrix entries OK. Stored levels",w+1)


def fresh(L):
    c = [min(i+1,L-i) for i in range(L)]
    r = Fraction(sum(a*b for a,b in zip(c,c[1:])),sum(a*a for a in c))
    loss = 1-r**8
    return r,loss


if __name__ == "__main__":
    for w in range(1,5):
        test(2*w,w)
    for L in (8,17,64,128,256,512):
        r,loss = fresh(L)
        print("aligned levels",L,"visibility",r,"added probability at most %.12g (rounded)"%float(loss))
    assert fresh(256)[1] < Fraction(1,1000)
    assert fresh(512)[1] < Fraction(1,5000)
