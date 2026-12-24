# How many times can a finite observer read a phase?

**R100 · Reference · Working research · 24 December 2026**  
[Programme](../README.md) · [R99](../../R99/README.md) · [Numerical checks](check.py) · [Output](results.txt)

A phase diagram lets us draw a direction every time we need one. A reader inside the experiment must carry a physical direction from one reading to the next. Here we put a price on that difference.

Give the reader one two-level phase standard, equally spread over energies zero and one. Supply signals with the same two energies, each pointing either along that standard or opposite to it. Allow all charge-conserving processing, with no other phase source.

| Experiment | Best performance under the stated rules |
|---|---|
| One signal, exact return of the standard, independent of the record for each sign | 50% correct, even with any finite standard |
| One signal, allow disturbance | 75% correct. At that score the minimum return error is 0.146447 in trace distance. |
| 16 independent signs, one at a time, only the standard and classical labels retained | At most 60.9693% correct on the weakest round, attainable on every round |
| 16 coherent examples of **one** sign, measured together | 98.4555% correct, minimum return error 0.014486 at that score |
| 256 coherent examples of one sign, measured together | 99.9024% correct, minimum return error 0.000972 at that score |

The last two rows spend additional coherent input and collective access. They show how a stable alternative can become easy to read while the local standard changes very little. **Every finite batch still has a strictly positive return cost for any advantage over chance.** The distinction between many examples of the same event and many unrelated events matters as much as the size of the clock.

These are conditional mathematical results and synthetic calculations. No laboratory data enter. They take quantum states, Born probabilities, the charge symmetry, the source alignment and the allowed operations as premises. The claims below concern the specified tasks. Priority has not been established.

## 1. What counts as a return?

Use additive dimensionless charge $Q$ with rotations $U_\theta=\exp(i\theta Q)$. For energy, one unit is the common gap $\hbar\omega$. A signal is

```math
|\psi_s\rangle=\sqrt p\,|0\rangle+s\sqrt q\,|1\rangle,\qquad
s=\pm 1,\quad p+q=1,\quad p,q>0.
```

Signs are equally likely. The aligned reference $C$ begins in a known state $\rho$, independent of the sign. The readout is a covariant channel from signal and reference to the returned reference and invariant classical labels $Y$. Simultaneous rotation of both inputs rotates the returned reference and leaves the label probabilities unchanged. A coherent drive or a clock that sets a phase during readout would count as an additional input.

Equivalently use a charge-preserving isometry with an environment and neutral label projectors. One can obtain this form by diagonalizing the channel's Choi operator in blocks of fixed output minus input charge, and giving each Kraus label the opposite charge shift. An overall environment charge offset can be supplied by a charge eigenstate. All explicit circuits below use nonnegative charges and require no charge offset. We allow invariant auxiliary systems, discarded outputs and classical processing without a reset or time budget.

Write $\sigma_{s,y}$ for the subnormalized returned state and $P_s(y)$ for its trace. Define

```math
d=\frac12\sum_y |P_+(y)-P_-(y)|,\qquad
D_s=\frac12\sum_y\|\sigma_{s,y}-P_s(y)\rho\|_1,\qquad
D=(D_++D_-)/2.
```

The best sign guess from the labels succeeds with probability $(1+d)/2$. Zero $D$ means the standard comes back unchanged and independent of the record, separately for each true sign. This includes the hidden sign in the return test. The test traces out waste systems. Requiring independence of **all** waste can only strengthen the lower bounds. Our attainability claims use the displayed test.

For orientation, if $C$ occupies the nondegenerate ladder $0,\ldots,K-1$, one unconstrained-return reading has

```math
P_{\rm best}=\tfrac12+\sqrt{pq}\sum_{j=0}^{K-2}|\rho_{j,j+1}|
\le \tfrac12+\sqrt{pq}\cos\!\frac{\pi}{K+1}.
```

