[R361 review draft](README.md) · [Reading guide](../README.md) · [Archived source](../../../papers/relay-2026-12-29/Draft-R361/ContactClock.md) · [Lean index](../../../proofs/relay334.md) · [Rebuild](../build.py)

# Can a reader check when its question became available?

**R361 · Two internal clocks, a local test and an exact counterfeit**

[Last contact](../../../papers/relay-2026-12-29/Inside-R360/Late.md) · [Shared past](../../../papers/relay-2026-12-29/Inside-R360/Seed.md) · [Choice and protected records](../../../papers/relay-2026-12-29/Inside-R353/Stability.md) · [Synthetic checks](../../../papers/relay-2026-12-29/Draft-R361/contact_clock.py) · [Output](../../../papers/relay-2026-12-29/Draft-R361/contact_clock.txt)

Two readers meet, separate, choose their questions, write their answers and later compare. Can the records show that neither side had a preview of the questions? A local interference test can bound the preview under specific hardware assumptions. A second apparatus with preset questions passes the entire public audit if it knows in advance when the check will be made. A protected intervention separates the two examples.

## 1. What a local check certifies

Use the [shared-past model](../../../papers/relay-2026-12-29/Inside-R360/Seed.md). Initial shared information may be classical, with product states conditional on it. All subsequent interactions across the split until the last contact have integrated operator norm at most $\theta$ in units of $\hbar$ in each branch. Include clocks, signal carriers and any source of prior information. No uncharged shared entanglement is supplied.

At the intended question time let each side have one qubit $Q_j$. Allow their joint state with the remaining apparatus to be arbitrary subject to the preparation budget. On each side a trusted local mode selector chooses fairly and independently of the entire state, including the other selector. One fixed implementation applies a Hadamard to a separately prepared pure zero bit on each side, uses the orthogonal modes as controls and never recombines them.

* **Play.** Read $Q_j$ in the $Z$ basis to get a question. Drive the local answer measurement with that bit. No other use of the question qubit's prior state is permitted. Keep both bits.
* **Audit.** Instead read $Q_j$ in the $X$ basis. Record its sign and leave the answer blank. Keep the mode in either case.

For either side write $v_j$ for the mean audit sign. The local selector assumption is what makes this the $X$ expectation of the **same** pre-read state as in play. Let $E$ include everything except this question qubit, including the other question and even a purification. Write $\rho_{00},\rho_{11}$ for its subnormalized diagonal blocks in the $Z$ basis. With $D$ the trace distance, the exact comparison to a new fair bit obeys

```math
D\left(\rho_{ZE},\frac{I_2}2\otimes\rho_E\right)
=\frac12\|\rho_{00}-\rho_{11}\|_1
\le \frac12\sqrt{1-v_j^2}.
```

Indeed choose the sign $B$ of $\rho_{00}-\rho_{11}$, assigning $+1$ on the kernel. The observables $X\otimes I$ and $Z\otimes B$ are anticommuting involutions. The sum of squares of their expectations is at most one, since any real unit combination squares to identity. The second expectation equals the displayed trace norm. The bound is sharp even with unbiased questions. For $(|0\rangle e_0+|1\rangle e_1)/\sqrt2$ take unit vectors with real overlap $v_j$. The difference of the two rank-one projectors has eigenvalues $\pm\sqrt{1-v_j^2}$ on their span when independent.

Measure both qubits in the play basis. Replace one question at a time by an independent fair bit. The first comparison includes the other question in $E$ and then measures it. The second traces away the first qubit. Contractivity and the triangle inequality bound the total change by

$$
\epsilon=\frac{\sqrt{1-v_L^2}+\sqrt{1-v_R^2}}2 .
$$

The reference experiment discards both original question qubits and uses independent new ones. This takes only local operations. It preserves the earlier interaction budget. For play bits $x,y$ and answer bits $a,b$, define $W$ as the **actual** probability of $a\oplus b=xy$ in a play/play trial, using the actual question frequencies. Under local subsequent operations the [late bound](../../../papers/relay-2026-12-29/Inside-R360/Seed.md) gives

