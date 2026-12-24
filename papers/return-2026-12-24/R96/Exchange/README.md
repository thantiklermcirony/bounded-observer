# What fixes the exchange price, and who can measure it?

[R96 overview](../README.md) · [R95 Symmetry](../../R95/Symmetry/README.md) · [Inertia](../../R95/Inertia/README.md) · [Probes](../../R95/Probes/README.md) · [Photon readout](../Lines/README.md) · [Code](check.py) · [Replay](results.txt)

**A single swap can set all the relative strengths.** Let either end of a link exchange a register with the same quantum reference. Keep a record of which end acted only if it changed the arrival label. Interference then selects exactly the R95 generators that preserve arrival. Coupling through the difference of the two paths gives the positive exchange sign at low energy.

**An observer can test the ratio without reading a clock.** Prepare one of four states, stop at a random time, and record one bit telling whether the mediator is occupied. A combination of the four click frequencies tends to **9/4 or 81/4**. It cancels the common coupling, detuning, stopping rate and detector gain and offset. The stopping mechanism still has to be stable and memoryless. The proof below also gives a simpler equal-strength test using one extra preparation.

This is a finite Hamiltonian model. It specifies physical choices that suffice, shows how to test them and identifies alternatives. No such microscopic apparatus has been identified in nature.

## 1. Where equal strengths come from

Use two banks with $N=12$ sites each. Couple all $L=N(N-1)=132$ within-bank edges to a common mediator with one allowed excitation. There are no edges between banks. The common excitation restriction will have an observable consequence even for these disconnected banks.

Each site is a $d$-level quantum register. The reference starts in $|\Omega\rangle=d^{-1/2}\sum_j|jj\rangle$. Swap the site with the first reference register. For any matrix $T$, define $|T\rangle=(T\otimes I)|\Omega\rangle$. Directly contracting indices gives

```math
\langle T|_{\rm ref}\,\mathsf S_{\rm site,1}\,|\Omega\rangle_{\rm ref}=T^\dagger/d .
```

Choose an **accepted subspace** of the reference pair. For three modes take the orthogonal complement of the blank. For four modes take the antisymmetric subspace under interchange of the two reference registers. These are respectively the vectorized traceless matrices and the vectorized skew matrices. Each has an orthonormal basis $|T_\alpha\rangle$ made from Hermitian calibration generators with $\mathrm{tr}(T_\alpha T_\beta)/d=\delta_{\alpha\beta}$. Their dimensions are $D=8$ and $D=6$ respectively. In four modes the matrices are imaginary antisymmetric.

Consequently the transition to that whole subspace, absorbing $1/d$ into the common coupling, is $\sum_\alpha |T_\alpha\rangle T_{\alpha,i}$ at site $i$. No generator-specific gain was inserted. In particular the two orientations of real bivectors are treated alike. The subspace choice and unbiased transmission **within** it are assumptions. A physical projector onto allowed reference states is sufficient. This is a transition amplitude in a Hermitian Hamiltonian, without postselection or a transpose operation on an unknown density matrix.

The complete local sum $\sum_\alpha T_\alpha^2=D I$ follows by invariance under the ambient unitary or orthogonal group and taking its trace. Choosing a non-maximally entangled blank or unequal transmission of the modes need not preserve this argument.

## 2. Write only changes of arrival

Use the Hermitian involution $R=F=\mathrm{diag}(-1,-1,1)$ for $d=3$. For $d=4$ use $R=iF$ where $F$ is the realification of $iI_2$. Its sign convention is immaterial. Decompose a site action as

$$
T^\pm=\tfrac12(T\pm RTR).
$$

A controlled bit flip conditioned on the negative eigenspace of $R$, applied before and after the action, sends a fresh bit to the coherent sum $T^+|0\rangle+T^-|1\rangle$ in operator notation. The bit records **change**, leaving both possible initial arrival labels available. No measurement of the initial label is required.

Let $V$ map the empty-mediator space to its excited space. For each edge $`i<j`$ and accepted reference mode $\alpha$ its three orthogonal components are

```math
(T^+_{\alpha,i}-T^+_{\alpha,j}),\quad T^-_{\alpha,i},\quad -T^-_{\alpha,j}.
```

They denote no change, change at $i$, and change at $j$. Different edges and reference modes have orthogonal output labels. The relative minus sign selects the antisymmetric comparison of the two paths. In a two-path device, equal amplitudes cancelling for identical scalar inputs fix that sign. The orientation assigned to an edge can be absorbed into its output phase. Simultaneous permutations of sites and edge labels preserve the interaction.