Indeed each interior total-charge block contributes a two-by-two off-diagonal difference. Its eigenvectors give the optimal readout. Positivity bounds each entry by the geometric mean of the diagonal entries. The resulting quadratic form on their square roots has off-diagonal weights $1/2$ on a path, with top eigenvector proportional to $\sin((j+1)\pi/(K+1))$. A pure state realizes the bound. This is the one-use point of departure in §4 of the working manuscript *From phase-sensitive dressed states to readable quantum records*.

## 2. Exact return forbids a sign advantage for every finite reference

This statement covers a single sign supplied as **any finite number** $n$ of coherent copies $|\psi_s\rangle^{\otimes n}$ and mixed, degenerate or uneven finite standards. Write $F$ for root fidelity, $B=\sum_y\sqrt{P_+(y)P_-(y)}$, and

$$
L_\theta=F(\rho,U_\theta\rho U_\theta^\dagger),\qquad
A_\theta=|p-q e^{i\theta}|^n .
$$

Then, at every angle,

```math
\boxed{ D\ \ge\ \tfrac18 L_\theta^2 [A_\theta-B]_+^2 },\qquad
B\le\sqrt{1-d^2}.
```

**Proof.** Compare the plus input to the jointly rotated minus input. Their fidelity is $L_\theta A_\theta$. The output fidelity is at least this large by data processing. The two ideal returned products have fidelity $L_\theta B$ by covariance. Replacing either actual output by its target changes the fidelity by at most $\sqrt{2D_s}$. Indeed choose optimal purifications of the actual pair, then purifications of their targets within vector distances $\sqrt{2D_s}$ by Uhlmann's theorem and $1-F\le D_s$. Their change of overlap is bounded by the sum of those distances. Thus $L_\theta(A_\theta-B)\le 2\sqrt{2D}$. The bound on $B$ is Cauchy–Schwarz applied to differences and sums of square roots. See [Watrous, chapter 3](https://johnwatrous.com/wp-content/uploads/TQI.pdf#page=169).

For exact return, $B\ge A_\theta$ wherever $L_\theta>0$. Even if $L_\pi=0$, there are such angles arbitrarily close to $\pi$. Indeed $L_\theta\ge|\mathrm{tr}(\rho U_\theta)|$, the modulus of a finite exponential sum equal to one at zero. It cannot vanish on an interval. Taking the limit gives $B=1$, hence identical label distributions. The proof also applies to any two inputs on the same continuous one-parameter orbit by approaching the rotation identifying them.

**Sharper bound for a pure standard.** The factor $1/8$ improves to $1/4$. In the charge-preserving dilation, project each output vector onto the initial reference ray. The norm discarded is at most $\sqrt{D_s}$ by testing that projector on the returned marginal. The rotated cross overlap of the two projected vectors has magnitude at most $L_\theta B$, by summing the products of their norms in the orthogonal label spaces. The two projection errors cost at most $2\sqrt D$ by telescoping. For balanced signal and standard qubits, choose $\cos^2(\theta/2)=1/(n+1)$. This gives

```math
D\ge\frac{[(n/(n+1))^{n/2}-\sqrt{1-d^2}]_+^2}{4(n+1)}.
```

**What if only the average reference is checked?** For a single fresh sign, even exact preservation of its average reference marginal forces chance. Purify the diagonal signal average by a second system with complementary charges so that the pair has fixed total charge. If $E_y$ is the effective signal effect with $\rho$ supplied, the second system's subnormalized state is $H E_y^{\mathsf T}H$ for $H=\mathrm{diag}(\sqrt p,\sqrt q)$. A charge-changing matrix element would create asymmetry on that system and the label while preserving the reference marginal, contrary to finite-dimensional no-broadcasting of asymmetry. The same argument covers independently randomized signs, allowing effects within degenerate total-charge sectors. For coherent copies of one common sign, the average generally contains even charge coherences. That argument no longer applies. The product-return proof above still does.

## 3. The exact one-signal tradeoff for a qubit standard

