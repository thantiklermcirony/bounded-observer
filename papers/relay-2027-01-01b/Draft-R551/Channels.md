# What if the reader already has a record of the route?

**Daniel John Murray · Bounded Observer R551 · 1 January 2027 · Written mathematics and a prospective test**

[Calculation](channels.py) · [Transcript](channels.txt)

In the R550 travelling-control experiment, each station picks one of two routes. A record of just **one** route can raise the apparent alignment score even when the usual negative control is exactly fair. A record of **only their parity**, however accurate, cannot raise it in the readout model below. Two complementary negative controls recover the original bound even with a complete route record.

## 1. What reaches the reader

Condition on the source setting and previous history. Choose independent uniform signs $s_1,s_2$, including dummy signs on bypass. Choose active or bypass with equal probabilities independently of them. The control coherence multiplier is

$$
 w=(a_1+i s_1 b_1)(a_2+i s_2 b_2)
$$

on active trials and one on bypass, with $a_j^2+b_j^2\le1$. This assumes the two target preparations factor and the extra register does not change either overlap. Independent of everything so far, apply the R550 fair sign mask $f$ to the control coherence. Multiply the binary readout by $f$ on bypass and by $-fs_1s_2$ on active trials. A positive result is success.

First take a control initially in $|+\rangle$ and a finite quantum register in state $\sigma_s$ conditional on the two signs. The reader receives

```math
 \tfrac12\begin{pmatrix}1&f\bar w\\fw&1\end{pmatrix}\otimes\sigma_s .
```

The register may be joint across stations, with arbitrary noncommuting states. Its conditional state is the same on bypass and active trials. The binary measurement can use the entire register but gets no separate branch or mask label. The apparatus must lock the outcome before scoring information is released. If the signs are physically fresh and independent of all earlier registers, pre-existing records have $\sigma_s$ constant. Allowing dependence explicitly relaxes that premise.

Write $\Sigma=E\sigma_s$, $\Delta_j=E[s_j\sigma_s]$, $\Delta_{12}=E[s_1s_2\sigma_s]$, $u=b_1b_2$, $h=1+u$, $A=a_1a_2$, $c_1=a_1 b_2$, $c_2=b_1 a_2$. Maximizing over all binary measurements, including measurements with complex phases, gives

```math
 K=h\Sigma-A\Delta_{12}-i(c_1\Delta_1+c_2\Delta_2),
 \qquad \boxed{\ p_*=\tfrac12+\tfrac14\|K\|_1\ }.
```

Here $`\|\cdot\|_1`$ sums singular values. Averaging the corrected sign over $f$ removes the diagonal blocks of the readout observable. Its upper right block $C$ is a contraction. Conversely any contraction works by taking the other off-diagonal block $`C^*`$ and zero diagonals. With $k_s=1-s_1s_2 w$ using the active $w$, the success probability obeys $`4p-2=\mathrm{Re}\,\mathrm{Tr}(CK)`$ and $K=E[k_s\sigma_s]$. The polar decomposition attains the trace norm. A route-independent mixed control just multiplies $C$ by a common complex factor of modulus at most one.

Only the average state $\Sigma$ is needed on bypass. If that average is instead $\Gamma$, the expression for $K$ acquires the additional term $\Gamma-\Sigma$. This distinction matters when a record also identifies the branch.

For the common average the Hermitian part $E[(h-A s_1s_2)\sigma_s]$ is positive since $h\ge|A|$. Its trace is $h$. A matrix has trace norm equal to the real part of its trace exactly when it is positive semidefinite, by equality on each singular vector pair. Thus

```math
 p_*=(3+u)/4\quad\Longleftrightarrow\quad c_1\Delta_1+c_2\Delta_2=0 .
```

Parity alone leaves both first moments zero. Two real overlaps or two purely imaginary overlaps leave both coefficients zero. A real overlap at one station and an imaginary overlap at the other can expose a single route record.

## 2. Product records, joint records and measurable bounds

