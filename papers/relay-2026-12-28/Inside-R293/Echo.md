# How much can two lamps disagree?

Daniel John Murray · Bounded Observer · R293 · 27 December 2026 UTC

[Guide](README.md) · [Clock theorem](Clock.md) · [Exact input law](Pure.md) · [Matrix replay](echo.py) · [Tolerance checks](robust.py)

Two laboratories explain every measurement available to a reader. They disagree over what the reader would see if a required intermediate measurement could be skipped. Can we bound that disagreement from the experiments available, and price a clock that compares the two explanations?

**Result.** For a fixed finite quantum process, the trace-norm distance of the unmeasured state from the real linear span of the recorded branches gives the exact largest hidden difference in probabilities. In the four-position clock below, the fraction of that difference realized fixes the least possible energy range for a coherent comparison. One optimization gives both limits, including an extension for imperfect agreement.

## 1. Which explanations are being compared?

Hold everything before the terminal lamp fixed. Let $X_h$ be the positive state presented to that lamp on recorded branch $h$, with trace equal to the probability of that branch given the settings. Include every allowed history. Let $`X_*`$ be the trace-one input if the intermediate readings are omitted. The hidden device may have memory. The terminal response is an arbitrary effect $0\le E\le I$ on the same specified input space. An unobserved ancilla starts in a common blank. A shared input space and specified upstream states are material premises.

For two candidate effects, $D=E_+-E_-$ is a Hermitian contraction. Conversely every Hermitian contraction arises from $(I\pm D)/2$. The difference of joint probabilities on a branch is $\mathrm{Tr}(DX_h)$. For a tolerance $\epsilon$ on a **conditional** lamp probability one must set $`\epsilon_h=\epsilon\mathrm{Tr}\,X_h`$. With a general budget $\epsilon_h\ge0$ and a bound $0\le t\le1$ on $`\|D\|_{\rm op}`$ define

```math
 F_\epsilon(t)=
 \max_{\|D\|_{\rm op}\le t,\;D=D^\dagger,\;|\mathrm{Tr}(DX_h)|\le\epsilon_h}
 \mathrm{Tr}(DX_*).
```

The sign can be exchanged, so this is the largest absolute gap. This optimizes over common observations satisfying the difference constraints. Prescribing both measured laws individually is a different problem.

**Reconstruction formula.** For any collection of branches,

```math
 F_\epsilon(t)=\inf_{c}
 \left\{t\left\|X_*-\sum_h c_hX_h\right\|_1+
             \sum_h\epsilon_h|c_h|\right\}.
```

Here $`\|\cdot\|_1`$ sums singular values. Use real, finitely supported coefficients. A positive coefficient adds a recorded answer. A negative one subtracts it. The first cost measures what the combination misses. The second charges for amplification of error.

For the upper bound insert the combination and use the triangle inequality. For equality, first restrict to finitely many branches and coefficients in the box $[-K,K]$. Consider the function

```math
 \mathrm{Tr}\big(D(X_*-\sum_h c_h X_h)\big)+\sum_h\epsilon_h|c_h|.
```

It is affine in $D$, convex in $c$, and continuous on compact convex domains. Finite-dimensional convex minimax interchanges maximum and minimum. Maximizing first gives the trace norm by using the sign of the Hermitian residual. Minimizing first subtracts $K$ times the sum of positive constraint violations from $`\mathrm{Tr}(DX_*)`$. The penalized optimum is at least zero, and the unpenalized objective is bounded by $t$. Along a convergent subsequence of optimizers as $K$ grows, every violation therefore tends to zero. The limiting value equals the constrained maximum. For infinitely many branches, take the infimum over finite subsets. Compactness of the norm ball gives the same result by the finite intersection property, adjoining the desired objective lower bound to every subset.

For perfect agreement this reduces to

```math
 g=\mathrm{dist}_1(X_*,\mathrm{span}_{\mathbb R}\{X_h\}),
 \qquad F_0(t)=tg.
```

Zero distance gives exact linear reconstruction. At positive distance a maximizing $D$ produces two actual lamps attaining the ambiguity. In the balanced pure one-contact experiment [the spectrum gives $`g`$ explicitly](Pure.md). The construction also explains why a known linear combination can be useful yet numerically fragile.

## 2. A clock comparing the lamps

Use the [four-position clock](Clock.md) with all-state advancement and no opposite coupling, arbitrary internal mixing and finite ancillary enlargement. Take successive gates

$$
 U,\quad V_+,\quad V_-^\dagger,\quad U^\dagger.
$$

Here $U$ is common preparation or other common reversible processing. The two alternative lamp implementations $V_\pm$ act on the **same** input and blank with the same physical output projector. The lap product is conjugate to $V_-^\dagger V_+$. This comparison assumes coherent access to both implementations including the inverse. It is an additional design problem beyond the compulsory-reader data.

For a requested absolute gap $\delta\in[0,F_\epsilon(1)]$, set

```math
 t_*=\min\{t\in[0,1]: F_\epsilon(t)\ge\delta\}.
```

This exists by compactness of the feasible contractions. Scaling down attains exactly the requested gap if needed. Then

