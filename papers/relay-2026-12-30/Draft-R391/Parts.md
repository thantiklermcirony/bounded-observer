# Can the interactions tell us which way round the instruments are?

**Daniel John Murray · Bounded Observer · R391 · 29 December 2026 · Research draft**

[Finite window test](Window.md) · [Checks](calibrate.py) · [Lean](Orientation.lean) · [Study guide](README.md)

Imagine a collection of switches. Each use records plus or minus. The switches have no positions, pairs, or laboratory labels. Which belong together? Can an unseen part of the instrument make two supposed neighbours look coupled? Could different parts of the world even run their quantum calculations with independently reversed imaginary units?

Here is a conditional answer using one system at a time. In a specified class of instruments, the records can identify the accessible two-level factors and tell whether a Hamiltonian on just those factors suffices. **Every actual interaction in a successful fit fixes the relative choice of complex conjugation between the parts it touches.** No entangled preparation, two-copy exchange or controlled phase operation is required. No distance, number of spatial dimensions or assumption of pair interactions enters the argument.

## What is supplied

1. A reproducible starting density matrix on an unknown **finite** complex quantum system. All degrees of freedom that persist between uses, including internal hardware, belong in this system. There is a finite menu of fixed binary projective probes. Each use updates by the Lüders rule $B\mapsto P_s B P_s$ on the unnormalized outcome branch, $P_s=(1+sS)/2$, $S=S^\dagger$, $S^2=1$. Immediate consecutive uses have negligible intervening evolution in the model.
2. A common wait operation with Heisenberg generator $LQ=i[H,Q]$ for one unknown fixed self-adjoint $H$, in units with $\hbar=1$. Waits on a continuous calibrated interval starting at zero suffice. [R389](../Draft-R389/Time.md) gives separate conditions for a time scale. The availability of these waits and probes here is an input.
3. The probability identities below. Exact equalities concern laws of records. Experiments estimate them. We give consequences of failure and a [bounded-duration test](Window.md) of the dynamical identities.

No initial rank, uniform temperature, qubit assignment, physical copies, Hamiltonian sparsity, isolation of the hardware or upper bound on its dimension is specified. The hypotheses about intervention and free evolution do real work. Even perfect immediate repeatability alone would allow an instrument to change hidden memory within a degenerate eigenspace.

## 1. Expose the reachable system

A preparation prefix can be drawn with positive probability for every finite length, for instance $2^{-m-1}$ at length $m\ge0$. At each step choose independently between all probes (forget their answers) and a wait with a density positive throughout an interval. Discard the choice record too. Use this same mixture before each test. It has finite expected length and no fixed maximum length.

The support of its averaged state is the span of the images of the original support under all words of branch projectors and waits. Indeed, a vector in the kernel has zero integral of nonnegative squared amplitudes. Each word has positive choice weight and its amplitudes are continuous in every wait, hence vanish everywhere on the specified intervals. The converse is immediate. This span is invariant under the projectors and under the generator by right differentiation at zero, so all reduce to it. In this space the average state $`\rho_*`$ is faithful. A finite cutoff on the prefix needs an independent reachability guarantee. Any other faithful preparation on this space suffices. Sectors never reached carry no claim.

## 2. Find the groups by asking a question twice

For each pair of distinct probes $A,B$, measure $A,B,A$. Let $p$ be the probability that the two outer answers differ. For **any** state $`\rho_*`$,

```math
8p=\mathrm{Tr}\,\rho_*[A,B]^\dagger[A,B],\qquad
4-8p=\mathrm{Tr}\,\rho_*\{A,B\}^\dagger\{A,B\}.
```

For example, in the two eigenspaces of $A$ the off-diagonal blocks of $B$ give the two flip amplitudes, divided by two with opposite signs for the two middle answers. The commutator has twice these off-diagonal blocks of $B$ up to sign. The two squared operators sum to $4I$. Faithfulness now gives commutation at zero and anticommutation at one half. Intermediate probabilities are outside this particular calibration.

Test whether the graph with edges at one half is a disjoint union of triangles and all other probabilities zero. If so, its components give the groups. Choose names $X_i,Z_i,T_i$ inside each triangle, freely fixing a convention. In each group, $X_i$ interchanges the two eigenspaces of $Z_i$ unitarily. Identifying those spaces by this map puts $X_i,Z_i$ into standard Pauli form tensored with an identity. All other groups lie in the commutant of that pair. Iteration yields

$$
\mathcal H=(\mathbb C^2)^{\otimes n}\otimes E,\qquad
T_i=Y_i\otimes C_i,\qquad C_i=C_i^\dagger,\quad C_i^2=I,\quad [C_i,C_j]=0.
$$

Here $Y=iXZ$. The form of $T_i$ follows by expanding in the Pauli basis and using its two anticommutations. Its commutation across sites gives the last relation. The labelled pairs generate their matrix factors. Two such identifications fixing the labelled pairs differ only on $E$ by the commutant calculation. An arbitrary initial change of basis, including one that scrambles every conventional site, is harmless. **This identifies an operational division relative to the permitted probes.** It does not give a unique embedding of those probes in a laboratory, or force all possible choices of probes to define the same parts.

