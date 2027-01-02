# A smooth pressure setting carries an unavoidable spread

**R593 · What a finite quantum controller can set, measure and return**

[Collision bank](Elastic.md) · [Gravity test](Fork.md) · [Measurement conditioning](Limits.md) · [The returning reader](Reader.md) · [Independent test](weights.py) · [Output](weights.txt)

A finite device can set all six **mean** pressures continuously, with exactly fixed energy and momentum. But whenever those six knobs respond smoothly and independently, every nonzero pressure combination has nonzero spread in one use of the device. The more precisely they are set, the easier nearby settings must become to distinguish. The same reasoning applies to a curvature meter if geometry responds to the program.

This note uses ordinary finite-dimensional quantum mechanics and the ideal packet costs of [Elastic](Elastic.md). Its pressure observables are the commuting kinetic entries at launch. A coupling of their expectations to a classical spacetime would be a separate physical premise.

## 1. Operating the device

Let $S$ be the seven-by-six matrix of pressure rows in [Elastic](Elastic.md), in the same frame and component order. Its table lists **six times** these rows. Let $D$ have rows $S_j-S_0$ for $j=1,\ldots,6$. Then $\det D=-128/27$. Write $K$ for the six-by-seven inverse allocation map. For a row $s$ of desired pressure changes take the last six entries of $sK$ to be $sD^{-1}$ and the first to be their negative sum. Thus $KS=I$ and $K\mathbf1=0$.

Let $w$ be positive weights of sum one. Prepare a stationary controller in $\sum_j\sqrt{w_j}|j\rangle$ with zero counter. The controlled collision permutations send the four mobile slots from setting 2 to

```math
 |\Psi(w)\rangle=\sum_{j=0}^6\sqrt{w_j}\,|j\rangle|B_j\rangle .
```

Here $|B_j\rangle$ is the binary occupation pattern of the corresponding four carriers. This is a unitary operation on the full register, since it applies a permutation in each control sector. All seven components have **five packets and four-momentum $(9,0,0,0)$** including the controller. All four charges therefore have zero variance. The mean spatial stress is $\mu=wS$ and a small desired change $s$ requires $w\mapsto w+sK$. Any interior point permits six independent motions and their repetitions. Constant phases on the amplitudes are immaterial for these readings.

The control moves in this chart are state preparation assumptions. In particular there is no claim that one fixed unitary can add the same pressure change to every unknown input. Finite Hilbert dimension allows continuous amplitudes without providing arbitrary real input precision, a way to clone them or an unlimited number of distinguishable settings.

**A fixed local reader.** Probe only the three binary occupancies in lanes 1, 2 and 8, in that order. The seven codes are

| Setting | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| Record | 000 | 110 | 111 | 100 | 101 | 011 | 001 |

Three controlled XOR gates into blank bits suffice irrespective of $w$. Two binary observations could distinguish at most four outputs. An exact record in an arbitrary finite quantum memory requires at least seven orthogonal states. Occupancies refer to the launch ports before translation, so no access to the distributed wave after launch is assumed.

A separate unit-mass recording packet with eight degenerate internal states would raise the energy per cell from nine to ten and the particle count to six, keeping all spatial momentum and kinetic pressure unchanged. Alternatively include the three bits in the resting controller, multiplying the assumed $14L$ states for a side-$`L`$ torus by eight. This option spends internal degeneracy instead of rest mass. The model charges no additional interaction stress or switching work. A physical apparatus would have to justify that idealization.

Undo the record before the inverse collisions and the original controller returns coherently. Keep the record and the occupations can still return, but the reduced program becomes $\mathrm{diag}(w)$. Its overlap probability with the initial pure program is $\sum_j w_j^2$, only $1/7$ for equal weights. A record of a definite branch costs no such coherence. As in [the returning reader](Reader.md), recovery of the source labels and erasure of a measurement history are separate requirements.

## 2. The uncertainty and the information are exact inverses

For one cell the full pressure covariance is
$$
 V=S^T\big(\mathrm{diag}(w)-w^Tw\big)S,\qquad
 \det V=(\det D)^2\prod_{j=0}^6w_j .
$$
Subtract row 0 from all pressures. The remaining covariance is the conjugation by $D$ of the six-category diagonal minus a rank-one matrix. Factoring the six diagonal entries from its determinant leaves $1-\sum_{j>0}w_j=w_0$. Consequently every interior setting fluctuates in all six pressure directions.