```math
 \boxed{\min\frac{B_HT}{\hbar}=3\pi+\tfrac12\arcsin t_*}.
```

Under perfect agreement and $g>0$, $`t_*=\delta/g`$. When $g=0$ only zero gap is possible under exact agreement. A larger gap than $F_\epsilon(1)$ is impossible at any width.

**Necessity.** Suppose the lap spectrum lies on a shortest arc of length $a\le\pi$. For every unit input and blank, the two output states have overlap of magnitude at least $\cos(a/2)$, by centering the arc and taking the real part. A binary test separates them by at most their pure-state trace distance $\sin(a/2)$. Taking the supremum over inputs proves $`\|D\|_{\rm op}\le\sin(a/2)`$. Thus $`a\ge2\arcsin t_*`$. If the arc exceeds $\pi$ the conclusion holds directly. The width theorem gives the bound.

**Attainment.** Diagonalize an optimizing difference $D$ with norm $`t_*`$. On the eigenvector of eigenvalue $\lambda$, rotate a blank two-level lamp by the real angles

$$
 \theta_\pm=\pi/4\pm\tfrac12\arcsin\lambda.
$$

Its yes probabilities are $(1\pm\lambda)/2$. The relative gate has eigenphases $\pm\arcsin\lambda$. All are in one arc of length $`2\arcsin t_*`$ and the two endpoints occur. A spare two-level register doubles every multiplicity, so the clock construction attains equality. The inverse comparison does not rely on reading a lamp halfway and discarding the result.

For example, one pure signal-memory pair with reduced eigenvalues $0.8,0.2$ has $g=0.8$. A hidden difference of $0.4$ requires $\Gamma\ge37\pi/12$ in this comparison. [The calculation](echo.txt) exponentiates twelve entire generators, checks the forbidden blocks and compares the branch responses for 1,200 complex branches.

## 3. A closed formula with noisy agreement

Take the independent pure pairs in [section 4 of the input paper](Pure.md). Suppose each full-rank spectrum is constant on each half in decreasing order. Allow also singular pairs of rank at most half the dimension. This includes all qubit pairs. Then the products $S=L$ defined there coincide and there is an actual recorded branch $u$ of squared overlap $S$ with the untouched vector $\Psi$. Use the top half at each full-rank slot and a containing subspace at the remaining slots.

Impose the same **conditional** tolerance $\epsilon$ on every nonzero branch. When $S\le1/2$ we already have $F_\epsilon(t)=t$ from exact agreement. Otherwise put $h=2S-1$ and $g=2\sqrt{S(1-S)}$. Then

```math
 F_\epsilon(t)=
 \begin{cases}
 t&\epsilon\ge ht,\\
 h\epsilon+g\sqrt{t^2-\epsilon^2}&0\le\epsilon<ht .
 \end{cases}
```

For the upper bound use a single coefficient $x\ge0$ on the **normalized** branch $u$. On the two-vector span the difference of the untouched projector and $x|u\rangle\langle u|$ has trace $1-x$ and determinant $-x(1-S)$. Its trace norm is $\sqrt{(x-h)^2+g^2}$, also valid at $S=1$. Minimize $t\sqrt{(x-h)^2+g^2}+\epsilon x$. Use $x=0$ in the first regime and $x=h-g\epsilon/\sqrt{t^2-\epsilon^2}$ in the second.

For equality, use the qubit decoding in the input paper. All recorded states become diagonal. The untouched vector has amplitude $\sqrt S$ on the largest coordinate and $\sqrt{1-S}$ on a normalized residual with disjoint support. Let $r=\min(ht,\epsilon)$. On these two axes take the difference

```math
 \begin{pmatrix}
 r&\sqrt{t^2-r^2}\\
 \sqrt{t^2-r^2}&-r
 \end{pmatrix}.
```

Use $-rI$ on the remainder. All diagonal entries are bounded by $\epsilon$ in absolute value. The operator norm is $t$ and its untouched expectation is $hr+g\sqrt{t^2-r^2}$. The pullback through the decoder therefore attains the bound. At $S=1$ a scalar difference $\min(t,\epsilon)I$ suffices.

For $g>0$ the inverse in the second regime is particularly simple. At target gap $\delta$ use $`t_*=\delta`$ when $\epsilon\ge h\delta$. Otherwise

```math
 t_*=\sqrt{\epsilon^2+((\delta-h\epsilon)/g)^2}.
```

Values above one are infeasible. For $g=0$ here only $\delta\le\epsilon$ is possible. In the $0.8,0.2$ example a conditional tolerance of 0.06 lowers the minimum for a gap of 0.4 from $3.083333\pi$ to about $3.075885\pi$. [Numerical checks](robust.txt) include 2,400 complex branches.

The tolerance is a deterministic bound on probabilities. A finite data set needs its own simultaneous uncertainty analysis. The [sample-rate theorem](Rate.md) addresses an unknown preparation in a different statistical problem. The present width law prices a specified comparison. It cannot infer physical energies from records alone, establish a unique dynamics, or make two observationally identical theories distinguishable by the original interface.
