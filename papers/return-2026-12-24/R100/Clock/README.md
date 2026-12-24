# When can a clock tell a fresh observation from a copy?

[R100](../README.md) · [R99](../../R99/README.md) · [Calculation](check.py) · [Replay](results.txt)

Two readers agree perfectly. One possible machine gives them real information about a source. Another leaves them guessing at chance. Both preserve what they write. **Connect a second meter to the source and the difference becomes measurable. In one family of machines the difference also predicts the entire energy spectrum, up to an overall scale and energy origin.**

Selection is conditional. With two interference loops built from the blank and the writing interaction, the orientation that minimizes the required spectral width also maximizes the information available for guessing a binary source. This works even when the two calibration axes are oblique and their strengths unequal. Under an explicit spectral constraint, even a suboptimal device can be forced above 69.77% source-guessing accuracy. Rewire one loop and the same optimization can select a blind reader. Remove the loops and the clock alone cannot distinguish any of the readers.

These are finite quantum models and ideal predictions. No laboratory data enter. We assume the tensor factors, preparations, a time-independent Hamiltonian family and quantum outcome weights. The spectral optimization is an extra design criterion. The Hamiltonian does not change its own parameters to satisfy it.

## 1. One closed device

The construction uses the clock idea of [Feynman](https://authors.library.caltech.edu/records/q2nej-gkv15), weighted links of the kind used by [Christandl and colleagues](https://doi.org/10.1103/PhysRevLett.92.187902) and the distinction between removable and frustrated unitary labels in [Bausch and Crosson](https://quantum-journal.org/papers/q-2018-09-19-94/). The comparison of preserved observables follows the pointer question of [Zurek](https://doi.org/10.1103/PhysRevD.24.1516).

The cursor occupies one of 19 vertices. Seven qubits hold a source $S$, two meters $M,N$, three readers $R_1,R_2,R_3$ and an analyzer $F$. The dimension is $19\cdot128=2432$. Initially the cursor is at vertex 0, the source and meters are in $|+X\rangle$ and the four output qubits are in $|0\rangle$. For every forward edge $i\to j$ of weight $w$ and unitary label $U$ add

$$
w\left(|j\rangle\langle i|\otimes U+|i\rangle\langle j|\otimes U^\dagger\right)
$$

to $h=H/(\hbar\Omega)$. All edges are present simultaneously. The cursor can go backwards and undo a write. The only time parameter in a prepared run is $t=\Omega t_{\rm lab}$.

Use the Pauli matrices $X,Y,Z$, a unit vector $n$, and

$$
D=n_x X+n_y Y+n_z Z,\quad W_J=e^{i\alpha Z_S Y_J/2},\quad
V_{Ji}=e^{-i\beta D_J Y_{R_i}},\quad
\eta=\sin\alpha,\quad c=\cos\alpha,\quad\tau=\sin(2\beta).
$$

Take $0<\alpha<\pi/2$ and $0<\beta\le\pi/4$. The line $0,\dots,L$ with $L=12$ has weights $g_j=\sqrt{j(L+1-j)}$ on the edges into $j$.

| $j$ | Label | Role |
|---|---|---|
| 1 | $W_M$ | First contact with the source |
| 2, 3 | $V_{M1},V_{M2}$ | Two contacts with the **same** meter |
| 4, 5 | $W_N,V_{N3}$ | Fresh contact with the source using a separate blank |
| 6 | $\exp(-i\pi X_S Y_F/4)$ | Store residual source coherence in an analyzer |
| 7 | Reversible comparison in the $X$ basis | Replace the three signs $(r_1,r_2,r_3)$ by $(r_1,r_1r_2,r_1r_3)$ |
| 8 through 12 | $U_{\rm hold}=\bigotimes_{i=1}^4 e^{-i\pi X_i/q_i}$ on the outputs, $q=(5,7,11,13)$ | Retain the four $X$ labels |

The source $Z$ is preserved through the five writing edges. The analyzer can disturb it afterwards. A **ready** read is conditioned on any of the six line vertices $7,\ldots,12$ or their union. Retrieve the three original signs by the same reversible comparison. Write $f$ for the fourth sign.

Two squares attach to vertex 0. Each has two distinct two-edge paths to its own opposite vertex, labelled in the orders $P,Q$ and $Q,P$. All weights on squares are one. Use the same $Q=V_{M1}^2$ on both. Take $P_X=e^{i\alpha X_M}$ on one and $P_Y=W_M^2$ on the other. The first is an added rotation about the blank polarization. The other two labels reuse the writing and reading couplings at doubled angles. These loops are specific physical assumptions.

## 2. Stability, readability and information

**Meter stability.** For any local meter observable $J$, preservation under a reader contact on arbitrary inputs is equivalent to

```math
[J\otimes I,V_{Mi}]=-i\sin\beta\,[J,D]\otimes Y_{R_i}=0.
```

The preserved local algebra is exactly the span of $I,D$. Two nonparallel contacts preserve only scalars in common. For a $D$ eigenvalue $d=\pm1$ a blank reader becomes $\cos\beta|0\rangle+d\sin\beta|1\rangle$. The probability of the correct $X$ label is $(1+\tau)/2$. For an initially diagonal reader of polarization $b$ along $Z$, optimal sign guessing with equal priors falls to $(1+|b|\tau)/2$. This follows by subtracting the two rotated density matrices.

**Retention.** For observables acting just on the four outputs, invariance across a storage edge is commutation with $U_{\rm hold}$. Its 16 phases are distinct. Equality would make $\sum_i (r_i-r_i')/q_i$ an even integer. Multiply by the product of the four primes and reduce modulo each one. All signs must match. Thus the entire preserved output algebra is diagonal in the physical $X$ labels. The nondegenerate phases are engineered. Identity storage would admit every basis. These are claims about adjacent storage positions, with no permanent memory guarantee under the full Hamiltonian.

**What the labels say.** For source $Z=s$ the first meter state $w_s$ has Bloch vector $(c,0,s\eta)$. The first sign has conditional mean $\tau(cn_x+s\eta n_z)$. Equal-prior optimal source guessing using that sign has success

$$
p_{\rm guess}=\tfrac12(1+\eta\tau |n_z|).
$$

Stable records distinguish the two preparations precisely when $n_z\ne0$. The same formula gives the branch contrast for a superposed source, without assigning it an earlier definite value. The first two labels share a meter eigenvalue in their joint probability law. The third comes from a separate conditional state. Tracing out both meters multiplies the original source coherence by $\langle w_-|w_+\rangle^2=c^2$. Therefore the ready output statistics satisfy

$$
m=\mathbb E r_1=\mathbb E r_3=c\tau n_x,\quad
A=\mathbb E[r_1r_2]=\tau^2,\quad
B=\mathbb E[r_1r_3]-m^2=\eta^2\tau^2 n_z^2,\quad
C=\mathbb E f=c^2.
$$

A second look at a perfect copy adds zero evidence. For a fresh sign $r$, discarding the analyzer and given only previous independent contacts conditional on $s$, Bayes' rule updates the prior imbalance $u$ by $(u+v)/(1+uv)$ with $v=r\tau\eta n_z/(1+r\tau c n_x)$ whenever the event has positive weight. The hyperbolic addition is a likelihood calculation. Its applicability depends on which contact was renewed.

The joint law follows directly from reader amplitudes $E_r=(\cos\beta I+r\sin\beta D)/\sqrt2$ and $u_s=E_{r_2}E_{r_1}w_s\otimes E_{r_3}w_s$,

```math
p(r_1,r_2,r_3,f)=\tfrac14\|u_++f u_-\|^2 .
```

## 3. What the cursor knows

On the open line multiply the payload basis at each vertex by the product of the preceding gates. This removes every unitary label. Clock position probabilities and energies by themselves therefore cannot select a readout. The squares change that conclusion.

For each square let $T_a=QP_a+P_aQ$ be the two-path amplitude. Direct Pauli multiplication gives

$$
[Q,P_a]^\dagger[Q,P_a]=4\eta^2\tau^2(1-n_a^2)I,\qquad
T_a^\dagger T_a=4I-[Q,P_a]^\dagger[Q,P_a].
$$

The extra factors $Z_S$ and $Y_{R_1}$ commute and square to identity. Stack the two $T_a$ into $T$. Then $T^\dagger T=4(2-k)I$ and

$$
\boxed{ k=\eta^2\tau^2(1+n_z^2)=B+(1-C)A. }
$$

**Spectral theorem for this device.** Let $J(k)$ be the zero-diagonal 16-site chain indexed by $-3,-2,-1,0,1,\ldots,12$ with successive weights

$$
\sqrt{k},\quad \sqrt{2-k},\quad 2,\quad g_1,\ldots,g_{12}.
$$

The full $h$ is unitarily equivalent to

$$
\left[J(k)\oplus\mathrm{diag}(0,\sqrt2,-\sqrt2)\right]\otimes I_{128}.
$$

Thus four output averages determine every normalized spectral return $`\mathrm{tr}\,e^{-ith}/2432`$ in this family. Compare the simpler exchange in [R99](../../R99/Pair/README.md). This does not identify all Hamiltonian matrix elements.

**Proof.** Let $h_0$ contain only the squares, and let $R$ embed the entire payload at the root. On the root and the two opposite vertices the even block of $h_0^2$ is

```math
\begin{pmatrix}4I&T^\dagger\\T&2I\end{pmatrix}.
```

Define $O=h_0R/2$, $E=(h_0O-2R)/\sqrt{2-k}$ and $`D'=(h_0E-\sqrt{2-k}\,O)/\sqrt{k}`$. The block identity makes these orthogonal isometries with $`h_0D'=\sqrt{k}\,E`$. Use $D',E,O,R$ as the first four columns of the chain embedding. Attach the prefix products on the line. This proves the reduction and makes the ready calculations of section 2 valid even after coherent excursions through the squares. The remaining opposite-vertex space $\ker T^\dagger$ has dimension 128. It has squared eigenvalue 2 and pairs with its normalized image under $h_0$, giving both signs of $\sqrt2$. One more 128-dimensional odd space has eigenvalue zero by dimension count.

**Three ways to read the same parameter.**

1. With $h_{\rm bare}$ the scalar adjacency matrix obtained by removing the gate labels,
   $`\displaystyle k=\left[\mathrm{tr}\,h_{\rm bare}^4-\mathrm{tr}\,h^4/128\right]/16.`$
   The only length-four closed walks sensitive to labels are the eight directed traversals per square, counting all starts.
2. For the spectral distribution of any root payload, $\mu_2=16$ and $\mu_4=528-4k$ by two steps along the reduced chain. Hence $k=132-64\mu_4/\mu_2^2$. Center at the spectral symmetry point. The ratio cancels an unknown common energy scale.
3. Even **without an external elapsed time**, prepare a single stationary chain eigenvector lifted with the stated payload. Let $p_0,p_{11},p_{12}$ denote position probabilities and $p_{\rm far}$ the sum on the two opposite vertices. When $p_0p_{12}>0$,
   $$
   k=2-\left(12p_{11}/p_{12}-2\right)^2\,p_{\rm far}/(4p_0).
   $$
   Indeed $\lambda^2=12p_{11}/p_{12}$ from the last edge and $`(\lambda^2-2)a_{-2}=2\sqrt{2-k}\,a_0`$ from the squared eigenvalue equation. This requires a prepared energy sector and repeated samples. Arbitrary stationary mixtures need not obey this ratio.

## 4. When is an informative axis forced?

Here is a criterion that makes no use of a reward for guessing the source. Fix the coupling strengths, hopping weights and time scale. Among these devices choose the reading axis that **minimizes the full energy bandwidth**. Equivalently, at a fixed available bandwidth, maximize the allowable common hopping scale. This compares Hamiltonians. It requires an additional resource constraint and optimization.

Take $b$ squares with $`P_i=\exp(i\alpha_i\,a_i\cdot\sigma_M\,L_i)`$, where $a_i$ is a unit vector and $L_i$ is a spectator Hermitian involution commuting with $Y_{R_1}$. Keep $Q$ unchanged. Define

```math
G=\sum_i\sin^2\alpha_i\,a_i a_i^\top,\qquad
k(n)=\tau^2\left(\mathrm{tr}\,G-n^\top G n\right).
```

**Claim.** The bandwidth-minimizing axes are exactly the unit vectors in the lowest eigenspace of $G$. Let the blank polarization be a pure unit vector $p$ and the writing axis be $a$ in $`W_M=\exp(i\alpha Z_S\,a\cdot\sigma_M/2)`$. If $p$ and $a$ are nonparallel and the squares use precisely those two directions with nonzero strengths, the only minimizers are

```math
n=\pm\frac{p\times a}{\|p\times a\|}.
```

These also uniquely maximize the source-guessing probability up to relabeling. More generally every minimizer is informative exactly when the lowest eigenspace is a line with a nonzero projection onto $p\times a$.

**Proof.** Repeating the block computation replaces $4I$ at the root by $2bI$ and gives $T^\dagger T=4(b-k)I$. The first three chain edges become $\sqrt{2k/b},\sqrt{2(1-k/b)},\sqrt{2b}$. The remaining spectrum consists of $b-1$ triples $(0,\pm\sqrt2)$ per payload dimension. The endpoint spectra follow by continuity.

Let $H_1$ denote the line restricted to vertices 1 through 12. Eliminating the opposite vertices in $h_0^2$ and the line in $h$ gives the equation for $t=\lambda^2$ away from poles,

$$
F(t,k)=t-2b-\frac{4(b-k)}{t-2}
  -L\langle 1|t(tI-H_1^2)^{-1}|1\rangle=0.
$$

The line term uses bipartite symmetry. For each eigenvalue $x\ge0$ of $H_1^2$, $t/(t-x)$ has derivative $-x/(t-x)^2$. Thus $F_t>0$. The largest root lies above $`\|H_1\|^2>2`$ because the endpoint has nonzero weight in the top line mode. There $F_k=4/(t-2)>0$. So the spectral radius strictly decreases with $k$, and bandwidth is twice that radius in these units. Maximizing $k$ selects the lowest eigenspace of $G$.

The meter density matrices obey $\rho_+-\rho_-=\eta(p\times a)\cdot\sigma$. The reader's success is $(1+\tau\eta |n\cdot(p\times a)|)/2$. The nullspace for the specified two squares is the common normal, proving the claim. Any eigenspace of dimension at least two contains a blind axis.

**How strong is the criterion?** At fixed $\eta=0.6,\tau=1$, changing from $Y$ to $Z$ lowers the half-bandwidth only from $12.000084984$ to $12.000084764$. Resolving that tiny change is a poor experimental strategy. The least nonzero absolute eigenvalue increases from $0.334222$ to $0.471589$. In the interior $`0<k<b`$, $F(0,k)=-2k$, and $F$ increases to $+\infty$ below the first pole. Here $H_1$ is invertible by the nonzero alternating links on an even chain. Since $F_k<0$ below that pole, the smallest positive eigenvalue increases with $k$. This is separation from the spectral **center**, distinct from a ground-state gap.

### A hard resource limit can replace optimization

Suppose a device must fit a maximum half-bandwidth $\Lambda$ and keep all noncentral levels at least $\Delta>0$ away from the symmetry center. Allow a common rescaling $\hbar\Omega$. Write $R(k)$ for the largest divided by the smallest positive eigenvalue of $h$, and $`R_*=\Lambda/\Delta`$. A scale exists exactly when $`R(k)\le R_*`$. Both monotonicity results above make $R$ strictly decreasing for the original two squares. With $k_0=\eta^2\tau^2$, this gives a sharp three-way test.

| Available ratio | Permitted records |
|---|---|
| $`R_*<R(2k_0)`$ | No setting fits. |
| $`R(2k_0)\le R_*<R(k_0)`$ | Every setting that fits carries source information. |
| $`R_*\ge R(k_0)`$ | A blind setting fits too. |

In the middle interval let $`R(k_*)=R_*`$. Then every allowed reader satisfies the sharp bound

```math
p_{\rm guess}\ge\frac{1+\sqrt{k_*-k_0}}{2}.
```

This follows because $B=k-k_0$ and every value in $[k_0,2k_0]$ is achieved by some axis. No optimization or inference of the source sign by the designer is needed. **Example.** At $\eta=0.6,\tau=1$, a ratio limit of 30 forces at least 69.7794% optimal guessing success. The blind machine would require a ratio of about 35.905. The limit 30 illustrates an imposed engineering requirement.

**A physical interpretation of the ratio.** For each pair of energies $\pm E$ relative to the symmetry point, prepare an equal superposition of one eigenstate from each side. Its survival probability under the same static Hamiltonian is $\cos^2(E t_{\rm lab}/\hbar)$. Require every such pair to be capable of reaching its orthogonal state by a deadline $T$, each at its own first passage. This is exactly $\Delta\ge\pi\hbar/(2T)$ as a required minimum spacing, so the available ratio is $2\Lambda T/(\pi\hbar)$. The slowest pair belongs to the cursor chain. Its root amplitude cannot vanish since its squared energy in dimensionless units lies below the first pole of the eliminated blocks. In principle projection of the root state onto this pair gives equal weights by bipartite symmetry. In the example below the slowest pair becomes orthogonal at dimensionless times 3.33086 for $Z$ and 4.69986 for $Y$. The replay projects the root and evolves the pair under the full Hamiltonian. This interpretation charges an energy and time budget. Preparing and checking such mode superpositions would be additional operations. The graph itself does not impose the deadline or the task.

The bracket $`0.5164911<k_*<0.5164912`$ is certified using exact leading determinants of $xI-J$, starting from $1,x$ and recurring by $d_{j+1}=x d_j-\ell_j^2d_{j-1}$ with successive links $\ell_j$. No determinant vanishes at the test points. Sign changes count negative pivots, hence eigenvalues above $x$. At the lower endpoint the counts above $x=0.400002820$ and $30x$ are 7 and 1, so $R>30$. At the upper endpoint take $x=0.400002835$ and get 8 and 0, so $R<30$. This places the worst permitted success strictly between 0.697794 and 0.697795.

**What breaks it.** Keep only the square using the writing axis $Y$. Both $Z$ and the blind $X$ minimize bandwidth. Replace the blank calibration $X$ by $Z$ in the original pair and the unique optimum becomes the blind axis $X$ up to sign. Thus the alignment between the calibration loops and the actual blank and writer is essential. If $p$ and $a$ are parallel there is no branch contrast to recover.

## 5. Test before interpretation

For the original two squares choose $\sin\alpha=3/5$ and $\beta=\pi/4$. All individual reader signs are fair in both examples.

| Readout | Same-meter agreement | Fresh agreement | Source guessing | $C$ | $k$ | Ready at $t=4.75$ |
|---|---:|---:|---:|---:|---:|---:|
| $Z$ | 1 | 0.68 | 0.80 | 0.64 | 0.72 | $(0.762549,0.762550)$ |
| $Y$ | 1 | 0.50 | 0.50 | 0.64 | 0.36 | $(0.623261,0.623262)$ |

**Protocol.** Estimate $A,B,C$ from ready records at early times. Hold the late cursor counts out of that fit. Predict the full ready curve as $\sum_{j=7}^{12}|\langle j|e^{-itJ(k)}|0\rangle|^2$. With the two exact settings in the table, the late threshold 0.693 discriminates the devices. At $t=4.75\pm0.002$ the probabilities stay above 0.754 and below 0.632 respectively. For 1,024 independent preparations the one-sided error for either setting is at most $\exp(-2\cdot1024\cdot0.061^2)<0.0005$ by [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830). This bound assumes perfect position readout and the specified dynamics. It excludes parameter estimation error. Reproducible disagreement after allowing for timing, calibration and sampling would reject the model of the device. As a fault test, the replay rotates the second reader to $X$ while retaining $Z$ on the first. The record prediction becomes 0.36 and the actual clock value remains 0.72.

**Why these timing intervals are certified.** In the reduced chain $`\|J\|\le2\sqrt{42}<13`$ by row sums. The degree-$`N`$ Taylor polynomial of the unitary applied to the initial state has vector error at most $\epsilon=(13t)^{N+1}/(N+1)!$ by the integral remainder. For $\epsilon<1$ the probability error is at most $3\epsilon$. Take out the product of the successive link weights from the root to each site and the phase $(-i)^{\rm distance}$. The remaining Taylor coefficients are rational since motion toward the root contributes a squared weight and outward motion contributes one. The replay uses integer recurrences and rational bounds, $N=256$ at the late test and $N=160$ on the early grid of spacing 0.004. The ready projection $\Pi$ satisfies $`|d\langle\Pi\rangle/dt|\le 2\Delta h\,\Delta\Pi\le4`$ since the root energy spread is 4. The early grid lower bound 0.809 therefore gives **ready probability above 0.80 throughout $[1.6,2.0]$** for both machines. This compares separately prepared runs. Repeatedly checking the same cursor can disturb it.

**What still looks identical.** The measured $m,A,B,C$ fix $n_x=m/\sqrt{AC}$ and $n_z^2=B/[A(1-C)]$, hence $n_y^2$ too. Changing the sign of $n_y$ conjugates the joint amplitude. Flipping both $n_y,n_z$ conjugates the meter operators by $X$ and exchanges $w_\pm$. Thus independent sign changes leave the entire original ready distribution and reduced clock law invariant. Replace the analyzer's $X_S$ by $Y_S$ or $Z_S$ on separate runs. The predicted correlations are

$$
\mathbb E[r_3 f_Y]=-\tau c\eta n_y,\qquad
\mathbb E[r_3 f_Z]=\tau\eta n_z .
$$

They follow by inserting the corresponding source Pauli operator before the final projection and evaluating the two-branch expectation. The squares of the predictions are $C[A(1-C)-B]-(1-C)m^2$ and $B$. These measurements can distinguish the missing signs. The blind reader can still tell us about a phase.

## 6. Reuse has a cost

One run consumes a specified root state, two pure meter blanks and four pure output blanks. The orientation of the blanks matters. Finite unitary motion recurs. The ready interval does not imply indefinite retention.

For a precise reuse task take arbitrary input on $S$ with the same six blanks. At a fixed ready vertex project the output qubits into a transcript $r$ of four $X$ signs. Let $K_r$ map the two-dimensional input to the remaining $S,M,N$ after this projection. Require a reversible reset of all seven work qubits to a fixed state while transferring **each projected branch subspace** into an orthogonal sector of a pure blank archive. The exact minimum archive dimension is

```math
d_{\rm archive}=\sum_r\mathrm{rank}\,K_r .
```

Orthogonality and preservation of inner products give the lower bound. Isometrically map a basis of each branch image into its own archive sector, then extend to a unitary. That unitary could be placed on an additional clock edge with a correspondingly larger device. It is outside the 19-vertex experiment.

For perfect $Y$ or $Z$ reading in the table, the first two signs agree, and each of eight supported transcripts leaves one projected meter ray and one analyzer-selected source ray. The cost is 8. For $0<\beta<\pi/4$ each $E_r$ is invertible. The conditional meter product states are then linearly independent for every label and both source branches overlap each analyzer result. All 16 transcript maps have rank two and the cost is 32. This discontinuity concerns exact preservation even of arbitrarily unlikely branches. Keeping just a classical statistic or allowing error is a different task. This dimension counts storage and gives no heat dissipation law.

## Replay and scope

Run `python -B check.py` in this directory with Python 3.10 or newer, NumPy and SciPy. See [results.txt](results.txt). All examples are synthetic. The script compares full sparse unitary evolution with the reduced chain, checks the spectra in four invariant sectors after flattening the line, tests stationary eigenvectors, independent joint amplitudes, archive ranks, oblique axes, varying loop counts and deliberately misaligned contacts. The time intervals and ratio-30 threshold use exact rational arithmetic. A numerical probability may round to a printed interval endpoint. The other numerical checks use floating point. The derivations here are analytic and have no accompanying Lean certification.

The remaining physical question is whether an observer that must renew its records has reason to implement the two relevant comparisons and optimize this particular resource. A stable, readable and internally comparable record alone permits both examples.
