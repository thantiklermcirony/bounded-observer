"""Finite checks for Computational Sufficiency. Run with Python 3.11+."""
from collections import deque
from itertools import combinations


def distinguish(left, right, read, operations):
    """Shortest common input word with different final readings, or None.

    The reachable state set must be finite, states hashable and operations
    deterministic and total. Encode observable errors as states if needed.
    A pair is deduplicated by Python equality and hashing. Equal states
    must give equal readings and equal successors under each command.
    Tag states explicitly if, for example, True and 1 mean different things.
    An empty tuple means the readings already differ.
    """
    queue = deque([(left, right, ())])
    seen = {frozenset((left, right))}
    while queue:
        a, b, path = queue.popleft()
        if read(a) != read(b):
            return path
        for label, step in operations.items():
            x, y = step(a), step(b)
            pair = frozenset((x, y))
            if x != y and pair not in seen:
                seen.add(pair)
                queue.append((x, y, path + (label,)))
    return None


def saturate(n, threshold, remaining):
    return min(n, threshold + remaining)


def update(kept, threshold, remaining, change):
    """Merge a nonnegative batch or spend one allowed deletion.

    A batch may be exact or capped at the same threshold + remaining.
    Deletion with no allowance is outside the contract.
    """
    if change == -1 and remaining > 0:
        return saturate(max(0, kept - 1), threshold, remaining - 1)
    if change >= 0:
        return saturate(kept + change, threshold, remaining)
    raise ValueError("invalid change")


def check():
    if not __debug__:
        raise RuntimeError("Run without -O so all checks execute.")
    expand = {"insert": lambda n: min(3, n + 1)}
    both = dict(expand, delete=lambda n: max(0, n - 1))
    assert distinguish(0, 1, bool, both) == ()
    assert distinguish(1, 2, bool, expand) is None
    assert distinguish(1, 2, bool, both) == ("delete",)
    assert distinguish(2, 3, bool, both) == ("delete", "delete")
    print("Counts 1 and 2 both read present. One deletion separates them.")
    print("Under insertions alone, they remain indistinguishable.")

    pairs = transitions = 0
    # Independent reference model. The large cap bounds the test graph.
    limit = 22
    for t in range(1, 6):
        for r in range(6):
            def insert(s):
                n, left = s
                return min(n + 1, limit), left

            def delete(s):
                # Unavailable after the last allowance. A self-loop keeps
                # the graph total and can never shorten a separating path.
                n, left = s
                return (max(0, n - 1), left - 1) if left else s

            for a, b in combinations(range(limit + 1), 2):
                word = distinguish((a, r), (b, r), lambda s: s[0] >= t,
                                    {"insert": insert, "delete": delete})
                assert (word is None) == (saturate(a, t, r) == saturate(b, t, r))
                if word is not None:
                    expected = max(0, t - b) if a < t else a - t + 1
                    assert len(word) == expected
                pairs += 1
            for n in range(limit + 1):
                x = saturate(n, t, r)
                if r:
                    assert update(x, t, r, -1) == saturate(max(0, n - 1), t, r - 1)
                    transitions += 1
                for m in range(limit + 1):
                    y = saturate(m, t, r)
                    assert update(x, t, r, y) == saturate(n + m, t, r)
                    transitions += 1
    print(f"Passed {pairs:,} pair checks and {transitions:,} update/merge checks.")


if __name__ == "__main__":
    check()
