# From one positive time to a cone recovered by records

**Daniel John Murray · The Bounded Observer · R208 · 26 December 2026 · Research draft**

[Guide](README.md) · [Physical probe data](Static.md) · [What is identified](World.md)

Can a comparison of laboratories test the shape of stable motion without assuming the two velocity ranges overlap? The answer below uses a fact about positive measures. Only one side of the comparison has to be known to have nonnegative frequencies in the direction being tested.

## 1 · What is specified

Let $V$ be a finite-dimensional real vector space of additive displacement labels with strongly continuous unitary translations $T(x)$ fixing the vacuum. Set $T(tv)=e^{itH_v}$. One nonzero direction $e$ has $H_e\ge0$ and is used for [the probes](Static.md). Assume the joint spectral covectors span the dual of $V$, equivalently there is no nonzero $v$ with $H_v=0$. Positions differing by an undetectable translation would first have to be identified. Define

```math
 P=\{v\in V:H_v\ge0\}.
```

It is closed, convex and pointed by the joint spectral theorem. Its interior is not yet assumed nonempty. No spatial dot product, quadratic interval, preferred speed or boost group is specified.

Use bounded Hermitian port families. The laboratory must include their small translates in a linear complement to $e$, on a dense countable set of shifts. Translation in $e$ follows from the dynamics. This gives correlation functions on an open patch of displacements by continuity, including open patches of independent increments for each finite word. The labels include which shifted contacts are translated copies. Matching lab data is an extra empirical premise. The construction does not assume such matches exist.

For a family to **detect the sign of energy** require that $v\in P$ if every spectral measure of $H_v$ on $B_a\Omega$ is supported on $[0,\infty)$. A sufficient condition is total span of all translates of these vectors and the vacuum. Indeed the negative spectral projection commutes with translations, so if it kills each such vector it kills their translated span. The sign requirement is weaker than this sufficient condition.

## 2 · One-sided spectral support transfers

