"""Independent qubit-reference check when the signal size grows."""
import numpy as np

for L in range(1, 129):
    # The first two labels are the parity tag and the returned bit.
    x = np.zeros((2, 2, L+1))
    seen = set()
    for u in range(2*L):
        for z in (0, 1):
            tag, bit, env = u % 2, (u+z) % 2, (u+z)//2
            assert (tag, bit, env) not in seen and bit+2*env == u+z
            seen.add((tag, bit, env))
            x[tag, bit, env] = (2*L)**(-.5)
    c = sum(a@a.T for a in x)/2
    err = np.linalg.norm(c-.5, "nuc")/2
    gap = np.sum(x[0]*x[1])
    assert abs(err-1/(4*L)) < 1e-13 and abs(gap-1+1/(2*L)) < 1e-13
    # Match the exact incoming sector norms using the product target direction.
    E = np.indices((2, 2, L))
    r = E[0]+E[1]+2*E[2]
    num = np.bincount(r.ravel())
    y = np.where(r < 2*L, 1/np.sqrt(2*L*num[r]), 0.)
    laws = np.bincount(r.ravel(), (y**2).ravel())
    assert np.max(abs(laws[:-1]-1/(2*L))) < 1e-13 and laws[-1] == 0.
    fidelity_root = np.sum(y)/np.sqrt(4*L)
    assert abs(fidelity_root-1+(1-1/np.sqrt(2))/(2*L)) < 1e-13
    A = y.reshape(2, -1)
    B = y.transpose(1, 0, 2).reshape(2, -1)
    sd = A@A.T
    rd = np.linalg.norm(B@B.T-.5, "nuc")/2
    assert max(abs(sd[0, 1]-.5), rd) <= np.sqrt(1-fidelity_root**2)+1e-13
    if L in (1, 4, 16, 64, 128):
        print(f"L={L:3} reader error {err:.7f} contrast {gap:.7f}"
              f"  signal error {rd:.7f} coherence {sd[0,1]:.7f}")
print("128 lengths, both operations, qubit reference.")