## 3. Read a real table of signs

After the prefix, forget the results of one $X_i$ and one $Z_i$ at every site. The unread map is $(B+SBS)/2$. The composition kills all nonidentity visible Pauli coefficients. Forget one $T_i$ per group too. This dephases the residual state in the commuting signs $C_i$. The result is

```math
\rho=2^{-n}I\otimes\omega,\qquad \omega>0,\quad
\mathrm{Tr}\,\omega=1,\quad [\omega,C_i]=0.
```

For a Pauli word $P_p$ put $D_p=\prod_{i:p_i=Y}C_i$ and $F_p=P_p\otimes D_p$. Each $F_p$ commutes with $\rho$. They are orthonormal in the real inner product
$`\langle U,V\rangle_\rho=\mathrm{Re}\,\mathrm{Tr}\,\rho U^\dagger V`$.
Write $V$ for their real span and $\Pi$ for orthogonal projection onto it. A word means the product of outcomes on the indicated distinct groups, using $T$ for $Y$. Weighting an outcome by its sign implements $(SB+BS)/2$. Consequently the ordinary product of the two word readings, one before and one after a wait, has expectation

$$
K_{pq}(t)=\langle F_p,e^{tL}F_q\rangle_\rho.
$$

We use $p$ for the earlier word. Degeneracies of the products cause no problem because the first measurement starts from a commuting state and the last is read only for its probability. No signed state has to be physically prepared.

## 4. The test for missing motion

For each single primitive $q$ calculate

```math
d_q=-K''_{qq}(0)-\sum_p K'_{pq}(0)^2
=\|(I-\Pi)LF_q\|_\rho^2\ \ge 0 .
```

Indeed $e^{tL}F_q$ is a Hermitian involution of constant unit norm even if $\omega$ is changing under the dynamics. Differentiate the squared norm twice at zero and use orthonormality. Any subset of the squared slopes gives an upper bound on the residual when subtracted from the same curvature. A sparse successful fit can thus be certified without assuming every omitted term away.

**Theorem.** All $3n$ residuals vanish if and only if, on the reachable space, the following description holds.

* In each connected component of the interaction graph, outcome signs on the third axes can be relabelled so that all its $C_i$ equal one common hidden sign $C_g$.
* For real coefficients $h_v$ and a hidden $H_0$ commuting with every $C_i$,

```math
H=I\otimes H_0+\sum_g\sum_{v\ne0:\ \mathrm{supp}(v)\subseteq g}
 h_v P_v\otimes C_g^{1+\#Y(v)} .
```

Here and below $v=0$ is the identity word. Join two sites whenever a nonzero coefficient has both in its support, including terms with more than two sites. Equivalently start with the unique expansion $H=\sum_v P_v\otimes H_v$ and join sites by nonzero $H_v$. The graph and coefficients in the successful case can be recovered from the records. Isolated vertices count as components.

### Proof and reconstruction

For $q=X_i$ or $Z_i$, every $v$ anticommuting with $q$ contributes a distinct output $p$, defined by $i[P_v,P_q]=2sP_p$ for $s=\pm1$. At site $i$ multiplication changes the presence of $Y$, so $D_p=D_v C_i$. In the hidden real inner product weighted by $\omega$, define

```math
x_v=D_v H_v,\qquad
a_{vi}=K'_{pq}(0)/(2s)=\langle x_v,C_i\rangle_\omega .
```

Left multiplication by $D_v$ preserves this norm whether or not $H_v$ commutes with the signs. Orthogonality of visible words gives

```math
d_q/4=\sum_{v:\{P_v,P_q\}=0}\|x_v-a_{vi}C_i\|_\omega^2 .
```

For each site touched by $v$ at least one of the two primitive choices anticommutes with it. Therefore zero residuals force the **same vector** $x_v$ to equal $a_{vi}C_i$ for every such site. A nonzero vector cannot be a multiple of two unit vectors unless they agree up to sign. In particular $C_j=(a_{vi}/a_{vj}) C_i$ along every link. These measured ratios are $\pm1$ and multiply to one around every cycle because the signs are invertible. Pick a root per component. Flip third-axis readings according to the path products and recompute word signs. Now $`H_v=h_v C_g^{1+\#Y(v)}`$, where the relabelled slopes give $h_v$ directly. All $H_v$ with $v\ne0$ commute with all hidden signs.

In $LT_i$ the coefficient of visible $Y_i$ alone is $i[H_0,C_i]$. No other $v$ can give this visible word. It is orthogonal to $C_i$ by $[\omega,C_i]=0$ and cyclicity. The residual on $T_i$ bounds its squared norm from above, so it must vanish too. After the first two axes pass, just one third-axis check per component suffices.

