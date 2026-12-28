# The exact cost of letting an observer intervene

[Guide](README.md) · [Code](ports.py) · [Results](ports.txt) · [Noisy trials](Lab.md)

Let a visible finite system follow a deterministic map $f:X\to X$, with $N=|X|>0$. We require one fixed reversible tick to give the right label for every possible initial label and every time through $T$. Use a separate identical preparation for each tested duration. There is no inspection or disposal of garbage mid-run. Here a slot is a perfectly distinguishable state, or one Hilbert space dimension. Bits of capacity are logarithms to base two.

## 1. Leave it alone

A leaf is a label with no predecessor. Put $A=X\setminus f(X)$ and $l=|A|$.

**Theorem.** Without interventions the minimum total number of slots is

$$
N+Tl .
$$

This allows visible labels to occupy unequal sectors. More precisely the minimum for the sector labeled $y$ is

```math
b_y(T)=\#\{x:f^T(x)=y\}+\sum_{j=0}^{T-1}\#\{x\in A:f^j(x)=y\}.
```

All minima are attained at once. If a common hidden register of dimension $h$ accompanies every label, the minimum $h$ is $\max_y b_y(T)$.

**Lower bound.** Let $U$ be a fixed unitary tick and $v_x$ a normalized launch in sector $x$. The vectors $U^T v_x$ for all $x$, together with $U^j v_a$ for all $a\in A$ and $`j<T`$, are orthonormal. At the same age rewind both vectors to the start. At different ages rewind by the shorter time. A leaf at launch is orthogonal to every positive-age label. Group the vectors according to their required outputs. The linear version only needs injectivity and appropriate linear filters. [Bound.lean](Bound.lean) and [Sector.lean](Sector.lean) prove these dimension bounds.

**Construction.** Pick one incoming arrow for each label with a predecessor. Connect the $l$ remaining sources bijectively to the leaves, making a permutation on $X$. On each added arrow from $x$ to a leaf insert $T$ extra positions carrying labels $f(x),\ldots,f^T(x)$. The original positions still report themselves. A launch at any original position either follows true arrows or enters one of the added strings. It cannot run off that string before the test deadline. The total number of slots saturates the sum of the sector bounds, so each bound is attained. For equal sectors pad with unused fixed points and identify the original positions with one common hidden launch. [Build.lean](Build.lean) verifies the permutation and capacities, including the zero-horizon case.

If $l>0$ no finite reversible room can sustain this exact behavior indefinitely under these requirements. The cost is a bound on dimension. It says nothing about energy needed to prepare unused slots or the complexity of implementing the permutation.

## 2. Give the observer a set of controls

Between ticks the observer may choose any one permutation $p$ from a fixed nonempty set $\mathcal P$ on $X$. Include identity if waiting is allowed. The operation on the device is exactly $p\otimes I_h$. Its control source does not access the hidden register. The desired trajectory is now $x\mapsto f(x)\mapsto p(f(x))$ and so on, tested at the output of every tick for every history. Initial states are $|x\rangle|0\rangle$. Write

$$
b_x(0)=1,\qquad
c_y(t+1)=\sum_{z:f(z)=y} b_z(t),\qquad
b_x(t+1)=\max\left(1,\max_{p\in\mathcal P} c_{p^{-1}x}(t+1)\right).
$$

**The exact minimum of $h$ is $\max_x b_x(T)$.** The result holds even allowing arbitrary quantum unitaries in the device. Its optimum has a classical permutation realization. This extension is a written proof.

**Necessity.** For each visible input $x$ span the hidden states reachable just before a tick after anywhere from zero through $t$ preceding ticks and permitted moves. The dimension is at least $b_x(t)$ by induction. Exact visible output puts the image of each such span inside the required sector. Inputs mapping to the same $y$ come from orthogonal sectors and their images are orthogonal by unitarity, forcing the sum $c_y$. A permitted move carries all these directions to input $p(y)$, without changing hidden coordinates. Distinct choices of move can reuse a span, hence the maximum. The original launch is always available. The last move is only a way of indexing output sizes. It need not actually be made since it preserves the maximum.

**Sufficiency.** All widths are nondecreasing by monotonicity from the all-ones seed. At input $x$ reserve hidden slots numbered from one, with launch one. For each $t=0,\ldots,T-1$, assign images of all previously unassigned input slots through $b_x(t)$ to output $f(x)$. At each output use the lowest unused slots. After this round the allocated outputs at $y$ are precisely the prefix of length $c_y(t+1)$. Every permitted move sends that prefix into one that fits at the next input. No assignment is ever changed. The resulting partial injection extends to a permutation by pairing unused input and output slots. This one tick works for every history. With identity alone the recurrence gives the earlier leaf formula by induction.

For full control and $m=\max_y |f^{-1}(y)|$, the minimum is $m^T$. If the hidden launch is mixed of rank $r$ and common to all inputs, exact success requires success on its support. Starting the recurrence at $r$ and retaining $r$ in place of one multiplies the required width by $r$. A permutation attains this by keeping the initial support index unchanged. Independent fresh environments or control operations that also move hidden states invalidate this model.

## 3. What makes the cost grow exponentially?

For row $x$, a permitted list of children is $f^{-1}(p^{-1}x)$ for one move $p$. Draw arrows from $x$ to all possible children. Group mutually reachable vertices into strongly connected components.

**Criterion.** The maximum width grows exponentially in the sense $2^{\Theta(T)}$ exactly when one permitted list contains at least two children in the parent's own component. Otherwise the cost is polynomial, including constant cost.

If two such children exist they both have paths back. Unroll their lists. After a bounded number of steps the parent width is at least double its previous value, using monotonicity to accommodate unequal path lengths. The trivial upper bound is $\max(1,N)^T$.

For the converse assign degrees to components starting with the sinks. Begin each at zero. For every possible list at a vertex in that component, consider each child outside it. Take that child's component degree plus one if the **same list** has an internal child, otherwise plus zero. The largest of these values and zero is the component degree $d$. Then each row in it is $\Theta((T+1)^d)$.

Indeed in expanding one maximizing list at each step there is at most one continuing internal branch. Its external contributions have degree at most $d-1$ and can accumulate for at most $T$ steps. When it exits, the last list has at most degree $d$ and occurs once. This proves the upper bound by induction. For a maximizing external child alone the lower bound follows from that child's growth. With an internal child, follow a path back to the parent and repeat the list at bounded intervals. Each repetition contributes the external child's width at the remaining horizon. The first fixed fraction of repetitions alone gives the extra power. Paths inside a component transfer the lower bound to all its rows.

**One additional move can suffice.** Any noninjective finite map has a cycle receiving a transient arrow $v\to y$ from outside the cycle. Allow identity and the transposition of $v$ with $y$. In the dependency graph, $y$ has a list containing its cycle predecessor and $v$. Both can return to $y$ by following the cycle backwards, with the swap allowing $v$ to use the same list. This gives exponential growth. For a fixed point with a one-step transient predecessor the width is at least $2^T$. Whether that transposition is locally implementable is a separate question. [The geometry example](Settle.md) has a single-site implementation.

## 4. Exact checks

The script tests 6,315 map and control combinations on one through four labels at horizon three. For 354 small capacity questions it also enumerates candidate permutations until it finds a witness or exhausts them. Examples include linear widths, triangular numbers plus one, Fibonacci growth, and doubling. [Output](ports.txt)

For the binary reset $0,1\mapsto0$ and $T=24$, passive observation requires 25 hidden slots per label. One optional bit flip raises this to **16,777,216**. That is a change from about 4.64 to 24 bits, not millions of bits. No work or heat conversion is assumed.
