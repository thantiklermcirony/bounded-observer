# Can an observer compare frequencies without first calibrating a clock?

**Daniel John Murray · Bounded Observer · R252 · 27 December 2026 UTC · Local research draft**

[Guide](README.md) · [How many comparisons?](Tree.md) · [One reading](One.md) · [Checks](Checks.md)

## Result

A calibrated clock is one way to compare transitions. Another is to couple a reference state to a fixed entrance and observe how the ground state changes. In a finite system with a specified form of coupling, **all visible excitation energies and their weights can be recovered from static probabilities, up to a common energy unit**. The strengths at the different settings need not be known. The measurements themselves tell us when there are enough settings for exact identification in this class.

An identical set of records can fit different laws when the criterion fails. Two explicit local chains exhibit the ambiguity. Exactly dark sectors, noise, ground-state preparation and physical implementation of the coupling remain important limits.

## 1 · The experimental promise

Let $K>0$ be a positive definite operator on a finite target space. Use one accessible unit vector $d$ there, called the port, and one extra state $e$ of reference energy zero. At setting $i$ use the Hermitian matrix

```math
 H_i=\begin{pmatrix}0&g_i d^\dagger\\g_i d&K\end{pmatrix},\qquad g_i>0 .
```

Only $g_i$ changes. Its numerical value is hidden. This is a physical promise about the apparatus, including a stable phase convention, fixed direction $d$ and absence of setting-dependent detuning. We can prepare the pure ground state $\psi_i$ for each setting. We can measure

$$
 P_i=|\langle e,\psi_i\rangle|^2,\quad Q_i=|\langle d,\psi_i\rangle|^2,\quad
 F_{ij}=|\langle\psi_i,\psi_j\rangle|^2 .
$$

Only the overlaps of a spanning tree have to be supplied. The [comparison theorem](Tree.md) proves the sharp worst-case count and gives a symmetric example needing fewer comparisons.

The first two are outcomes of one three-way measurement. The third can use a swap measurement on independent copies, since its expectation on two pure states is the squared overlap. This costs a second preparation and joint access. No clock readings or energy measurements enter the reconstruction.

Write $\lambda_l>0$ for the distinct energies of $K$ having nonzero port weights $`w_l=\|\Pi_l d\|^2`$. There are $r$ such lines. Their weights sum to one. The visible subspace is the span of the $r$ vectors $\Pi_l d$. Multiplicity within a degenerate energy and directions with no port component are invisible to the data.

## 2 · Why the phases are recoverable

The restriction to the target space is positive. There is at most one negative eigenvalue, by the dimension of the complementary subspace. A small negative port component added to the source gives negative expectation, so there is exactly one and it is simple. Choose the phase making the source amplitude positive. For ground energy $-s_i$ one has

$$
 \psi_i=\sqrt{P_i}(e-x_i),\qquad
 x_i=g_i(K+s_i I)^{-1}d,\qquad
 u_i=\langle d,x_i\rangle=s_i/g_i=\sqrt{Q_i/P_i}.
$$

Indeed $s_i=g_i^2 B(s_i)$ for $B(s)=\sum_l w_l/(\lambda_l+s)$. The right hand side is positive and strictly decreasing in $s$. The positive root grows strictly with $g_i$. Distinct settings can be checked by distinct rays, since a common $x$ would give $Kx=g_i(d-u x)$ with $Kx$ nonzero. Duplicate rays supply no additional information.

The coefficients of $x_i$ in the orthogonal decomposition of $d$ are positive real. This fixes the signs of the overlaps, an essential extra property compared with generic phase retrieval. The records give the Gram matrix

$$
 G_{ij}=\langle x_i,x_j\rangle=\sqrt{\frac{F_{ij}}{P_iP_j}}-1 .
$$

Its diagonal is $1/P_i-1$. The Gram matrix augmented with the port is obtained by appending the column $u$ and a unit diagonal element. A general unknown field acting throughout the target does not ensure these identities.

## 3 · Calibrating the unknown strengths

The target equation gives $Kx_j=g_j(d-u_j x_j)$. Thus for $A_{ij}=u_i-u_jG_{ij}$,

$$
 g_j A_{ij}=\langle x_i,K x_j\rangle
 =g_i g_j \sum_l \frac{w_l\lambda_l}{(\lambda_l+s_i)(\lambda_l+s_j)}>0.
$$

Hermiticity implies $g_j/g_i=A_{ji}/A_{ij}$. Set $g_1=1$ as the unit. This reconstructs all the coupling ratios and the matrix $T_{ij}=(g_j/g_1)A_{ij}$ of the form $K/g_1$ on the tested vectors. A simultaneous positive rescaling of $K$ and all strengths leaves every state unchanged. An overall choice of energy origin was already made at the source.

