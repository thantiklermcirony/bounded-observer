"""R285. A number-conserving physical prefix merge with two-body terms.

Result and conventions
----------------------
For a programmed contact the construction below gives one static
Hamiltonian, not a sequence of externally switched subgates. It uses
one moving fermion in degenerate clock modes and at most two-body terms
in the microscopic fermions. The hardware may be set for each contact.
It implements any nonnegative norm-at-most-one row per surviving charge.
These include ordinary Dicke coefficients, rows normalized by the counts
of paths still in a band, and rows retaining the original denominators
even when paths have been removed. The test is destructive.

Use W store cells and two input cells v,w. A cell is a low orbital A at
energy 1 and a high orbital B at energy 3, with pair creator A^dagger
B^dagger. For the input the two cells are (A0,B1) and (A1,B0). Their
product has positive sign in order A0,A1,B0,B1. The store code C_s fills
the first s cells, leaving the rest empty, for 0<=s<=W. Thus its charge
width is W pairs and its logical dimension is W+1 although the physical
encoding uses 2W orbitals. Place a definite s0 pairs in it at the start.
After m accepted contacts s=s0+total input pairs-m.

Let D_k be the normalized local triplet ray with k pairs. The pass map
on C_s tensor D_k sends it to C_t with coefficient row[t,k], t=s+k-1.
Entries with invalid s or t vanish. All other local states fail.
At the output of a pass v is full, w is empty, and the clock is in one
fixed final mode. No charge or history label is read from the store.
The first contact starts with a definite charge and no phase reference.

The logical rotations
---------------------
An exchange from source to target through angle theta is the real rotation

    source' = cos(theta) source - sin(theta) target
    target' = sin(theta) source + cos(theta) target

of amplitudes with a pair in exactly one cell and the other cell empty.
It acts as identity elsewhere. First exchange w into v through pi/4.
This packs the middle triplet into 10 and the singlet into 01 up to sign.
At fixed output height t the legal packed alternatives are

    C_(t+1) 00          C_t 10          C_(t-1) 11.

To rotate the first into the middle exchange cell t+1 into v, requiring
w empty, cell t full, cell t+2 empty. To rotate the third into the middle
exchange w into cell t, requiring v full, cell t-1 full, cell t+1 empty.
Store cells here are numbered 1 through W, with sentinel 0 full and W+1
empty. Omit nonexistent exchanges. On the packed code each condition
isolates the indicated edge because of the occupied prefix. It suffices
to condition on the low occupations. These rotations keep every legal
word inside its three-dimensional sector. The singlet is never coupled.
Underflow and overflow stay at 00 and 11. For an unpaired input, the
local differences n_A-n_B are preserved at the completed exchanges, so
the final pattern of one full and one empty cell is impossible.

For row (a,b,c) use angles atan2(a,b) then atan2(c,hypot(a,b)), taking
atan2(0,0)=0. The middle component is now the normalized row amplitude
when the row is nonzero. If its norm is below one, rotate a pass/fail
clock color by acos(norm), selected by cell t full and t+1 empty. A
zero row always fails. These controls are uncomputed. Read only v,w
and the terminal clock. Reject unless v full, w empty, and color pass.
For exactly normalized rows no attenuation stage is needed on reachable
heights. A failed attempt may stop with the current material set aside.
No fresh store is assumed after failure.

Clock compilation with no multi-fermion control terms
-----------------------------------------------------
Put a single fermion in a layered clock with one mode for each color of
each layer, all of energy 2. A forward link from one clock mode to the
next is a clock hop multiplied by either a scalar, an occupation, a
vacancy or one equal-energy single-fermion hop. Thus each term has at
most two creations and two annihilations and preserves bare energy.
The following recipe specifies the complete links used on legal data.

1. Route each spectator control bit n coherently by updating the clock
   color with n. Add the occupations of the two exchanging cells to two
   mod-three counters separately for A and B. Each update uses the two
   coefficients n and 1-n on the corresponding branches.
2. If controls agree and both counts equal one, pack A then B into the
   target cell. With a fresh color bit, the A map is

       |0> n_At + |1> A_t^dagger A_s .

   The second term marks an A moved from the source. Likewise for B.
   The two packed orientations have identical physical occupancies.
   Apply the desired real rotation to the colors for both-moved and
   neither-moved, fixing the two mixed orientations. Undo both packs by
   their adjoints. Their reverse maps are isometric on the packed image
   since both orientations were available. The product of the two moves
   is (B_t^dagger B_s)(A_t^dagger A_s) = A_t^dagger B_t^dagger B_s A_s.
   This gives the specified sign even with intervening occupied modes.
   Inactive branches take identity hops throughout.
3. Undo the count and control updates in reverse. Both totals and all
   spectators were preserved. An attenuation uses only control routing,
   a clock color rotation and inverse routing.

The clock costs at most 13 links plus two per spectator per exchange,
and five per attenuation. Thus J<=43 W+18 links suffice using O(W+1)
degenerate modes. At most 8 control patterns, 9 count pairs and 4
orientations occur per exchange layer, with a separate binary flag in
the attenuation stages. These are transient quantum registers. On pass
only the charge code survives to the next contact. A known program index
can be classical. Programmed couplings, arrival synchronization, timed
harvest, detectors and their records are required, and have not been
optimized. No assumption of spatial nearest-neighbor couplings is made.

Let V_l be the entire forward link between layers l and l+1. From the
initial embedding E_0, let E_(l+1)=V_l E_l. The inverse checks above give
V_l^* E_(l+1)=E_l. This is needed even where V_l is not unitary off the
code. Layer tags make the embeddings orthogonal. Use the fixed generator

    H = H_bare + sum_l sqrt((l+1)(J-l)) (V_l+V_l^*)/4 .

On the legal histories its interaction is the symmetric J-spin-half
restriction of sum X_i/4 by counting single flips. In time 2 pi the
clock transfers to the last layer with phase (-i)^J. Integer bare
energies give identity at that time. This needs no oscillator coherent
across charge sectors. The interaction strength grows with J at fixed
duration. One can slow the transfer instead. As with any finite coherent
clock one must read at the specified time or explicitly price failures.

An exact N-contact reader can use W=2N-2 between contacts with s0=N-1.
At the last contact temporarily prepend one filled cell and append one
empty cell, so s increases by one and the last possible extreme is not
lost. Both are fixed fresh states and no charge memory is required after
readout. Equivalently grow the store this way at every step for width
2m after step m<N. The fixed-band examples below instead keep the same
W throughout and explicitly test the two different normalizations.
"""

