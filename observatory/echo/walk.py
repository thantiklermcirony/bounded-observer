"""Finite echo demonstration. The integer pairs are complex numerators.

Each step contributes a factor d to the common denominator. Uniform launch
and detection contribute one more d in total. All graphs are undirected.
"""
from collections import Counter
from fractions import Fraction as F

# 0..7 = X0..X7, 8..11 = Y0..Y3, 12 = A, 13 = B.
ROWS = ((0, 1, 2, 3), (0, 1, 4, 5), (4, 5, 6, 7), (2, 3, 6, 7))
EDGES = ((0, 1), (2, 6), (3, 7), (4, 5), (8, 12), (9, 12), (10, 13), (11, 13))
EDGES += tuple((x, y) for y, row in enumerate(ROWS, 8) for x in row)


class Walk:
    def __init__(self, n, edges, d):
        self.n = n
        self.d = d
        self.edges = tuple(edges)
        self.neighbours = [[] for _ in range(n)]
        for a, b in sorted(edges):
            if not 0 <= a < b < n or b in self.neighbours[a]:
                raise ValueError("Each ordinary link must occur once, smaller endpoint first.")
            self.neighbours[a].append(b)
            self.neighbours[b].append(a)
        if any(len(row) > d for row in self.neighbours):
            raise ValueError("Insufficient doors.")
        self.swap = list(range(n*d))
        self.tags = [None]*(n*d)
        for a, b in edges:
            i = a*d + self.neighbours[a].index(b)
            j = b*d + self.neighbours[b].index(a)
            self.swap[i], self.swap[j] = j, i
            self.tags[i] = self.tags[j] = (a, b)

    def step(self, wave, tag=None):
        d = self.d
        out = [None]*len(wave)
        for i in range(0, len(wave), d):
            r, s = (2*sum(column) for column in zip(*wave[i:i+d]))
            for j in range(i, i+d):
                a, b = wave[j]
                u, v = r-d*a, s-d*b
                if tag is not None and self.tags[j] == tag:
                    u, v = -v, u
                out[self.swap[j]] = (u, v)
        return out

    def returns(self, root, last, door=None, tag=None):
        """Return one matrix column, or the scalar uniform-mode numerator."""
        start = root*self.d
        wave = [(0, 0)]*(self.n*self.d)
        for i in range(self.d):
            wave[start+i] = (int(door is None or door == i), 0)
        for t in range(last+1):
            local = wave[start:start+self.d]
            yield tuple(map(sum, zip(*local))) if door is None else tuple(local)
            if t < last:
                wave = self.step(wave, tag)

    def scan(self, root):
        """Only observed differences enter the onset estimate for each tag."""
        limit = 2*self.n
        clean = list(self.returns(root, limit))
        for link in self.edges:
            tagged = self.returns(root, limit, tag=link)
            first = next((t for t, (a, b) in enumerate(zip(clean, tagged)) if a != b), None)
            yield link, first

    def differences(self, root, tag, last):
        """Largest absolute component of each normalised complex change."""
        clean = self.returns(root, last)
        marked = self.returns(root, last, tag=tag)
        for t, (a, b) in enumerate(zip(clean, marked)):
            yield F(max(abs(x-y) for x, y in zip(a, b)), self.d**(t+1))

    def classical(self, root, tag, last):
        """Count classical paths returning after having traversed the tag."""
        paths = {(root, False): 1}
        for _ in range(last):
            out = Counter()
            for (i, seen), count in paths.items():
                for j in self.neighbours[i]:
                    out[j, seen or (min(i,j), max(i,j)) == tag] += count
                out[i, seen] += count*(self.d-len(self.neighbours[i]))
            paths = out
            yield paths[root, True]