The self terms in $V^\dagger V$ sum to $2DL I$, since $(T^+)^2+(T^-)^2=(T^2+RT^2R)/2$. Only the no-change amplitudes interfere. Therefore, **exactly**,

```math
V^\dagger V=2DL I-2K,\qquad K=\sum_{i<j,\ \alpha}T^+_{\alpha,i}T^+_{\alpha,j}.
```

Each edge is counted once within its bank. The $+$ map is an orthogonal projection on generator space. In a basis adapted to it, $K$ is exactly the sum of the two dimensionless projected exchanges in R95. This is how one local parity record implements the restriction that simultaneous arrival symmetry could not supply.

**Controls.** If both ends write the same change bit, the odd actions also interfere. The result still commutes with joint arrival, yet the local parity commutator has operator norm 8 or 12 on a single edge for the real or complex case respectively. If the no-change paths also carry distinguishable end labels, all cross terms vanish. Choosing the sum port instead gives $2DL I+2K$ and reverses the low-energy sign. These are different physical couplings.

## 3. Exact spectrum and controlled low-energy limit

Set $c=1$, keep $\hbar$ explicit and take $\Delta,g>0$. The mediator has one empty sector and one excited sector, degenerate in its labels. The Hamiltonian is

```math
H=M_* I+
\begin{pmatrix}0&gV^\dagger\\gV&\Delta I\end{pmatrix}.
```

Here $`M_*`$ is a common bare mass offset. The finite space and its adjoint transition make the dynamics autonomous and unitary. A bank state $s$ with $V^\dagger V$ eigenvalue $\xi_s>0$ couples only to its normalized image $V|s\rangle/\sqrt{\xi_s}$. Extra excited directions orthogonal to the range stay at $`M_*+\Delta`$. Each coupled pair has

```math
\Omega_s=\sqrt{\Delta^2+4g^2\xi_s},\qquad
M_s^\pm=M_*+\tfrac12(\Delta\pm\Omega_s).
```

On the opposite-charge, equal-spin bank preparations of R95, let $(A,B)=(1,1)$ for four real modes or $(2/9,2/3)$ for three complex modes. Here $A,B$ in formulas denote metric coefficients. As state names they denote the two preparations. Write

$$
e_{k,\ell}=k^2/A+\ell(\ell+2)/B,\qquad K_s=e_{k,\ell}-4N,\qquad
\xi_s=2DL+8N-2e_{k,\ell}.
$$

| State | $(k,\ell)$ | Real $e$ | Real $\xi$ | Complex $e$ | Complex $\xi$ |
|---|---|---:|---:|---:|---:|
| $G$ | $(2,0)$ | 4 | 1672 | 18 | 2172 |
| $A$ | $(4,0)$ | 16 | 1648 | 72 | 2064 |
| $B$ | $(2,2)$ | 12 | 1656 | 30 | 2148 |
| $AB$ | $(4,2)$ | 24 | 1632 | 84 | 2040 |

Over all sectors $K\ge-4N$ by the one-bank formula in Inertia. On the complex branch the extra single-bank term combines with the charge square as $9k^2/2-3k\ge0$ for integer $k$. Two neutral singlets attain the bound. Hence $\xi_{\max}=2DL+8N$. A positive entire spectrum is obtained with $`M_*>(\Omega_{\max}-\Delta)/2`$, where $\Omega_{\max}^2=\Delta^2+4g^2\xi_{\max}$. If the additional R93 mass condition $M_G^-\ge(M_A^--M_G^-)/3$ is needed, choose $`M_*\ge(\Omega_G-\Delta)/2+(\Omega_G-\Omega_A)/6`$ too.

**The sign and the error.** The derivative of $M^-$ with respect to $K_s$ is $2g^2/\Omega_s>0$. Every positive gap on the lower branch lies between $\Delta/\Omega_{\max}$ and 1 times its prediction using the linear exchange strength $J=2g^2/\Delta$. The excited-sector probability in a lower eigenstate is bounded by $(1-\Delta/\Omega_{\max})/2$. Starting empty, the probability of transfer at any time is at most $1-\Delta^2/\Omega_{\max}^2$. These inequalities require no truncated perturbation series.

Write $r=(e_A-e_G)/(e_B-e_G)=3B/(2A)$. At finite coupling the ratio of lower gaps is