Let $\mu,\nu$ be finite positive measures with the same Fourier transform in a real neighborhood of zero. Suppose only $\mu$ is known supported on $[0,\infty)$. Then $\mu=\nu$. This is a special case of [Mitkovski and Poltoratski, Corollary 3.3](https://arxiv.org/pdf/1406.0025#page=10), taking $w(x)=\max(0,-x)$. Here is a direct proof.

Use $e^{-izx}$ and split $\nu=\nu_++\nu_-$ at zero, assigning zero to the positive part. The transform of $\nu_-$ is holomorphic above the axis. It agrees on the stated segment with the boundary value of the transform of $\mu-\nu_+$ holomorphic below. Both are continuous up to the segment. Glue by Morera's theorem to obtain one analytic function $F$ in a disk of radius $\delta>0$ about zero.

Put $c=\delta/4$. The Taylor series in $s$ of $F(i(c-s))$ about $s=0$ has coefficients

```math
 \frac1{n!}\int_{x<0}|x|^n e^{-c|x|}\,d\nu_-(x).
```

They are nonnegative and the series converges at $s=2c$. Summing by monotone convergence gives a finite exponential moment with weight $e^{c|x|}$. Thus the entire measure $\nu$ has a transform analytic also on the strip $-c<\Im z<0$. Equality with the transform of $\mu$ on that strip follows by gluing or reflection and the identity theorem. Take boundary values on the real line and invoke Fourier uniqueness. Positivity of the measures matters. The result is not a statement that a short noisy sample can detect a weak negative tail.

## 3 · Applying the test without a common interior

Let $g$ be an invertible linear change of displacement labels. Suppose matched families on both sides detect energy sign, and for each matched pair we have equality near $x=0$,

$$
 \langle A_a\Omega,T(x)A_a\Omega\rangle
 =
 \langle B_a\Omega,T(gx)B_a\Omega\rangle.
$$

These diagonal correlations need at most two active target probes. Convert the sign of the Fourier convention by reversing $t$ on both sides. If $v\in P$, §2 implies every matched $B_a$ has nonnegative frequencies along $gv$. Coverage gives $gv\in P$. Reverse the argument to get $gP=P$. No cone of common positive directions was needed. One-sided coverage alone gives only the corresponding implication.

If the orbit of $e$ under the generated comparison group spans $V$, $P$ contains a basis. The open positive combinations of that basis give interior. Only finitely many words in the comparisons are needed to witness span. This obtains an open cone of positive generators from one direction plus **actual measured matches** and coverage.

## 4 · When the whole dynamics follows

For §§4–5 retain the spanning-orbit condition of §3, or assume explicitly that $P$ has nonempty interior. In addition suppose a consistent family dictionary preserves the mixed two- and three-insertion functions on a patch of independent increments and that the single-insertion translates and vacuum span densely in both laboratories. Include the identity to obtain the lower orders. Unlike §3 this assumption ties different ports to each other.

Choose a basis in the interior of $P$. Both that basis and its $g$ image consist of positive directions. Express each increment in this basis. Holding all coefficients but one real and fixed, each compared correlation has a bounded analytic extension in the appropriate half-plane of the remaining coefficient. The sign is now upper for $e^{izH_v}$. The same interval argument as in Static §7 applied to a product of open intervals gives equality everywhere, one coefficient at a time.

The mixed two-point functions identify the Gram matrix of all translated single insertions. Their correspondence gives a unitary $U_g$ with $`U_g T(x)U_g^*=T(gx)`$. Three-point functions identify each port on this span as in [World §2](World.md). With the region generation premise there, the corresponding local algebras are mapped to each other. If only a longer word span is dense, use the corresponding higher orders. No common unitary for different dictionaries has been presumed. The diagonal tests by themselves give the cone comparison, not this full conclusion.

## 5 · When a Lorentz cone is forced

Assume throughout this section that $P$ has nonempty interior. Here is the rank argument in general dimension $d\ge3$, extending the setting of R204. Let $G$ be the closure in $\mathrm{SL}(V)$ of the group generated by the orientation-preserving comparisons divided by their positive determinant roots. All of $G$ preserves $P$. Suppose

$$
 \dim G\ \ge\ d(d-1)/2 .
$$

This is a test on the **closure**, not a count of maps. For example a comparison rotating an invariant two-plane through an irrational fraction of a turn while fixing a complementary space produces a circle in the closure. Conjugations and Lie brackets can furnish further independent infinitesimal directions. The test can fail. Translations alone do not imply it.

For an interior vector $u$ the interval $`I_u=\{x:u\pm x\in P\}`$ is a compact neighborhood of zero. An unbounded sequence normalized along a subsequence would put a line in $P$. If $h u=\lambda u$ for $h\in G$ and $\lambda>0$, then $h/\lambda$ preserves $I_u$. Volume gives $\lambda=1$. The ray stabilizer preserves this compact neighborhood, hence is compact since it is closed and bounded with bounded inverses. Averaging any auxiliary inner product over the stabilizer gives a faithful orthogonal action on a complement to $u$, of dimension $d-1$.

By the closed subgroup and orbit dimension theorems, the orbit of the ray has dimension at most $d-1$ and its stabilizer at most $(d-1)(d-2)/2$. The proposed rank forces equality in both. The stabilizer contains all rotations of the complement, because its identity component has the full dimension of that rotation group. In coordinates $t u+y$, averaging rotations gives $t u\in P$. Pointedness forces $t\ge0$, and a rotation sending any given $y$ to $-y$ excludes nonzero $y$ at $t=0$. The section $t=1$ is closed, bounded, convex and rotationally invariant, with zero in its interior. It is a ball of radius $s>0$ in the auxiliary coordinates. Therefore

```math
 P=\{tu+y:t\ge0,\quad t^2-\|y\|^2/s^2\ge0\}.
```

The choice of auxiliary coordinates has no geometric content. Any quadratic form vanishing on this boundary is proportional to the displayed form by evaluation on opposite unit directions and polarization. This determines a Lorentzian quadratic cone up to scale. The four-dimensional rank threshold is six. The argument does **not** infer four dimensions. It applies in other dimensions with the corresponding rank.

## 6 · What the cone describes

$P$ tests the sign of translation energy on all states of the covered representation. A separate [propagation argument](Signal.md) derives the asymptotic signal cone with an additional locality assumption. The propagation test can use four-point functions such as the vacuum norm squared of a commutator of two translated Hermitian observables. A nonzero norm witnesses failure of commutation, which allows some input state to exhibit a response if the corresponding local operations are available. This need not be a response on the vacuum. A zero norm implies operator commutation only if the vacuum separates the relevant algebra, or if the test also gives zero on a dense set of word states. With the spanning assumptions of §4, those functions are already determined by the reconstructed operators. Otherwise use higher-order records. Lack of a detectable signal at finite precision is not a proof of commutation.

The main reduction here is from agreement of calibrated local records to a symmetry of the energy cone before assuming an open cone of stable clocks. The local protocols supply a meaning to the data used in R203–R204. Neither positivity nor the frame similarities follow from limited memory alone. In particular a nonrelativistic laboratory need not produce frame matches of the required rank.