$$
W\le \frac12+\frac14\sqrt{1+\sin^2(2\min(\theta,\pi/4))}+\epsilon.
$$

This argument bounds the raw joint event. Using a separately normalized table that weights rare question pairs equally would require another estimate. If an extra path can change the joint event probability by at most $\delta$, add that allowance. A bound on the norm integral of an unmodeled Hamiltonian term gives such an allowance by integrating the difference of the unitary propagators. An unbounded path or a programmable selector can void the test.

### Connection to the three-mode path test

The [path experiment](Path.md) obtains a related number with two alternative interventions. In a local isometric representation, keep coherent endpoint labels and one middle label. Apply a minus sign to the second middle branch exactly when the endpoint side has changed. The result is $|0\rangle z_0+|1\rangle z_1$ in the notation of Path. The sign is local and invisible in play because endpoint and middle labels are recorded in their designated bases. Insert the middle label only once in this coherent representation, before any duplicate copies. The branches retain any inaccessible environment carried by the stipulated motion. By the path identity its $X$ mean is $`1-\|z_0-z_1\|^2=1-2\delta_j`$. The argument uses a representation of the prescribed projective instrument. It would fail if an uncontrolled copy of the middle bit could alter subsequent motion.

Apply the trace-distance proof to these two local representations with the rest of the system as side information. This gives the same late-action inequality with

$$
\epsilon=\sqrt{\delta_L(1-\delta_L)}+\sqrt{\delta_R(1-\delta_R)}.
$$

Thus the path test also yields a sufficient action bound under an entangled preparation budget. It is conservative at zero entanglement, where [the full separable frontier](Frontier.md) is sharper.

### Prospective counts

For a fixed independently repeated experiment suppose all $N$ trials are counted. If both sites have zero negative audit clicks, a simultaneous lower bound is $v_j\ge1-4\log(300)/N$. For each site the chance of a negative audit on any trial is $(1-v_j)/4$, including the mode probability. The chance of zero such events beyond the bound is at most $1/300$. Use the estimate only when its lower endpoint is positive. With $n>0$ play/play trials and $k$ wins, a lower bound on $W$ is $k/n-\sqrt{\log(300)/(2n)}$, by the one-sided Hoeffding inequality conditional on the mode count. The three failures together have probability at most 1%. Preselect the design. A missing record is inconclusive.

For the **synthetic** counts $N=2^{20},n=2^{18},k=223754$, with zero negative audits, the lower bound on $W-\epsilon$ exceeds 0.84365. The implied lower bound on the preparation action exceeds 0.616 radians, assuming an exact local cut and no further errors. This is a design calculation in independent repetitions. A hidden memory between repetitions is outside that guarantee.

## 2. A finite autonomous implementation

Use two independent local clock registers of length $L$, both initially at zero, and the following logical bits per side. A signal carrier $S$, question $Q$, mode $F$, answer $A$ and three private backup bits for the public registers $F,Q,A$ start at zero. The clock phases are prepared with respect to a common launch. Their joint state is a product. Encode each logical bit and each clock as one excitation among two or $L$ equal-energy modes. Thus the apparatus carries sixteen excitations, including the two clocks. With common bare energy $\omega$ per excitation, all gates preserve the number on each register. The initial clean registers, synchrony, engineered couplings and a later read within the retention interval are resources. No reset is claimed.

The first tick acts on the signal pair by

$$
G=\exp(-i\pi Y\otimes X/4),\qquad G|00\rangle=(|00\rangle+|11\rangle)/\sqrt2.
$$

Choose $n$ with $`1<n`$ and $`n+4<L/2`$. Use these local gates at the indicated ticks.

| Tick reached | Operation on each side |
|---|---|
| $n+1$ | Apply a Hadamard to $Q$. |
| $n+2$ | Apply a Hadamard to $F$. |
| $n+3$ | If $F=1$, apply a Hadamard to $Q$ for the $X$ audit. If $F=0$, write the answer controlled by the question value. |
| $n+4$ | Copy the three visible bits into their three separate backups. |

