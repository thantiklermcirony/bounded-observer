# Paying for an absolute warning time

**Daniel John Murray · Bounded Observer R446 · Written construction for review**

[Main result](Main.md) · [Bell laboratory](Sharp.md) · [Matrix check](device.py) · [Transcript](device.txt)

Does storing a readable first-warning time force another factor of $N$ in the private dimension? The apparatus can reserve one event for the warning on exactly the branches that will need it. Those branches can afford a clock. On the others, knowing the ages of the flips suffices.

## Contract and bound

Fix the horizon $N$. On each active tick the examiner applies its own unitary. The reference then applies $I$, applies $Z$ to the port qubit, or warns permanently, with respective probabilities $1-p-q,p,q$, where $p=p_N$, $q=q_N$ and $p+q\le1$. On warning the affected port is discarded, a zero qubit is returned, the visible flag receives the **absolute tick** and all visible registers freeze. The flag begins at zero and is read-only during the run. The examiner can start in any working state and measure any visible effect, including one mixing flag times, at any chosen prefix.

Let $E$ count flips up to the first warning or the horizon, plus one if there is a warning. For an integer $0\le k\le N$ there is one repeated device unitary with a pure private launch, no intermediate readings and private dimension at most
$$
1+3\sum_{j=1}^{k}\binom Nj .
$$
At every prefix its visible state has trace distance at most $\Pr(E>k)$ from the reference. For fixed $k$ this costs $O(N^k)$ private dimensions. The visible flag has $N+1$ positions in addition to the working laboratory. If the latter has dimension $D$ including the port, the joint dimension is at most $D(N+1)$ times the private bound.

At $k=0$ use the identity device with no warning. It agrees on the all-identity paths of probability $(1-p-q)^N$. Assume henceforth $k\ge1$.

## Prepare two orthogonal sectors

Put $a=1-q$ and $z=p/a$ for $a>0$, with $z=0$ when $a=0$. The first warning is at $`t\in\{1,\ldots,N\}`$ with probability $a^{t-1}q$, or never with probability $a^N$. Conditional on that time, preceding nonwarning ticks have independent flip probability $z$. The same statement holds through $N$ conditional on no warning. This follows by factoring the probability of each stopped word.

Give the two sectors orthogonal private supports and launch the single vector

```math
\sqrt{a^N}\,|\mathrm{free},\varnothing\rangle
+\sqrt{1-a^N}\,|\mathrm{pending},0,\varnothing\rangle .
```

Preserve their separation, including descendants that warn. The first sector will never warn within the horizon. The second sector will warn and reserves one of the $k$ events for that purpose. This initial choice depends on the reference law and the horizon alone. It needs no future laboratory input.

## No warning · use ages

Store a subset $`S\subseteq\{0,\ldots,N-1\}`$ of at most $k$ flip ages. The most recent possible flip has age zero. Before the last permitted update every existing age is at most $N-2$. Write $`S+1=\{s+1:s\in S\}`$ and $z_S=z$ if $`|S|<k`$, zero otherwise. Prescribe

```math
|\psi,S\rangle\ \longmapsto\
\sqrt{1-z_S}\,|\psi,S+1\rangle
+\sqrt{z_S}\,|Z\psi,(S+1)\cup\{0\}\rangle .
```

Omit zero terms, here and below. Every output subset recovers its unique parent by deleting zero if present and subtracting one. Both terms preserve the input inner product after summing their squared weights. This is an isometry on the required columns with no clock. At each fixed terminal time distinct retained flip histories have distinct age sets.

## A warning is due · use the reserved dimension

When $q>0$, the conditional probability of warning on tick $t$ given no earlier warning and a warning due by $N$ is
$$
h_t=\frac{q}{1-a^{N-t+1}},\qquad h_N=1.
$$
This is the probability of the next warning divided by the probability of any remaining warning, conditional on reaching the tick. For $q=0$ the pending sector has zero launch amplitude and may be omitted. For $q=1$ it warns immediately.

Store elapsed time $s=0,\ldots,N-1$ and the subset $`A\subseteq\{1,\ldots,s\}`$ of at most $k-1$ earlier absolute flip times. At $t=s+1$ set $z_A=z$ if $`|A|<k-1`$, zero otherwise. The quiet input $|\psi\rangle$ with this label has the following outputs, with sectors and the visible flag explicit.

