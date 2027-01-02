# Three delays can identify the dynamics behind a record

**R580 · Daniel John Murray · 2 January 2027 · Research draft**  
[Lean matrix proof](Labels.lean) · [Compiler log](Labels-log.txt) · [Calculations](labels.py) · [Results](labels.txt) · [Single-qubit simulation](onebit.py) · [QASM replay](onebit.txt)

A record carries a label. The observer can initialize states under each label and later ask whether the label agrees. There is no distance here, no grid, no momentum, no dimension of space and no designated propagation cone. With sufficient mixing, a test of **label agreement alone** determines the two free time evolutions up to an overall phase and a choice of internal basis under each label.

This is a result about a particular communication task. The observer needs calibrated comparisons at different delays. A common clock tick, a shared set of labels and the ability to make a matched measurement have already been supplied. The [two-speed observer](Web.md) is evidence against assuming every useful observer must pass such a comparison.

## 1. What to ask

Use two finite complex signal spaces of the same total dimension $n$. Each is partitioned into orthogonal subspaces indexed by the same labels. Individual block sizes need not be equal at the start. One tick is a unitary $S$ on the sender and $W$ on the receiver. An accepted transfer is any fixed nonzero completely positive trace-nonincreasing map $\Phi$ between them. It may erase information or have hidden outcomes. Its initial resources are prepared independently of the input and current test. The acceptance decision precedes readout.

For each label and each element of a basis inside it, let the sender advance $j$ ticks, convert, then read the receiver in its own $j$-tick advanced basis. Equivalently, apply $W^{-j}$ before reading. Only compare the **block labels**. Require zero probability of an accepted disagreement at every tested delay. A block cannot be left out. Probabilities are unconditioned joint probabilities even when acceptance varies between inputs.

Let $\mathcal A$ be the algebra of all block-diagonal operators on the receiver. These operators never move a record to another label. Suppose that, for some $h\ge0$,

$$
 \mathcal A\cap W\mathcal A W^\dagger\cap\cdots\cap W^h\mathcal A W^{-h}
 =\mathbb C I.
$$

The test of this premise uses the receiver alone. It is a finite linear system. It says no nonscalar observable can be kept inside the record blocks at each of these times. If the successive intersections stop shrinking, they are fixed by the recursion $L_{j+1}=\mathcal A\cap W L_j W^\dagger$. Thus if the condition ever holds, it holds by $h\le\dim\mathcal A-1$.

**Theorem.** If the transfer passes at $j=0,\ldots,h+1$, all corresponding block sizes coincide. There are a label-preserving unitary $U$, a phase $z$, and a number $`0<p\le1`$ such that

$$
 US=zWU,\qquad \Phi(\rho)=p U\rho U^\dagger .
$$

The success probability is independent of the input. Every delay then passes. Conversely this expression gives a passing operation. If the mixing condition holds already for one tick, **three delays suffice**. One can allow arbitrary processing within a label. The conclusion recovers coherence even though the final measurement reads only the labels.

## 2. Proof

Let $K$ range over the Kraus matrices and set $K_j=W^{-j}KS^j$. Every tested $K_j$ takes each sender block into its corresponding receiver block, because each forbidden probability is a sum of squares. For any two Kraus matrices $K,R$ and $0\le j\le h$,

$$
 W^{-j} K R^\dagger W^j=K_j R_j^\dagger\in\mathcal A .
$$

Therefore $K R^\dagger$ is scalar. For a nonzero $R$ this gives $R R^\dagger=aI$ with $a>0$. Equal finite total dimensions make $U=R/\sqrt a$ unitary. It respects the labels, hence matches each block dimension. Every $K$ is proportional to $U$. Summing the Kraus contributions gives the asserted form with $p>0$, and trace nonincrease gives $p\le1$.

There is one more use for the last delay. For $0\le j\le h$,

$$
 W^{-j} R_1 R^\dagger W^j=R_{j+1}R_j^\dagger\in\mathcal A.
$$

Thus $R_1 R^\dagger$ is scalar too. Since $R_1$ has the same nonzero norm as $R$, $R_1=zR$ for a phase $z$. This finishes the proof. [Labels.lean](Labels.lean) checks the cross-product identity and scalar reduction, cancellation and the three-delay matrix implication. Positivity, the channel reduction, arbitrary $h$ and normalization are written arguments.

