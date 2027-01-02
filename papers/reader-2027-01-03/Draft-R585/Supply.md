# How many physical qubits must a closed supply contain?

**Bounded Observer R585 · Charge-resolved simulation theorem on paper**  
[The service model](../Draft-R584/Pressure.md) · [Retaining a history](History.md) · [Arithmetic and controls](supply.py) · [Transcript](supply.txt)

A machine presents a fresh noisy switch whenever asked. It returns each output before the next input arrives. Its user may keep a quantum memory, send entangled probes and choose later inputs in response to earlier outputs. Inside the machine no fresh blank cells, discarded waste or hidden controller are free.

For the efficient three-level example of R584 we find an asymptotic cost of **about 1.74287 physical qubits per fresh call** with about **0.72844 excitations initially supplied per call**. These figures describe a specific implementation task under a bare conservation law. Exact agreement with zero tolerance needs two qubits per call. For other examples even the best entropy-only estimate can be too low.

[Seth Douglas, *Bath dimension and initial entropy for closed repeated use of a quantum channel*, arXiv:2609.18267](https://arxiv.org/abs/2609.18267) treats a closed adaptive device and obtains the maximum entropy exchange as the pure-bath dimension rate, as well as a stronger tradeoff for general mixed initialization. We address a different restriction on that pure supply. Every physical cell has a fixed binary excitation, the initial total is fixed, and **each use must conserve the total exactly**. The size of each individual energy sector now matters. We give a direct proof and make no priority claim.

## 1. The physical contract

The switch and each supply cell have bare energy $\Delta|1\rangle\langle1|$ for one common gap $\Delta>0$. We count excitations. There are $L_n$ supply qubits, initially in a pure state at exactly $A_n$ excitations. The supply includes every internal register. For each intended horizon $n$ choose one unitary on switch and supply that commutes with the sum of all bare energies. Use that same unitary on each visit. Between visits the laboratory has no access to the supply. All output registers, input preparation and the scheduling of visits belong to the tester. The error is the largest trace distance of final laboratory states over all such tests of up to $n$ visits, with an initially independent supply. An early stop can be padded by unused calls. There is no requirement to return the supply to its original state.

The desired fresh channel $\Phi$ is the same on every visit. It preserves phase rotations about occupation in the sense of covariance. On an input qubit of occupation $u$, the probabilities of losing and gaining one excitation are $pu$ and $z(1-u)$ respectively. On a density matrix it acts by

```math
 \Phi(\rho)_{11}=u-pu+z(1-u),\qquad
 \Phi(\rho)_{01}=\gamma\rho_{01}.
```

Assume $`0<p,z<1`$ and $|\gamma|^2<(1-p)(1-z)$ throughout. For the stationary independent contact of R584, $z=rp$. The joint evolution commutes with the logarithm of the stationary product, so tracing out the hidden state gives the asserted covariance. At an efficient ladder the two vectors of amplitudes that retain the original bit, weighted by the square roots of the resting hidden probabilities, have squared norms $1-z,1-p$ and inner product of magnitude $|\gamma|$. They are not proportional. At the bottom and top of the ladder their magnitudes have inverse ratios, because only one bit can transfer at each endpoint.

A minimal isometry into output and a four-dimensional environment is given by

```math
 \begin{aligned}
 |0\rangle&\mapsto |0\rangle|g\rangle+\sqrt z\,|1\rangle|-\rangle,\\
 |1\rangle&\mapsto |1\rangle|w\rangle+\sqrt p\,|0\rangle|+\rangle .
 \end{aligned}
```

The orthogonal sectors $-,0,+$ have charges $-1,0,1$. The independent vectors $g,w$ are in the two-dimensional zero sector with $`\|g\|^2=1-z,\ \|w\|^2=1-p,\ \langle w|g\rangle=\gamma`$. Thus the isometry preserves charge if the environment is understood as an increment. Tracing out the output defines the complementary channel $\Phi^c$. For diagonal input its state, mean charge and entropy are

$$
 \sigma(u)=pu\oplus z(1-u)\oplus[(1-u)gg^\dagger+uww^\dagger],\qquad
 d(u)=pu-z(1-u),\qquad s(u)=S(\sigma(u)).
$$

All logarithms are natural. Write $h(x)=-x\log x-(1-x)\log(1-x)$ with continuous endpoint values. Twirling the input phase cannot reduce the complementary entropy because it mixes unitarily related environment states. It preserves the mean charge. Therefore diagonal inputs suffice when maximizing $`S(\Phi^c\rho)-\beta\,\mathrm{tr}(Q\Phi^c\rho)`$ for any real slope $\beta$, where $Q$ is the environment increment.

## 2. The exact limiting region

Let $B=\lim L_n/n$ and $A=\lim A_n/n$. Finite rates are feasible with error tending to zero exactly when, for **every** $0\le u\le1$,

```math
 \boxed{
 0\le A+d(u)\le B,\qquad
 s(u)\le B\,h\!\left(\frac{A+d(u)}B\right).
 }
```

Here $B>0$. Necessity holds even at fixed error strictly below one. Sufficiency allows sublinear overhead in $L_n$ and $A_n$. No efficiency of circuit synthesis or spatial locality is assumed.

A useful scalar reduction sets $\ell_B(u)=h^{-1}(s(u)/B)$ on the increasing half of binary entropy. First require $B\ge\max s/\log 2$. Each input then leaves an interval for $A$,

$$
 B\ell_B(u)-d(u)\le A\le B(1-\ell_B(u))-d(u).
$$

The intersection is nonempty exactly when every pair of these intervals intersects, since the largest left endpoint cannot exceed the smallest right endpoint. In particular the full minimum size test reduces to

$$
 |d(u)-d(v)|+B[\ell_B(u)+\ell_B(v)]\le B\qquad\text{for all }u,v.
$$

The endpoints $u=0,1$ already imply $A\ge z$ and $B-A\ge p$. At the entropy-only candidate $B_0=\max s/\log 2$ the unique maximizing $`u_*`$ forces $`A_0=B_0/2-d(u_*)`$. Strict concavity follows already from the two nonzero change probabilities on the open interval.

### Necessity

Feed $n$ copies of $\sqrt{1-u}|0,0\rangle+\sqrt u|1,1\rangle$ with an untouched reference at each visit. Assign the reference *minus* its occupation as a bookkeeping label. Each input-reference pair starts with net label zero. In the ideal tester state the sum of reference occupations minus the sum of output occupations is a classical label $k$, distributed as the sum of $n$ independent increments of mean $d(u)$. The nonzero eigenvalues of that tester state are products from the spectrum of $\sigma(u)$, by purifying the ideal implementation. In particular almost all weight lies at $|k/n-d(u)|\le\eta$, and all but vanishing weight lies on eigenvalues at most $\exp[-n(s(u)-\eta)]$ for any fixed $\eta>0$. Both statements follow from the weak law of large numbers applied to bounded random variables on the nonzero support.

In the actual implementation a tester label $k$ requires a bath with exactly $A_n+k$ excitations. Since initial bath and test are pure, the reduced tester state is block diagonal and its rank in this sector cannot exceed $\binom{L_n}{A_n+k}$, taken as zero for impossible charges. Projecting onto its support must give ideal probability at least one minus the trace-distance error. If the claimed conditions fail, choose a small fixed $\eta$. Either the typical charge interval is impossible, or the sum of the rank bounds over its $O(n)$ labels is exponentially less than $\exp[n(s(u)-\eta)]$. Here we used $\binom{L}{a}\le\exp[Lh(a/L)]$ and continuity. The support then catches vanishing ideal probability, a contradiction. This argument also gives a lower bound tending to one on the worst error when the region is violated by a fixed amount.

### Sufficiency, part one. Allocate space by the amount of charge actually received

Put $`G(\beta)=\max_u\{s(u)-\beta d(u)\}`$. The maximizing $\sigma_\beta$ has full rank because both endpoint inputs leave a missing change label and a small mixture with a full-rank output increases entropy by order $-\epsilon\log\epsilon$. For each $\beta$, first variation toward any complementary output gives

```math
 \mathrm{tr}\,\Phi^c(\rho)[-\log\sigma_\beta-\beta Q]\le G(\beta).
```

The observables on the left commute. The maximizing state is continuous in $\beta$ by compactness and strict concavity, so the eigenvalues of the bracket stay bounded on every compact slope interval. Also $G(\beta)\ge0$ by the input with $d(u)=0$.

The region implies for every slope

$$
 G(\beta)\le C_\beta=B\log(1+e^{-\beta})+\beta A .
$$

Indeed $s(u)$ is bounded by the sector entropy, and maximizing that entropy minus $\beta d$ over all allowed sectors gives the displayed expression. Give the construction rates $B'=B+2\eta,\ A'=A+\eta$ for a fixed $\eta>0$. Write $g'(x)=B'h((A'+x)/B')$ here, with the prime denoting the enlarged supply. Then

```math
 C'_\beta-C_\beta
 =\eta\log[(1+e^\beta)(1+e^{-\beta})]\ge 2\eta\log2 .
```

At step $j\le n$ imagine the ideal environment of $j$ fresh uses. In its sector $k$, retain only charges with $x=k/n\in[-z-\eta/2,p+\eta/2]$. For each retained sector choose **its own** slope
$\beta=\log[(B'-A'-x)/(A'+x)]$.
All slopes used are in a fixed compact interval and $`g'(x)=C'_\beta+\beta x`$. Retain the eigenvectors of $\sigma_\beta^{\otimes j}$ in this sector for which

$$
 -\log(\text{eigenvalue})-\beta k\le jG(\beta)+n\eta\log2 .
$$

The number of these vectors is at most

$$
 \exp[jG(\beta)+\beta k+n\eta\log2]
 \le \exp[n(g'(x)-\eta\log2)] .
$$

The first inequality uses unit total eigenvalue mass, the second $j\le n$, $G\ge0$ and the strict slack. Denote the joint projection across sectors by $P_j$, with $P_0=I$. The projections for successive prefixes need not commute. Distinct slopes at the **same** step occur in orthogonal sectors.

### Sufficiency, part two. A uniform bound even for feedback

Fix any tester. In the ideal process the discarded probability at each prefix is exponentially small in $n$, uniformly in that tester. For the charge restriction, conceptually measure each ideal environment increment. Conditional on previous labels its expectation is in $[-z,p]$ because the current input has some reduced state, even if entangled with the laboratory. Each increment lies in $[-1,1]$. A bounded-difference estimate controls either tail beyond the stated window.

For a particular retained sector, fix its slope and instead conceptually measure every past environment in the common eigenbasis of $\sigma_\beta,Q$. The probability of a prefix violating that sector's information threshold is bounded above by the corresponding upper tail without fixing the sector. The measured quantities $-\log\lambda-\beta q$ have conditional means at most $G(\beta)$ and a common bounded range. These conceptual measurements leave every subsequent ideal tester marginal unchanged when their outcomes are ignored, because the measured factors never interact again. The chosen basis can be different in each calculation of a tail bound.

For clarity, if the conditional range length is at most $R$ and conditional means at most $g$, the probability that a sum of $j$ values exceeds $jg+t$ is at most $\exp(-2t^2/(jR^2))$. The log conditional moment generating function centered at the conditional mean has zero value and slope at zero. Its second derivative is a variance under a tilted law, at most $R^2/4$ by centering at the range midpoint. Integrate twice, iterate conditional expectation and optimize Markov's exponential bound. Applying this estimate and summing over the at most $2n+1$ sectors gives
$\mathrm{tr}[(I-P_j)\rho_{E^j}]\le C n e^{-c n}$
for constants depending on the channel and slack alone.

### Sufficiency, part three. Nothing is thrown away

Encode the successful subspace $\mathrm{ran}(P_j)$ at tick $j$ as a labeled direct summand of the physical supply. At each step apply the fresh isometry conceptually to the previous successful sector. Map its projected part into the new successful subspace. Map the orthogonal remainder **isometrically** into a new failure subspace indexed by this step. On all previous failures return each subsequent input unchanged and advance the time label. This is a coherent direct sum. It needs neither measurements nor postselection. The failure dimension at charge $k$ for a new failure at step $j$ is bounded by the sum of at most four previous successful dimensions at charges $k,k\pm1$. Indeed project onto $I-P_j$ the space $\mathrm{ran}(P_{j-1})\otimes E$ charge by charge.

There are polynomially many tick and failure labels. For $k/n$ in the retained window or one step from it the sector entropy varies by $O(1/n)$ under a one-step change of $k/n$. Every needed charge stays a fixed distance from the boundaries of the enlarged supply in rate units. Rounding $nB',nA'$ to integers costs a constant in the log count. Using

$$
 \binom{L}{a}\ \ge\ (L+1)^{-1}\exp[Lh(a/L)]
$$

leaves room for all these subspaces, because the spare term $n\eta\log2$ dominates the logarithm of every polynomial. The binomial inequality follows by considering the mode of a binomial with success probability $a/L$. All cell counts include the tick and failure records. Encodings can be assigned inside the existing excitation sectors. No separate clock register is exempted.

Within each sector of total input-plus-supply charge the specified maps from all times $0$ through $n-1$ form a single partial isometry. Distinct time images are orthogonal and each step preserves charge. Extend orthonormal bases in that sector to obtain a unitary and take the direct sum over sectors. This proves that one fixed unitary suffices. There is no constraint on its later action after the $`n`$th tick.

Purify the tester operations. In the conceptual ideal spaces, the norm distance between the ideal state at step $j$ and the unnormalized successful part of the actual state increases by at most $`\|(I-P_j)\Psi_j^{\rm ideal}\|`$. This follows by the triangle inequality, isometric evolution and contraction of $P_j$. Thus the final norm difference is at most $n\sqrt{C n e^{-cn}}$. The total probability on failure branches tends to zero since the squared norm of the successful part tends to one. Tracing out the encoded supply on the successful part has the same effect as tracing out its conceptual environment. The failure subspaces are orthogonal there. Hence the final laboratory trace distance tends uniformly to zero. Letting $\eta$ decrease to zero sufficiently slowly proves the closed region.

## 3. What the efficient three-level contact costs

For a common operating price the [earlier efficiency calculation](../Draft-R584/Pressure.md) chooses a specific ladder. The worked example $r=1/2,D=3,m=2,h_{\rm overhead}=1$ gives $p\approx0.75968012,\ z=p/2,\ |\gamma|\approx0.26472063$. With $s$ measured in nats the numerical optimizer and supply rates are

| Parameter | Value |
|---|---:|
| Input occupation $`u_*`$ maximizing entropy exchange | 0.458822 |
| $`s(u_*)`$ | 1.208063 |
| Minimum qubits per use $B_0$ | 1.742867 |
| Initial excitations per use $A_0$ | 0.728437 |
| Excitations absorbed per ordinary loaded attempt | 0.759680 |

Here charge conservation can be met **at** the entropy-only asymptotic minimum. The following check covers the whole input interval, including coherent adaptive experiments through the theorem.

Write $R=(1-u)gg^\dagger+uww^\dagger$ and $D_0=ww^\dagger-gg^\dagger$. On the open interval,

$$
 -s''(u)\ge\frac p u+\frac z{1-u}
 +\frac{(2-p-z)^2-4|\gamma|^2}{1-pu-z(1-u)}.
$$

To see the last term, diagonalize $R$ with eigenvalues $r_i>0$. The negative entropy second derivative of this block is the sum of $`|(D_0)_{ij}|^2`$ times the divided differences of $\log$ at $r_i,r_j$, with the diagonal interpreted by continuity. This follows from differentiating the matrix log, for example by integrating $(R+tI)^{-1}D_0(R+tI)^{-1}$ for $t\ge0$. Each divided difference is at least $2/(r_i+r_j)$ by convexity of the reciprocal. Cauchy–Schwarz against the entries of the sign of $D_0$ then bounds the sum below by $`\|D_0\|_1^2/\mathrm{tr}(R)`$. The sign is unitary because $D_0$ has opposite nonzero eigenvalues in sign. Evaluating the two-by-two determinant gives the stated numerator.

At $B_0,A_0$ put $`x(u)=1/2+(p+z)(u-u_*)/B_0`$. The negative second derivative of the available sector entropy is $(p+z)^2/[B_0 x(1-x)]$. The [rational check](supply.py) proves that the preceding lower bound on $-s''$ exceeds this expression on every one of 100 subintervals. Thus the available entropy minus the required entropy is convex. It has value and derivative zero at $`u_*`$ and so is everywhere nonnegative. An equivalent interpretation is that the drop in complementary entropy from its maximum dominates the loss of log volume from moving off the middle charge sector.

The arithmetic uses the following enclosures. At width $y$, minimizing $(1+C)/p$ in the tilt gives $a=\sqrt{1+y}/(\sqrt{1+y}+\sqrt{1+16y/7})$. The remaining stationary equation is
$k(1-\cos y)-(1+ky)\sin y=0$ with $k=1+9a/7$. The signs at $2.5327049966$ and $2.5327049967$ bracket the unique optimum. Uniqueness can also be seen directly. The equation is $\tan(y/2)-y=1/k$ on $(0,\pi)$. At any root the left side is positive and its derivative is greater than one since $y>2$ there. The derivative of $1/k$ is below one, by differentiating the displayed $a$. There is a sign change from negative to positive. The script propagates rational intervals through the two retained amplitudes, the complementary eigenvalues and the entropy derivative. It obtains $`0.759<p<0.760`$, $0.263<|\gamma|<0.266$, $`0.4588218<u_*<0.4588221`$, $`1.7428<B_0<1.7430`$ and $`0.7283<A_0<0.7286`$. The tighter digits in the table are floating estimates.

### When charge adds a strict cost

Take the balanced full-transfer ladder $D=8$, $r=0.99$, $y=\pi$, $a=1/2$. Then $p=(1-r^7)/(1-r^8)$ and $z=rp$. Both exceed $0.85$. The complement has four labels and their combined probability of a charge change is at least $0.85$. Thus $s(u)\le \log2+h(0.85)$ by first recording whether the charge changed and allowing at most two labels within either answer. This bound in bits is below $1.61$. Charge alone requires $B\ge p+z>1.70$. Moreover equality at $p+z$ would force a zero-volume-rate shell at each endpoint despite the positive endpoint entropies $h(p),h(z)$. This is a strict example within the ladder family.

### Zero error and the price of a small tolerance

For any of these full-rank channels exact simulation at $n$ visits requires at least $2n$ physical qubits initially carrying at least $n$ excitations and with at least $n$ empty places. Indeed all moves up and all moves down have positive probability under two different deterministic input strings. A pure bath also needs dimension at least $4^n$ from the rank of the output with maximally entangled tests. Two qubits per use initialized with one excitation attain all three limits. Identify the four environment labels with the zero, one and two excitation sectors of the pair, use the isometry on a fresh pair, then rotate the supply pairs by one place. Extend the isometry within each sector as above. Repeating this single unitary visits every pair once.

## 4. What has been paid for

There is an explicit conserved energy and the supply stores all waste coherently. The energy span of the bare bath is $L_n\Delta$. Its initial energy is $A_n\Delta$. The above unitary can be realized at one stroboscopic time $T$ by a time-independent Hamiltonian. Take the Hermitian log of the target after removing the bare evolution, separately in each conserved sector. The added generator commutes with the bare one and has norm at most $\pi\hbar/T$. Its support can involve the whole supply.

The construction gives neither local implementability nor a passive initial state. The pure cells are prepared resources. The controls needed to synthesize the matrix, timing and arrival of the laboratory inputs, and later restoration of the original stock are outside this task. Bare charge is an explicit added conserved quantity. The R584 quoted loading bill includes the full interaction, and it cannot be identified with this bare charge. The simulator reproduces the fresh single-wait channel. It need not reproduce interventions during a wait, access to an interior retained for repeated loading, or a test of the full Hamiltonian's work ordering. These qualifications are essential if the result is used to discuss an autonomous observer.
