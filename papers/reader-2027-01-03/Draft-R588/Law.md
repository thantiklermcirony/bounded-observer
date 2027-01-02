# Which questions determine the law of motion?

**Bounded Observer R588 · Main theorem · Written proof**  
[Which parity readers suffice?](Readers.md) · [From the law to a map](Maps.md) · [Numerical reconstruction](restore.py) · [Output](restore.txt)

[The previous edition](../Draft-R587/Graph.md) inferred links from measured returns when every bit could change individually and no elementary transition changed more than one. Here we remove both restrictions. Instead of assuming a transverse control at each bit, we ask when **binary questions about the same classical records** suffice to recover the entire finite generator. The distinction between reading a comparison coherently and comparing two stored answers is essential.

## 1. Assumptions and exact statement

Let $S$ be a known finite list of $D$ distinguishable records, each represented by one eigenline, together spanning a closed complex quantum system. Use a fixed time-independent Hermitian $H$ with $\hbar=1$, positive calibrated waits, and instantaneous ideal binary Lüders measurements. The allowed questions $`q:S\to\{0,1\}`$ separate every pair of labels. An answer $b$ filters the state by $\rho\mapsto P_{q=b}\rho P_{q=b}$ without resolving anything further. Assume each starting label can be prepared, for example by conditioning on a complete readout with full support. There are no phase pulses, transverse readouts or measurements of signed energy.

For an unordered pair $s\ne t$, write its signature as the list of **ordinary integer sums**

```math
 \sigma(s,t)=\big(q(s)+q(t)\big)_q .
```

Each entry is 0, 1 or 2. Build the configuration graph from $H_{ts}\ne0$ for distinct labels. The graph and its components are themselves inferred.

**Theorem.** For these questions the following conditions are equivalent.

1. Distinct unordered pairs of different labels have distinct signatures.
2. For every $H$, the full record statistics determine it on each configuration component exactly up to the following operations, separately on each component.
   * Choose an arbitrary phase for each label.
   * Add a common scalar energy.
   * Optionally replace $H$ by $-\overline H$ in the label basis.

The bar is entrywise conjugation. Energy reflection with conjugation preserves forward-wait probabilities. It need not preserve a separately calibrated work sign. Disconnected components cannot interfere under the allowed instruments. The result makes no assumptions on transition magnitudes, energy gaps, degeneracy, sparsity, geometry or tensor factors. The rank-one completeness, the clock, the preparations and the instruments remain real assumptions.

All claims of exact determination concern probabilities known exactly. Section 6 gives a finite list of settings for each finite dimension. The list can be extremely large.

## 2. Selecting an interference term in recorded data

In matrix units, the unnormalized outcome map for answer zero keeps entries with signature entry 0, and the one map keeps entries with 2. Subtract both outcome maps from the identity channel to keep entries with 1. Their product over the questions for a particular signature isolates the two entries $(s,t),(t,s)$ precisely under condition 1. No diagonal entry can have that signature. Denote this projection by $Q_{s,t}$.

The filters are implemented by linear combinations of measured branch probabilities in separate schedules. An identity means omitting the measurement. A specified outcome uses its **joint probability**, without renormalization. A negative coefficient is a subtraction after the trials. The same filter identity can be applied repeatedly, expanding the product by linearity. [Parity readers](Readers.md) give a particularly simple realization.

Write $K=-iH$, so $K^\dagger=-K$ and $L(X)=KX-XK$. Let $K_{vv}=i w_v$ for real $w_v$. For an ordered list of waits between filters, take the mixed first derivative in every wait at zero. This replaces each wait by one $L$. The second-order transition probability between different complete labels first gives $|K_{vu}|^2$, including exact zeros.

## 3. Following one end of a coherence

Choose an anchor $r$ and a closed walk $r=v_0,v_1,\ldots,v_m=r$ with no internal visit to $r$. Consecutive vertices are distinct and adjacent. Interior vertices may repeat. Start in $P_r$ and after wait $`j<m`$ filter by $Q_{r,v_j}$. End with the probability of $r$. The mixed derivative equals

```math
 \boxed{2\,\mathrm{Re}\,\prod_{j=1}^m K_{v_j v_{j-1}} .}
```

Indeed after the first filtered step the entry $(v_1,r)$ is $K_{v_1 r}$. With only this entry and its conjugate present, the next filtered step to a different internal vertex multiplies that entry by $K_{v_{j+1}v_j}$. Moving the anchor cannot contribute to the new pair. The final diagonal reads twice the real part. If a step **holds** an internal vertex $v$ by repeating the same filter, the multiplier is instead $i(w_v-w_r)$. This remains true if the diagonal is degenerate.

Immediate consequences follow.

* Go from $r$ to any other vertex $v$ along a simple path, then retrace the path. The product is $(-1)^\ell$ times the product of squared edge magnitudes on a path of length $\ell$. Insert two holds at $v$. Dividing by the original nonzero result gives $-(w_v-w_r)^2$. Thus all pairwise squared diagonal differences within a component are known.
* For any simple cycle its normalized product $z$ of the unit edge phases of $K$ has known real part. Reversing a path of $\ell$ edges conjugates its product and multiplies by $(-1)^\ell$.

## 4. Why the remaining ambiguity is only one reflection per component

The squared differences determine the real numbers $w_v$ up to translation and reflection. For example, set $w_r=0$ and choose a vertex $b$ with $w_b>0$ when there is one after reflection. Then $2w_b w_v=w_b^2+w_v^2-(w_v-w_b)^2$.