The observed branch has score vector $\partial_\mu\log w_j=K_{\cdot j}/w_j$. Its information matrix and the pure-state quantum information matrix coincide,
$$
 I=K\mathrm{diag}(1/w)K^T=V^{-1}.
$$
For the first equality with the quantum expression, differentiate the square-root amplitudes. The derivative is orthogonal to the state and the pure-state information is four times its real Gram matrix. For the inverse identity the centered pressure rows and the score columns have cross-covariance $I_6$ by $KS=I_6$. Both are bases of the six-dimensional space of zero-mean functions on the seven outcomes. Hence one is the inverse covariance transform of the other. No phase reference is needed to attain this information.

For the equal-weight setting $\mu=(41,41,41,13,13,-13)/21$. The sum of the three diagonal pressures has mean $41/7$ and variance $4/147$. An unknown mean differs from a known branch. One use draws a seven-valued result even at arbitrarily precise control calibration.

## 3. A bound that also applies to the geometry meter

Here is a direct proof independent of the particular branch alphabet. On a smooth finite pure state family let $F$ be four times the real Gram matrix of the derivatives with the state direction projected out. For fixed Hermitian meter entries $A_i$ let $J$ be the Jacobian of their means with rows indexed by readings, and $C$ the real symmetrized covariance matrix. The vectors
$$
 (A_i-\langle A_i\rangle)|\psi\rangle,\qquad
 2(1-|\psi\rangle\langle\psi|)\partial_j|\psi\rangle
$$
have real Gram blocks $C,J,J^T,F$. The off-diagonal block follows by differentiating the expectation. Thus

```math
 C\succeq J F^+ J^T,\qquad \mathrm{rank}\, C\ge\mathrm{rank}\, J .
```

Indeed project the first vectors onto the span of the second. The superscript $+$ is the inverse on the support and zero on the kernel. For a joint classical record one can use commuting pointer observables on the enlarged state after the fixed readout. These bounds also hold on smooth purifications using the corresponding enlarged $F$.

For $N$ independent copies of section 1, $F=NV^{-1}$ because the projected state derivatives on different copies are orthogonal. Any fixed readout with a locally unbiased estimate of $\mu$ has $J=I_6$, so its covariance is at least $V/N$. Reading the three bits of each copy and averaging the corresponding pressures attains equality in every direction simultaneously. A fixed additional device acting unitarily on the input and independent blank ancillas preserves the Gram bound.

**Consequence for the [gravity test](Fork.md).** Suppose its six pressure parameters are smooth finite quantum preparation coordinates, and the twenty curvature readings are means of fixed physical meters on the resulting smooth state family. On a branch satisfying its nonzero Einstein response with constant coefficients also across these trials, the curvature Jacobian has rank six because the six independent stress changes are a fixed linear contraction of curvature changes. Thus the curvature covariance has rank at least six. If the coefficients vary across trials, project away the two directions of $G$ and the metric in the stress variation. The space they span intersects the transverse pressure space in dimension at most one, since the metric has a nonzero charge column. This gives rank at least five even then. If $G$ contracted with the trial normal is independent of the metric contracted with it, the intersection is zero and rank six follows.

**The complete geometry comparison gives a stronger dimension bound.** Assume all the hypotheses and the no-hidden-pair branch of [Fork, section 5](Fork.md). Its designated pressure derivatives satisfy $\delta G=\gamma\delta T$ with $\gamma\ne0$ even at singular background points. For each of the 38 orientations the six curvature changes must span that orientation's six-dimensional double-normal space. The [orientation certificate](../Draft-R592/ThirtyEight.md) shows that together these span **all twenty** algebraic curvature coordinates. The ability to append scans makes these tangents available together at the same state. If all twenty readings come from one fixed finite quantum meter with the same output state at zero move, its real covariance must have rank twenty. A meter that changes its calibration, input apparatus or baseline state with the chosen orientation does not automatically satisfy this condition.

Consequently a pure program on its own needs dimension at least eleven if all parameter dependence must enter by that program, because a normalized complex vector modulo phase in dimension $d$ has at most $2d-2$ real tangent directions. A parameter-independent unitary with fixed ancillary inputs cannot raise that rank. A mixed-state program needs at least $d=5$ since trace-one Hermitian matrices have $d^2-1$ real entries free. A single classical joint output alphabet needs at least **21 possible words**, since $m$ probabilities have dimension at most $m-1$. A single seven-setting program cannot by itself supply this whole comparison. Physical orientations, clocks, environments or additional cells can provide further degrees of freedom. These are bounds on a single smooth accessible family, not counts of independent readings in one shot.