$$
\frac{M_A^--M_G^-}{M_B^--M_G^-}
=r\frac{\Omega_G+\Omega_B}{\Omega_G+\Omega_A}>r.
$$

For $g/\Delta=0.01$ the values are 1.50072 and 4.52049. The lower gaps also lose exact additivity because the common single excitation makes $M^-$ a strictly convex function of $K_s$. The weak-coupling limit recovers the R95 ratios, with the absolute gaps shrinking at fixed $\Delta$. The invariant at finite coupling is the ratio of **differences of squared splittings** $(\Omega_G^2-\Omega_A^2)/(\Omega_G^2-\Omega_B^2)=r$.

**How to reach both branches.** In the empty and image basis write the lower and upper vectors as $(c_s,-d_s)$ and $(d_s,c_s)$ where $c_s^2=(1+\Delta/\Omega_s)/2$ and $d_s^2=1-c_s^2$. The occupied-sector projector has transition amplitude $-g\sqrt{\xi_s}/\Omega_s$ between them. A probe acting as the R95 switch $X$ or spin comparison $O$ only in the empty sector connects $G^-$ to $s^-$ and $s^+$ for the corresponding $s=A,B$ with amplitudes $c_G c_s$ and $c_G d_s$. This supplies nonzero matrix elements. A preparation procedure, radiative coupling and selection of observed channels are separate choices. [Lines](../Lines/README.md) examines a photon-based readout.

## 4. An internal test with one bit per trial

Prepare a **bare** bank state $s$ with empty mediator. Ask only if the excitation is present at the stopping time. The two-level block gives

$$
p_s(t)=\frac{4g^2\xi_s}{\Omega_s^2}\sin^2\left(\frac{\Omega_s t}{2\hbar}\right).
$$

Use a separate memoryless trigger with common rate $\gamma>0$, independent of the prepared state and the evolution. Stop once, without monitoring the mediator beforehand. Integrating with density $\gamma e^{-\gamma t}$ gives

$$
P_s=\frac{2g^2\xi_s}{D_0+4g^2\xi_s},\qquad D_0=\Delta^2+\hbar^2\gamma^2.
$$

This relation is fractional linear. Allow a common readout $y_s=\alpha+\beta P_s$ with unknown offset and positive gain, giving valid probabilities. A difference $y_i-y_j$ is proportional to $(\xi_i-\xi_j)$ divided by $(D_0+4g^2\xi_i)(D_0+4g^2\xi_j)$. Every denominator therefore cancels in the cross ratio

```math
\boxed{\frac{(y_G-y_A)(y_B-y_{AB})}{(y_G-y_B)(y_A-y_{AB})}
=\left(\frac{e_A-e_G}{e_B-e_G}\right)^2
=\begin{cases}9/4 & d=4,\\81/4 & d=3.\end{cases}}
```

The last equality uses the **bare** rectangle $e_G+e_{AB}=e_A+e_B$. No absolute time reading or spectrometer enters the experiment. The waiting law is additional physics. An exponential trigger is an ideal stochastic resource, separate from the closed finite Hamiltonian above. A preparation-dependent rate can hide all four differences. To force a common $P_s=p$, choose $\hbar^2\gamma_s^2=2g^2\xi_s/p-4g^2\xi_s-\Delta^2$ with sufficiently small $p>0$.

**Fewer preparations for a decision.** Even without $AB$, the population contrast satisfies

```math
r<\frac{y_G-y_A}{y_G-y_B}
=r\frac{D_0+4g^2\xi_B}{D_0+4g^2\xi_A}
<r\,\frac{\xi_B}{\xi_A}.
```

Thus the sign of $C=(y_G-y_A)-3(y_G-y_B)$ separates the two equal-strength cases. Use the difference directly to avoid dividing by a noisy denominator. With $n$ independent Bernoulli trials per preparation, [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830) bounds the wrong-sign probability by $\exp(-2n C^2/14)$, since $(-2)^2+(-1)^2+3^2=14$.

| Example with $g/\Delta=0.02$, $\hbar\gamma/\Delta=1$, $\alpha=0.03$, $\beta=0.9$ | $y_G$ | $y_A$ | $y_B$ | $y_{AB}$ | Sufficient trials per setting for 1% sign error |
|---|---:|---:|---:|---:|---:|
| Real | .287495 | .285901 | .286435 | .284823 | 12,824,160 |
| Complex | .315622 | .310266 | .314461 | .309027 | 9,180,002 |

