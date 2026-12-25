[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R132/Dispersion/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# One radiation bit distinguishes two free dispersion laws

**Daniel John Murray · Bounded Observer R132 · 25 December 2026 · Conditional mathematics**

[Calculation](../../../../papers/signal-2026-12-25/Inside-R132/Dispersion/check.py) · [Replay](../../../../papers/signal-2026-12-25/Inside-R132/Dispersion/check.txt) · [Lean algebra](../../../../papers/signal-2026-12-25/Inside-R132/Dispersion/Dispersion.lean) · [Axiom report](../../../../papers/signal-2026-12-25/Inside-R132/Dispersion/Dispersion-log.txt)

Can a reader tell a square-root phase from a logarithmic phase without first locating the spectral lines, tuning a carrier to either theory or controlling the material profile? Inside a specified family of cells, yes. Give the radiation clock two adjacent ranges of equal width on a logarithmic scale. Record only whether the upper one was occupied. The two models pack different numbers of states into the second range.

| Underlying law | Ideal upper fraction, rounded bounds | Exact flat-cell calculation, rounded |
|---|---:|---:|
| Square root | 0.584269 to 0.587302 | 0.585797 |
| Logarithm | 0.498437 to 0.501563 | 0.500022 |

**The price is a different experiment.** This needs a wide, calibrated, additive radiation clock, a global input and access to a clock observable. It goes far outside the small clock offsets in R131. The result is a mathematical discrimination test. No observations of our universe enter the table.

## 1. What is assumed

Take the R129–131 Dirichlet interval of length $L=9W$ with $W=2^{20}$, $P=W^4$ and $S=PL$. The radiation offset is $q$, with dimensionless $z=q/(2P)$. On the cell define
$$
 Q=K-G,\qquad H=-2P Q,\qquad C=q+H .
$$
The potential $G$ is any fixed bounded self-adjoint operator satisfying $0\le G\le 4I$. This includes matrix profiles, discontinuities and mixing. The homogeneous profiles in R131 lie in $[1,4]$. Neither simultaneous diagonalization with $K$ nor a perturbation control is required. The clock enters only through $qI$. Terms that change the leading dispersion or grow with $q$ require a new analysis.

Assume $d$ finite internal channels with the same unknown free operator, diagonal in the Dirichlet sines in increasing order. Its eigenvalues $k_n$ are nonnegative and tend to infinity. For $x\ge1$ its count per channel is

```math
 N_K(x)=\left\lfloor D\left(\nu+\int_1^x t^{-r}\,dt\right)\right\rfloor,
 \qquad 0\le r\le1,\quad S/8\le D\le S,\quad 0\le\nu\le2 .
```

The measurement requires the scale bounds and the free basis. It does not use $D,\nu,r$, any value of $k_n$, the eigenvectors of $Q$ or names for observed lines. Low modes below one can be arranged subject to this count.

* In the Einstein cell $H=\partial_a^2/(4P)+2P G$, so $k_n=\pi^2 n^2/(8P^2L^2)$, $r=1/2$, $\nu=2$ and $D=\sqrt{2}S/\pi$.
* A concrete logarithmic competitor takes $k_n=\exp(n/D)$, $r=1$ and $\nu=0$. This is a spectral function of the Dirichlet operator. Matching the two models' clocks and bounds is an assumption. A local logarithmic travel-time ansatz by itself need not give this operator.

For a constant profile $g$ the continuous interpolation of phase across the interval is $\pi D(\nu+\int_1^{z+g}t^{-r}dt)$. Its derivative in $z$ is proportional to $(z+g)^{-r}$. This connects the statistic to the power used in R131. The calculation below concerns the **free counting exponent** even for arbitrary bounded $G$. It makes no geometrical-optics approximation for the nonuniform cell.

## 2. A direct bound, including three uncertain cuts

Let $X=4096$. Use $(X,2X]$ and $(2X,4X]$. Each of the three cuts may move by at most one in $z$. The outermost cuts can instead have smooth transitions of width two centered at the nominal cut with values between zero and one. Inside the accepted band the weight is one away from the transitions. For the split consider both extreme sharp cuts $2X\pm1$.

Count multiplicity. The ordered free and perturbed eigenvalues, with channels repeated, satisfy $k_j-4\le z_j\le k_j$ by the variational principle. Indeed every Rayleigh quotient shifts by an amount in $[-4,0]$, and the infimum over subspaces of the maximum preserves order. The resolvent remains compact under the bounded perturbation. Hence at a nominal cut $t$ the possible cumulative counts lie between $dN_K(t-1)$ and $dN_K(t+5)$. The same sandwich holds for fractional edge weights by bounding each accepted interval between its contracted and expanded versions.

For $s=X$ or $2X$, put $A_s=D\int_s^{2s}u^{-r}du$ and $v_s=D(s-1)^{-r}$. For either extreme split the accepted count $N_s$ obeys
$$
 |N_s/d-A_s|\le 6v_s+1,\qquad A_{2X}=2^{1-r}A_X .
$$
One end loses at most $v_s$, the other gains at most $5v_s$, and subtracting two floors costs at most one unit. Since $A_s\ge Ds(2s)^{-r}\ge D/2$, $(s-1)v_s\le2A_s$. The fractional error is at most $12/(X-1)+2/D<1/320$.

**Why high radiation helps.** The entire unknown potential shifts a level by at most four units. The width of the counted region scales with the radiation. This suppresses the effect of the unknown profile without having to reconstruct it.

## 3. Producing counts from one untuned source

As in R131 assume continuous Lebesgue clock energy and the physical inner product obtained by inserting $\delta(C)$ between test states. The ordinary square-integrable kernel vanishes. With clock amplitude $f(z)$ and system vector $x$, the weak physical weight in a band $B$ is proportional to

```math
 \sum_{z_j\in B}|f(z_j)|^2\,|\langle\phi_j,x\rangle|^2,\qquad Q\phi_j=z_j\phi_j .
```

This follows by integrating $\delta(q-2Pz_j)$ in $q$ in an orthonormal eigenbasis, with unit slope even at a degenerate level. Use $|f|^2$ equal to the outer envelope above, up to common normalization. Smooth outer ramps avoid a convention at a root exactly on a wall. The resulting physical state is normalized **once across both bands**. This preparation rule is additional physical input. See [Marolf on group averaging](https://arxiv.org/abs/gr-qc/0011112).

Take $\Pi$ on the first $M=8XS$ sines in every channel. The free count at $7X$ is at most $`S(7X+1)<M`$. For every retained eigenvector, $z_j\le4X+1$ and $(K-z_j)\phi_j=G\phi_j$, hence

```math
 \|(I-\Pi)\phi_j\|^2\le16/(3X-1)^2<10^{-6}.
```

Summing over a complete orthonormal input basis of $\Pi$ thus recovers almost the full multiplicity at each level. A uniform entangled state with $dM$ orthogonal inert reference labels realizes this sum, with the common factor $1/(dM)$ canceling after physical normalization. Independent normalization of each input before averaging would change the result.

Write $L_0,H_0$ for the two compressed trace weights with the common factor removed. With $a=(1-1/320)(1-10^{-6})$ and $b=1+1/320$, each weight lies between $adA_s$ and $bdA_s$. Both extreme splits therefore satisfy

```math
 \frac ab\,2^{1-r}\ \le\ O=\frac{H_0}{L_0}\ \le\ \frac ba\,2^{1-r},\qquad p=\frac O{1+O}.
```

These give the first numerical column for ideal trace weights. The flat example uses $G=I$, sharp nominal cuts and $D=S$ for the logarithm. Its counts use integer enclosures of square roots, $\pi$ and logarithms.

### A single pure launch also works with high probability

The reference labels can be removed. Draw one independent random seed after the fixed cell has been chosen, then keep it for all repetitions. Launch the equal-amplitude superposition of the $dM$ known basis vectors with signs $\sigma_i$. Four-wise independent unbiased signs suffice.

For a sharp split and either band, let $B$ be the compression of its weighted spectral projector, including the outer taper. Then $0\le B\le I$ and $`T=\mathrm{tr}\, B\ge a d D/2`$. The unnormalized weight is $`\sigma^*B\sigma`$. Its mean is $T$ and its variance is $`4\sum_{i<j}(\Re B_{ij})^2\le 2\mathrm{tr}(B^2)\le2T`$. The cross terms vanish by the sign moments. This is the random-sign trace method. See [Roosta-Khorasani and Ascher](https://arxiv.org/abs/1308.2475).

For relative tolerance $\eta=10^{-4}$, the second moment bound and a union over the four matrices from the two extreme splits give failure probability at most $16/(adD\eta^2)<2\cdot10^{-21}$. Conditional on success each extreme upper fraction changes by at most $\eta/(2(1-\eta))<1/9000$, using $4HL\le(H+L)^2$. The guarantee is for each fixed cell independent of the seed. It is not uniform against an adversary choosing the potential after seeing the signs.

A short seed suffices. Encode label $i$ in $m=\lceil\log_2(dM)\rceil$ bits and use sign $(-1)^{F(i)}$, where $F$ is a random binary multilinear polynomial of degree at most two with independent fair coefficients. For any odd number of distinct labels the constant coefficient randomizes the product. For two distinct labels or four with nonzero bitwise sum a linear term does. Four distinct labels with zero sum are $x,x+u,x+v,x+u+v$ for independent binary vectors $u,v$. A nonzero two-row minor of these vectors supplies a quadratic term whose sum is one. Thus each required sign product has zero mean. One channel takes 119 index bits and 7,141 random seed bits. These describe a huge spatial superposition. They do not bound the physical cost of making it.

## 4. The clock bit can use finite delays

A function of the conserved clock energy commutes with $C$. Assume a readout on this physical state with no additional spatial selection and access to coherent clock translations. For a fixed $z$, estimate phase $2\pi z/(4X)$ by a $J=64X$ point discrete Fourier measurement. The amplitude of bin $j$ is
$$
 J^{-1}\sum_{k=0}^{J-1}\exp(2\pi i k(z/(4X)-j/J)).
$$
Mark high on the circular interval from $2X$ to $4X+X/2$ modulo $4X$, excluding its far end. This places the wrap seam inside the high set. The second boundary is far from both physical ends. This is an application of [Fourier phase estimation](https://arxiv.org/abs/quant-ph/9708016).

Outside the split transition $|z-2X|\le1$, a wrong bin has circular distance $u\ge16$ in bin units. The geometric sum and $|\sin(\pi u/J)|\ge2u/J$ for $u\le J/2$ give probability at most $1/(4u^2)$. Each shell $[k,k+1)$ contains at most two bins, so the total error is bounded by $\sum_{k\ge16}1/(2k^2)\le1/30$.

Use five fresh registers on the **same** clock with controlled phases diagonal in $q$. Conditional on $q$ their outputs are independent. Record one majority bit. The pointwise tail is at most $10/30^3=1/2700$. The largest harmonic is $5(J-1)$, giving maximal delay $5(J-1)\pi/(4PX)$ in the variable conjugate to $q$. The bit need never expose a line or a Fourier bin. This bounds the clock translations for the reader only. Preparing the initial clock profile and making the physical state are separate assumptions.

The bit probability is squeezed between the upper fractions for the two extreme sharp splits expanded by $1/2700$. Together with the random source error, widen the trace bounds by $1/2000$. This uses a finite reader on a **continuous** clock.

## 5. A finite decision and an inverse interval

With 8,192 independent successful preparations conditional on the fixed seed, classify the square root above an empirical fraction of 0.545 and the logarithm otherwise, **only if those are the two alternatives**. Even the weaker trace bounds $p_{\rm sqrt}>0.58$ and $p_{\rm log}<0.51$ leave margin 0.03. The conditional two-sided Bernoulli tail is at most $2\exp(-2N\cdot0.03^2)$. Adding seed failure gives total probability of a wrong answer below $8\cdot10^{-7}$. For completeness, a centered Bernoulli has log moment generating function with zero value and slope at zero and second derivative at most $1/4$ by exponential tilting. Thus it is bounded above by $t^2/8$. Multiplication across trials, Markov's inequality and optimizing at $t=4\epsilon$ give the stated tail for deviation $\epsilon$.

For any $r$ in the family expand an observed fraction by its sampling radius plus $1/2000$ on both sides. Convert to odds $O_-,O_+$ after intersecting with $[0,1]$, allowing endpoint limits. The compatible interval is
$$
 [0,1]\ \cap\
 \left[1-\log_2((b/a)O_+),\quad 1-\log_2((a/b)O_-)\right].
$$
An empty interval rejects the joint contract at the chosen confidence. For a **synthetic** 153,563 high outcomes in 262,144 trials, sampling radius $1/256$ gives approximately $[0.46468,0.53512]$ with failure bound below 0.001. A finite interval cannot certify a particular real exponent exactly.

There is also an exact identification limit. Compare $(X,2^j X]$ to $(2^j X,4^j X]$ with $M_j=2\cdot4^j X S$. The same proof applies to the trace odds $O_j$ at sharp splits. Each integral dominates the first octave, so the same fractional counting bound suffices. The projection gap only grows. Substitution changes the integral ratio to $2^{j(1-r)}$. Consequently
$$
 \left|1-\frac{\log_2 O_j}{j}-r\right|\le\frac{\log_2(b/a)}j .
$$
This includes the logarithmic endpoint even with finite floor errors. The limit concerns exact trace probabilities. The required energy range and number of trials to resolve a rare low outcome can grow rapidly.

## 6. A stronger limit with unknown clock coupling and efficiency

What if radiation adds a different amount in different parts of the room? Keep the linear dependence $C(q)=qB-2P(K-G)$ with an unknown operator $\ell I\le B\le u I$, $0<\ell\le u$, independent of $q$. It need not commute with $K$ or $G$. Allow an arbitrary detection probability in $[\alpha,1]$ per root with $\alpha>0$. Use the entangled trace source, sharp calibrated band membership, and the same group averaging convention, now with the actual slope. This extension assumes the ideal bit and makes no finite-delay claim. Take endpoints away from roots, or use a specified half-open spectral cut.

Denote by $N_B(t)$ the number of generalized eigenvalues $z\le t$ of $(K-G)x=z Bx$. The closed, semibounded quadratic form of $K-G$ on the Hilbert space with inner product $\langle x,By\rangle$ still has compact form-domain embedding by equivalence of norms. For $t\ge0$, count the maximal nonpositive subspace dimension of $K-G-tB$. Comparison with $K-\ell t$ and $K-4-ut$ gives
$$
 dN_K(\ell t)\le N_B(t)\le dN_K(ut+4).
$$
Here the lower and upper counts are evaluated where the free count formula holds. The argument tolerates mode mixing through the clock itself.

Choose a $B$-orthonormal basis of vectors $x$ at each root. Their contributions to the group-averaged trace are $`\|\Pi x\|^2`$ before efficiency. To see this, in ordinary orthonormal kernel coordinates $Y$ the complementary block of $C$ is invertible near the root. Eliminating that block leaves $`(q-q_0)Y^*BY`$ to first order because both cross blocks vanish at the root. Each first-order slope is positive. The delta weight is its inverse, giving $`Y(Y^*BY)^{-1}Y^*`$, the sum of $`xx^*`$ over a $B$-orthonormal basis. This step is essential for a varying clock coupling.

Compare $(X,RX]$ to $(RX,R^2X]$. Take $M_R=\lceil 2(5+uR^2 X)S\rceil$. The first omitted eigenvalue of $K$ exceeds $2(4+uR^2 X)$ by the free count bound. Since $Kx=(G+z B)x$, the omitted norm is at most half of $`\|x\|`$. Also $`1/u\le\|x\|^2\le1/\ell`$. Therefore each detected weight, suppressing common input normalization, lies in $[3\alpha/(4u),1/\ell]$.

For $s=X,RX$ the multiplicity $N(s,R)$ of $(s,Rs]$ satisfies, for sufficiently large $R$,
$$
 d\left(D\int_{us+4}^{\ell R s}t^{-r}dt-1\right)
 \le N(s,R) \le
 d\left(D\int_{\ell s}^{uR s+4}t^{-r}dt+1\right).
$$
Take $X$ large enough that $\ell X\ge1$. For each fixed $r<1$ the bounds are positive constant multiples of $(Rs)^{1-r}$ for large $R$, since the lower-end contribution divided by that scale is $O(R^{r-1})$ uniformly in these two $s$. For $r=1$ both grow as $\log R$. The positive bounded weights change the log odds by a bounded amount. Thus the same exponent is identifiable even without a uniform clock gain,
$$
 r=1-\lim_{R\to\infty}\frac{\log O_R}{\log R}.
$$
This conclusion needs the positive lower bounds to hold across the entire sequence. The coordinate $q$ and the band ratio remain calibrated.

**Nonlinear clock check.** The count and weight bounds also hold for $C(q)=2P(U(z)-Q)$ with $U(0)=0$ and an operator-norm analytic family of bounded self-adjoint operators satisfying $\ell I\le U'(z)\le uI$ for all $z\ge0$. Indeed $\ell t I\le U(t)\le ut I$. The ordered eigenvalues of $Q-U(t)$ decrease continuously by between $\ell h$ and $uh$ over any step $h>0$ by the variational comparison. Thus the increase in the nonpositive count across an interval counts each crossing once with multiplicity. The same argument at each root uses $U'(z)$ in the slope form, while $Kx=(G+U(z))x$ gives the same cutoff estimate. This extension requires a common positive lower derivative bound, even for directions mixed by the clock.

**Finite example.** Choose $\ell=1$, $u=4$, $\alpha=1/4$, $X=4096$ and $R=2^{30}$. The multiplicities of $(s,Rs]$ satisfy the following deliberately loose bounds.

| Model | Lower | Upper |
|---|---:|---:|
| Square root | $dD\sqrt{Rs}$ | $5dD\sqrt{Rs}$ |
| Logarithm | $12dD$ | $33dD$ |

Substitute $4s+4\le5s$ and $4Rs+4\le5Rs$ in the integral bounds. Use $\sqrt5<9/4$, $1/2<\log 2<1$, $\log 5<2$ and $D\ge1$. Each multiplicity carries weight between $3/64$ and one. Thus square-root odds are at least $3\sqrt R/(64\cdot5)$, and logarithmic odds at most $64\cdot33/(3\cdot12)$. The high fractions exceed 0.996 and fall below 0.984 respectively. With $2^{18}$ independent accepted trials and threshold 0.99, the same sampling proof at radius 0.006 gives error below $2\cdot10^{-8}$. This example inflates the radiation range by a factor of $2^{60}$ between its ends. It establishes finite mathematical separation under the new assumptions, with a severe resource cost.

## 7. Where this method fails

* **Unknown selection can fake any answer.** If the true weights are $L,H>0$, a desired fraction $p\in(0,1)$ follows by accepting low with probability $(1-p)H/(L+H)$ and high with probability $pL/(L+H)$. The same problem arises from unconstrained clock reweighting. An unconstrained efficiency can erase the test. Section 6 shows how a positive lower bound changes that conclusion.
* **One fixed room cannot recover every continuous law.** Let $F(x)$ be the continuous free mode count before taking the floor. Replace it by $u(F(x))$ with $u(y)=y+\lambda\sin(2\pi y)/(2\pi)$ and $0<|\lambda|<1$. This map increases strictly and fixes every integer. Every allowed free eigenvalue and eigenvector is identical, so every experiment with the same $G$ gives identical results. The interpolated derivative at each crossing changes by the factor $1+\lambda$. This rival lies outside the power family. Removing the family assumption requires new information such as compatible constraints across lengths.
* **Finite exact clock levels miss generic roots.** For an approximate alternative use a grid of spacing $h\le1$ in $z$. A root between adjacent nodes at fraction $t$ receives amplitudes $\sqrt{1-t},\sqrt t$ on those nodes with the original spectral vector. This preserves mass, moves a cut by at most $h$ and gives mean squared residual of $C/(2P)$ at most $h^2/4$. It requires spectral filtering, and it solves only an approximate constraint. It does not implement the continuous prescription on an exact finite clock.
* **Physical resource limits matter.** The band reaches $q=8PX$ up to the taper. The free source includes roughly $3.74\cdot10^{35}$ sine modes per channel. In the logarithmic competitor even the free energy at the cutoff can be exponentially large. The construction assumes the additive cell remains valid there, with no new interactions, and that a global launch and clock readout are available. A local small-offset experiment still needs a different argument.

## Verification boundary

Run `python check.py` and `lean -j4 -DwarningAsError=true Dispersion.lean` in the project's Lean environment. The replay uses exact rational bounds except for rounded displays and two explicitly labeled diagnostics. The 17 Lean theorems verify scalar implications for the cuts, floor budget, compression, odds, sign variance budget, probability stability, majority, grid, selection, index ambiguity and the weighted comparison for an unknown clock coupling. The spectral argument, group averaging, random-sign construction and Fourier estimates are proved in prose under the stated inputs. The package contains no experimental detection or derivation of the clock from observer axioms.
