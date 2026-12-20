"""Exact checks of the proposed sharpness examples. Run with Python 3.9+.

The enumeration verifies these examples, not the upper bound for all alphabets.
Lengths count the letters of w, not the longer loop e w* e w e used to test it.
"""

from collections import deque
from fractions import Fraction


def first_defect(n, t):
    """Search the chain example without using the predicted length as a limit."""
    # Basis vectors form layers of size t. The last layer may be shorter.
    # Each generator is a partial permutation. -1 represents the zero vector.
    forward = tuple(i + t if i + t < n else -1 for i in range(n))
    back = tuple(i - t if i >= t else -1 for i in range(n))
    record = tuple(i if i < t else -1 for i in range(n))
    generators = [forward, back, record]
    if n % t == 0:
        # A full last layer needs one extra operation to distinguish its lanes.
        generators.append(tuple(i if i == n - t else -1 for i in range(n)))

    # Equal restrictions to the first layer stay equal under left multiplication.
    # Breadth-first search can therefore merge them without missing a shorter word.
    start = tuple(range(t))
    queue = deque([(start, 0)])
    seen = {start}
    while queue:
        image, length = queue.popleft()
        # For e w e, the squared Frobenius norm counts surviving columns and
        # the trace counts fixed columns. Both are exact integers here.
        surviving = sum(0 <= j < t for j in image)
        fixed = sum(i == j for i, j in enumerate(image))
        defect = t * surviving - fixed * fixed
        if defect:
            return length, defect
        for gen in generators:
            nxt = tuple(gen[j] if j >= 0 else -1 for j in image)
            if nxt not in seen:
                seen.add(nxt)
                queue.append((nxt, length + 1))
    raise AssertionError(("No distinguishing trip", n, t))


def duplicated_qubit():
    # Q(a) = a tensor I_2, with e projecting onto the first two coordinates.
    # Check scalar compression on a complex-linear basis of all accessible trips.
    def check(a):
        q = [[a[i // 2][j // 2] if i % 2 == j % 2 else 0
              for j in range(4)] for i in range(4)]
        trace = q[0][0] + q[1][1]
        norm2 = sum(q[i][j] ** 2 for i in range(2) for j in range(2))
        if 2 * norm2 != trace ** 2 or trace != 2 * a[0][0]:
            raise AssertionError(("Compression failed", a))
        return Fraction(trace, 2)

    for row in range(2):
        for col in range(2):
            check([[int((i, j) == (row, col)) for j in range(2)] for i in range(2)])
    half = Fraction(1, 2)
    if check([[half, half], [half, half]]) != half:
        raise AssertionError("Wrong chance for the plus projection")


if __name__ == "__main__":
    cases = 0
    longest = 0
    for n in range(2, 41):
        for t in range(2, n + 1):
            r, s = divmod(n, t)
            expected = (2 * r, s * (t - s)) if s else (2 * r - 1, t - 1)
            observed = first_defect(n, t)
            if observed != expected:
                raise AssertionError((n, t, observed, expected))
            cases += 1
            longest = max(longest, observed[0])
    print(f"PASS  {cases} chains, 2 <= t <= n <= 40. Longest first witness: {longest}.")
    duplicated_qubit()
    print("PASS  Duplicated qubit. Four matrix units checked. Plus projection chance = 1/2.")
