"""Exact stopping powers, with a deliberately pessimistic scale illustration."""
from math import sqrt, log10
from random import Random

rng = Random(497)
totals = 0
for k in range(1, 9):
    M = 2*k+14
    H = (2*k)**k * M**(k*k+k-1)
    assert H == (2*k*M)**k * M**(k*k-1)
    assert k*(M//2)-2-k*(k+4) == 3*k-2 >= 1
    # Encode scales as exponents of theta, reversing the ordering.
    for trial in range(128):
        events = ['state']*(k-1) + ['map']*(k*k-1)
        rng.shuffle(events)
        states = [0]   # largest eigenvalue above theta
        modes = []     # the zero singular value lies outside every interval
        t = 1
        for event in events:
            if event == 'state':
                states.append((1+2*k*M)*t//2)
                t *= 2*k*M
            else:
                modes.append((k+k*M)*t//2)
                t *= M
        # Add a separate test of exact endpoints and partially empty lists.
        if trial%2:
            states[1:] = [rng.choice([1,2*k*M,rng.randrange(1,H)]) for _ in states[1:]]
            modes[:] = [rng.choice([k,k*M,rng.randrange(1,H)]) for _ in modes]
        t = 1
        steps = 0
        while True:
            assert 2*k*M*t <= H
            if any(t < x < 2*k*M*t for x in states):
                t *= 2*k*M
            elif any(k*t < x < k*M*t for x in modes):
                t *= M
            else:
                break
            steps += 1
        assert steps <= k + k*k - 2
        totals += 1

print(totals, "formal spectral lists checked, k = 1 through 8.")
print("Signal with four distinct energies. Target unhalved upper bound 0.1.")
print("k  H  log10(K)  sufficient -log10(delta) approximately")
for k in (2,3,4,5,6):
    M = 2*k+14
    H = (2*k)**k * M**(k*k+k-1)
    omega = 40*sqrt(k)*(4+k)*4**(4+k)
    K = 256*sqrt(k)*(8*k*omega)**(k-1) + 120*k*k
    print(k,H,format(log10(K),".3f"),format(H*(log10(K)+1),".4e"))
print("Sufficient thresholds only. This bound gives no improvement at laboratory scales.")