Let $`D_j=\|\Delta_j\|_1`$ and $`D_{12}=\|\Delta_{12}\|_1`$. The best probability of guessing the corresponding sign or parity from the register alone is $(1+D)/2$, by optimizing a binary observable. A particular unsuccessful guessing measurement supplies no upper bound on $D$.

For local product records $\sigma_s=\rho_{s_1}\otimes\eta_{s_2}$, put $R=E\rho_{s_1}$, $X=E[s_1\rho_{s_1}]$ and analogously $S,Y$ for the second station. Then

$$
 K=hR\otimes S-A X\otimes Y-i(c_1 X\otimes S+c_2 R\otimes Y).
$$

In particular $D_{12}=D_1D_2$, and the local sign distances are the global ones. For joint records the two marginal registers can each be independent of both signs while together determining $s_2$. A classical example stores a fair sign $r$ in one register and $r s_2$ in the other. Local calibration alone misses this case.

**A sharp bound from three distance ceilings.** For arbitrary joint records there is a small linear program. Let $v=(x,y,z)$ be the posterior means of $s_1,s_2,s_1s_2$ given a measurement outcome. Put

$$
 L(v)=\sqrt{(h-Az)^2+(c_1x+c_2y)^2}.
$$

The trace norm above equals the maximum of $E L(v)$ over measurements of the side register alone. Indeed diagonalize an optimizing unitary $C$ and use its spectral projections as the measurement. Conversely for any measurement with effects $P_i$, choose a unit phase per outcome to align the corresponding complex value. Their weighted sum $\sum_i e^{i\theta_i}P_i$ is a contraction by Cauchy–Schwarz.

Use eleven possible values of $v$. They are zero, the six signed coordinate unit vectors, and the four $(s_1,s_2,s_1s_2)$. Choose nonnegative probabilities adding to one, require $Ev=0$, impose $E|x|,E|y|,E|z|$ at most the three respective distance ceilings, and maximize $E L(v)$. This is sharp over all compatible register ensembles without a dimension restriction.

To see this, posterior means lie in the tetrahedron with those four sign vertices, since the four conditional probabilities are $(1+s_1x+s_2y+s_1s_2z)/4$. In each closed octant the vertices of the cut tetrahedron belong to the eleven listed points. The coordinate planes meet its edges at signed axis points, and the axes cut it in unit segments on each side of zero. Splitting a posterior among these vertices preserves the absolute moments within that octant and can only increase the convex objective. Each absolute moment is bounded by the optimal guessing advantage. Conversely draw the vertex with its prescribed probability and draw the signs from its posterior. The unconditional signs are uniform by $Ev=0$. A classical register recording the vertex attains the objective and the stated distances.

For **classical independent local** records the sharper exact worst case at fixed $D_1,D_2$ is independent erasure. Reveal sign $j$ with probability $D_j$, otherwise report nothing about it. Indeed the posterior obeys $z=xy$ with independent $x,y$. The function $L(x,y,xy)$ is separately convex. Split $x$ within each half interval into zero and its signed endpoint, then do the same for $y$. This preserves both distances and independence. For noncommuting product states the matrix formula above permits a joint measurement. The classical splitting argument requires classical local records.

## 3. Which negative control is needed?

Let $\beta,\alpha$ denote the mean corrected signs on bypass and active trials. Let $v_j$ denote the corrected **active** mean when station $j$ is diverted as in R550, replacing only its multiplier by one. All four settings require the same conditional register, preparation and readout. Write $e_s=\mathrm{Tr}(C\sigma_s)$, $`r=E[s_1s_2\mathrm{Re}\,e_s]`$, $`q_j=E[s_j\mathrm{Im}\,e_s]`$. Then

```math
 \begin{aligned}
 \beta&=E\mathrm{Re}\,e_s,\qquad
 \alpha=u\beta-Ar+c_1q_1+c_2q_2,\\
 v_1&=-a_2 r+b_2q_1,\qquad v_2=-a_1 r+b_1q_2 .
 \end{aligned}
```

**One diversion.** The exact sharp bound given an upper limit $D$ on $D_2$ is

$$
 4p-2-a_1v_1=h\beta+c_2q_2
 \ \le\ h+ D\big(\sqrt{h^2+c_2^2}-h\big).
