"""Threshold example from Ceiling.md, with mixed comparator."""
import numpy as np
for N in (512, 999, 2048):
    j = np.arange((N + 7)//8, N//6 + 1)
    s, b = len(j), 1/32
    w = b/N
    H = 2*np.pi*np.r_[0, j, N-j]
    U = np.exp(-1j*H/N)
    peak, click = 0, []
    for a in (1, 0, 0.5):
        p = np.r_[1-w, np.full(s, a*w/s), np.full(s, (1-a)*w/s)]
        v = np.sqrt(p)
        psi = v.copy()
        peak = max(peak, H @ p)
        for _ in range(N):
            r = psi*U
            psi = 2*v*(v @ r)-r
            peak = max(peak, H @ (abs(psi)**2))
        click.append(abs(v @ psi-1j)**2/4)
    advantage = (click[0]-click[1])/2
    assert peak <= 50*np.pi*b <= 5 and advantage >= b/24
    print('%4d  X %.6f  peak %.6f  advantage %.6f' % (N, N**3*w**2/s, peak, advantage))