from math import acos, atan2, comb, cos, hypot, pi, sin, sqrt

import numpy as np


def route(controls):
    # Spectator index is a zero-based cell, or None for a fixed sentinel.
    controls = [(2*j, b) for j, b in controls if j is not None]
    links = [("add", 0, mode, 1 << j) for j, (mode, _) in enumerate(controls)]
    wanted = sum(b << j for j, (_, b) in enumerate(controls))
    return links, wanted


def invert(links):
    return [(op, *data, -sign) for op, *data, sign in reversed(links)]


def exchange(src, dst, theta, controls=()):
    gates, wanted = route(controls)
    gates += [("add", 1+r, 2*j+r, 1) for j in (src, dst) for r in (0, 1)]
    gates += [("pack", wanted, 2*src+r, 2*dst+r, 1) for r in (0, 1)]
    return gates + [("turn", wanted, theta)] + invert(gates)


def program(rows):
    width = len(rows)-1
    v, w = width, width+1

    def cell(j):
        return j-1 if 1 <= j <= width else None

    links = exchange(w, v, pi/4)
    for t, (a, b, c) in enumerate(rows):
        assert min(a, b, c) >= 0 and hypot(a, b, c) <= 1+1e-13
        if t < width:
            links += exchange(t, v, atan2(a, b),
                              [(w, 0), (cell(t), 1), (cell(t+2), 0)])
        else:
            assert a == 0
        if t > 0:
            links += exchange(w, t-1, atan2(c, hypot(a, b)),
                              [(v, 1), (cell(t-1), 1), (cell(t+1), 0)])
        else:
            assert c == 0
    for t, row in enumerate(rows):
        # Keep even zero-angle slots so the clock depth is independent
        # of roundoff at unit norm.
        norm = min(1.0, hypot(*row))
        g, want = route([(cell(t), 1), (cell(t+1), 0)])
        links += g + [("flag", want, acos(norm))] + invert(g)
    assert len(links) <= 43*width+18
    return links


def transfer(mask, src, dst):
    assert src % 2 == dst % 2  # The physical hop stays in one energy group.
    assert (mask >> src) & 1 and not (mask >> dst) & 1
    crossed = (mask >> (min(src, dst)+1)) & ((1 << (abs(dst-src)-1))-1)
    return mask ^ (1 << src) ^ (1 << dst), (-1)**crossed.bit_count()


def step(link, node, reverse):
    # A node is (Fock mask, spectator bits, A count, B count, orientation, flag).
    mask, pat, a, b, orient, flag = node
    op, want, *rest = link
    if op == "add":
        mode, change = rest
        if (mask >> mode) & 1:
            tag = list(node)
            if want == 0:
                tag[1] ^= abs(change)
            else:
                tag[want+1] = (tag[want+1] + change*(-1 if reverse else 1)) % 3
            node = tuple(tag)
        yield node, 1
        return
    if want != pat or (op != "flag" and (a != 1 or b != 1)):
        yield node, 1
        return
    if op == "pack":
        src, dst, direction = rest
        bit = 1 << (src % 2)
        undo = (direction < 0) ^ reverse
        if undo:
            if orient & bit and mask >> dst & 1 and not mask >> src & 1:
                out, sign = transfer(mask, dst, src)
                yield (out, pat, a, b, orient ^ bit, flag), sign
            elif not orient & bit and mask >> dst & 1:
                yield node, 1
        elif not orient & bit:
            if mask >> dst & 1:
                yield node, 1
            if mask >> src & 1 and not mask >> dst & 1:
                out, sign = transfer(mask, src, dst)
                yield (out, pat, a, b, orient ^ bit, flag), sign
        return
    theta = rest[0]*(-1 if reverse else 1)
    if op == "flag":
        yield node, cos(theta)
        yield (*node[:-1], flag ^ 1), (1-2*flag)*sin(theta)
    elif orient in (0, 3):
        yield node, cos(theta)
        yield (*node[:-2], 3-orient, flag), (1 if orient else -1)*sin(theta)
    else:
        yield node, 1


