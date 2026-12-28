# When the question arrives

**Daniel John Murray · Bounded Observer · R360 · 29 December 2026**

[Illustrated edition](Timing.pdf) · [Exact treatment](Late.md) · [Shared histories](Seed.md) · [Try it](index.html) · [Reproduce](Checks.md)

## 1. A fact missing from the answers

Two laboratories meet and separate. At each, an observer answers one of two possible questions with a plus or a minus. Suppose we know the probability of every pair of answers, for every pair of questions.

**When did the observers learn their questions?** The answer sheets can leave this undecided. Yet changing that one detail can double the least interaction needed to produce them. When the observers already share classical information, the ratio in our example grows to about 3.705.

We compute this price in a finite quantum model. The early experiment allows the interaction to use the questions. The late experiment requires the observers to prepare for every possible pair before either question arrives.

For the comparison the readers try to give matching answers on three pairs of questions and opposite answers on the fourth. At the chosen endpoint their success rate is about 85.36 percent in every case.

The difference gives an observer a reason to keep a record of the procedure as carefully as a record of the answers.

## 2. Which interactions count?

Divide the entire experiment into two sides. Include the memories, controls, mediators and anything discarded. Start with independent resources. Local changes are free. For a Hamiltonian with local parts and a remainder $J(t)$ across the split, charge

```math
\theta=\int \|J(t)\|_{\rm op}\,dt/\hbar .
```

Minimize over the permitted operations and decompositions. The result is dimensionless. Converting it to a time requires a physical limit on coupling strength.

**Why an angle?** Purify local states on their own sides. Delete the interaction and use that local evolution as the reference frame. In this frame the state moves on the unit sphere with speed at most $`\|J(t)\|_{\rm op}/\hbar`$. Its final absolute overlap with the reference product vector must be at least $\cos\theta$ up to $\pi/2$.

Conversely, a single rotation from a unit vector to another through their angle achieves that price if arbitrary joint generators are allowed. These are ideal control assumptions. A particular clock and source can impose a higher cost.

## 3. When the questions come first

For one table of answer probabilities $P_{ab}$ form $T_{ab}=\sqrt{P_{ab}}$ entry by entry. The least interaction from an independent start is

$$\theta_{\rm one}=\arccos\sigma_{\max}(T).$$

With the interaction deleted the probabilities factor as $u_a^2 v_b^2$. Cauchy-Schwarz applied separately to the outcomes bounds the absolute overlap by $u^T T v$ for nonnegative unit vectors $u,v$. Its maximum is the largest singular value. Rotate the maximizing product to the state with amplitudes $T_{ab}$ to attain the bound.

For balanced signs $a,b$ and setting indices $x,y$ write $P_{ab|xy}=(1+ab C_{xy})/4$. In every table the maximizing local vectors are uniform. An operation controlled by the two question registers performs all the rotations in separate blocks. Its cost is the largest angle,

$$\theta_{\rm early}=\tfrac12\arcsin\max_{x,y}|C_{xy}|.$$

The interaction is allowed to see both questions. This protocol cannot stand in for a test with separated choices.

## 4. When the questions come last

Prepare a single state before the questions arrive. Each side must have a response available for every local question. Put $c$ equal to the largest Schmidt amplitude, the greatest overlap with a product state. Then $c\ge\cos\theta$ for small action.

Let $R$ be the diagonal matrix of Schmidt amplitudes. Represent sign measurements by Hermitian involutions on enlarged local spaces. For a sign $A$ with mean $m$ use the vector $R^{1/2}(A-mI)R^{1/2}$ in the real space of Hermitian matrices. Transpose the sign on the other side. Dot products give covariances.

**A bound independent of dimension.** Split $R$ into blocks by the two eigenspaces of $A$. Their four Frobenius norms form a matrix $Q$ with squared Frobenius norm one and operator norm at least $c$. Consequently $|\det Q|\le c\sqrt{1-c^2}$ when $c^2\ge1/2$. Expanding this inequality bounds the squared length of every centered vector by $2c\sqrt{1-c^2}$. For diagonal entries $a,b$ and off-diagonal $z$ in $Q$, put $k=2c\sqrt{1-c^2}$. The step is

$2ab\le 2z^2+k\quad\Longrightarrow\quad (1+k)(a^2+b^2-2z^2-k)\le(a^2-b^2)^2.$

Here $a^2-b^2=m$. Subtracting the squared mean gives the centered bound.

This is a restriction on all possible responses of the same apparatus.