Let $p=q=1/2$, let $t=|\rho_{01}|\le1/2$ and measure the coherence still available after a read, averaged over hidden signs but keeping the labels, by

```math
m'=\sum_y\left|\left[(\sigma_{+,y}+\sigma_{-,y})/2\right]_{01}\right|,
\qquad f(x)=\cos\!\left(\tfrac12\arcsin x\right).
```

Then $d\le t$, $m'\le t f(d/t)$, and

$$
\boxed{D\ge t-m'\ge t[1-f(d/t)]\ge \tfrac12[1-f(2d)]}.
$$

Terms with $t=0$ are interpreted by continuity on the feasible domain. The final bound is sharp for every $0\le d\le 1/2$.

**Proof.** In the isometry $V$, use the input order signal, reference. Split the total-charge-one images by output reference charge, with normalized environment vectors subscripted by charge,

```math
V|01\rangle=\cos\alpha\,|1\rangle A_0+\sin\alpha\,|0\rangle B_1,\qquad
V|10\rangle=\sin\beta\,|1\rangle C_0+\cos\beta\,|0\rangle D_1 .
```

Here $\alpha,\beta\in[0,\pi/2]$. The only interference contributing to invariant labels pairs these two vectors. Sum absolute cross terms over labels, using Cauchy–Schwarz separately for each returned charge. This gives $d\le t\sin(\alpha+\beta)$ even if a decoder also reads the returned charge. For the sign average the source is diagonal. The only contributions to the returned 01 entry pair the images of 00 with 01 and 10 with 11. The norms of the relevant 00 and 11 components are at most one, hence

$$
m'\le t(\cos\alpha+\cos\beta)/2\le t\cos((\alpha+\beta)/2)\le t f(d/t).
$$

With general $p,q$, the same estimates give $`d\le 2\sqrt{pq}\,t\sin(\alpha+\beta)`$ and $m'\le t(p\cos\alpha+q\cos\beta)\le t|p e^{i\alpha}+q e^{-i\beta}|$. The script also tests this version.

Trace distance after dropping labels and averaging signs bounds the change of a qubit's off-diagonal entry. This gives $D\ge t-m'$. The function $f$ is decreasing and concave on $[0,1]$ by its half-angle formula. Convexity of $1-f$ and its value zero at the origin give the last inequality.

**Attaining circuit.** Start $C$ in $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$. Use output order returned reference, residual energy qubit, neutral label qubit. For $0\le a\le\pi/4$ use

```math
\begin{aligned}
V|00\rangle&=|000\rangle,& V|11\rangle&=|111\rangle,\\
V|01\rangle&=\cos a\,|100\rangle+\sin a\,|010\rangle,&
V|10\rangle&=\sin a\,|101\rangle+\cos a\,|011\rangle .
\end{aligned}
```

The columns are orthonormal and the first two output bits sum to the incident charge. Measure the neutral bit in its plus/minus basis. For label $y=\pm1$ put $k=\cos a+sy\sin a$. Then $P_s(y)=(1+k^2)/4$ and the conditional reference has diagonal $1/2,1/2$ and real off-diagonal $k/(1+k^2)$. Thus $d=\sin(2a)/2$ and $D=(1-\cos a)/2$. A qubit with the same diagonal and real off-diagonal $m\ge0$ yields $d=m\sin(2a)$ and, once the sign is averaged, each label leaves the normalized off-diagonal $m\cos a$.

## 4. Many fresh signs with a single carried qubit

Each signal is independently drawn, balanced and presented once. Between rounds keep just the qubit and an arbitrary invariant classical history. There is no later feedback of true signs. Let $d_j$ be the optimal marginal bias for sign $j$ from the available records, and $m_j$ the sum of magnitudes of 01 entries of the unnormalized qubit states over histories after averaging hidden signs.

Apply §3 in each history. Concavity with weights proportional to its unnormalized coherence gives

$$
m_j\le m_{j-1} f(d_j/m_{j-1}),\qquad
\sum_{j=1}^n d_j^2\le4(m_0^2-m_n^2)\le1.
$$

The sum bound uses $f(x)^2\le1-x^2/4$. Even delayed classical decoding cannot gain more. After averaging future independent signals their inputs are invariant, so the remaining test on the current qubit is diagonal in charge. Section 3 already allows this test when bounding bias.

For an optimal minimum per-round score, define

$$
z_1=1,\qquad z_{r+1}^2=z_r^2+\frac14+\frac1{4(4z_r^2-1)}.
$$

The minimum reserve needed for bias at least $d$ for $r$ remaining rounds is $d z_r$ whenever feasible. Indeed one reading needs $d$, and solving $m f(d/m)=d z_r$ gives the recurrence. The left side increases with $m$. Equality is attained at each round by the circuit in §3 with $a=\arcsin(1/z_r)/2$ for $r$ rounds left. The averaged qubit is the same for both labels, so this schedule needs no hidden sign information. Hence

$$
\boxed{\max_{\rm protocols}\min_{j\le n}P_j=\frac12+\frac{1}{4 z_n}}.
$$

Since $z_r^2\ge1+(r-1)/4$, the correction sums to $O(\log n)$ and $z_n^2=n/4+O(\log n)$. A fixed advantage cannot last indefinitely. The restriction on persistent quantum memory is essential.

## 5. Many coherent copies of one sign

Give the reader $n$ identically phased signals with a common sign and collective access. Keep $C=|+\rangle$. Work in the symmetric source basis $|z\rangle$ of charge $z$, put $B_z=\binom nz p^{n-z}q^z$ with zero outside $[0,n]$, and let $N=n+1$.

**Best sign score.** In sector $z$, the incident amplitudes on $|z,0\rangle,|z-1,1\rangle$ are $s^z(\sqrt{B_z},s\sqrt{B_{z-1}})/\sqrt2$. The difference between the two density matrices is off-diagonal with entries $\sqrt{B_zB_{z-1}}$. Projecting onto its positive and negative rays is optimal, and the end sectors are uninformative. Thus

```math
P_n^*=\tfrac12\left(1+\sum_{z=1}^n\sqrt{B_zB_{z-1}}\right).
```

For $p=q=1/2$, the error $`1-P_n^*`$ is a quarter of $\sum_{z=0}^N(\sqrt{B_z}-\sqrt{B_{z-1}})^2$. Replacing the denominator $(\sqrt{B_z}+\sqrt{B_{z-1}})^2$ in the rationalized difference by $B_z+B_{z-1}$ changes the sum by a factor between one and two. Since $(B_z-B_{z-1})/(B_z+B_{z-1})=(N-2z)/N$ and $(B_z+B_{z-1})/2$ is a fair binomial law on $N$ trials,

```math
\frac{1}{4N}\le 1-P_n^*\le \frac{1}{2N}.
```

### Exact minimum disturbance at the best score

For the rest of this section take $p=q=1/2$. Define $r_z=(B_z+\sqrt{B_{z-1}B_{z+1}})/4$. The full instrument optimization at $`P_n^*`$ reduces to the following finite concave maximization,

```math
\boxed{
D_n^*=\frac12-
\max_{\substack{x_0=1,\ x_N=0\\0\le x_z\le1}}
2\sum_{z=0}^{N-1} r_z\sqrt{x_z(1-x_{z+1})}.
}
```

**Upper bound on returned coherence.** Group all labels by the best sign guess $y=\pm1$. This cannot increase $D$. At optimal score every interior block must use its unique binary sign projections, since each has one strictly positive and one strictly negative eigenvalue. Write $W_z^y$ for the output isometry image of the normalized $y$ ray in block $z$. It lies wholly in label $y$. At the two ends define $W_0^y$ as $\sqrt2$ times the label-$`y`$ projection of the image of $|0,0\rangle$, and $W_N^y$ as $y\sqrt2$ times that of $|n,1\rangle$. Thus $`\sum_y\|W_z^y\|^2=2`$ also at the ends. The output in sector $z$ and label $y$ has vector

$$
\frac{s^z}{2}\left(\sqrt{B_z}+sy\sqrt{B_{z-1}}\right)W_z^y .
$$

Only successive sectors can contribute to the 01 entry of $C$. The product of their real prefactors, averaged over $s$, is exactly $y r_z$. Let $x_z$ be half the sum over $y$ of squared norms of the reference-zero components of $W_z^y$. Then $1-x_z$ is its reference-one counterpart. Cauchy–Schwarz over the remaining systems and $y$ gives the displayed objective as an upper bound on the real averaged 01 entry. Allowing environment charges beyond the source range only gives $0\le x_0,x_N\le1$. The objective increases on setting $x_0=1,x_N=0$. Testing $|+\rangle$ on the returned qubit bounds $D$ below by $1/2$ minus that real entry.

**Attainment.** The objective is concave by concavity of the geometric mean. Reflection $x_z\mapsto1-x_{N-z}$ leaves it invariant. Averaging an optimizer with its reflection gives a symmetric optimizer. In the order reference, residual charge, neutral sign label choose

$$
W_z^y=y^z\left(\sqrt{x_z}|0,z,y\rangle+
\sqrt{1-x_z}|1,z-1,y\rangle\right)
$$

with zero terms omitted. Use equal splitting at the ends as specified by the end-vector definitions. This defines a charge-preserving isometry on the input subspace. The signs cancel in the 01 sum and Cauchy–Schwarz is saturated. For fixed $s,y$, reflection changes the sector prefactor including $y^z$ by a common sign and interchanges the reference populations. Consequently each conditional qubit has equal diagonal entries and real coherence. Testing $|+\rangle$ then attains the trace distance for every record. This proves the formula. The isometry can be extended sector by sector with invariant auxiliary space if needed.

A numerical certificate needs only positive numbers $\ell_z$ with $\ell_z\ell_{z+1}\ge r_z^2$. Twice the geometric mean is bounded by the sum, so the objective is at most $\sum_z\ell_z$. Equality follows if the product conditions are tight and $\ell_z x_z=\ell_{z+1}(1-x_{z+1})$ throughout. The script constructs both arrays and checks agreement to floating-point tolerance at every size from 1 through 256. The variational formula holds for all $n$ independently of that particular solver. At $n=2$, $r=(1,3,1)/16$, $x=(1,8/9,1/9,0)$ and $\ell=(1,9,9,1)/48$ give $`D_2^*=1/12`$ exactly. The bare square-root measurement with equal end splitting gives $0.135723\ldots$ at the same sign score. **Two readers can report exactly the same measurement statistics yet leave different capacity for tomorrow's measurement.**

### A bound when the apparatus falls short of optimality

Let $`\delta=P_n^*-P`$ be the score deficit. For $n\ge1$ one has

```math
D\ \ge\
\left[\sqrt{D_n^*}-\sqrt{2\sqrt n\,\delta}\right]_+^2 .
```

In fact the probability of failing the projector test onto the initial standard already obeys this lower bound. An experiment can estimate that probability without reconstructing each conditional state.

To see this, let $e_{z,y}$ be the probability of a wrong label on the interior block's normalized $y$ eigenvector of the two-state difference. Each block contributes independently to the loss, giving

```math
\delta=\tfrac12\sum_{z=1}^n\sqrt{B_z B_{z-1}}\,(e_{z,+}+e_{z,-}).
```

Replace each such output vector by its normalized projection onto the correct label. If the projection vanishes, supply a unit vector there with that charge, extending the environment if needed. The squared vector distance is $2-2\sqrt{1-e_{z,y}}\le2e_{z,y}$. The new images are orthogonal by charge and label. Leaving the endpoints alone gives an optimal isometry.

Different sectors remain orthogonal before the projector test. The largest eigenvalue of the sign-averaged input block is $\max(B_z,B_{z-1})/2$. Therefore the average squared change of output vector is at most

```math
\sum_{z=1}^n\max(B_z,B_{z-1})(e_{z,+}+e_{z,-})\le 2\sqrt n\,\delta,
```

since consecutive binomial weights differ by a ratio between $1/n$ and $n$. Apply the triangle inequality after projecting both outputs onto the complement of the standard, using the direct sum over signs with equal weights. The optimal isometry has failure probability at least $`D_n^*`$ by the coherence bound above. Its failure amplitude can exceed the actual one by at most $`\sqrt{2\sqrt n\,\delta}`$. This proves the estimate.

### The leading price is one quarter divided by the number of copies

In fact $`\lim_{n\to\infty} n D_n^*=1/4`$. Here are matching estimates including the lower bound against arbitrary allowed instruments at the optimal score.

Set $L_z=(B_z+B_{z-1})/4$ and $\theta_z=\arcsin\sqrt{z/N}$. Direct substitution gives

```math
r_z=\sqrt{L_zL_{z+1}}\,h_z,\qquad h_z=\sin(\theta_z+\theta_{z+1}).
```

The sum in the objective, including its factor two, is at most $\sum_z L_z\max(h_{z-1},h_z)$ by the arithmetic-geometric mean bound, taking missing $h$ to be zero. Both adjacent factors are at most

```math
\sqrt{1-\left[(|2z-N|-2)_+/N\right]^2}.
```

Indeed, below the midpoint use $\sin(2\theta_{z+1})$ whenever $z+1\le N/2$, above it use the reflected argument, and near the midpoint use one. For $Z$ fair binomial on $N$ trials, $\Pr(Z=z)=2L_z$. Since $1-\sqrt{1-u}\ge u/2$,

```math
D_n^*\ge \frac{\mathbb E[(|2Z-N|-2)_+^2]}{4N^2}
\ge\frac{N-4\sqrt N}{4N^2}.
```

Conversely take $x_z=1-z/N$. The achieved objective is

$$
\frac{1}{2N}\mathbb E\left[\sqrt{(n+1-X)(X+1)}+\sqrt{(n-X)X}\right],
\qquad X\sim\mathrm{Bin}(n,1/2).
$$

For $a=n/2$ or $n/2+1$ each corresponding square root has expectation $a-n/(8a)+O(1/n)$. This follows by writing it as $a\sqrt{1-(X-n/2)^2/a^2}$, using $0\le1-u/2-\sqrt{1-u}\le u^2/2$ on $[0,1]$ and the centered fourth moment $(3n^2-2n)/16$. Hence $`D_n^*\le1/(4N)+O(N^{-2})`$, yielding the stated limit.

## 6. A control that breaks the sequential ceiling

What if the independent signals in §4 all remain coherent until the final readout? With the **same** qubit standard, every marginal sign can now reach 75% correct, simultaneously, for any $n$. This is a different memory budget.

For balanced inputs, let $u$ be an $n$-bit energy string, $|u|$ its weight, and $\chi_y(u)=\prod_i y_i^{u_i}$ for a vector of guesses $y$. In sector $z$ use the effect

```math
E_{y,z}=2^{-n}|v_{y,z}\rangle\langle v_{y,z}|,\qquad
|v_{y,z}\rangle=\sum_{u:\ z-|u|\in\{0,1\}}\chi_y(u)\,|u,z-|u|\rangle .
```

Summing over $y$ gives the sector identity by character orthogonality. Summing with weight $y_i$ keeps exactly pairs differing in bit $i$. To remain in the sector the reference must flip oppositely. Thus the signed marginal effect acts on bit $i$ and the standard as $|01\rangle\langle10|+|10\rangle\langle01|$, tensored with identity on the other bits. Its expectation is $s_i/2$. The marginal ceiling also follows by averaging all other signs, which makes those signals invariant. The construction consumes the batch and places no return requirement on $C$.

Errors are strongly correlated. The probability of getting the entire string correct for this readout is

$$
\frac{\sum_z\binom{n+1}{z}^2}{2^{2n+1}}
=\frac{2\binom{2n+2}{n+1}}{4^{n+1}} .
$$

The first expression follows by counting the terms in each matching-sign amplitude. It is $5/8$ for two signs, compared with $9/16$ for independent 75% scores.

## 7. Implications for an internal reader

In the nondemolition model of §§5–7 of the working manuscript, take the two conditional meter states $a|+\rangle+b|-\rangle$ and $b|+\rangle+a|-\rangle$, with $a\ge b\ge0$ and $a^2+b^2=1$. Assign charge zero to $(|+\rangle+|-\rangle)/\sqrt2$ and charge one to $(|+\rangle-|-\rangle)/\sqrt2$. The states become exactly the signals of §1 with $p=(1+2ab)/2$. Branch-conditioned repeated meters give the common-sign ensemble. Independent resampling of the branch gives the fresh-sign ensemble. The quantitative sharp qubit examples in §§3–6 use $a=1,b=0$ unless another $p$ is explicitly indicated.

Reading charge alone can produce the same probabilities for both branches. Reading the original plus/minus basis would reveal the branch with success $a^2$ if a free phase standard were allowed. Under the specified symmetry an exactly reusable finite reader cannot gain that advantage. A neutral coin can duplicate an uninformative probability distribution without implementing the corresponding coherent phase kick. If the **original** plus/minus basis instead carries definite charges, the informative readout is already invariant. Calibration of the meter Hamiltonian therefore matters. Preparation of coherent meters also needs a source, and retaining access to that source changes the problem.

This adds a conservation constraint to [R99's memory question](../../R99/Capacity/README.md). A register's dimension alone does not specify how many future comparisons it can support. One must also specify which coherence it carries, what correlations survive, whether fresh inputs repeat a common alternative, and what must be handed back. These conditions constrain which instruments can exist. They leave the choice among allowed instruments, the physical preparation and the probability postulate open.

**Concrete test.** Randomize signs independently across trials. Compare a single signal with a pair prepared at the same sign. Certify a resonant two-level standard in the balanced state, implement the optimal readout and estimate the returned reference conditional on true sign and label. Keep the phase source disconnected during readout. Later tomography may use an independent calibrated phase source. For one signal, any observed bias requires $D\ge(1-f(2d))/2$. For the pair, at ideal score $(1+1/\sqrt2)/2$, the lower boundary is $D=1/12$. Test the two different post-measurement updates at that score. If the pair score is within 0.001 of ideal, §5 still requires at least 5.5456% projected failures on the standard. Use a lower confidence bound on success and an upper confidence bound on failures, accounting for calibration uncertainty and joint coverage. Uncounted coherent control, leakage, postselection or an extra persistent register would invalidate the premises.

## 8. Prior work and reproduction

Finite standards and their degradation have substantial prior work. [Bartlett, Rudolph, Spekkens and Turner](https://arxiv.org/abs/quant-ph/0602069) analyze reference longevity, including a phase oscillator. [Marvian and Spekkens](https://arxiv.org/abs/1812.08766) and [Lostaglio and Müller](https://arxiv.org/abs/1812.08214) establish finite-dimensional no-broadcasting results. [Van Luijk, Werner and Wilming](https://arxiv.org/abs/2301.09877) analyze correlations with catalysts and dilating systems. Our explicit tasks fix what the observer can retain and which correlations enter the return error. None of the general no-broadcasting claims is presented here as a new discovery.

Run **python check.py** from this directory using Python 3.10+ with NumPy. The [saved output](results.txt) was produced using Python 3.12 and NumPy 2.3.5. The program checks charge-preserving isometries, sampled covariant instruments, the sequential recurrence, the common-sign readouts and primal/dual agreement, 1,000 near-optimality stress tests and the collective control. All computations are dimensionless and synthetic. Random checks can expose implementation mistakes. The universal statements rely on the arguments above. There is no Lean certification of this note.
