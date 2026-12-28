# Can a passing signal change the geometry we measure?

**Daniel John Murray · Bounded Observer · R354 · 29 December 2026 · Research draft**

[Guide](README.md) · [Technical construction](Surface.md) · [Moving signal](Motion.md) · [Reader](Reader.md) · [Checks](Checks.md)

## 1. A question for someone inside

Imagine carrying an arrow around a closed route, keeping it straight at every step. You get home and find that the arrow has turned. Repeat the walk after a signal has passed. Can the two turns be different even if the shortest paths between your old landmarks have exactly the same number of steps?

**Yes.** We construct a finite surface on which one moving signal changes how the triangles meet. On the affected layer the second walk differs by a sixth of a full turn. An observer can keep evidence of this even after the signal and the triangles return home.

The distinction matters for any attempt to infer the shape of a world from inside it. An exact angular response can coexist with a failed prediction about distance. The signal in our construction carries a conserved count. Its identification with energy would need an additional argument.

## 2. A local exchange fixes the sign

Start with a closed oriented triangulated surface. Insert a hub per face and join it to the corners. Replace each original edge joining two tips by a link between its two adjacent hubs. In each resulting patch subdivide one of its two triangles with a new marker joined to its three corners. The tip touching that marker is its address.

Let a signal at tip $u$ exchange addresses with the marker at $v$. The marker gains contact with $u$ and loses contact with $v$. Write $m=6-d$ at a vertex with $d$ neighbours. The changes at $u,v$ are $-1,+1$, exactly the changes of signal occupancy.

Use $k$ copies with matching sites. A hop changes one marker in one copy. Sum $m$ over a region in each copy and call the results $M_\ell$. Let $N$ count the signal there. Every allowed hop preserves

$$
G=\sum_{\ell=1}^k M_\ell-N.
$$

The local exchange is a premise. Global conservation alone also allows the marker to stay put or to travel with the signal. Those alternatives give zero or reversed response.

## 3. The rule survives a quantum wave

Give all configurations a basis state. Allow a Hermitian matrix $H$ to connect them only by the permitted exchanges. Then the diagonal operator $G$ commutes with $H$. Each matrix entry of the commutator is a transition amplitude times a change of $G$, and every such product vanishes.

The result holds throughout the motion $U(t)=\exp(-itH)$. Assume further that the input and the dynamics are symmetric under permutations taking any layer to any other. Their expected changes are equal, so

$$
\Delta\langle M_\ell\rangle=\Delta\langle N\rangle/k.
$$

A single observation can give one whole unit on a single layer. The fraction belongs to an average. The sum over layers obeys the constraint without an averaging assumption.

Glue equilateral triangles of unit side. This adds a ruler and angles. Transport around a vertex then turns an arrow through $(6-d)\pi/3$ modulo a full turn. Internal circuits cancel in pairs, giving the enclosed sum on a boundary [1]. This interpretation requires the supplied geometry. The integer rule came first.

## 4. Solve the motion on individual links

Take a route of $L$ links and give the signal $L$ two-state tags. At step $j$ exactly $j$ tags are occupied and a word of length $j$ says which layer changed at each link behind the signal. A forward hop takes any free tag and selects any layer. A backward hop frees any occupied tag and undoes the last marker change.

Every configuration has $j$ backward and $k(L-j)$ forward neighbours. Give every link the same coupling $g$. With $`a=g\sqrt{k}\,t`$, the amplitude at each configuration reached from the blank start is

$$
\psi_j=(\cos a)^{L-j}(-i\sin a/\sqrt k)^j.
$$

Differentiate. The result multiplied by $i$ is exactly the sum of neighbouring amplitudes times $g$. The initial values are correct, so uniqueness gives the full evolution. Lean checks this argument including the graph counts at unit coupling. Scaling time supplies $g$.