These dimensions are not artifacts of loose counting in the pure-state case. For a purely mathematical example take $|0\rangle$ in dimension eleven, with the twenty real tangent vectors $|j\rangle,i|j\rangle$ for $1\le j\le10$. Let $H_l=|v_l\rangle\langle0|+|0\rangle\langle v_l|$ for these tangents. Use twenty effects $I/21+H_l/500$ and a final effect obtained by subtracting their sum from the identity. All are positive by the triangle inequality. Output the twenty coordinate vectors on the first twenty labels and zero on the last. The mean Jacobian at $|0\rangle$ is $2I_{20}/500$. The example realizes rank only. It supplies neither a dynamical production of curvature nor the reference frame needed to read it.

Even without the Einstein form, if **all** the curvature readings are sharp across an open six-pressure chart, then all their derivatives vanish. On a connected local chart curvature must stay constant. The six spatial stress directions still give six independent trace-free changes because no nonzero pure metric multiple has zero charge column. This would exhibit the hidden pair of [Fork](Fork.md) under its scan assumptions. Sharpness at a single point would give zero derivative there only. A classical external geometry, a setting-dependent meter, or a solution whose geometry is not itself a finite quantum record lies outside this argument. The bound concerns record spread and implies no microscopic spacetime fluctuations by itself.

## 4. Correlating the cells beats independent averaging

Take $N$ copies. An aggregate measurement sees the count vector $m$ with nonnegative integer entries and $\sum m_j=N$, giving mean-per-cell reading $\hat\mu=mS/N$. Because the seven rows are affinely independent, this reading determines the entire histogram. The mean constraint $\mathbb E\hat\mu=wS$ is equivalent to $\mathbb E m=Nw$. Superposition phases cannot change these count probabilities for the commuting launch pressures.

There are $\binom{N+6}{6}$ count records. Distinguishing all of them requires at least the ceiling of the binary logarithm of this number in bits. A fixed streaming reader can use six counters modulo $N+1$ for settings 1 through 6. Each of the three-bit codes controls a reversible increment. Uncompute the temporary code while the cell is present. After the last cell the missing count follows from the known length. A variable stopping point also needs a visit count. This uses one pass with local access to each code and requires a serial input or a travelling reader. It assumes the launch registers can be held through the visit or that independent trials arrive in succession, unlike the simultaneous access in the pressure calculation. No arbitrary-distance data transfer is free.

The simple array costs $9N$ energy units and $5N$ packets, plus any separate reader. In a larger volume at fixed density the statistic is a spatial average. Co-locating $N$ banks in separate slots multiplies the local stress and the energy by $N$ before normalization. One cannot exchange the two descriptions inside a nonlinear law without a limit theorem.

**A sharp count bound.** Put $r_j=Nw_j-\lfloor Nw_j\rfloor$. Measure squared error in the calibrated coordinates of the seven weights. For every joint program with this mean,

```math
 \mathbb E\|(\hat\mu-\mu)K\|_2^2
 =\sum_j\mathrm{Var}(m_j/N)
 \ \ge\ \frac1{N^2}\sum_j r_j(1-r_j).
```

For every integer $m$, the product $(m-k)(m-k-1)$ is nonnegative. Apply this with $k=\lfloor\mathbb E m\rfloor$. Equality requires the two nearest counts, or the single count at an integer. Thus a deterministic exact mean is possible precisely when every $Nw_j$ is integral. At equal weights, seven copies already allow a sharp aggregate by routing one cell to each branch. No random measurement is needed for that known setting.

All seven lower bounds can be attained **together**. Order the categories $0,1,6,2,3,4,5$. Write $A_0=0$ and let $A_j$ be successive cumulative sums of $Nw$ in this order. With one uniform shift $U$ on $[0,1)$ use the successive differences of $\lfloor A_j+U\rfloor$. These are nonnegative, sum to $N$ and have the prescribed means. Each is a floor or ceiling of its target. There are at most seven shift intervals since the two endpoint cuts coincide. One needs no continuous random source. A finite pure program superposes the corresponding sorted words with amplitudes given by square roots of the interval lengths, each word using the unchanged collision gates. A classical mixture has exactly the same pressure statistics. Word preparation and correlations are real resources, and the marginal distribution of a particular position need not be $w$. A further random cyclic shift makes each position identically distributed if required.