def apply(link, state, reverse=False):
    out = {}
    for key, row in state.items():
        for k, w in step(link, key, reverse):
            if w:
                out[k] = out.get(k, 0) + w*row
    return out


def close(x, y):
    np.testing.assert_allclose(x, y, atol=3e-12, rtol=0)


def compile_test(rows):
    width = len(rows)-1
    size = 16*(width+1)
    shift = 2*width
    data = {}
    start = np.eye(size)
    for j in range(size):
        s, raw = divmod(j, 16)
        mask = ((1 << (2*s))-1) | (raw << shift)
        data[mask, 0, 0, 0, 0, 0] = start[j]
    links = program(rows)
    for link in links:
        nxt = apply(link, data)
        back = apply(link, nxt, True)
        err = max(np.max(np.abs(data.get(k, 0)-back.get(k, 0)))
                  for k in data.keys() | back.keys())
        assert err < 3e-12
        data = nxt
    states = np.stack(list(data.values()))
    close(states.T @ states, start)
    passed = np.zeros((width+1, size))
    for (mask, pat, a, b, orient, flag), amps in data.items():
        assert not (pat or a or b or orient)
        if not flag and mask >> shift == 3:
            store = mask & ((1 << shift)-1)
            slot = store.bit_count()//2
            assert store == (1 << (2*slot))-1
            passed[slot] += amps
    target = np.zeros_like(passed)
    for t, row in enumerate(rows):
        for k, words in enumerate(((0,), (3, 12), (15,))):
            s = t+1-k
            if 0 <= s <= width:
                for raw in words:
                    target[t, 16*s+raw] = row[k]/sqrt(len(words))
    close(passed, target)
    return passed.reshape(width+1, width+1, 16), len(links)


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def sequence(width, n, local):
    initial = width//2
    counts = np.eye(width+1, dtype=int)[:, initial]
    state = counts[:, None].astype(float)
    offset = initial
    links = 0
    for m in range(1, n+1):
        if local == "grow":
            width += 2
            initial += 1
            counts = np.pad(counts, 1)
            state = np.pad(state, ((1, 1), (0, 0)))
        new = 2*counts.copy()
        new[1:] += counts[:-1]
        new[:-1] += counts[1:]
        before, after = counts, new
        if local != "band":
            before = [choose(2*m-2, m-1+t-initial) for t in range(width+1)]
            after = [choose(2*m, m+t-initial) for t in range(width+1)]
        rows = np.zeros((width+1, 3))
        for t in range(width+1):
            z = after[t]
            for k in range(3):
                s = t+1-k
                if z and 0 <= s <= width:
                    rows[t, k] = sqrt(comb(2, k)*before[s]/z)
        merge, depth = compile_test(rows)
        links = max(links, depth)
        col = merge[:, :, [0, 3, 12, 15]]
        state = np.einsum("tsk,sh->thk", col, state).reshape(width+1, -1)
        counts = new
    # Independent enumeration of legal prefixes on all paired histories.
    total = np.arange(4**n)
    heights = np.full(4**n, offset)
    ok = np.ones(4**n, dtype=bool)
    for j in reversed(range(n)):
        heights += np.array([-1, 0, 0, 1])[(total >> (2*j)) % 4]
        if local != "grow":
            ok &= (heights >= 0) & (heights <= width)
    heights += initial-offset
    expected = np.zeros_like(state)
    for t in range(width+1):
        valid = ok & (heights == t)
        assert valid.sum() == counts[t]
        if counts[t]:
            expected[t, valid] = 1/sqrt(after[t])
    close(state, expected)
    prob = np.sum((state.sum(axis=1)/2**n)**2)
    if local == "grow":
        close(state @ state.T, np.eye(2*n+1))
        close(prob, 1)
    print(f"{local:5}  N={n}  final W={width}  max links={links:3}  "
          f"legal words={int(ok.sum())}/{4**n}  ideal pass={prob:.9f}")
    return links


def clock(depth):
    k = np.arange(depth)
    h = np.diag(np.sqrt((k+1)*(depth-k))/4, 1)
    e, v = np.linalg.eigh(h+h.T)
    end = v @ (np.exp(-2j*pi*e)*v[0])
    close(end, np.eye(depth+1)[-1]*(-1j)**depth)


if __name__ == "__main__":
    for kind in ("band", "full", "grow"):
        clock(sequence(0 if kind == "grow" else 3, 3 if kind == "grow" else 5, kind))
    print("All raw columns, signed transfers, link inverses and clock arrivals passed.")
