# A fixed reader can reverse every step using a line of bits

[R89 overview](../README.md) · [Finite history theorem](../../R88/Horizon/README.md) · [Original construction](../../R88/Sharp/Sharp.lean) · [Python check](check.py) · [Results](results.txt)

The machine displays one bit. A command clears it to zero or flips it. Either starting bit and every sequence of up to $h$ commands must work. At each step the full internal update for the supplied command is reversible. There is no free outlet for old information.

**A reader at one end of a binary line can keep up at one command every two layers.** The first answer arrives in one layer. Under the assumptions below both this timing and the $h+1$ bits used are optimal. With nonlinear local operations, the storage per command can be brought arbitrarily close to the Fibonacci limit of about 0.69424 bits, at a cost in circuit complexity.

## 1 · Moving the reader and moving the memory

Number the sites from zero. A layer of disjoint nearest-neighbor gates propagates information by at most one edge. A read-only command $c$ is 0 for clear and 1 for flip. On a fresh neighbor $y=0$ the reversible gate

$$
(x,y)\mapsto(x,\ y\oplus[c(1-x)])
$$

puts the next visible bit at the next site and retains the old bit in place. Supplying the successive commands **at the moving head** allows one step per layer. This uses a moving choice of active bond, or a supplied local mechanism for activating it.

A remote user faces a different question. If command $t$ is first available at the origin at time $r_t$, a result at site $t$ that can depend on this choice needs at least $r_t+t$ layers from launch. Take the branch on which the current bit is zero. Both answers are possible. A head moving one site per layer cannot be caught by a new command emitted behind it at the same speed. Pre-positioned commands avoid this obstruction.

If the protocol requires a fresh signal from the previous site $t-1$ to reach the origin before a fresh choice is made there, the return trip followed by delivery to site $t$ takes at least $2t-1$ layers. Over $h$ such rounds the bound is $h^2$. This assumes actual causal feedback on the branch in question. A user who knows the starting bit and predicts every intermediate value need not wait for a return signal.

### A pipeline at a fixed port

Instead use $n=h+1$ binary sites, with site 0 always visible. For $h\ge1$, start with $x$ at the port and zeros elsewhere.

1. Swap the disjoint pairs $(0,1),(2,3),\ldots$ except that the port pair uses $(x,y)\mapsto(y\oplus[c(1-x)],x)$. Read the answer at site 0.
2. Swap the disjoint pairs $(1,2),(3,4),\ldots$. The answer stays put. Until the last command, the next blank arrives at site 1.

Unpaired sites stand still. The two swap layers together advance every bit one position in the cyclic ordering

$$
0,\ 2,\ 4,\ \ldots,\ \text{remaining odd sites in descending order}.
$$

For example with seven sites the order is $0,2,4,6,5,3,1$. This follows by tracking an even site two places to the right and an odd site two to the left, with reflection at the ends. In this order the full action on the word $z$ is

```math
(z_{n-1}\oplus[c(1-z_0)],\,z_0,\ldots,z_{n-2}).
```

Through the first $h$ commands the old last slot is blank. The first answer is ready after one layer and answer $h$ after $2h-1$. Completing the last permutation takes the trailing layer. The next command is no longer guaranteed to work. If the initial bit was 1, a clear at step $h+1$ incorrectly displays 1.

**Program cost.** The circuit can instead carry a preloaded second rail of $n$ command bits on the same sites. Put the first command at site 0, the second at site 1 and the rest in reverse cyclic order, leaving one spare cell. Use the old port command as the control before swapping both rails on the same bonds. Each local gate is now a permutation on two *two-bit sites*. The data never change the command rail. This doubles the storage in this layout and supplies an advance program. The two layer types still require alternation. A local circuit description alone provides no time-independent Hamiltonian clock.

## 2 · Two sharp limits in the binary circuit model

**Bits.** Use classical reversible gates on at most two binary data wires, with wiring and gates fixed for each command. The readout is one wire, or any fixed affine binary function. Every such gate is affine over the two-element field. Indeed, the six invertible two-by-two binary matrices and four translations already give all 24 permutations. The clear command therefore has form $w\mapsto Aw+b$ with $A$ invertible on the entire memory. This argument allows distant gates too.

Take the difference $d$ of the two prepared start states. The linear part $\ell$ of the readout satisfies $\ell(d)=1$ and $\ell(A^t d)=0$ for $1\le t\le h$ by repeated clearing. The $h+1$ vectors $d,Ad,\ldots,A^hd$ are independent. In any nonzero binary relation, apply the inverse power corresponding to the earliest nonzero coefficient, then apply $\ell$. Only that coefficient survives, a contradiction. Thus **at least $h+1$ data bits** are necessary. The fixed port achieves equality. Repetition of the same affine clear map matters. Nonlinear gates or readout, a varying external program, and general two-qubit unitary gates need separate arguments.

**Layers.** Now require exactly one binary wire per site, disjoint nearest-neighbor gates per layer, visible site 0 and consecutive command intervals. Each interval must end with the visible answer. A template may depend on the interval number and current read-only command. It cannot consult any earlier command from outside the counted line or receive a future choice early. No other data wire can enter at the boundary.

Consider the templates for clear. Every interval must touch bond $(0,1)$ at least once, since the preceding all-flip prefix leaves either value possible and site 0 alone can only permute them. Call an interval with just one such touch a single. **Between the unique touches of any two successive singles there must be a touch of $(1,2)$.**