In particular, for label projectors $P_x$, a product of projected time steps along any closed sequence transforms by conjugation inside the starting label and a phase $z^m$ for $m$ forward steps. Singular values and relative phases at equal duration are preserved. This constrains interference between routes even though no paths or distances were supplied at the outset. It does not identify a gauge field, gravitational dynamics or the dimension of the universe.

## 3. When is the condition natural?

For one-dimensional labels, draw one input column vertex and one output row vertex per label. Join row $i$ to column $j$ exactly when $W_{ij}\ne0$. A diagonal $D$ belongs to $\mathcal A\cap W\mathcal A W^\dagger$ precisely when $D W=W D'$ for some diagonal $D'$. Its entries and those of $D'$ must agree along every edge. Hence **connectedness of this bipartite graph is equivalent to the one-tick condition**. It can be checked from the support of a single set of transition probabilities. It does not require knowing each phase. For larger labels use the algebra condition directly. A connected graph of block names by itself may miss an internal conserved quantity.

If $W=I$ and $S=\mathrm{diag}(1,i)$, a direct handover preserves every label forever. Their spectra differ even after a common phase shift. A failure of the mixing premise leaves a genuine ambiguity.

## 4. Why two prescribed delays cannot always work

Let $H$ be the Hadamard and $Z=\mathrm{diag}(1,-1)$. With one-dimensional labels take $W=H$ and $S=HZ$. Both have identical transition probabilities at one tick. The direct handover passes at 0 and 1. But $W^2=I$, while $S^2=XZ$ exchanges the two labels. Even their absolute traces differ. They cannot be related by the conclusion of the theorem.

More generally suppose two prescribed tests are separated by $g\ge2$ ticks. Choose a real rank-one projection $P$ with diagonal $(3/4,1/4)$ and take $W=P+e^{2\pi i/g}(I-P)$, $S=I$. The receiver has all four entries nonzero and $W^g=I$. A unitary handover at zero passes at $0,g$ even though the spectra disagree. In either example a pair starting at time $r$ can be handled by changing the handover $K$ to $W^r K S^{-r}$. Thus **no fixed pair of delays** gives a universal criterion over the one-tick mixing class. Particular systems can be distinguished using only two.

## 5. A sharp one-qubit challenge

Return to $W=H$, $S=HZ$. For every attempt choose the input bit fairly. Hide the bit and the delay from the box except for the signal itself. At delays 0 and 2 the box sees the same two possible input states with the same prior probabilities. At delay 2 their correct answers are reversed. The final measurement basis is identical for both delays. With a fair choice of 0 or 2, **any setting-blind accepted operation has conditional hit probability exactly one half** whenever it accepts. This requires accounting for all accepted readouts. Treating missing accepted outcomes as misses makes it an upper bound. With delays 0, 1 and 2 equally likely the best possible score is two thirds. Direct handover attains it. Seven prescribed hits in the two-delay version have probability at most $1/128$ if each new choice is fresh conditional on history. This is a control for shared information and timing, not a test that selects quantum theory over classical alternatives.

[The QASM script](onebit.py) ran 18 ideal local circuits with a total of 4,608 simulator shots. The input and delay are visible to the local simulator. This validates the signs and gate order only. A physical realization would have to equalize timing, control leakage of the schedule, isolate the converter while privately choosing the test and count every attempt. The [finite matrix script](labels.py) checks both one-qubit limits and several examples with internal blocks.

## 6. Finite tolerances

Let $P$ denote the Hilbert–Schmidt projection on maps preserving the label and $T K=W^\dagger K S$. For a finite list $J$ of delays choose the delay uniformly, and feed uniformly sampled complete basis states. The sharp maximum hit probability conditioned on acceptance is

```math
 \lambda_{\max}\!\left(\frac1{|J|}\sum_{j\in J} T^{-j} P T^j\right).
```

Indeed the accepted numerator and denominator are the sums of the corresponding quadratic forms and squared Kraus norms. Scaling a top eigenmatrix to a contraction attains the ratio. The maximum is one precisely when there is a common passing vector. Under the theorem's mixing and delay hypotheses this is equivalent to the claimed unitary relation. The number needs the full calibrated tick matrices. It is not in general determined by a table of classical transition probabilities. In [Pulse](Pulse.md) we allow displacement into neighbouring sites and calculate a different sharp ceiling for that case.

The physical question is now precise. Is preservation of record identity across unknown delays a necessary feature of an internal observer, or just a demanding benchmark achieved by special instruments? The proofs establish the mathematical implication. Observers that explicitly measure elapsed time, choose a decoder for that time or communicate only through selected modes can live outside it.
