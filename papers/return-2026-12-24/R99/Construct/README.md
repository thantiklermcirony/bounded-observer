# What fits inside six coordinates?

[Research map](../README.md) · [Dimension test](../Minimum/README.md) · [Data and credit](../../R98/Hardware/README.md) · [Exact replay](check.py) · [Results](results.txt) · [Fresh experiment](#a-test-that-separates-the-two-architectures)

**A single bit recording which operation occurred is enough in one construction. A three-level quantum system with no separate bit also works.** Both can even give exactly the same answers to every suffix in the table. To tell those possibilities apart we give a new test that asks which operation occurred.

These are examples that fit stated error regions. The experiment provided final-zero frequencies for twelve preparations and six suffix tests at each delay. We use the same data as [R98](../../R98/Residual/README.md), from [Rudinger et al.](https://doi.org/10.5281/zenodo.5146074). We sum over the recorded intermediate outcome. The test below uses no new laboratory observations.

## What the minimum means

At 500 ns the [projected test](../Minimum/README.md) excludes any normalized description with five or fewer linear coordinates and fixed subsequent tests within its confidence set. We construct possible tables in that set with six coordinates, including normalization. They use fixed preparations and two fixed insertion channels over the entire delay range, with **a new set of six effects at each delay**.

* The smallest **compatible linear coordinate count** at 500 ns is six. The original experiment may involve more.
* A qubit has four real Hermitian coordinates. Our qutrit realization makes the smallest **compatible Hilbert dimension** three under the same readout rules. It uses a restricted set of states.
* Compatibility applies to these marginal tables. We give no gate-by-gate decomposition of the effects, common readout over all delays, prediction of conditional outcomes, or bound on the true memory of the hardware.

We first give the two constructions and then identify a shared error. A small change to the input states and the intermediate measurement gives witnesses that survive two additional pooled tests. We keep the errors in view because fitting a separate region at every delay can hide a persistent bias.

## A qubit with a route flag

Use axes in the order $Z,X,Y$. Prepare the six pure qubit states with Bloch vectors $+e_0,+e_1,+e_2,-e_0,-e_1,-e_2$, in the order empty, X, Y, XX, XXX, YYY. These labels index preparations. The construction does not assume an ideal sequence of quarter turns actually produced them.

Gi keeps the qubit. Iz measures the first axis and puts the two possible outputs into separate classical states. The allowed records are block diagonal in $\mathbb C^2\oplus\mathbb C\oplus\mathbb C$. This is a qubit and a binary route flag with all qubit coherence removed on the Iz route. The state space spans at most $4+1+1=6$ real coordinates.

For any suffix read its twelve observed proportions as a column $y$, indexed from zero. Use

$$
m=\frac16\sum_{i=0}^5 y_i,\qquad
v_i=\frac{y_i-y_{i+3}}2\quad (0\le i<3),\qquad
h=\frac16\sum_{i=6}^{11} y_i,\qquad d=\frac{y_6-y_9}2.
$$

Take the common effect on this space to be

$$
E=(mI+v\cdot\sigma)\oplus(h+d)\oplus(h-d).
$$

For every column at every delay, $`\|v\|^2<\min(m,1-m)^2`$ and $`0<h\pm d<1`$ by exact rational comparisons. The effect and complement are positive. Gi yields $m\pm v_i$, while Iz yields $h+d,h,h,h-d,h,h$. Every difference and mean used by the left projection in the dimension test is preserved exactly. The formula was designed to do so.

## A qutrit without a route flag

Embed Gi in the first two basis vectors of $\mathbb C^3$. Let Iz measure the same first axis and write one of the orthogonal unit vectors

$$
u=(1,-1,3)^T/\sqrt{11},\qquad w=(-1,5,2)^T/\sqrt{30}.
$$

These outputs overlap the Gi subspace. A three-dimensional space cannot make two planes orthogonal. The six coordinates arise from the four-dimensional Hermitian span of Gi and the two output projectors. The latter contribute independent cross terms with the third level. These fixed vectors were selected after exploring the data.

Each effect is stored as nine integers in [qutrit.json](qutrit.json). In order they are $a,b,c,x,y,u_1,v_1,w_1,s$ in

```math
10^{-6}\begin{pmatrix}
a&x+iy&u_1+i v_1\\
x-iy&b&w_1+i s\\
u_1-i v_1&w_1-i s&c
\end{pmatrix}.
```

The verifier checks all three leading principal minors of every effect and its complement strictly positive by integer arithmetic. It evaluates all probabilities as rational numbers. The optional [search program](search.py) fits effects by constrained least squares and moves each slightly toward $I/2$ before rounding. No convergence, uniqueness or optimality assumption enters the certificate.

**An exact ambiguity.** Compress any such qutrit effect to the Gi plane, then place $\langle u|E|u\rangle$ and $\langle w|E|w\rangle$ in the two classical slots of the flag model. Both constructions give exactly the same probabilities for any qubit input using the same intermediate measurement. This works for all delays and for the adjusted inputs below. The converse need not hold. A route flag can support a test unavailable to a qutrit.

## Checking the separate regions

Write $D$ for fitted minus empirical probabilities and $L$ for the matrix with orthonormal rows in the [dimension test](../Minimum/README.md). The first two error columns are $`4096\|D\|_F^2`$ and $`4096\|LD\|_F^2`$. The latter upper bounds the projected error in **every** normalized right direction since the right projection also has orthonormal rows.

| Unadjusted witness | Full error | Left projection | Largest cell error |
|---|---:|---:|---:|
| Flag at 500 ns | 44.1634 | 0 | .02962 |
| Qutrit at 500 ns | 58.1953 | 13.8194 | .03609 |
| Flag maximum over delays | 47.2624 | 0 | .04704 |
| Qutrit maximum over delays | 58.1953 | 13.8194 | .04974 |

Both fit within the 152 full-error bound and satisfy the projected test with threshold 32. These checks are sufficient for compatibility. In particular, 32 is a bound for a specified direction in the statistical test. The matrix-wide check here is deliberately stronger.

## A persistent error in both constructions

For every suffix, four Iz preparations must give the midpoint of the two endpoint responses. Let

```math
r_{ij}=Y_{ij}-\tfrac12(Y_{6j}+Y_{9j}),\qquad i\in\{7,8,10,11\}.
```

Holding these four rows out of the midpoint calculation gives **.0182274 RMS** error across 936 cells. Only the measured endpoints enter those predictions. This is a retrospective check and the full data were available during model selection.

The errors have structure. For prefix YYY, the mean difference $r_{11,3}-r_{11,0}$ between suffix XX and empty, averaged equally over all delays, is **2103/79872 = .0263296**. Both unadjusted constructions require zero. A separate Gi check compares the means of any two opposite pairs at each suffix. Its largest pooled discrepancy is .0118565, again against zero.

These pooled tests require independent shots **also across delays**. For $n=39$ delays and $N=1024$ trials per circuit, the sums of squared contrast weights within one delay are 3 and 1 respectively. The [bounded-variable inequality](https://doi.org/10.1080/01621459.1963.10500830) and a union bound over four prefixes times fifteen suffix pairs, or three opposite-pair comparisons times six suffixes, give

$$
\Pr(\max|\text{Iz contrast error}|\ge z)\le120e^{-2nNz^2/3},\qquad
\Pr(\max|\text{Gi contrast error}|\ge z)\le36e^{-2nNz^2}.
$$

At the observed maxima these bounds are below $1.16\times10^{-6}$ and $0.00048$. The simple symmetric models fail these pooled checks under the stronger sampling assumptions. These bounds cover the specified families. They do not correct for selecting the analysis after reading the data.

### A restricted prediction check

Estimate two slopes using only the empty suffix and first four delays. With $g=Y_{6,0}-Y_{9,0}$ at each delay, set

```math
(a,b)=\frac{\sum g\,(Y_{7,0}-Y_{10,0},Y_{8,0}-Y_{11,0})}{2\sum g^2}
=(.0108359,.0136973)\quad\text{approximately}.
```

For a new delay and suffix take the observed endpoint mean and add the observed endpoint difference times $a,b,-a,-b$ respectively. This is a prediction conditional on two other readings at that delay. On the 840 remaining inner-row cells, RMS improves from .0183378 to .0178804. X and Y worsen individually. XXX and YYY improve. There is no independent validation of the model choice.

### A simultaneous fit with imperfect preparations

Keep both sets of effects unchanged. Replace the first-axis measurement by the two effects $(I\pm n\cdot\sigma)/2$ with $n=.999(1,2a,2b)$. Its norm is below one. On the original axis states this gives exactly the slope relation above, expressed using the model's two endpoints.

Now replace each original Bloch vector $\pm e_i$ by $\beta_i\pm.989 e_i$ with

```math
\beta=\begin{pmatrix}
.005&0&-.005\\
0&-.010&-.010\\
-.005&.010&.010
\end{pmatrix}.
```

These lie in the unit ball. To obtain the offsets, average the Gi formula for $v$ over all delays, stacking its six columns as $B$. Similarly form $M$ from pooled opposite-pair means minus their grand mean in each column. The rows of $\beta$ are the least squares coefficients for $M\approx\beta B$ rounded to .005. The script verifies the rounding by rational elimination. The contraction .989 leaves room for the offsets. This adjustment uses all the data.

| Adjusted witness, maxima | Full error | Left projection | Largest cell | Pooled Iz error | Pooled Gi error |
|---|---:|---:|---:|---:|---:|
| Flag | 44.0413 | 1.8115 | .04657 | .009994 | .003293 |
| Qutrit | 50.9229 | 20.6292 | .05038 | .010004 | .003296 |

The final two columns compare observed contrasts with those of the fitted tables. Both adjusted witnesses satisfy additional bands of .020 on all 60 pooled Iz contrasts and .011 on all 18 pooled Gi contrasts. Their combined extra risk bound is below .0052. Adding the two per-delay family bounds .005541 and .000080 gives **at least 98.9% simultaneous coverage** for this specified combined region under shot independence. A witness inside that region demonstrates feasibility. It need not equal the actual population table.

## A test that separates the two architectures

**Proposed, unperformed.** At 500 ns use four histories. For each route Gi or Iz, choose either the empty preparation or XX. Randomly select one of two measurements after the history. The ordinary test is the empty suffix and final readout. The new binary test tries to tell which route occurred. Give the four histories equal weight.

Let $D_G,D_I$ be the **signed** differences of the two ordinary final-zero probabilities within each route, empty minus XX. Let $S$ be the average fraction of correct route guesses. For any quantum record of dimension at most three,

$$
\boxed{W=D_G+D_I+4S\ \le\ 3+\sqrt5\ \simeq\ 5.23607.}
$$

This is the established two-bit random access code bound for a qutrit. Its average bit recovery probability is $(2+W)/8\le(5+\sqrt5)/8$. [Tavakoli et al., Physical Review A 98, 062307 (2018), Appendix G](https://doi.org/10.1103/PhysRevA.98.062307) · [Author manuscript](https://access.archive-ouverte.unige.ch/access/metadata/0581bc0d-ed72-47f6-928e-35cfddf74b6c/download#page=14). The application here pairs the endpoint and route labels from the fitted tables and gives an explicit sampling rule.

The bound is sharp in this preparation and measurement problem. It survives shared classical randomization independent of the chosen settings because the score is linear. A four-level flag model can attain six by encoding both labels perfectly.

**Proof.** Write $E$ for the ordinary zero effect and $T$ for the effect guessing Gi. The four states enter $W-2$ with coefficients $E+T,T-E,E-T,-E-T$ respectively. Maximizing over states yields

$$
W\le 2+\mathrm{width}(E+T)+\mathrm{width}(E-T),
\qquad
\mathrm{width}(A)=\lambda_{\max}(A)-\lambda_{\min}(A).
$$

Each width is convex. Every effect is a convex combination of projectors, as seen by integrating its spectral projections above thresholds from zero to one. It suffices to bound projector pairs in three dimensions, embedding smaller spaces if necessary. Complementing either projector preserves the sum of widths. Thus either a projector is trivial, giving $W\le4$, or both may be taken rank one.

Let $c$ be the absolute overlap of their unit vectors. Their sum has spectrum $1+c,1-c,0$ and their difference has spectrum $\sqrt{1-c^2},0,-\sqrt{1-c^2}$. Hence

$$
W\le3+c+2\sqrt{1-c^2}\le3+\sqrt5.
$$

Equality is attained by taking $c=1/\sqrt5$ and using the four top eigenstates of the corresponding coefficient matrices. This shows sharpness for unrestricted preparations. It imposes no claim about saturation by the original device.

**The same fitted readings lead to different possibilities.** For the adjusted qutrit fit at 500 ns the two endpoint differences sum to 1.8006834. Any qutrit tag on those records therefore succeeds less than 85.9% of the time on average. The exactly equivalent flag realization can read the sector perfectly in principle and score 5.8006834. This is an example of discrimination by an additional operation that was absent from the original table. Whether a practical tag detector can reach useful accuracy is open.

**A prospective numerical rule.** The published 500 ns endpoint differences are .92969 and .90430. These inspired the design. Collect **fresh** observations for all eight cells, four histories times two readout choices, 1,024 independent trials each. Fix the detector, scoring, sample size, delay and threshold before collection. Reject the single-qutrit description if $\widehat W\ge5.58$. A pair of .89 endpoint differences and a .95 tag accuracy would reach this threshold.

The score sums eight independent sample proportions with coefficients of magnitude one, with some signs negative. Under the stated model and sampling design the probability of false rejection is bounded above by

```math
\exp\!\left[-\frac{2(1024)(5.58-3-\sqrt5)^2}{8}\right]<8\times10^{-14}.
```

This bound concerns shot fluctuations in this one proposed test. It does not cover drift, repeated selection, information leakage or calibration failures. No tag outcomes have been measured in the supplied dataset.

The later test must see only the physical record under study. The dimension claim assumes no entangled side resource held by the detector. Withhold route labels, earlier reported results and control logs from the detector. Randomize histories, blind the scoring and choose the readout independently after preparation. A route-dependent test or other side channel changes the boundary under examination. A failed attempt to read a flag would leave open a flag inaccessible to the chosen apparatus.

## Replay

Run **python -B check.py** from this directory with Python 3.9 or later. The [report](results.txt) includes all 39 checks. The independent arithmetic verifier needs only the standard library, the supplied qutrit coefficients and the pinned R98 data reader. Optionally run **python -B search.py** with NumPy and SciPy and save its stdout as a separate ASCII JSON file. Pass that path to **python -B check.py** to check a new candidate. Optimizer outputs can vary. The archived certificate fixes the reported example.
