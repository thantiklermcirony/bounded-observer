"""An exactly complete mixed-shift channel. NumPy grid controls for Sense.md."""
import numpy as np

I = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
Y = np.array([[0., -1j], [1j, 0.]])
Z = np.diag([1., -1.])


def adj(A):
    return A.conj().swapaxes(-1, -2)


def phase(a, P):
    return np.cos(a)[..., None, None]*I + 1j*np.sin(a)[..., None, None]*P


def frame(q, y, z):
    A = I
    for p, P, Q in zip((2*q, y, z), (X, Y, Z), (Z, Z, X)):
        H = phase(q/2, Q)
        A = A @ H @ phase(p, P) @ adj(H)
    return A


def walk(q, y, z):
    return adj(frame(q+np.pi, y, z)) @ frame(q, y, z)


def check(A, B, eps=2.e-12):
    assert np.max(np.abs(A-B)) < eps


N = 48
angles = np.arange(N)*2*np.pi/N
q, y, z = np.meshgrid(angles, angles, angles, indexing='ij', sparse=True)
W = walk(q, y, z)
S = adj(W)
Wshift = np.roll(W, -N//2, axis=0)
K = (W@Z-Z@W)/2
J = W[..., 0, 0, None, None]*I
check(W@S, I)
check(np.linalg.det(W), 1)
check(Wshift, S)
check(W.trace(axis1=-2, axis2=-1), S.trace(axis1=-2, axis2=-1))
check(W@K, K@S)
check(Wshift@J, J@S)
check(adj(K)@K+adj(J)@J, I)
print(N**3, "momentum labels, both intertwiners and trace preservation checked")


def radii(A):
    f = np.fft.fftn(A, axes=(0, 1, 2), norm='forward')
    weights = np.abs(f).max(axis=(-1, -2))
    indices = np.argwhere(np.fft.fftshift(weights) > 1.e-10) - N//2
    r = tuple(int(n) for n in np.max(abs(indices), axis=0))
    assert all(n <= m for n, m in zip(r, (10, 2, 2)))
    return r


for label, A in [('receiver', W), ('sender', S), ('aligned', K), ('shifted', J)]:
    print(label, "Fourier radii", radii(A))
check(W[0, 0, 0], I)
check(K[0, 0, 0], 0)
check(J[0, 0, 0], I)
check(K[0, N//8, 0], -X)
check(J[0, N//8, 0], 0)
print("At the node only the shifted branch operates, at y=pi/4 only the aligned one")

axes = []
for j, expected in enumerate((4*X, 2*Y, 2*Z)):
    p = np.eye(3)[j]*1.e-6
    deriv = (walk(*p)-walk(*(-p)))/(2.e-6j)
    check(deriv, expected, 2.e-9)
    axes.append(deriv)


def orientation(a, b, c):
    return np.trace(a@(b@c-c@b))/1j


check(orientation(*axes), 64, 1.e-7)
check(orientation(*[-a for a in axes]), -64, 1.e-7)
print("Receiver orientation +64, sender orientation -64 at the same origin")
for j in (1, 4, 17):
    Sj = np.linalg.matrix_power(S, j)
    back = np.linalg.matrix_power(adj(W), j)
    check(back@K@Sj, K)
    check(np.roll(back, -N//2, axis=0)@J@Sj, J)
print("Both accepted kernels unchanged by delays 1, 4, 17")