```math
\begin{aligned}
&\sqrt{(1-h_t)(1-z_A)}\,|\psi,0;\mathrm{pending},t,A\rangle\\
{}+{}&\sqrt{(1-h_t)z_A}\,|Z\psi,0;\mathrm{pending},t,A\cup\{t\}\rangle\\
{}+{}&\sqrt{h_t}\sum_{b=0}^1\langle b|\psi\rangle\,
|0,t;\mathrm{warned},0,A,b\rangle .
\end{aligned}
```

The last term transfers the incoming port to a private bit. This works also on a port entangled with the rest of the laboratory. The quiet outputs identify the previous time and subset uniquely. A warning entry identifies the previous time through the visible flag, and stores the earlier subset and port privately. Its age is zero. Thus distinct prescribed inputs have orthogonal images and the squares of the three weights sum to one. No pending label at $t=N$ is needed.

After warning, advance the private age $j$ by one while $`t+j<N`$. Leave the absolute flag, stored subset, private port bit and visible registers alone. Existing warnings therefore advance to positive ages, orthogonal to new entries. Distinct old columns have distinct successors. At a terminal tick $n$ the private age $n-t$ distinguishes different first-warning times even if the final effect tests their superpositions.

## Reuse pending labels

Put $C=\sum_{j=1}^{k}\binom Nj$. The free sector has $1+C$ labels. The number of possible pending labels is
$$
\sum_{s=0}^{N-1}\sum_{\ell=0}^{k-1}\binom{s}{\ell}=C
$$
by counting subsets by their largest element, with impossible binomial coefficients zero. At warning age $j$, the stored subset is contained in $`\{1,\ldots,N-1-j\}`$ because $t+j\le N$. The same sum in reverse order, times two for the lost port, provides $2C$ private labels $(j,A,b)$. The absolute time is already present on the visible flag.

The pending sector fits inside those same $2C$ labels. Set $\max\varnothing=0$. Assign the pending pair $(s,A)$ the private triple
$$
(s-\max A,A,0).
$$
This is in range and injective. The visible flag separates pending and warned columns throughout the unitary construction. To exclude visible interference one must check the **private** labels too. At any fixed terminal tick $n$ the pending triples satisfy $j+\max A=n$. Every warned triple instead has $j+\max A\le j+t-1=n-1$, since the warning itself was never a flip. Their private supports are orthogonal at every allowed readout. The total is therefore $1+3C$.

The prescribed columns, including the free sector, form a single finite isometry on their input subspace. Extend orthonormal bases to complete one unitary. No unspecified column is visited through tick $N$. The examiner's unitary is gated off on warning. Composing the two controls gives a single repeated evolution of the closed room. There is no persistence claim beyond the chosen horizon.

**Smaller boundary cases.** When $q=0$ the free sector alone needs $1+C$ dimensions. For $p=0$ or $1$ in this case the operation is deterministic and one private dimension suffices. When $p=0$, $q>0$ and $k\ge1$, use only empty flip subsets. The pending and warned states together need $2N$ labels. The free sector adds just one label if $q<1$, none if $q=1$. This reproduces the warning-only process exactly.

## Compare all prefixes

After tracing the private registers at any prefix, the distinct retained paths add as a classical mixture. In the pending sector the conditional hazards generate exactly the intended first-warning law. Couple this mixture to the reference by keeping the same warning time and suppressing flips after the first $k$ on never-warning paths or after the first $k-1$ on paths that warn. For $E\le k$ nothing changes at any prefix. The visible states therefore contain a common positive contribution of trace $\Pr(E\le k)$. The two remaining positive parts each have trace $\Pr(E>k)$, proving the claimed distance for arbitrary initial states and terminal tests.

The bound uses the **horizon** tail. For $N=2$, $k=1$ and an identity examiner starting in $|+\rangle$, the reference has a flip followed by warning with probability $pq$. The pending sector suppresses that flip. The first-tick probability of quiet and $|-\rangle$ differs by $pq$ even though the first tick alone cannot contain more than one event. A bound by the shorter prefix's own tail would require a different argument.