$$

For the right side maximize $`\mathrm{Re}\,\mathrm{Tr}\,C(h\Sigma-i c_2\Delta_2)`$. In the posterior formula, $\sqrt{h^2+c_2^2 y^2}$ lies below the chord in $|y|$ between zero and one. Erasing the second sign with probability $1-D$ attains equality with $v_1=0$. The remaining risk is a record of the **undiverted** station's route.

For example let station one have overlap $i s_1$ and station two have overlap one. The true product $u$ vanishes. A full record of $s_2$ permits $e_s=(1+i s_2)/\sqrt2$. Then $p=1/2+\sqrt2/4$, $v_1=0$ and $v_2=1/\sqrt2$. This passes the first diversion in population and fails the second. It needs no branch or mask information.

For a specified ensemble the exact optimum subject to $v_1=0$ is obtained by replacing $`\|K\|_1`$ in section 1 by

```math
 \min_{\lambda\in\mathbb R}\|K-\lambda(-a_2\Delta_{12}-i b_2\Delta_1)\|_1 .
```

This is the distance to a real line in trace norm. Duality on the quotient restricts the optimizing contractions exactly to those with $v_1=0$.

**Two diversions.** For every allowed readout,

```math
 \boxed{\quad 4p-2-a_1v_1-a_2v_2
 =E[(h+A s_1s_2)\mathrm{Re}\,e_s]\le h .\quad}
```

The weights are nonnegative and average to $h$. Both negative controls being fair therefore suffices even for complete sign records. The ideal readout attains equality. In an R548 mixture each $a_j$ is common across components, so the correction survives averaging. With varying $a_j$ one needs the weighted conditional corrections. Small unconditional diversion means alone could conceal cancellation. For common unknown $a_j$, the looser added allowance $(|v_1|+|v_2|)/4$ in probability is safe. These are population bounds. A finite check needs simultaneous confidence limits on the means or a predeclared combined statistic.

## 4. When the record can change preparation

Allow any joint initial control and register state $\rho_s$ independent of branch, diversion and mask conditional on the signs. The target action must still multiply the entire $10$ block by $w$ and leave the diagonal blocks unchanged. The exact norm formula of section 1 now uses $K=E[k_s T_s]$ with $T_s=2\langle1|\rho_s|0\rangle$ in place of $\sigma_s$. Positivity gives $`\|T_s\|_1\le1`$ by factoring the off-diagonal block through a purification and applying Cauchy–Schwarz. Thus $`|e_s|=|\mathrm{Tr}\, C T_s|\le1`$ and the two-diversion proof still applies. The parity-only conclusion also holds as an upper bound if the **entire** state depends only on parity, by averaging each parity class before taking norms.

For one diversion let $D$ now bound $`\|E[s_2\rho_s]\|_1`$ on the entire input. The sharp bound changes to

$$
 h\beta+c_2q_2\le\max_{0\le x\le D}
 \left(h\sqrt{1-x^2}+|c_2|x\right).
$$

Indeed $|q_2|\le D$ by using the observable with upper right block $-iC$, and $\beta^2+q_2^2\le1$ by averaging unit-disk vectors. Equality uses pure controls $(|0\rangle+e^{i s_2\theta}|1\rangle)/\sqrt2$ with $\sin\theta$ of the appropriate sign and magnitude $x$. Their sign distance is $x$. This construction also has $v_1=0$. If both individual marginals must be constant, replace $|0\rangle,|1\rangle$ by $|00\rangle,|11\rangle$ and measure the corresponding coherence jointly. The phase information then resides entirely in correlations. A side register supplied before a fixed preparation channel bounds the resulting joint distance by its input distance, by pulling each guessing measurement back through the channel.

**One measurable upper bound.** Given access to all relevant registers of known total dimension $m$, prepare two independent calibration copies from the same ensemble. Measure their swap, with outcome $J=\pm1$. Record $`Y=s_2 s'_2 J`$. Then $EY=\mathrm{Tr}(\Delta_2^2)$, using the entire input for $\Delta_2$ if preparation can depend on the signs. Thus $D_2\le\sqrt{m EY}$, with equality for a two-dimensional register since $\Delta_2$ is traceless. With $n$ independent pairs a one-sided Hoeffding upper limit at error probability $\gamma$ is