## 4 · When recovery closes

**Theorem.** With $m$ distinct settings the data determine the visible spectral measure up to scale, in the unrestricted finite class above, if and only if the measured Gram matrix has the same rank after appending the port. Equivalently, $m\ge r$. The test uses exact data. For a maximal independent subset of settings it is the scalar condition $`1-u^*G^{-1}u=0`$.

**Proof.** In the normalised port eigenbasis the columns have entries $g_i\sqrt{w_l}/(\lambda_l+s_i)$. Their rank is $\min(m,r)$. To see this take at most $r$ columns and suppose a linear combination vanishes. Clearing the distinct denominators gives a polynomial of degree at most the number of columns minus one, vanishing at all $r$ energies. It is identically zero. Evaluating at the negative shifts makes every coefficient vanish. If $`m<r`$ the same argument including a constant term proves that $d$ is independent of all the columns. Thus the augmented-rank test is exact.

If $d$ is in the span, the target equation shows that the span is invariant under $K$. On a maximal independent column subset solve the Hermitian generalised eigenproblem

```math
 T c_l=\nu_l G c_l,\qquad c_l^*G c_j=\delta_{lj}.
```

These are the coordinates of an orthonormal basis on the invariant span. The eigenvalues are exactly $\lambda_l/g_1$ and the weights are $`|u^*c_l|^2`$. All compatible models have this same visible spectrum. The actual matrices outside the span can differ.

If the test fails, let $h$ be the normalised component of $d$ perpendicular to the sampled span, within the visible subspace. Replace $K$ by $K+t hh^\dagger$ for any $t>0$. The operator stays positive and its action on every $x_i$ stays fixed. Therefore **all measured ground vectors, ground energies and couplings are unchanged**. The first port moment increases by $t|\langle h,d\rangle|^2$. A common rescaling of the visible energies cannot explain this because the unchanged port resolvent at $s_1>0$ decreases strictly with such a scale. This gives a different visible spectral measure. ∎

The proof gives a stopping rule for the ideal model without advance knowledge of the number of visible lines. Decreasing numerical rank thresholds cannot turn finite samples into an exact proof of absence. A weak extra line changes the probabilities continuously while changing the rank.

## 5 · A counterexample with only three sites

Use source, port and one additional site. Take $d=(1,0)$, $g=1$, and either of the target matrices

```math
 K_1=\begin{pmatrix}2&-1\\-1&3/2\end{pmatrix},\qquad
 K_2=\begin{pmatrix}5/2&-2\\-2&7/2\end{pmatrix}.
```

Both are positive and both lines are visible. With $x=(1/2,1/4)$ the vector $(1,-x)$ gives the common ground energy $-1/2$. The probabilities of source, port and remainder are exactly $16/21,4/21,1/21$. Yet the scale-free number $\mathrm{tr}(K)^2/\det K$ is $49/8$ versus $144/19$. These yield different frequency ratios.

The port resolvents have numerator difference $(2s-1)^2/8$ after clearing the two positive denominators. They coincide only at the original setting. Holding the same second strength in both devices separates the ground shifts. More generally the theorem works even if the two strength dials are unrelated. [Exact arithmetic](exact.txt).

## 6 · Interpretation and prior work

The [earlier dial study](https://github.com/thantiklermcirony/bounded-observer/blob/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/relay-2026-12-25/Inside-R191/Dial.md) used directions of resolvent returns with an unknown distortion. [R251](https://github.com/thantiklermcirony/bounded-observer/blob/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/relay-2026-12-27/Inside-R251/Static.md) used ground-energy curvature under an ordinary held field. This experiment uses a more restrictive port to obtain a finite-strength result. A simple realisation is a one-excitation chain with a variable first bond and a positive target block. A general port can be collective. Implementing it inside a many-body world could require an expensive state-selective interaction.

Static Hamiltonian learning has an extensive literature, including [Bairey, Arad and Lindner](https://arxiv.org/abs/1807.04564). Rational reconstruction by matrix pencils has a precedent in the [Loewner framework of Mayo and Antoulas](https://doi.org/10.1016/j.laa.2007.03.008). The question posed here concerns overlap probabilities at unknown positive settings, a fixed port and an explicit ambiguity when the observable span is incomplete. No priority or superiority claim is made.

The law of quantum evolution is assumed when an energy ratio is read as a frequency ratio. The proof concerns visible transitions. It does not reconstruct spatial extent, causal propagation, the origin of the coupling or a universal time parameter.