These are model calculations for a fixed trial count using the three-setting sign test. They illustrate a cost of the restricted readout. Algebraic cancellation does not guarantee a useful contrast. Arbitrarily weak coupling or gain can require arbitrarily many trials. A reproducible bias of at most $\epsilon$ per setting can shift $C$ by up to $6\epsilon$.

### Test equality itself

An observed ratio alone cannot distinguish a change of apparatus from a change of the two strengths. Consider alternatives in which the squared transition amplitudes for the retained central and spin generators acquire factors $\eta_t,\eta_x>0$, with the rejected odd channels unchanged. The neutral pair has

$$
\xi_{k,\ell}=2L(D-4)+2N^2(\eta_t+3\eta_x)
-2\left[\eta_t k^2/A+\eta_x\ell(\ell+2)/B\right].
$$

To see the constant term, the central and three spin self-squares summed across both banks are $2N$ and $6N$. They remain so in the complex implementation because the total number of active sites is fixed at sixteen. Each site participates in $N-1$ edges. The cross terms subtract the collective squares and add back one copy of the retained self-squares. The cross ratio now reads $(r\eta_t/\eta_x)^2$.

Use the following extra equal-spin, opposite-charge preparations. A neutral singlet of **the two banks together** can have nonzero spin in each bank. Allow access outside the exchange-odd harmonic sector for the $k=0$ reference.

| Apparatus | Test $(k,\ell)$ | Reference $(k,\ell)$ | $\xi_{\rm test}-\xi_{\rm ref}$ |
|---|---:|---:|---:|
| Real | $(4,2)$ | $(0,4)$ | $-32(\eta_t-\eta_x)$ |
| Complex | $(4,0)$ | $(0,6)$ | $-144(\eta_t-\eta_x)$ |

For $k=0$ each bank has twelve spin doublets in the real case, eight in the complex case, enough for the displayed spins. Prepare $\ell$ doublets in their symmetric spin representation in each bank, put the remaining doublets into singlet pairs, then couple the two bank spins to zero. This assumes the additional state control.

Because $y_s$ is strictly increasing in $\xi_s$, **equal population click probabilities for this pair are equivalent to equal strengths** within this family. The test needs no knowledge of the common rate, zero, gain, detuning or coupling. Finite observations can bound a discrepancy, never establish exact equality. Other changes of the Hamiltonian or readout need not respect this equivalence.

## 5. Alternative with repeated pulses

A controlled duration can replace the random trigger. Suppose $\Omega_G t/(2\hbar)\le\pi/4$ and $t>0$. At common duration $t$ the derivative of $p(t)$ with respect to $\xi$, divided by $g^2t^2/\hbar^2$, is

```math
(1-v)\mathrm{sinc}^2 x+v\mathrm{sinc}\, x\cos x,\qquad
x=\Omega t/(2\hbar),\quad v=4g^2\xi/\Omega^2,\quad \mathrm{sinc}\,x=\sin(x)/x .
```

This lies between $2/\pi$ and 1. The mean value theorem therefore puts the three-setting click ratio between $2r/\pi$ and $\pi r/2$. These intervals are disjoint. With two durations and a zero-duration baseline, put $q_s(t)=y_s(t)-y_s(0)$. Then

$$
x_s=\arcsin\sqrt{1-\frac{q_s(2t)}{4q_s(t)}},\qquad
r=\frac{x_G^2-x_A^2}{x_G^2-x_B^2}.
$$

This requires a known first fringe and an accurately repeated interval. Without a coarse phase bound there is aliasing. Pulses and random stops have different failure modes.

## 6. Scope and replay

Run `python -B check.py` with Python and NumPy. The [calculation](check.py) constructs the swap, reference selection and coherent parity bits on one edge, checks the coupled eigenvectors, reverses the sign and deliberately erases the end distinction. It sums the two bank self-terms separately using exact fractions, checks 108 exact random-stop identities, integrates the stopping law independently and tests 1,000 fixed-duration settings. The many-site reduction uses the R95 representation calculation. It does not require diagonalizing the full tensor product.

The derivation supplies an explicit way to realize common exchange and to challenge it from within the model. It assumes a common maximally entangled reference, the accepted reference sector, an antisymmetric link comparison, reliable arrival-change records, equal couplings to all edges, and a shared excited sector with uniform detuning. The relevant preparations, repeated readout and trigger are also supplied. None follows solely from being a bounded observer.
