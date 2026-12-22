[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Matter/Dynamic.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A moving gauge field can change which record to trust

[Source and singlet](Source.md) · [Earlier two-turn statistic](Plaquette.md) · [Electric transport](Electric.md) · [Recalculate](../../collection/Inside-Matter/dynamic.py) · [Results](../../collection/Inside-Matter/dynamic.txt)

Can a pair carry a record around a loop while the field it disturbs is itself moving? In this model **yes, at finite hopping strength**. Three results separate how much the reader knows about its preparation from how fast it can operate.

* With any finite upper bound on initial field energy, there is an explicit finite hopping strength that guarantees the sign of the two-turn comparison. The electric and magnetic terms both run throughout.
* Starting in the constant electric vacuum gives a **one-schedule** alternative. With pure electric dynamics it cannot give the wrong sign at any time. Any continuous spread of readout times gives a strict sign. The size of that signal can still be arbitrarily small.
* For one four-link apparatus the simpler score has a guaranteed margin above 0.22 even with a nonzero magnetic potential. At a different setting with a late readout the earlier two-schedule comparison provably picks the wrong family. The simpler score still works there.

These are conditional predictions for an engineered Hamiltonian. They test two proposed representations against each other. They do not select the Hamiltonian, prepare the apparatus or determine which family nature uses.

## 1. What moves and what is read

Use a simple cycle of $L$ distinct links with independent Haar coordinates, group $SU(n)$ or $S(U(n)\times U(2))$, $n=2,3$. The moving charge is the [weak-singlet carrier $`A`$&#8203;](Source.md) in the defining or dual colour representation, with central charge of magnitude $q=n-1$ for the full groups in the [electric convention](Electric.md). Omit the central term for $SU(n)$. The partner stays at the root. Both start in the normalized singlet $\Omega=\mathrm{vec}(I)/\sqrt n$. Only one pair is required. Write $g$ for the ordered product of the link matrices in $A$ around the cycle. The singlet projector $P$ acts on a pair matrix by $F\mapsto I\mathrm{tr}(F)/n$.

Let $D_i$ be the invariant derivatives on the product group, with the square roots of the electric coefficients included. Take colour coefficient $\alpha>0$ with Hermitian generators normalized by $\mathrm{tr}(T_a T_b)=\delta_{ab}/2$. Use one common coefficient per simple factor to preserve bi-invariance, with positive coefficients also for the other group directions when present, including central coefficient $\gamma$. The weak factor acts trivially on $A$. Put $\hbar=1$ and

$$
E=-\sum_i D_i^2,\qquad H_f=E+V,\qquad
C=\alpha\frac{n^2-1}{2n}+\gamma q^2 .
$$

Here $C$ is the energy of one matrix coefficient on one link. $V$ is a bounded nonnegative gauge-invariant real multiplication potential, common to all positions, spins and records. An example is $`V=\eta(1-\mathrm{Re}\,\mathrm{tr}(g)/n)`$. This quantum magnetic term need not commute with $E$. The [classical Wilson probability law](Plaquette.md) is **not** assumed.

The reader has orbital labels $j=0,\ldots,N$, $N=2L+2$. Each lap uses $L$ consecutive link hops and a local step at the root. Both laps use the same quantum links in the same order. Distinct orbital modes at a repeated vertex prevent shortcuts. A link step multiplies the moving index by that link matrix. A local step can record a singlet on its own degenerate pointer bit by

$$
P\otimes X+(I-P)\otimes I,
$$

where $X$ flips the bit. Both bits start at zero. The last step always records. The first local step either records (interrupted schedule) or acts as identity (plain schedule). This coherent gate preserves the entire unsuccessful branch. No measurement or irreversible latch is assumed during propagation. Backtracking can undo a record.

Write $U_{j+1}$ for each step. With $J>0$ the **static** total Hamiltonian is

$$
H=H_f-J\sum_{j=0}^{N-1}\sqrt{(j+1)(N-j)}
\left(|j+1\rangle\langle j|\otimes U_{j+1}+\mathrm{h.c.}\right).
$$

The orbital label determines the vertex of the moving charge. The link transforms at its two ends, exactly intertwining the gauge actions before and after a hop. The two record gates act only where both charges coincide and commute with their joint gauge action. Thus the gauge constraint is preserved. The Hamiltonian has no externally switched sequence of pulses.

**Only read the terminal port.** Give every other position score zero, keeping those launches in the denominator. At the terminal port the plain schedule scores 3 on success and zero otherwise. The interrupted schedule scores $1,-4,5,-3$ on $00,01,10,11$ respectively. Write $T_{\rm obs}$ for the sum of the two population means with identical initial field and matched readout times. The sign sought is negative for two colours and positive for three. Set $\sigma_n=2n-5$.

## 2. A strict lower bound from the energy of the field

For an ideal history at fixed $g$, put $a=\mathrm{tr}(g)/n$, $b=\mathrm{tr}(g^2)/n$, $r=|a|^2$. The [joint record calculation](Plaquette.md) gives

$$
T(g)=1+4r-8r^2+3|b|^2-5|b-a^2|^2 .
$$

There is a useful quantitative strengthening of its [sign](../../collection/Internal-Paths/Blind.lean). For eigenvalues $z_i$,

```math
\boxed{\displaystyle
\sigma_n T(g)=\frac{(1-r)^2}{n-1}
+\mathbf{1}_{n=3}\frac{\prod_{i<j}|z_i-z_j|^2}{54}.}
```

For two colours remove a common phase and substitute $b=2r-1$ with $a$ real. For three, set determinant one by the same phase freedom. Then $b=3a^2-2\bar a$ and $T=1-4r-r^2+4\mathrm{Re}(a^3)$. Expanding the squared Vandermonde product using the roots of $X^3-3aX^2+3\bar a X-1$ gives $27(1-6r-3r^2+8\mathrm{Re}(a^3))$. This proves the identity. Averaging gives a lower bound $(1-m)^2/(n-1)$ with $m=\langle r\rangle$.

A finite kinetic energy keeps $m$ uniformly away from one. In fact

```math
Er=\alpha Ln(r-1/n^2),\qquad
\sum_i |D_i r|^2\le \frac{2\alpha L}{n}\, r(1-r).
```

For the first equation $n^2r$ is one plus the adjoint character. Each link contributes the same adjoint Casimir $n$. For the second, the trace derivative on each link inserts a conjugated generator. The [generator completeness relation](https://arxiv.org/pdf/1912.13302#page=2) gives $`\sum_a|\mathrm{tr}(T_a g)|^2=(n-|\mathrm{tr}\,g|^2/n)/2`$. Differentiate $|a|^2$ and bound the real part by the modulus. The central phases cancel and the weak derivatives vanish.

For any normalized wavefunction with electric form energy at most $e$, integrate the first equation against its squared norm. Integration by parts, Cauchy–Schwarz and $\langle r(1-r)\rangle\le m(1-m)$ give

$$
\alpha Ln|m-r_0|\le 2\sqrt{e}\sqrt{(2\alpha L/n)m(1-m)},\qquad r_0=1/n^2 .
$$

Solving the quadratic inequality gives

$$
\xi=\frac{8e}{\alpha L n^3},\qquad
1-m\ge d=\frac{2(1-r_0)^2}
{2(1-r_0)+\xi+\sqrt{\xi^2+4\xi r_0(1-r_0)}}>0,\qquad
M=\frac{d^2}{n-1}.
$$

Thus $\sigma_n\langle T\rangle\ge M$. This rules out arbitrarily sharp concentration on scalar transport at bounded energy. It applies also to vector-valued wavefunctions, hence to mixed inputs by purification.

For the following theorem assume a gauge-invariant input with $\langle H_f\rangle\le e$. Under free field evolution this ceiling still bounds $\langle E\rangle$ because $V\ge0$. For the Wilson potential both the constant input and the ground state in the invariant sector qualify with $e=\eta$. The constant has zero kinetic energy and Haar mean trace zero, so the variational bound gives the latter claim. The two inputs generally differ.

## 3. A finite hopping guarantee for arbitrary bounded-energy inputs

Define

$$
K=4LC,\qquad R=K+2\sqrt{Ke},\qquad p(t)=\sin^{2N}(Jt).
$$

**Theorem.** At any common readout time $t\ge0$,

$$
\boxed{\displaystyle \sigma_n T_{\rm obs}(t)\ge p(t)M-12tR.}
$$

In particular, for $|Jt-\pi/2|\le\delta<\pi/2$ it suffices that

$$
J>\frac{12(\pi/2+\delta)R}{\cos^{2N}(\delta) M}.
$$

Matched timing distributions supported in this interval obey the same uniform guarantee. Taking the larger threshold for the two models makes the apparatus choice independent of the answer.

**Proof.** Put $W_j=U_j\cdots U_1$ and $W_0=I$. In the absence of $H_f$, dressing orbital $j$ by $W_j$ turns the hopping into the [perfect transfer chain](https://arxiv.org/abs/quant-ph/0309131). This follows by restricting $-J\sum_{\ell=1}^N X_\ell$ to symmetric states of $N$ bits. Counting flips between weights $j$ and $j+1$ gives the square root in the Hamiltonian. The hopping norm is $JN$. The amplitudes $c_j(t)$ from zero have squared moduli $\binom Nj \sin^{2j}(Jt)\cos^{2(N-j)}(Jt)$.

The total generator is bounded below by $-JN$. Adding $JN$ times the identity makes it nonnegative without affecting any probability. For input field $\phi$, compare the exact state with the normalized vector

$$
\Phi(t)=\sum_j c_j(t)|j\rangle W_j
\bigl(|\Omega,00\rangle\otimes e^{-itH_f}\phi\bigr).
$$

This comparison evolves the field throughout. Its mean combined score is $p(t)$ times the ideal score averaged in the freely evolved field. Since $[V,W_j]=0$, the residual $(i\partial_t-H)\Phi$ consists only of the components $-c_j[E,W_j]$ on the freely evolved input.

Let $m_{j\ell}$ count occurrences of link $\ell$ in the first $j$ steps. For $K_j=C\sum_\ell m_{j\ell}^2\le K$, pointwise operator norms obey

```math
\|E W_j\|\le K_j,\qquad
\left\|\sum_i (D_iW_j)(D_iW_j)^\dagger\right\|\le K_j.
```

Here $E W_j$ means entrywise differentiation of the multiplier. For each occurrence, the row and column of first derivatives over the directions of that link have norms $\sqrt C$ by the one-link Casimir. Remaining factors are unitary and independent of the direction index. Summing over $m$ occurrences in a derivative costs at most $m\sqrt C$ by the triangle inequality. In the second derivative the $m$ single-occurrence terms each cost $C$. Each of the $m(m-1)$ ordered cross terms also costs at most $C$, by multiplying a derivative row, the intervening unitary and a derivative column. The constant record gates add no derivatives. This proves both estimates.

By Leibniz, on a normalized vector $\psi$ with electric energy at most $e$,

```math
\|[E,W_j]\psi\|_2
\le K_j+2\sqrt{K_j}\Big(\sum_i\|D_i\psi\|_2^2\Big)^{1/2}\le R .
```

Orthogonal orbital labels and $\sum_j|c_j|^2=1$ bound the whole residual by $R$. Integrating the derivative of $e^{itH}\Phi(t)$ bounds the final norm error by $tR$. For normalized vectors total variation of any measurement is at most the vector norm difference, by factoring differences of squared outcome norms and applying Cauchy–Schwarz. The schedule score ranges are 3 and 9, including incomplete arrivals. This proves the bound.

**Domains.** Use the positive Laplacian of the product compact group with the chosen electric metric. Its closed energy form has domain $H^1$. Its [self-adjoint realization](https://www.math.ru.nl/~landsman/trieste.pdf#page=10) has domain $H^2$ and compact resolvent by compact Sobolev embedding. The [bounded perturbation theorem](https://www.imo.universite-paris-saclay.fr/~antoine.levitt/blog/quantum-mechanics/sec_spectral.html) keeps that domain for both Hamiltonians. Compactness of the resolvent persists by the resolvent identity. Restriction to the invariant sector is reducing. Smooth $W_j$ preserve $H^2$, so the differentiation above is valid first for operator-domain inputs. For form-domain inputs use normalized spectral cutoffs of $H_f$. Their energies converge and both evolutions are continuous in the initial vector. One can likewise truncate a purification in the passive factor before taking the limit. No uniform operator-norm estimate of an unbounded commutator was used.

**Example.** Set $L=4,\alpha=1,\gamma=1/12$, $e\le6$, $\delta=1/10$, $J=20000$. For two colours $d>1/5$ and $R<32$. For three, $d>2/5$ and $R<53$. Squaring rational inequalities verifies these claims in [the calculation](../../collection/Inside-Matter/dynamic.py). Using $\cos\delta\ge1-\delta^2/2$ and $\pi<22/7$ still gives margins above 0.004 and 0.019 respectively. The bound is deliberately conservative. A much smaller setting works for a specified input below.

## 4. A different statistic needs only one schedule

For this section take the constant field input and $V=0$. Use the plain schedule. Score a terminal **failure** by $+1$, a terminal **success** by $-2$, and anything unfinished by zero. Denote its mean by

$$
D_{\rm end}=\Pr(\text{terminal})-3\Pr(\text{terminal and singlet}).
$$

**Theorem.** For all hopping strengths and readout times, $\sigma_n D_{\rm end}\ge0$. The inequality is strict outside a discrete set of times for $J>0$. This statement tolerates any readout distribution with a nonzero absolutely continuous component. It does not promise a uniform margin.

**Proof by exact reduction.** In either schedule the last record gate can be removed by a unitary change of basis at the terminal port alone. It commutes with $H_f$, so one simply measures $P$ there. Work in the pair matrix norm $\mathrm{tr}(F^\dagger F)/n$ integrated over Haar. Put $S_k$ equal to the first $k$ link product in transport order and write $g=Q_k S_k$. At every port keep two amplitudes $u,v$ for the same matrix function

$$
F(g)=u g+v a I,\qquad a=\mathrm{tr}(g)/n .
$$

Map this function into the physical wavefunction as follows.

* On the first lap at $j=0,\ldots,L$ use $S_j g^\dagger F=Q_j^\dagger F$.
* After the first local step, at $j=L+1+k$ with $0\le k\le L$, use $S_k F$. Use $g F$ also at $j=N$.

The initial pair and constant field at zero correspond to $(u,v)=(1,0)$. Each link hop is now identity in these coordinates, including the last link of each lap. The first singlet projection, if used in the pointer gate, maps $(u,v)\mapsto(0,u+v)$. The Gram matrix for the coordinates is

```math
M_0=\begin{pmatrix}1&x\\ x&x\end{pmatrix},\qquad x=1/n^2,
```

using $\int |a|^2=x$. These coordinates need not be orthonormal.

The per-link electric energies act by the following two matrices and the scalar $C$ from section 1.

```math
B_0=\alpha n\begin{pmatrix}0&-x\\0&1\end{pmatrix},\qquad
B_2=\big[\alpha(n-2/n)+4\gamma q^2\big] I
+\alpha\begin{pmatrix}0&1/n\\ n&0\end{pmatrix}.
```

The full diagonal block is $(L-j)B_0+j C I$ on lap one and $(L-k) C I+kB_2$ on lap two, with $k=L$ also at the terminal. To see this, when the prefix is held fixed the first-lap expression involves $g^\dagger F=uI+v a g^\dagger$. This is a constant plus an adjoint, and the constant projection in coordinates is $(u+xv,0)$. When the suffix is held fixed, $Q_j^\dagger F$ has single-carrier Casimir. On lap two the unused links still see single-carrier flux. The used links see $g F=u g^2+v a g$ since $S_k F=Q_k^\dagger g F$. The two-index Casimir is the [symmetric and antisymmetric calculation](Electric.md). Interchanging the two contractions sends $g^2\mapsto n a g$ and $a g\mapsto g^2/n$, giving $B_2$. Left and right translations on a held-fixed subproduct preserve a bi-invariant Laplacian. This proves invariance under the entire Hamiltonian, including all backtracking. For the interrupted schedule carry a copy of the two amplitudes for each value of the first bit.

For final amplitudes $u,v$, the total terminal weight and singlet weight are

$$
w=|u|^2+x(2\mathrm{Re}(\bar u v)+|v|^2),\qquad
h=2x(|u|^2+x|v|^2).
$$

Indeed the singlet amplitude is $ub+v a^2$. The two characters $(\mathrm{tr}^2 g\pm\mathrm{tr}(g^2))/2$ of the symmetric and antisymmetric squares are orthonormal under Haar. Here $\mathrm{tr}^2g$ means $`(\mathrm{tr}\,g)^2`$. For $n=2,3$ these representations are inequivalent and irreducible already on the simple factor. One can see irreducibility by isolating the distinct diagonal weights within each square and using permutations of the basis. In the symmetric case a two-coordinate rotation connects diagonal and off-diagonal tensors. Character orthogonality follows by averaging on the space of intertwiners. Thus $\int |b|^2=2x$, $\int |a|^4=2x^2$ and the cross integral vanishes.

The two directions $(1,\pm n)$ are orthogonal for both $w$ and $h$. In these directions $h/w=2/[n(n\pm1)]$, respectively.

| Colour number | Symmetric return fraction | Antisymmetric return fraction | $D_{\rm end}=w-3h$ |
|---:|---:|---:|---:|
| 2 | $1/3$ | $1$ | $-2w_-$ |
| 3 | $1/6$ | $1/3$ | $w_+/2$ |

Here $w_\pm$ are unconditioned terminal weights in the respective directions. No dynamics inside the reduced space can reverse these signs. Each terminal amplitude is analytic in time by the finite reduction. Its first possible term is order $N$, from the unique sequence of forward steps. In the plain schedule this term is $(iJt)^N(1,0)$, with both directions present. Neither amplitude vanishes identically, proving the assertion about isolated zeros.

The state restriction matters. For fixed scalar transport every terminal singlet test succeeds, so $D_{\rm end}$ alone would give the negative sign even for three colours. The two-schedule $T$ instead vanishes on scalar transport and retains the energy guarantee of section 3.

## 5. Rigorous examples at moderate hopping strength, including a wrong sign

Keep the constant initial field but now let $`V=\eta(1-\mathrm{Re}\,a)`$ act throughout. For the full groups a central element acts by $-I$ on $A$. Translate one link by it. This changes the sign of $`\mathrm{Re}\,a`$ and of the two hopping edges using that link. Rephasing orbital $j$ by $(-1)$ to the number of prior crossings of that link restores the hopping. The field Laplacian, input and readout effects are unchanged. Dropping the constant $\eta I$, the mean of every schedule is therefore even in $\eta$. The same argument works for simple $SU(2)$. It would require modification for simple $SU(3)$.

For any score of range $b_0$, subtract its midpoint so its operator norm is at most $b_0/2$. The bounded perturbation $`-\mathrm{Re}\,a`$ has norm at most one. Differentiating the unitary in the coupling by Duhamel gives first and second derivative norm bounds $t$ and $t^2$, respectively, by integrating one insertion or twice the ordered two-insertion integral. These bounds also follow by the strong Dyson expansion on each input vector. The product rule bounds the second derivative of the expectation by $2b_0 t^2$. The first derivative at zero vanishes by evenness. Hence

$$
|T_{\rm obs}(\eta)-T_{\rm obs}(0)|\le12(\eta t)^2,\qquad
|D_{\rm end}(\eta)-D_{\rm end}(0)|\le3(\eta t)^2 .
$$

These bounds cover magnetic leakage **out of** the reduced electric space. We never truncate the magnetic evolution to two modes.

For $L=4,\alpha=1,\gamma=1/12$ the following values use the full candidate groups. The electric means are rounded. The implications for the magnetic means use rational bounds rounded outward.

| $n$ | $J$ | $t$ | $\eta$ | Electric $T$ | Electric $D_{\rm end}$ | Guaranteed with magnetism |
|---:|---:|---:|---:|---:|---:|---|
| 2 | 10 | $4/25$ | 1 | −0.64207 | −0.49536 | $T<-0.334$, $D_{\rm end}<-0.418$ |
| 3 | 10 | $4/25$ | 1 | +0.61607 | +0.30175 | $T>0.308$, $D_{\rm end}>0.224$ |
| 2 | $3/4$ | $16/3$ | $3/100$ | +0.47598 | −0.72776 | **$T>0.168$ wrong**, $D_{\rm end}<-0.650$ |

The one-schedule score in the first two rows takes values in $[-2,1]$. For independent fresh launches with the specified preparations the one-sided Hoeffding error is at most $`\exp(-2m\,0.22^2/9)`$ after $m$ launches. **279 launches** suffice for an error bound below 5%. A persistent unknown bias in source preparation is not included. The late-readout example demonstrates why controlling the interaction time or changing the statistic matters.

**Arithmetic certificate.** The function `electric` in [dynamic.py](../../collection/Inside-Matter/dynamic.py) divides each orbital amplitude by $\sqrt{\binom Nj}$. This replaces square-root hoppings into $j$ by $-Jj$ from the left and $-J(N-j)$ from the right. Endpoint amplitudes are unchanged. Every resulting matrix entry is rational. On this finite invariant electric sector, in the original physical norm, with $\alpha=1$,

```math
\|tH(0)\|\le X=t\{NJ+L\max(C,n,n-2/n+4\gamma q^2+1)\}.
```

The bound follows from the per-link spectra above and the hopping norm. Evaluate the degree-$`m`$ Taylor polynomial on the input by exact integer Horner recursion with a common denominator. The state remainder is bounded by $\epsilon=X^{m+1}/(m+1)!$ using unitarity in the integral remainder. The unnormalized approximant changes the combined score by at most $8\epsilon(2+\epsilon)$ from the two observable norms 3 and 5. The same bound suffices for $D_{\rm end}$. The code checks $\epsilon<10^{-18}$ and the strict sign margins with rational inequalities. No eigenvalue rounding enters those checks.

## 6. Independent simulation with all electric and magnetic terms

A second calculation in [dynamic.py](../../collection/Inside-Matter/dynamic.py) retains a growing angular basis for simple $SU(2)$, $\alpha=1$, with no central term. For background on angular formulations see [Bauer et al.](https://arxiv.org/abs/2307.11829). The following basis and cutoff check specify the calculation here.

In both laps use the transported frame $S_k F(g)$, where $k$ counts steps in the current lap and resets to zero on closure. In this frame only the closing hop of each lap multiplies by $G:F\mapsto gF$. For one-link Casimir $\mathcal C$ the electric block is $(L-k)\mathcal C+kG^\dagger\mathcal C G$ by the same prefix and suffix argument as in section 4. Write $g=x_0I+i\mathbf v\cdot\boldsymbol\sigma$ with $x_0=\cos\theta$ and $|\mathbf v|=\sin\theta$. Covariant pair functions have the form $`f(x_0)I+i\mathbf v\cdot\boldsymbol\sigma\,h(x_0)`$. Multiplication by $G$ sends $(f,h)$ to $(x_0 f-(1-x_0^2)h,f+x_0 h)$. The potential is $\eta(1-x_0)$.

Haar radial density is $2\sin^2\theta/\pi$ from the unit three-sphere. The triplet norm includes a further $\sin^2\theta$. Use scalar basis $U_\ell=\sin((\ell+1)\theta)/\sin\theta$ and triplet basis $`U'_\ell(x_0)/\sqrt{\ell(\ell+2)}`$ for $\ell\ge1$. Since the generators are half Pauli matrices, $\mathcal C=-\Delta_{S^3}/4$. The equation $`(1-x_0^2)U''_\ell-3x_0U'_\ell+\ell(\ell+2)U_\ell=0`$ and its derivative give common eigenvalue $\ell(\ell+2)/4$. Integration by parts gives the triplet normalization. Weighted sine quadrature integrates the matrix elements exactly in real arithmetic by discrete sine orthogonality.

$G$ and $x_0$ shift $\ell$ by at most one. Indeed multiplication by a coordinate on the sphere maps a degree-$`\ell`$ harmonic to degrees $\ell\pm1$, as is seen by taking the flat Laplacian of a coordinate times a homogeneous harmonic polynomial. $G^\dagger\mathcal C G$ preserves $\ell$ because the product rule adds only the single-carrier Casimir and a constant matrix linear combination of invariant derivatives to $\mathcal C$ when differentiating $g$ by right multiplication. These derivatives commute with $\mathcal C$. Use one extra shell when forming this block.

Cut off at $\ell=B$. In the interaction picture of the electric term and scalar shift, the remaining generator has norm at most $NJ+\eta$ and shifts angular degree by at most one per insertion. Starting at $\ell=0$, full and compressed Dyson series agree through order $B$. For $`y=(NJ+\eta)t<B+2`$ the state norm difference is therefore at most

$$
\frac{2 y^{B+1}}{(B+1)!}\frac1{1-y/(B+2)} .
$$

For $L=4,\eta=1,t=\pi/(2J)$ and $B=60$, the largest such bound in the [reported run](../../collection/Inside-Matter/dynamic.txt) is below $1.7\times10^{-8}$. At $J=1$ the computed terminal probabilities are about 0.3942 plain and 0.6638 interrupted, with combined $T\approx-1.07387$. At $J=5000$ the score is about $-0.62500007$, approaching the Haar limit $-5/8$. The angular calculation also reproduces the independently reduced pure electric calculation at $J=2,t=4/5$. The cutoff bound controls the analytical truncation. Floating-point errors of the sparse evolution have not been enclosed by intervals.

## Scope and reproduction

From this folder run `python -B dynamic.py` with NumPy and SciPy. Compare with [dynamic.txt](../../collection/Inside-Matter/dynamic.txt). Sections 2–5 are mathematical arguments with exact code checks for the examples. The infinite-dimensional estimates here have not been formalized in Lean.

No embedding distance enters the graph calculation. Physical inputs include compact links with a chosen electric metric, a magnetic coefficient, identifiable charged modes, a neutral source, coherent transport through distinct orbitals, readable local singlet gates and a supply of fresh preparations. The worst-case high-speed guarantee costs hopping bandwidth of order $JN$ and a timing window of order $1/J$. It gives no continuum speed limit. A microscopic derivation of these capabilities and a comparison to laboratory records remain open.