Conversely decompose $E$ by the joint signs. In a sector with $C_g=+1$ component $g$ uses $h_g=\sum_v h_v P_v$. In the negative sector all its words are complex conjugated and its Hamiltonian is $-\overline{h_g}$. Its Heisenberg evolution is exactly the conjugate of the positive one. $H_0$ stays within sectors. Thus every $F_q$ evolves in $V$ with precisely the same real coefficient table as the visible Hamiltonian in the relabelled axes. This proves the converse and the stronger conclusion for **all** word columns.

Starting from the prepared $\rho$, all sequences of the primitive probes and waits now have the ordinary visible-model probabilities. In each sector each component starts maximally mixed. Its local branch updates and unitaries are ordinary or conjugated throughout, giving the same real probabilities. Even correlated sector weights do not affect the result. Equality for every fixed branch also covers adaptive choices. The assertion concerns these experiments after the stated preparation. It does not identify the untreated initial state or probabilities for new joint probes.

## What can and cannot be removed

- A single overall conjugation per connected component is invisible in the above sense. Changing the third-axis convention for an entire component and replacing its $h$ by $-\bar h$ in the new description has no operational effect. An additive scalar, invisible multiplicity, sector weights and allowed $H_0$ cannot be inferred. With axes fixed and aligned the visible generator is unique modulo a scalar since all its commutators with $X_i,Z_i$ are known.
- If $d_q>0$ for any primitive there is no closed Hamiltonian description on just these calibrated Pauli factors with those probabilities. The record may be signalling an environment or an invalid model of the probe or wait. It does not identify a cause by itself.
- For a term touching two sites take $a=a_{vi}$, $b=a_{vj}$ and choose $\epsilon=\pm1$ to minimize $|a-\epsilon b|$. Using the two appropriate local residuals gives

```math
 |a|\,\|C_i-\epsilon C_j\|_\omega
 \le (\sqrt{d_{q_i}}+\sqrt{d_{q_j}})/2+|a-\epsilon b|.
```

This is the triangle inequality applied through $x_v$ and $b C_j$. Since the signs commute, one quarter of the squared distance is the weight of sectors disagreeing after the chosen sign flip. Weak interactions give poor orientation estimates. A path adds distance bounds. An inconsistent signed cycle costs at least two in their sum, the distance from a unit vector to its negative. These statements require exact static calibration. They provide no uniform operator bound on a low-weight hidden sector.

## Reading an interaction when closure fails

A separate test can locate **all** nonidentity supports even if the generator needs hidden variables. Use only the paired $X,Z$ signs for this part. Their unread maps are the projections $`(1+\mathrm{Ad}_S)/2`$. Subtracting the unread experiment from skipping it implements the complementary projection as a linear combination of observed means. The $2n$ projections commute as maps, even within a pair. Products selecting all the conjugation eigenvalues give a filter $J_p$ retaining the visible Pauli word $p$ with any hidden coefficient. It is a calculation on experiments.

For $v\ne0$ choose an anticommuting $q=X_i$ or $Z_i$ and $p$ as above. Measure $q$, wait $t$, insert the filter, wait $t$, measure $q$. In Heisenberg notation the filtered product mean has expansion

$$
\langle F_q,e^{tL}J_p e^{tL}F_q\rangle_\rho
   = -4t^2\mathrm{Tr}(\omega H_v^2)+O(t^3).
$$

Indeed $p\ne q$ removes both one-sided terms. The first commutator reaching $p$ is $2sP_p\otimes H_v$. To return to $q$ only $v$ contributes, with factor $-2s$ and hidden factor $H_v^2$. This proof needs no stationary hidden state. Faithfulness makes the coefficient strictly negative for every active $v$. The weight measures participation in the chosen visible support, including any interaction with a hidden device. If $M_{qv}$ denotes the filtered mean, each summand of $d_q/4$ is $-M_{qv}^{\prime\prime}(0)/8-a_{vi}^2$. Thus failures can be assigned to specific words. A term $Z_1 Z_2\otimes B$ with $B$ hidden is counted. Calling that a direct two-body force would go beyond the data. Compare [the four-copy separation](Bypass.md).

## Where this fits

Observable algebras as a basis for factorization are established in [Zanardi, Lidar and Lloyd](https://arxiv.org/abs/quant-ph/0308043). [Bowles and collaborators](https://arxiv.org/abs/1801.10446) certify Pauli measurements using entangled systems. [A single-system self-test](https://arxiv.org/abs/2203.09003) uses contextuality. These are relevant comparisons with different assumptions. The result to examine here is the specific implication from temporal residuals to a common conjugation choice along interactions in a fixed Lüders model. No priority claim or device-independent certification is made.

[Orientation.lean](Orientation.lean) checks the residual identity in a real inner product space, exact and approximate alignment, a unit-vector distance identity and propagation on arbitrary paths. The reduction from records to that geometry, matrix factorization and physical interpretation are written arguments.