Otherwise, in the first single the two prior values of site 0 are still distinct just before its sole port gate. Clearing needs two distinct local pairs afterward. They remain distinct through the end of that interval because nothing can leave the pair. Both now show zero. Had this command been flip, a pair showing one would also be possible. The next clear thus faces at least three distinct pairs. Through its last port gate there is still no way out, since that gate falls no later than the next single's touch. Three distinct pairs cannot all give one fixed value of site 0. Any subsequent gate acting on site 0 alone only permutes its values.

With $s$ singles among the $h$ intervals, at least $s+2(h-s)$ layers touch the port bond and at least $\max(0,s-1)$ other layers transfer across $(1,2)$. The sum is at least **$2h-1$** on the all-clear schedule. The alternative flip is used to prove what that schedule has to handle. Moving the readout or adding a wire at the port removes a hypothesis of this bound.

## 3 · Why simply deleting unused states can spoil locality

R88 uses the legal words of length $n=h+1$ with no consecutive ones, newest bit first. It completes the specified shift on words ending in a padding zero to a permutation of just those legal words. The binary pipeline works on a larger space. After $h$ commands it reaches exactly the legal words. Every adjacent transition to zero can use clear and every transition to one from zero can use flip. The whole legal set need not stay legal on the following step.

Here is a locality obstruction for **every** completion of that particular padded shift, in the literal word coordinates. Among the legal words, the number with a one at position $j$ is $L_j=F_{j+1}F_{n-j}$, by counting the independent strings on either side of its forced zero neighbors. Use $F_0=0,F_1=1$. A permutation must preserve these counts.

If output position $j\ge1$ cannot be influenced by the old last bit, it always equals old position $j-1$. Indeed, replacing the last bit by zero preserves legality and forces precisely that shift. Therefore $L_j=L_{j-1}$. This requires $2j=n$, since the consecutive Fibonacci ratios $F_{r+1}/F_r$ for $r\ge1$ are distinct by coprimality and the recurrence. All other positions must lie in the causal future of the last bit in **one update**. In the folded line above the old last bit sits at site 1. Even excluding the exceptional position, the required distance is at least $n-3$ for $n\ge4$, since at most one of the two most distant sites is exceptional. This obstructs constant depth for that encoding and full-domain extension. It does not exclude a different representation.

## 4 · A local repair and compression to the limiting rate

Add a guard bit. On $n=h+2$ sites exclude consecutive ones also across the wrap around the cycle. Toggle the old last bit by

$$
c(1-z_0)(1-z_{n-2})
$$

before the rotation. Both its neighbors must be zero, so the toggle is an involution preserving the cyclic constraint. Rotation preserves it too. The last two slots are blank before each of the first $h$ commands. In the folded layout the entire toggle lies in the first four sites. This gives bounded range with a nonlinear gate. There are $F_{n+1}+F_{n-1}$ legal cyclic configurations by splitting on the first bit. At $n=h+2$ this is less than twice the R88 minimum $F_{h+3}$. That state count concerns an invariant subset. The physical array still has $n$ wires.

**Actual bit packing.** Choose any fixed block length $d\ge2$. Pad to $n=dB$ with $B=\max(2,\lceil(h+2)/d\rceil)$. Split the cyclic word in order into $B$ blocks. Fold the **blocks** onto the line in the same order used for bits above. Each stores the rank of its legal first $d-1$ bits and its last bit separately. This takes

$$
r=1+\lceil\log_2 F_{d+1}\rceil
$$

binary wires per block. The visible bit is a fixed local function of the first prefix, or it can be held on an extra wire by reversible copying and uncopying.

* The first and last logical blocks occupy physical sites 0 and 1. Their prefixes supply the two controls for the guarded toggle of the last outgoing bit. On invalid prefix codes suppress the toggle.
* Rotate the outgoing bits between blocks by the two layers of adjacent swaps. All prefixes stay in place.
* Each block now has a new first bit and its old prefix. On legal concatenations recode these $d$ bits as the rank of the new prefix and the new last bit. This partial map is injective. Pair the unused input and output codes in increasing order to make a local permutation.

This takes four parallel layers of bounded-size block gates for fixed $d$. Local computation may be costly. On a binary line each block permutation can be decomposed into neighboring swaps and gates of width at most three, using one restored helper bit per block. To see this, decompose a permutation into transpositions. Walk between the two bit strings along a path changing one bit at a time, then undo all but the last edge in reverse order. Each edge transposition toggles one bit conditioned on a pattern of all other bits. To implement a toggle with at least three controls, split them into a group of two and the remainder. Toggle a helper by the first group's conjunction, toggle the target by the helper and the remainder, then repeat both operations in that order. The helper returns to its old value and the target changes by the entire conjunction. Recurse on the smaller controlled toggles, borrowing an unused wire and restoring it. Adjacent swaps route each gate inside the fixed block or neighboring pair. This gives finite depth depending on $d$ and no uniform efficiency claim in $d$.

For example, through 1,022 commands the two-bit gate minimum is 1,023 bits. Blocks of 64 need 720 data bits, or 736 including the restored helpers. The unrestricted minimum is 711 bits. In general the asymptotic ratio at fixed $d$ is $(r+1)/d$ with helpers. As $d$ increases this tends to $\log_2\varphi$, where $\varphi=(1+\sqrt5)/2$. The [R88 lower bound](../../R88/Horizon/README.md) forces at least this limiting ratio. Thus for every positive storage slack a fixed finite local gate size and depth suffice at all sufficiently long horizons. This statement concerns the memory device with externally supplied commands. It leaves the cost of physical control, the clock, and the command source separate.

Run `python -B check.py` with Python 3.10 or later. The [replay](results.txt) checks finite examples, including unused codewords, several sizes of compressed blocks, the preloaded rail and local gate cases. The general locality and asymptotic arguments are written proofs. All timing here is in circuit layers.