At $T=\pi/(2g\sqrt{k})$ the signal arrives with certainty. All $k^L$ terminal words have equal amplitude. Untouched, it returns perfectly at $2T$. This uses a known transfer mechanism [2] with a changing surface attached to the motion.

## 5. Which evidence survives a return?

At arrival let a reader take a record $r_w$ for each possible word $w$. Assume unit vectors, no switching of words and no further interaction. Run the same motion for another $T$. The matrix is symmetric, so the amplitude to go home from each word equals the corresponding outward amplitude. The probability of returning is

```math
P=\left\|k^{-L}\sum_w r_w\right\|^2.
```

With two layers, storing which layer changed at each of four cuts gives sixteen equally likely orthogonal records. Hence $P=1/16$. Keeping only the total across layers leaves $P=1$ if no relative phase is added.

A third reader retains a direction from one layer. Its alternatives make an angle of $60$ degrees, with overlap $1/2$. The mean of the two unit vectors has squared length $3/4$. Four separate readers give $(3/4)^4=81/256$.

This is a finite example of path information and interference [3]. Phases alone can suppress a return. A missed return cannot establish that anyone acquired a readable memory.

## 6. Include the reader in the motion

Here is a second apparatus. Use $2L$ clock tags and a slot with $k$ internal ports at each link. During the first $L$ stages the signal moves out. A Fourier transform of a blank port chooses the changed layer coherently. During the last $L$ stages it moves back. Copy the chosen information to the reader, restore the marker and recombine the slot by the inverse transform.

Let $W_j$ be the product of the first $j$ operations, with $W_0=I$. For occupied tag set $S$ change the memory basis by $W_{|S|}$. Conjugating the sum of independent clock flips by this basis change gives a fixed Hamiltonian. Adding any tag executes exactly the next operation. Removing one undoes it.

At $\pi/(2g)$ all clock tags are full. The signal has come home and every marker is restored. Ask whether all internal ports are blank. The first Fourier column and inverse row give the same average as on page 5.

**Position now returns with certainty.** The measurable cost has moved into the internal ports. The design still needs clock resources, preparation and a time to read the result.

## 7. The distance prediction fails

Make a sphere from rings of $W$ sites with triangular bands and two caps. Move the signal along a column. Draw a loop around the departure end between two rings, using the midpoints of edges crossing the boundary. For the cells that straddle the cut, either exclude all their markers from the interior or include them all. Keep each convention fixed.

In both surveys the interior loses one unit on the changed layer. An arrow comes back turned by an extra $-60$ degrees. Yet the first loop gains one segment and the second loses one. The number of steps between any original sites and hubs stays exactly fixed. A marker cannot shorten a path since all its neighbours are already joined.

Allow travel through the triangles as well. On these tubes the area within a given distance of the pole grows linearly on the macroscopic interior scale. Doubling that distance doubles the limiting area. A flat cone measured from its apex would give four times the area.

This rules out the proposed cone at that pole in this family. Other families and other distance questions remain open.

## 8. The missing physical identification

A separate test asks if the neighbour count tracks the full local energy of a scalar wave with half the link contribution assigned to each end. On a triangulated sphere with 176 vertices the answer can reverse. A vertex of degree ten has energy above $1.7145$ while one of degree eleven lies below $1.6981$ in the same units. Integer residual checks certify both bounds.

**The next test** is whether a single dynamics makes different forms of energy produce the same change in what other signals can measure. It must explain how observers build their own clocks and records under those dynamics. Choosing a conserved token for each desired effect would leave this unexplained.

The study includes five Lean modules and separate written proofs, calculations and counterexamples. These are conditional results in finite models. No physical measurement is reported.

[1] T. Regge, [General relativity without coordinates](https://doi.org/10.1007/BF02733251) (1961).

[2] M. Christandl et al., [Perfect state transfer in quantum spin networks](https://arxiv.org/abs/quant-ph/0309131) (2004).

[3] E. Bagan et al., [Duality games and operational duality relations](https://arxiv.org/abs/1708.03968) (2017 preprint).