The left observables are $Z,X$. The right ones are $(Z+X)/\sqrt2,(Z-X)/\sqrt2$. For either selected observable $M$ the write is $(I+M)\otimes I/2+(I-M)\otimes X/2$ on carrier and blank. The backup copies make the public density matrix diagonal when they are inaccessible. Keep all local gates idle through tick $L-n$, then undo them in reverse order before wrap (take $n\ge5$). There is no claim of irreversible state reduction.

With both modes in play the two questions are independent fair bits. On the Bell state the $ZZ$ and $XX$ expectations are one and the two mixed expectations are zero. Thus

$$
\Pr(x,y,a,b\mid\text{both play})=\frac{1+(-1)^{xy+a+b}/\sqrt2}{16}.
$$

The win chance is $(1+1/\sqrt2)/2$. Both audits click positive with certainty. In a mixed-mode pair the playing side has uniform question and answer.

### The clock Hamiltonian and the actual cost

Use $\hbar=1$ and tick duration $T$. For one clock put $F_{jk}=e^{2\pi i jk/L}/\sqrt L$ (here $F$ denotes a matrix), and $`C=F\,\mathrm{diag}(2\pi k/(LT))F^\dagger`$. Then $e^{-iTC}$ advances by one position. On each side let $A_j$ be the local product of gates through tick $j$, with $A_0=A_1=A_{L-1}=I$. Let $A$ be the tensor product of the two local clock-controlled matrices $\sum_j |j\rangle\langle j|\otimes A_j$. With $P$ the projection onto the **left** clock at zero and identities implicit, put

$$
D=I+P\otimes(G^\dagger-I),\qquad
H=\omega N+A D(C_L+C_R)D^\dagger A^\dagger .
$$

Here $N$ counts excitations. The formula is on the one-excitation sectors and can be extended by identity gates and zero clock generators outside them. It is time independent and conserves the bare energy. Its interaction and clock part has width $4\pi(1-1/L)/T$. The prepared clock-zero state's mean above bare energy is $2\pi(1-1/L)/T$, from two uniform Fourier distributions. The coupling can address distant clock positions and several registers at once. It is not a spatial locality law.

Conjugation gives the exact propagator. On departure from clock zero the factor $D^\dagger$ inserts $G$. On reentry $D$ removes it. At all intervening **integer ticks**, for arbitrary data on the prescribed clock positions, both factors are identity at the ends of each step. The one-tick map is then the product of local clock advances and local gates. This remains true after arbitrary local interventions on data at those ticks that preserve the clock positions. The first tick is therefore the last operational contact for this restricted sampled experiment. Its action can be bounded by applying the late theorem to preparation through tick one and then using the equivalent local continuation.

There is a price to this distinction. Subtract the local generator $\omega N+A(C_L+C_R)A^\dagger$. The remaining interaction $J$ has norm

```math
\|J\|=\|(I-P)C_LP\|\ \|G-I\|
=\frac{\pi}{T}\sqrt{\frac{1-L^{-2}}3}\,2\sin(\pi/8).
```

The off-diagonal clock block and its adjoint are the entire difference before the local dressing. The first factor is the standard deviation of the equally weighted clock frequencies. At $L=64$ this decomposition spends about 1.38805 radians in the first tick. Its **continuous** norm integral over $j$ ticks is $`jT\|J\|`$, including after tick one. This is an implementation cost, not a minimized value. The ideal abstract lower limit $\pi/4$ is not attained here.

### Why a continuous last contact is harder

For a finite autonomous Hamiltonian, $[e^{itH}B_R e^{-itH},A_L]$ is analytic in real time. If it vanishes throughout an open interval for every operator on each full factor, it vanishes identically. Differentiating at zero gives $[[H,B_R],A_L]=0$. Expand $H$ in a basis of left operators beginning with identity. Independence of the nonidentity basis elements forces each of their right coefficients to commute with every $B_R$, hence be scalar. The generator is then a sum of local terms. An analogous analyticity argument applies to an amplitude required to vanish throughout an interval after being nonzero. This obstruction concerns a fixed finite split with unrestricted access. It does not exclude a change of accessible factors or an approximate cut.

For the specified launch and no unscheduled interventions there is a quantitative comparison. Replace the departure contact by an already prepared Bell pair, evolve with the local generator and omit $D$. The actual and comparison vectors differ by norm at most