```math
 \min\{1,\sqrt{m\max(0,\bar Y+\sqrt{2\log(1/\gamma)/n})}\}.
```

This assumes trusted swaps, labels and the calibration ensemble used in the test. Include any setting available to the reader as part of the register or calibrate conditionally. Unobserved records, changed preparations and correlations between copies invalidate this inference.

## 5. A test allowing complete route knowledge

Even with arbitrary sign-dependent preparation, the exact worst case over records is $4p-2\le E|k_s|$, attained by orthogonal records of both signs and a phase choice for each. By Cauchy–Schwarz,

$$
 E|k_s|\le\sqrt{1+2u+|a_1+i b_1|^2 |a_2+i b_2|^2}
 \le\sqrt{2+2u}.
$$

Thus $Eu\le0$ implies $p\le1/2+\sqrt2/4$ by concavity, sharply by section 3.

For the **four-level split** null of R550 there is a stronger geometric bound. Assume one joint R548 table, the same component on independent targets, and commutator words as in that experiment. A genuine split forces every component to be reducible. Indeed the common real traces fix the doubled representation up to unitary equivalence. An irreducible component would leave only itself or its conjugate, giving one real table.

Blocks of size at most two give only real commutator traces. In a $3+1$ decomposition both normalized traces belong to the triangle with vertices $1$ and $r_\pm=(-1\pm3\sqrt3 i)/8$. To see this, a determinant-one three-level matrix has real trace $\cos x+\cos y+\cos(x+y)\ge-3/2$ by completing the square in $|\cos((x+y)/2)|$. Multiplication by either nontrivial cube root of unity gives the other two sides. Add the idle dimension and divide by four.

The function $E|k_s|$ is convex in each trace separately, hence maximized at vertices. The largest pair is $r_+,r_+$ or its conjugate. The R550 split example realizes that pair. With full route knowledge the sharp ceiling is

$$
 p_{\rm split}=\tfrac12+\frac{\sqrt{8208}+92}{512}=0.85663674\ldots .
$$

This ceiling concerns failure of a single table. It does not equate a high reading with the original quantitative bound $Eu>27/64$ when route records exist. It also covers $Eu\le0$, so exceeding it forces a nonzero first reference in the inferred single table.

Here is a prospective alternative to the R550 sample sizes. Allow an additional independently justified $0.005$ in whole-trial probability in either direction, count erasures as failures, and require both stages. The second stage keeps the first station fixed and substitutes the held-out operation at station two.

| Decision | Pass condition | False pass below | Ideal-example power above |
|---|---:|---:|---:|
| Exclude a split or nonpositive alignment | 61 of 64 | 0.01712 | 0.99968 |
| Positive held-out sign in that convention | 906 of 1,024 | 0.00785 | 0.99339 |

The respective example probabilities before allowance are one and $3/4+3\sqrt3/32$. The null ceilings above and these alternatives give binomial bounds under the respective conditional probability bounds on each trial. The combined error is below $0.025$ by a union bound and ideal-example power exceeds $0.993$. This design needs no diversion data for those two conclusions. It still assumes stable operations, the stated joint table, and selection before validation. These numbers are prospective calculations.

**Timing matters.** A route record supplied later but before readout fits the readout formula if it obeys the same branch-independent conditional law and product assumption. Records supplied after a locked readout cannot change it. Distinguishing active from bypass changes the bound, even for identity targets, since the required correction then becomes known with a parity record. Distinguishing diverted trials separately removes the common-response premise of the veto. A separate record of $f$ invalidates the off-diagonal reduction. For example always reporting $f$ gives probability $3/4$ and fair diversion means even for opposite perfect turns, where the masked bound is $1/2$. Neither a veto nor a swap calibration certifies absence of these later channels.

Run **python -B channels.py** with Python 3.11 and assertions enabled. No measurements or formal certification are claimed.