Because the first three categories have trace $17/3$ and the others trace six, their combined count also attains the nearest-integer bound. Put $v=w_0+w_1+w_6$ and $`r=\{Nv\}`$, the fractional part. For the sum of diagonal mean pressures,

```math
 \mathrm{Var}_{\min}=\frac{r(1-r)}{9N^2},
 \qquad \mathrm{Var}_{\rm independent}=\frac{v(1-v)}{9N}.
```

At equal weights the values for thirteen cells are about 0.000161 and 0.002093 respectively. The first value is optimal for this trace even among arbitrary quantum programs supported on these branch words.

For all seven weights together, $\sum r_j$ is an integer between zero and six. At fixed sum $b$, concavity gives $\sum r_j(1-r_j)\le b(7-b)/7\le12/7$. Thus the root mean square calibrated error is at most $\sqrt{12/7}/N$. This worst-case constant is sharp for $N\ge3$ by choosing all seven fractions $3/7$ and distributing the remaining $N-3$ integer units. This is optimal in the stated weight norm. It need not minimize every pressure projection simultaneously.

## 5. Keeping a smooth program near count boundaries

The optimal rounding rule has a cost which matters for the gravity argument. At a grid point it can make the pressure exactly sharp. By section 3 a differentiable quantum family through that state cannot have a full-rank pressure derivative there. Square roots of newly occupied probabilities are singular at such boundaries. Here is a smooth substitute with almost the same accuracy.

Let $M=\binom{N+6}{6}$, choose $a>0$, and range over all histograms. Use probabilities

```math
 p_m=\frac{\exp(-a\|m\|_2^2+\theta\cdot m)}{\sum_h\exp(-a\|h\|_2^2+\theta\cdot h)}
```

with the last component of $\theta$ fixed to zero. Set $\theta$ so that $\mathbb E m=Nw$. The log denominator minus $\theta\cdot Nw$ is coercive for interior $w$ because each nonconstant linear functional has strictly larger maximum on the count simplex than its value at the interior target. Compactness of the unit sphere in the six parameters gives a uniform margin for that fixed target. The Hessian is the positive definite covariance of the six independent counts. The minimizer is unique and varies smoothly by the inverse function theorem. All amplitudes $\sqrt{p_m}$ are strictly positive.

Among distributions of the given mean this choice minimizes $`a\,\mathbb E\|m-Nw\|_2^2-H(p)`$, where $H$ is entropy in nats. Substitution shows the difference for any competitor is its relative entropy against $p$, nonnegative by the logarithm inequality. Comparing with optimal rounding and using $0\le H\le\log M$ gives

```math
 0\le N^2\mathbb E\|(\hat\mu-\mu)K\|_2^2-\sum_jr_j(1-r_j)
 \le \frac{\log M}{a}.
```

Choosing $a=(\log M)/\epsilon$ costs at most an extra $\epsilon/N^2$ in squared error while retaining differentiability. Exact minimum at a sharp point is excluded. For fixed $N$, demanding vanishing error there forces a diverging state derivative by section 3. In this family the score is linear in the centered counts, so the pressure covariance and information remain exact inverses. The result is a preparation tradeoff. Correlated inputs are not a way to estimate a pre-existing unknown independent program more precisely.

**Testable consequence within the model.** Compare thirteen independently programmed cells and the common-shift program at equal weights. Their total four-charges and mean pressures agree. Their trace variances differ by a factor of thirteen. Charge leakage, extra control stresses or correlated detection errors can spoil the comparison. If an inferred response differed between the two settings after those effects were controlled, an assumption that only the mean matters would need re-examination. This is a proposed control experiment, with no gravitational signal predicted independently of a coupling model.

## Reproduction

Run **python -B weights.py** with Python 3.11 and NumPy. The code independently enumerates the charge sector, builds the controlled permutations, checks the three-bit reader, differentiates the state, and verifies the variance floors for 288 rational count settings. It solves the smooth count problem numerically in 18 cases. These tests concern finite quantum records. They neither certify the [continuum gas assumptions](Gas.md) nor justify replacing the actual source of a single geometry by its expectation.
