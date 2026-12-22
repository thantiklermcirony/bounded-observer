"""Finite precision segment replay. NumPy only, fixed PCG64 seeds."""
import numpy as np


def matrix_test():
    # Three different strict contractions. Build projected embeddings directly,
    # using an independent Gaussian block on each newly added defect space.
    rng = np.random.Generator(np.random.PCG64(12345))
    q, m, L = 2, 192, 240
    eye = np.eye(q)
    h = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
    ops = [h @ np.diag([.99, .76]), np.diag([.85, .94j]) @ h,
           np.array([[.52j, .24], [.13, .46]])]
    assert all(np.linalg.norm(t, 2) < 1 for t in ops)

    def block():
        return (rng.normal(size=(m,q)) + 1j*rng.normal(size=(m,q))) / np.sqrt(2*m)

    x = block()
    frames = []
    for i in range(L+1):
        if i:
            a = ops[(i-1) % len(ops)]
            d, u = np.linalg.eigh(eye - a @ a.conj().T)
            x = x @ a.conj().T + block() @ (np.sqrt(d)[:,None] * u.conj().T)
        u, _, vh = np.linalg.svd(x, full_matrices=False)
        frames.append(u @ vh)
    f = np.concatenate(frames, axis=1)
    g = (f.conj().T @ f).reshape(L+1,q,L+1,q)
    actual, expected = [], []
    for i in range(L+1):
        t = eye
        np.testing.assert_allclose(g[i,:,i,:], eye, atol=1e-12, rtol=0)
        for j in range(i+1, L+1):
            t = ops[(j-1) % len(ops)] @ t
            actual.append(g[j,:,i,:])
            expected.append(t)
    worst = np.linalg.norm(np.subtract(actual,expected), ord=2, axis=(1,2)).max()
    assert worst < .35
    print('Varying q=2, L=%d, intervals=%d, exact=%d, approximate=%d, max_error=%.8f'
          % (L,len(actual),q*(L+1),m,worst))


def sign_test():
    # A single diagonal unitary. All intervals of the same length agree.
    rng = np.random.Generator(np.random.PCG64(20261222))
    a = 1 / np.sqrt(2)
    M, m = 2**19, 2048
    L = M-32
    prob = (1-a*a)/(1-2*a*np.cos((2*np.pi/M)*np.arange(M))+a*a)
    labels = rng.choice(M, size=m, p=prob / prob.sum())
    counts = np.bincount(labels, minlength=M)
    moments = np.fft.ifft(counts * (M/m))
    e = np.abs(moments[1:L+1] - a**np.arange(1,L+1))
    k = int(np.argmax(e))+1
    assert e[k-1] < .1
    for d in [1,2,4,10,31,12345,k,L,M-1,M]:
        # Independent direct exponentiation using integer remainders.
        direct = np.exp((2j*np.pi/M)*((d*labels) % M)).mean()
        assert abs(direct-moments[d % M]) < 2e-13
    print('Scalar q=1, L=%d, intervals=%d, exact=%d, approximate=%d' %
          (L,L*(L+1)//2,L+1,m))
    print('Distinct phases=%d, max_error=%.8f, at length %d' %
          (np.count_nonzero(counts),e[k-1],k))
    print('Length, absolute target, absolute replay, absolute error')
    for d in [1,2,10,20,40,k,L,M-1,M]:
        v = moments[d % M]
        print('%d %.8f %.8f %.8f' % (d,a**d,abs(v),abs(v-a**d)))
    print('Relative-error lower bound at tolerance 0.1: %d dimensions' %
          int(np.ceil((L+1)/(1+2*1.1**2*a**2/(1-a**2)))))
    error = np.abs(np.r_[moments[1:],1.] - a**np.arange(1,M+1))
    fail = int(np.flatnonzero(error>.1)[0])+1
    assert fail==524282
    print('First error above 0.1 at step %d, error %.8f'%(fail,error[fail-1]))
    print('All intervals through L and the forced recurrence at M checked.')


if __name__ == '__main__':
    matrix_test()
    sign_test()
