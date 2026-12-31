"""Exact exponent checks. An exponent e means exp(2*pi*i*e/M)."""
from itertools import product


def compare(a,c,b,q):
    M = b*q
    h,place = 1,b
    while place < M:
        step = M//(3*place)
        # Controlled S^e acts on the eigenvector for a by adding a*e.
        angles = [((a*(-h*u*step))+(c*u*step)) % M for u in range(3)]
        # The inverse Fourier gate returns digit d if all corrected
        # amplitudes align. The other two outputs cancel by 1+w+w^2=0.
        matches = []
        for d in range(3):
            terms = [(x-d*u*(M//3)) % M for u,x in enumerate(angles)]
            if terms == [0,0,0]:
                matches.append(d)
            else:
                assert set(terms)=={0,M//3,2*M//3}
        assert len(matches) == 1
        h += place*matches[0]
        place *= 3
        assert (c-a*h) % place == 0
    return h


def check(r,t):
    b,q = 3**r,3**t
    M = b*q
    H = range(1,M,b)
    hist = [0]*q
    for a,c in product(H,repeat=2):
        h = compare(a,c,b,q)
        assert h in H and h == (pow(a,-1,M)*c)%M
        hist[(h-1)//b] += 1
    assert set(hist) == {q}
    # Check phase transport on coordinate amplitudes of v_c -> v_gc.
    for g in H:
        image = [(i*pow(g,-1,q)) % q for i in range(q)]
        assert sorted(image)==list(range(q))
        for i,l in enumerate(image):
            assert (i-g*l)%q==0
            for c in H:
                assert (-c*i+(i-g*l)+g*c*l)%M==0
    # Verify wrapped shift multiplication on the eigenstates.
    for e in range(-2*q,2*q+1):
        for i in range(q):
            wrap,l = divmod(i+e,q)
            for a in H:
                assert (-a*i+q*wrap -a*e+a*l)%M == 0
    print(f"b={b:2} q={q:3} comparisons={q*q:5} outcomes={q:3} equal-sized cells, {t} ternary probes")


if __name__ == "__main__":
    for case in [(1,1),(1,2),(2,2),(1,3),(3,3),(1,4)]:
        check(*case)
    print("b=3 q=3. Rows a=1,4,7. Columns c=1,4,7. Result h.")
    for a in [1,4,7]:
        print(*(compare(a,c,3,3) for c in [1,4,7]))
    print("Exact ternary probes, wrapped shifts and preparation corrections passed.")