Choose a spanning tree and orient its edges away from its root. A diagonal unitary makes every forward tree entry of $K$ positive real. Its reverse is negative real. Each remaining chord is determined by its magnitude and the phase around its fundamental cycle, since all other factors in that cycle are known. These cycles consist of a chord and the unique tree path between its endpoints.

**Nonconstant diagonal.** Choose the orientation of the diagonal once. For any fundamental cycle there is a walk measuring its imaginary part. If two cycle vertices have different diagonal values, start at one and insert one hold at the other. The product acquires the known imaginary factor. Otherwise choose a shortest path from the cycle to a vertex with a different value. Start the cycle away from the attachment vertex. At the attachment take that path out and back, inserting one hold at its far end. The path avoids the anchor and contributes a known nonzero real multiplier in addition to the imaginary factor. Therefore all cycle phases follow. Reversing the diagonal choice conjugates them all.

**Constant diagonal.** A single real part leaves two choices for each nonreal cycle phase. For two distinct fundamental cycles their intersection is empty, one vertex, or a tree path. This follows because their tree paths intersect in a connected path whenever they meet and the chords are distinct.

* In the disjoint case use the shortest connecting path between the cycles, go around one cycle, detour round the second via the connector at its attachment, and return along the connector. Choose the anchor on the first cycle away from the attachment. The connector contributes only a known real factor. The same construction works for a single common vertex with no connector.
* When they share an edge path, orient them oppositely on that path. Erasing the common path leaves one simple cycle. The removed factors in the product were known signs times squared magnitudes.

These walks give the real part of the product of the two normalized phases in the chosen orientations. Reversal costs only known signs and conjugation. Since $`\mathrm{Re}(z z')=\mathrm{Re}\, z\,\mathrm{Re}\, z'-\mathrm{Im}\, z\,\mathrm{Im}\, z'`$, all pairwise products of imaginary parts in fixed orientations follow. Fix the sign of any one nonzero imaginary part to recover all others. If none exists there is nothing to choose. Thus at most one simultaneous conjugation of $K$ survives. Trees and one-vertex components obey the same statement without cycle tests.

The reconstructed $iK$ is $H$ up to exactly the operations in section 1. They really preserve every allowed record. Diagonal phases commute with each filter. A scalar cancels out of conjugation. Replacing $K$ by $\overline K$ conjugates the entire experiment, including branches, and the final probabilities are real.

## 5. Why a collision destroys the guarantee

Two different pairs with the same signature must be disjoint since the questions separate labels. Place the four labels at the corners of a binary square with the colliding pairs as opposite corners. For every question both diagonals have the same sum. Its restriction is constant, a row bit or a column bit, possibly complemented. Thus every available instrument on the four labels is trivial or acts on one of the two binary coordinates alone.

Isolate this square as a component and set $A=X+Z,\ B=X+2Z$. Compare

$$
 H_+=A\otimes I+I\otimes B,\qquad
 H_-=-A\otimes I+I\otimes B .
$$

Use the same diagonal motion elsewhere. From any complete starting label each branch on the square stays a product. Conjugating the first factor alone gives identical probabilities for every adaptive schedule. Yet the change of the diagonal values reverses just one of the two slopes, impossible with diagonal phases, a common shift and simultaneous reflection on this connected component. This proves necessity. The obstructing square is connected. If other labels exist the example isolates that square. [For parity questions](Readers.md) we distinguish exact recovery from uniform stability when the full graph is required to be connected.

## 6. Why finitely many positive delays suffice

Each mixed derivative here is read from a finite sum of exponentials in the waiting times. In each variable at most $D^2$ distinct real frequencies occur, from the energy differences. Choose positive $u,v$ with irrational ratio. For each wait use all times $pu+qv$ with $0\le p,q<2D^2$ integers. Zero means consecutive operations with no drift.

Two candidate functions of one variable differ by at most $2D^2$ distinct exponentials. Their phase pairs $(e^{i\omega u},e^{i\omega v})$ are distinct for distinct frequencies. Group by first phase and use Vandermonde independence in $p$, then separate each group by Vandermonde independence in $q$. A difference vanishing on this grid vanishes everywhere. Apply one variable at a time to the full product grid. All derivatives in the proof are thereby unique. One can sample all schedules of the indicated lengths, or choose them once the nonzero edges are known. All walks above have length at most $4D+2$ counting holds. No unbounded search over walk length is required.

This argument identifies a unique continuous function from ideal compatible data. It supplies no uniform conditioning over unbounded energies. Finite noisy records can be arbitrarily close for distinct very fast oscillations. [The finite experiment](Experiment.md) tests a specified pair of alternatives directly. The [independent reconstruction](restore.py) checks the algebraic inversion from mixed derivatives, including signs and exact zeros, rather than simulating every point of the exponential grid.

## 7. Scope and prior work

[Schirmer and Oi](https://arxiv.org/abs/0902.3434) analyse Hamiltonian estimation in a fixed basis, including phase and inversion ambiguities. Gauge-invariant phases in quantum transport are studied by [Zimborás and colleagues](https://arxiv.org/abs/1208.4049). [R586](../Draft-R586/Thermal.md) used strong spectral resolution and an extra type of coherent intervention. The present question is which families of **diagonal Lüders instruments** identify every generator, including those with accidental equalities. No literature priority or empirical universality claim is made.