```math
2\sin(\pi/8)\,|\langle0|e^{-it C}|0\rangle|
\le \frac{2\sin(\pi/8)}{L\sin(\pi n/L)}
\quad\text{for } n\le t/T\le L-n.
```

The finite Fourier sum has absolute value $|\sin(\pi t/T)|/[L|\sin(\pi t/(LT))|]$. Only the zero-position component is changed. This is also a bound on the change in any event probability at that time. For $L=64,n=16$ the bound is below 0.016913. Closeness to the comparison trajectory does not guarantee that all local gates have finished at every fractional time. A fractional-time read must also allow for unfinished clock positions. The exact nominal table uses a prescribed completed tick.

## 3. A device that passes the entire visible audit at zero interaction

Remove $D$ from the Hamiltonian and prepare the following **shared classical** list before launch. Choose the two mode bits fairly and independently. Draw $(x,y,a,b)$ from the play table above. Give each side its local entries. Conditional on the list the two laboratories have a product state. On a playing side preload the mode qubit with $H_2|0\rangle$ and question with $H_2|x\rangle$ or $H_2|y\rangle$, where $H_2$ is Hadamard. Prepare the carrier in the eigenvector of the prescribed local question with the prescribed answer. On an auditing side preload the mode as $H_2|1\rangle$ and the question as zero. The carrier there is unused. All read operations, local clock ticks, answer writes and backup copies are the same as before.

The public density matrices are identical. The played question and answer are now deterministic given the list, while an audited question still produces a perfect positive click. Every mixed-mode marginal agrees too. The backup copies remove off-diagonals in both implementations. Even a joint quantum test on the six public bits and final clock labels cannot distinguish them. Independent copies of the list fake every finite batch of such audits. This fails the trusted mode-selector premise and the independence of the questions from the common past. It does not violate the late bound.

The same defeat works for the [three-mode path](Path.md). In the ideal path start on side zero and use two Hadamards with an intervening record, idle or sign. Idle returns to zero, sign ends on one and the play question and final side are independent fair bits. In the replica use an extra hidden local program. When the preknown mode is play it makes the first movement $I$ or $X$ according to the preset question. Otherwise the first movement is Hadamard. The second is always Hadamard. This can be one fixed block-diagonal unitary acting on different initial programs. The final play side remains fair even given the preset question. The carriers use the eigenvectors specified above. All public endpoint, mode, question and answer probabilities agree, with both nominal path defects zero. The different preparation across modes is precisely the broken assumption. This variant requires a three-valued mode register and the additional hidden program, outside the sixteen-excitation honest example.

**A local test of the explicit replica.** Insert a protected bit flip on the left question at tick $n+2$ only when playing, before the answer write. The fresh superposition is unchanged. In the preset device it changes the question to the complementary axis, on which the prepared eigenstate has a fair answer. The play win chance drops to $1/2$. The left reader can retain the intervention flag and quantify the difference after comparing with the other reader. Its own visible play marginal remains uniform. A physical implementation needs a genuinely protected decision to insert the flip, or a separately fixed comparison on identically prepared inputs. An apparatus warned which run will be changed could preload a different list. This check separates these two mechanisms and cannot certify freshness against all hidden programs.

## Reproduction and limits

The [calculation](../../../papers/relay-2026-12-29/Draft-R361/contact_clock.py) checks all 4,096 entries of the joint public record density matrix, the intervention, the complete one-tick map of the 256-dimensional left clock and carrier core before local dressing, the recurrence, fractional-time estimates, correlated input tests and the synthetic counts. The second clock is an independent factor in that calculation. [Output](../../../papers/relay-2026-12-29/Draft-R361/contact_clock.txt) includes no laboratory observations. This construction develops the protected-record issue in [R353](../../../papers/relay-2026-12-29/Inside-R353/Reach.md) and uses the cyclic clock method in [R359](../../../papers/relay-2026-12-29/Inside-R359/Drive.md). It assumes the initial preparation, protected mode split, input timing and allowed interventions. It does not derive these resources from boundedness alone.