## 5. The cost doubles

For a matrix $C$, let $\gamma_2(C)$ be the smallest product of the two maximum vector lengths in a real factorization $C_{xy}=u_x\cdot v_y$. For unbiased signs the previous bound requires $\gamma_2(C)\le\sin(2\theta)$ up to $\theta=\pi/4$ and at most one thereafter.

With two rows, project the other vectors onto the span of those two. They now fit in a plane. Rescale to equal maximum lengths. A pair of qubits in $\cos\theta|00\rangle+\sin\theta|11\rangle$ realizes the factors with equatorial spin measurements, reversing the imaginary axis on the right and randomizing short vectors. Thus the bound is exact.

The game score is the CHSH sum, the first three correlations added and the last subtracted. With uniform settings the chance of meeting the requested sign is one half plus one eighth of this sum.

Take $C_{xy}=q(-1)^{xy}$ for bits $x,y$. The sum and difference of the two column vectors give $\gamma_2(C)\ge\sqrt2 q$ by the parallelogram law. Orthogonal unit rows attain equality. At $q=1/\sqrt2$,

$$\theta_{\rm early}=\pi/8,\qquad \theta_{\rm late}=\pi/4.$$

Above that visibility no late preparation works. The same change of timing that altered the price now decides possibility.

## 6. What a shared past changes

Give the readers unlimited shared classical information independent of the questions. Require the same action cap in every branch and a product start conditional on the shared label. A shared relabelling of questions and answers turns a CHSH sum $S$ into the balanced table of visibility $S/4$.

For late choices, decompose each side's two sign observables into common blocks of dimension at most two. A block pair with largest squared Schmidt coefficient $s$ scores at most $2\sqrt{1+4s(1-s)}$. Averaging by concavity gives the sharp bound $2\sqrt{1+\sin^2(2\theta)}$ up to $\pi/4$. The late price at the endpoint is unchanged.

For early choices, deleting the interaction leaves four products of local means. The rotation can improve each chance of success. The resulting optimization reduces to two magnitudes in a square. A rational certificate covers the square with 367 rectangles at the lower trial price. At the upper trial price a single pair of magnitudes suffices.

This gives an early price of about 0.21199012 radians. The ratio is now about 3.705. A freely supplied entangled pair would erase the late preparation charge.

## 7. A third direction

Give each side three possible questions. Keep the signs unbiased. Ask for correlation 0.7 on matching questions and zero on all others. Any two rows are attainable at $\tfrac12\arcsin(0.7)$, approximately 0.38770 radians.

**There is no single preparation at that price for all three.** If the largest squared Schmidt coefficient is at least $30/37$, the response vectors have too little freedom outside the plane of their leading complex off-diagonal entry. The projection of three vectors into this plane has a null direction. The required table would still have correlation 0.7 along that direction.

The weighted projection proof and rational polynomial certificate give a dimension-independent exclusion. It survives absolute errors up to 0.002 in the product means and 0.001 in local biases. A construction with three levels per side gives the other end of the interval,

$$0.44999256 < \theta_{\min}\le 0.47694831 .$$

The exact infimum remains open. This gap concerns simultaneous access to three questions. It does not count spatial dimensions.

## 8. An experiment needs a history

An observer who keeps only the answers can lose the information needed to interpret them. A full account must say which systems were already correlated, where the interaction took place and when the settings became available. The next problem is to supply those choices and check them inside the same physical apparatus.

The study assumes finite quantum mechanics, a split and specific controls. Its tables are constructed. No new measurements or priority claims are made. The accompanying proofs cover the wider class of planar factorizations, biased covariances, the shared-past optimization and the three-level construction. The formal files check scalar reductions. The operator arguments are written proofs.

[1] [Lapidoth and Pfister, Two Measures of Dependence (2016)](https://arxiv.org/abs/1607.02330). Singular values and dependence.

[2] [Rudnicki (2021)](https://arxiv.org/abs/2107.11877). Geometric entanglement and speed limits.

[3] [Cleve, Høyer, Toner and Watrous (2004)](https://arxiv.org/abs/quant-ph/0404076). Quantum XOR games.

[4] [Masanes (2005)](https://arxiv.org/abs/quant-ph/0512100) and [Verstraete and Wolf (2001)](https://arxiv.org/abs/quant-ph/0112012). Binary measurements and the two-qubit CHSH bound.

[5] [Pozsgay and colleagues (2017)](https://arxiv.org/abs/1710.02445). Covariance Bell inequalities.
