"""Check the exact finite equality with one autonomous private ring.
Enumerate full error coefficients, including off-diagonal paths. No file inputs.
"""
import numpy as np

had = np.array([[1, 1], [1, -1]], float) / np.sqrt(2)
plus = np.ones((2, 2)) / 2


def check(n, k):
    width = n-k
    dim = 2**width
    rho = np.ones((1, 1))
    for t in range(width):
        rho = np.kron(rho, np.eye(2)/2 if t < k else plus)
    assert np.linalg.matrix_rank(rho) == 2**k
    assert abs(np.trace(rho @ rho)-2.0**-k) < 1e-12
    order = np.arange(dim).reshape(2, -1).T.reshape(-1)
    transform = np.kron(had, np.eye(dim//2))[order, :]
    assert np.allclose(transform.T @ transform, np.eye(dim), atol=1e-12)
    ops = [transform * (np.arange(dim)//(dim//2) == bit) for bit in [0, 1]]
    # W = I tensor ops[0] + Z tensor ops[1].
    W = np.kron(np.eye(2), ops[0]) + np.kron(np.diag([1, -1]), ops[1])
    assert np.max(np.abs(W.T @ W-np.eye(dim*2))) < 1e-12
    paths = np.eye(dim)[None, :, :]
    total = 0
    for tick in range(1, n+1):
        paths = np.stack([op @ paths for op in ops], axis=1).reshape(-1, dim, dim)
        gram = (paths @ rho).reshape(len(paths), -1) @ paths.reshape(len(paths), -1).T
        assert np.max(np.abs(gram-np.eye(len(paths))/len(paths))) < 1e-12
        total += gram.size
    return total


print('Exact fair phase simulation. All prefixes, private ring only.')
total = 0
for horizon in range(1, 7):
    row = []
    for entropy in range(horizon//2+1):
        total += check(horizon, entropy)
        row.append((entropy, 2**(horizon-entropy)))
    print('ticks', horizon, '(launch bits, private dimension)', row)
print(total, 'history coefficients checked, including cross terms.')
