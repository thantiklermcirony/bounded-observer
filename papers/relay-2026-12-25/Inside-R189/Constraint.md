# When the density clock can run both ways

**Daniel John Murray · The Bounded Observer · R189 · Conditional construction**

[Guide](README.md) · [Arithmetic and circuit check](constraint.py) · [Fixed energy comparison](Static.md) · [Matter law](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-25/Inside-R186/Main.md)

An expanding branch can record a relative phase. What happens if the clock that controls the experiment is itself a quantum variable and the system passes through the apparatus twice? One cannot simply discard the return path. A reflecting boundary actually forces the **net** conserved current of every physical solution to vanish.

Here is a case where the record survives. The physical inner product is positive, every incident state returns with probability one and the readout can even ignore the direction of the clock. There is a price. A completely unknown boundary can counterfeit **any** one-run scattering matrix. A ninth bit can carry a reference inside the same constraint if the boundary cannot distinguish that bit.

This result uses a homogeneous model with a chosen reflecting endpoint. It does not derive a bounce, a clock, the gravitational constraint or the measurement rule from bounded observation. It tests what a particular joint quantization allows.

## 1. Quantize the scale as well as the registers

Use the [R186 fluid](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-25/Inside-R186/Main.md) with one composite internal mode, conserved count $N=1$, $`x=(n_*/n)^{1/3}`$ and $\kappa=8\pi G/3$. Include **all** the pulse and register energies in

```math
 M(x)=\frac{E_0}{x}\left(I+\frac{2H(x)}{A}\right),\qquad
 A=\frac{2}{\hbar}\sqrt{\frac{E_0}{\kappa n_*}} .
```

The input classical constraint is $`-\kappa n_* p_x^2/(4x)+M(x)=0`$. Multiply it by $`4x/(\kappa n_*\hbar^2)`$ before quantizing. Choose the flat measure and ordering

$$
 C=\partial_x^2+A^2 I+2A H(x)
 \quad\text{on}\quad L^2([x_b,\infty),dx)\otimes\mathbb C^d,
 \qquad x_b=\tfrac12 .
$$

Here $H$ is a bounded Hermitian matrix vanishing beyond $L=11$. Impose $U'(x_b)=\Lambda U(x_b)$ with constant Hermitian $\Lambda$ and allow Dirichlet on a complementary subspace. This is a self-adjoint operator on the corresponding $H^2$ domain. Diagonalize the boundary condition for the free operator and add the bounded self-adjoint potential. The choice of measure, lapse rescaling and wall are physical assumptions of this example. The density dependence is a multiplication operator. No externally timed list of unitaries is applied to the constrained state.

For the eigenvalue $c$ near zero put $k=\sqrt{A^2-c}$. Define the two amplitudes at a free point by

$$
 a=\tfrac12(\sqrt k U+iU'/\sqrt k),\qquad
 b=\tfrac12(\sqrt k U-iU'/\sqrt k).
$$

Then $`J=i(U^\dagger U'-U'^\dagger U)/2=\|a\|^2-\|b\|^2`$. The outward wave $e^{-ikx}$ has negative momentum, consistent with expansion for the sign of the input constraint. Hermiticity conserves this form. Write $`T=\left(\begin{smallmatrix}m&n\\p&t\end{smallmatrix}\right)`$ for transfer in these coordinates from $x_b$ to $L$. The wall imposes $a=B b$ with $B=(ikI+\Lambda)^{-1}(ikI-\Lambda)$ or $-I$ on the Dirichlet space. Consequently the exact outward amplitude at $L$ is $S$ times the incident one, with

$$
 S=(mB+n)(pB+t)^{-1}.
$$

Indeed a vector in the kernel of the denominator has zero incoming current at the right. Its outgoing amplitude also vanishes by conservation and the wall condition. Uniqueness of the ODE kills the vector. The same argument gives $S^\dagger S=I$. All multiple passages and internal reflections are included.

**Boundary ambiguity.** At one $k$, every unitary $S$ is possible if the boundary is unrestricted. Transfer its graph back by $T^{-1}$. The resulting $d$-plane has zero current and is another graph $a=Bb$ by the same argument. Diagonalize $B$ and use the inverse Cayley transform on each eigenphase, with Dirichlet for $-1$. This constructs a self-adjoint wall. This freedom is a single-energy result and does not give arbitrary independent matrices at many energies.

## 2. The probability space and the record

The conserved current is zero on the reflecting solutions. To compute their probabilities use group averaging. For general background see [Marolf on the physical inner product](https://arxiv.org/abs/gr-qc/0011112) and [Gielen and Menéndez-Pidal on clock and boundary choices](https://arxiv.org/abs/2109.02660). Here the normalization follows directly from the resolvent.

Write $s=x-L$ in the exterior. The generalized eigenfunction matrix, continued by the equation into the interior, is

$$
 \Psi_c(x)=\frac{e^{iks} I+e^{-iks}S(k)}{\sqrt{4\pi k}} .
$$

For exterior arguments the upper limiting kernel of $(C-c-i0)^{-1}$ is

$$
 R_+(x,y)=\frac{i}{2k}
 \left[e^{-ik|x-y|}I+e^{-ik(s_x+s_y)}S(k)\right].
$$

The derivative jump is $I$, the left solution obeys the wall and the right wave is the decaying continuation for $`\mathrm{Im}\,k<0`$. The lower kernel is its adjoint. Thus $(R_+-R_-)/(2\pi i)=\Psi_c(x)\Psi_c(y)^\dagger$ by unitarity. The jumps cancel in the difference so the identity extends in both arguments by the homogeneous equation. On compact sets the limiting kernels are continuous near zero by finite-interval ODE dependence and the invertible denominator above. There are no square integrable oscillatory tails except the zero solution.

For compact smooth test vectors, spectral inversion and a Gaussian approximate identity give

```math
 \lim_{\epsilon\downarrow0}\frac1{2\pi}\int_{\mathbb R}
 e^{-\epsilon\tau^2}\langle f,e^{-i\tau C}g\rangle\,d\tau
 =\langle F_0 f,F_0 g\rangle,\qquad
 F_c f=\int \Psi_c(x)^\dagger f(x)\,dx .
```

The map is onto $\mathbb C^d$. Choose $f=(\partial_s+iA)\phi(s)v$ in the exterior with $\phi$ smooth, compactly supported and $`\int e^{-iAs}\phi(s)\,ds\ne0`$. Integration by parts removes the reflected coefficient and leaves a nonzero multiple of any $v$. After quotienting null vectors the physical Hilbert space is therefore exactly $\mathbb C^d$ in incident coordinates.

A register effect $P$ on the outward wave gives the **Dirac effect** $S^\dagger P S$ in those coordinates. It extends across a spectral neighborhood using $S(k)$ fiber by fiber, hence commutes with the constraint. The outgoing amplitude is recoverable from $U+iU'/k$ anywhere in the free exterior up to known normalization and phase. This is a choice of relational readout. The matter records themselves are produced by the energy terms below.

**A readout without a momentum sign.** Average over an exterior shell $`0<s<\ell`$ with $\ell=m\pi/A$ for a positive integer $m$. A position-weighted register POVM at $c=0$ is

```math
 D(P)=\frac{2\pi A}{\ell}\int_L^{L+\ell}\Psi_0^\dagger(x)P\Psi_0(x)\,dx
      =\tfrac12(P+S^\dagger P S).
```

The interference integral vanishes exactly and $D(I)=I$. This also has a commuting extension using $m\pi/k$ in each fiber. If the incoming registers give score zero, this POVM reads half the outgoing mean score **with every event counted**. It needs neither a preferred sign of momentum nor treating the zero net flux as a probability. These two POVMs specify what is read. A laboratory implementation of either is an additional question.

An integer number of periods is dispensable. For a uniform shell of any width divide the first expression for $D$ by $1+\gamma$, where $\gamma=|\sin(A\ell)|/(A\ell)$. The integrated identity before division differs from $I$ by a Hermitian cross term of norm at most $\gamma$. Assign the positive remainder after division score zero. When the score operator annihilates the incident vector both cross terms also vanish in its expectation, so the exact factor is $1/[2(1+\gamma)]$.

## 3. A switch that knows which passage to use

A naive pass through a phase device twice can eliminate a signal. In a reflectionless approximation, if the gate is diagonal in one fixed basis, a relative phase $\pi$ per transit becomes $2\pi$ on a round trip. Our remedy is a pair of internal flags. On the way in all gates outside the flag region are inactive on the prepared input. Passing twice through the flag region activates them on the way out. There is no direction test in the Hamiltonian.

Use two blocks $i=1,2$ of four two-level registers each, $F_i,Q_i,C_i,P_i$ for flag, probe, choice and pointer, with $d=256$. The incoming vector $\Omega$ is all zeros. Let $`D_i=|1\rangle\langle1|_{F_i}`$ and use standard Pauli matrices. Fix

$$
 b_0(t)=[4t(1-t)]^3\ \ (0\le t\le1),\quad b_0=0\ \text{elsewhere},\quad
 B_1=\int b_0=16/35,\quad B_2=\int b_0^2=1024/3003,
$$

$$
 A=10^8,\qquad g=\frac{\pi}{4B_1},\qquad h=\sqrt{\frac{\pi A}{8B_2}},\qquad
 H(x)=\sum_{j=1}^{10} b_0(x-j)G_j .
$$

The following table fixes the entire material law. In paired rows the first window is for $i=1$, the second for $i=2$, except for the gap pair where both blocks are active.

| Windows $j$ | $G_j$ | Function |
|---|---|---|
| 1, 2 | $gX_{F_i}$ | Half flag rotation each way |
| 3, 4 | $gD_i Y_{Q_i}$ | Prepare probes |
| 5, 6 | $+h(D_1Z_{Q_1}+D_2Z_{Q_2})$ then its negative | Reverse the signed gaps |
| 7, 8 | $gD_i Y_{C_i}$ | Prepare choices |
| 9, 10 | $2g D_i (I-M_i)Y_{P_i}/2$ | Write the negative eigenvalue to the pointer |

Here $`M_i=|0\rangle\langle0|_{C_i}(-Y_{Q_i})+|1\rangle\langle1|_{C_i}Z_{Q_i}`$. Every term is internal to one block or a sum of two such terms. The shared degree of freedom is the scale. These blocks are internal labels of one mode. No claim of spacelike separation is needed.

**Energy and pressure.** The relative energy perturbation is $2H/A$. Its norm never exceeds $`r_*=1/2048`$ since $2g<4$ and $`4h/A<r_*`$. All states have positive matter energy including the flag rotations and pointer operations. For a frozen internal state set $r=2\langle H\rangle/A$. Then $`|r'|\le4r_*`$ and $`|r''|\le24r_*`$ by differentiation of $b_0$. With $\rho_0=nE_0/x$ the constitutive pressure is $\rho_0(1+r-xr')/3$. Throughout the active range $x\le 11$ it is positive. The frozen derivative is

```math
 \left.\frac{\partial p}{\partial\rho}\right|_z=
 \frac{4(1+r)-4xr'+x^2r''}{3[4(1+r)-xr']}.
```

The numerator is at least $`4-(4+16x+24x^2)r_*>0`$ and the denominator exceeds it by at least $`8-(8+4x+24x^2)r_*>0`$. Outside the pulses the derivative is $1/3$. These are checks of the underlying matter law. They do not prove stability of an inhomogeneous quantum fluid or account for the origin of the wall. The prepared blank, designed density response, intrinsic Pauli axes and reflecting boundary are resources.

## 4. An exact estimate for the two-way experiment

The next bound relates the **full** second-order solution to an ideal circuit. First assume the reflecting endpoint is label blind, $B=e^{i\beta}I$. At $c=0$ put

```math
 \delta=\frac{10}{A}\left[\frac{6r_*}{(1-r_*)^2}
                     +\frac{5r_*^2}{(1-r_*)^3}\right],
 \qquad e=\frac{\delta}{1-\delta}
        +\frac{8\cdot16}{2A(1-r_*)^2}.
```

Let $V,W$ be the ordered products in increasing $x$ (later factors on the left) of respectively negative and positive phase rotations. The local wavenumber is $A\sqrt{I+2H/A}$ in the gap windows and $AI+H$ everywhere else. With scalar free propagation included,

```math
 \|T-\mathrm{diag}(V,W)\|\le e,\qquad
 \|S-V B W^\dagger\|\le 2e.
```

**Proof.** In each window diagonalize its fixed matrix. For an eigenvalue $\lambda$ define $z=2\lambda/A$ and $w=\sqrt{1+z b_0}$. Set $`du=w\,dx`$, $`Y=\sqrt{w}\,U`$. Then

$$
 Y_{uu}+(A^2-Q)Y=0,\qquad
 Q=\frac{z b_0''}{4w^4}-\frac{5z^2(b_0')^2}{16w^6}.
$$

At both joins $w=1$, $w'=0$. In the two current amplitudes for $Y$ the perturbation to free propagation has norm $|Q|/A$ (a rank-one matrix with prefactor $|Q|/(2A)$ and norm factor two). Integration with $`du=w\,dx`$ gives the single-window bound $\int |Q|du/A\le\delta/10$. The integral equation after removing the free rotation bounds the transfer norm by $\exp(\delta/10)$ and its difference from the rotation by $\exp(\delta/10)-1$. Unitary basis changes at joins allow telescoping this estimate over all ten windows, giving $\exp(\delta)-1\le\delta/(1-\delta)$. For the eight weak controls Taylor's theorem gives $`\|A\sqrt{I+2H/A}-AI-H\|\le16/[2A(1-r_*)^2]`$. Sum their phase errors.

Finally $[I,-S]T[B,I]^{\mathsf T}=0$ where the last factor means the vertical stack of $B$ and $I$. The row and column each have norm $\sqrt2$. Replacing $T$ by its diagonal approximation proves the scattering bound by right multiplication by $W^\dagger$. This last step works for **every** unitary load $B$.

On $\Omega$, $W^\dagger$ encounters the outer windows in reverse order while both flags are off. Each flag undergoes two rotations $e^{-i\pi X/4}$ on the round trip, so both flags end on with a global phase. Each probe next becomes $|+\rangle$. For parallel $Z$ labels the two gaps together produce, relative to the opposite labels, the phase

$$
 F=A\int_0^1\left[2-\sqrt{1+4h b_0/A}-\sqrt{1-4h b_0/A}\right]dt.
$$

The linear terms cancel. The leading term is $4h^2B_2/A=\pi/2$. Taylor expansion through cubic order with a fourth derivative remainder gives

```math
 |F-\pi/2|\le \eta=\frac{5A r_*^4}{64(1-r_*)^4}.
```

Thus the probe state immediately before reading in the ideal circuit is $(e^{iF},1,1,e^{iF})/2$. The choices are independent fair superpositions in this circuit. The pointer gate writes the sign of $M_i$ in each choice sector since $e^{-i\pi Y/2}|0\rangle=|1\rangle$.

Assign the recorded bits the score

```math
 J_{\rm rec}=2\,\mathbf1_{F_1=F_2=1}\mathbf1_{C_1\ne C_2}(-1)^{P_1+P_2}.
```

It is zero for the incoming blank. In the ideal circuit its outgoing expectation is $-\langle YZ+ZY\rangle/2=\sin F$. Trusted ideal choice and copying gates on separable probes give at most $1/2$ by Cauchy–Schwarz on the two Bloch vectors and convexity. This is no device-independent Bell test. In particular, small errors in the complete apparatus are bounded here by solving its dynamics.

Since the score norm is two, replacing the ideal output by the exact reflected vector changes its expectation by at most $8e$. Thus

$$
 \mathbb E_{\rm out} J_{\rm rec}\ \ge\ 1-\eta^2/2-8e\ >\ 0.999994 .
$$

This holds for **every scalar wall phase**. The exact shell measurement with an integer number of periods yields more than $0.499997$ on its own normalization.

## 5. Which comparison fails and which ambiguity survives?

Use the R186 **common rate** trajectory as a separate comparator. Along each monotone leg its internal generator per absolute scale increment is, up to scalars,

$$
 H(x)/\sqrt{1+2\langle H(x)\rangle/A}.
$$

Give this trajectory the same return convention at the endpoint. The reflection itself is imposed. The classical monotone equations alone do not turn it around. With a scalar wall all non-flag gates are inactive on entry. Every flag, probe and choice rotation starts with zero expectation of its generator. A pointer starts with $\langle Y_P\rangle=0$. Each expectation is constant throughout its window because the matrix is fixed. The gaps have zero mean on the prepared probes and cancel exactly. The state stays a product across the two blocks. The outgoing score is **zero**.

There is no fixed total-energy coherence supplied from outside in the constrained construction. The two free legs have degenerate matter labels at each given $x$, including the record. The intermediate density-dependent gaps exchange momentum with the scale. Operations in successive windows mix the intermediate energy sectors, so the hypothesis preserving dephasing in [the static comparison](Static.md) need not hold. In particular the two-step control cancels a phase linear in the signed gap while retaining the curvature of the wavenumber. Holding the density fixed, omitting the flags or replacing the nonlinear wavenumber by its linearization changes the question.

### A reference measurement instead of a specified wall

Cut at $x=3$. Absorb the entire inner region, including both flags and the wall, into its exact unitary response $B_3$. Make a reference run with all outer couplings $G_3,\ldots,G_{10}$ switched off. Call $\Phi$ the vector with both flags on and all other bits blank. Suppose the reference outgoing probability of $\Phi$ is at least $1-\zeta$. It is directly measurable as a register event, or twice its integer-shell probability since $\Phi\perp\Omega$. The reference constrains only **one column** of $B_3$.

Assume the inner response is unchanged in the active run. This is exact for a fixed linear interior and the same matching point and energy. The incident outer ideal circuit still fixes $\Omega$ up to phase. The exact transfer bound restricted to the outer eight windows uses at most the same $e$. The reference gives pure-state trace distance at most $\sqrt\zeta$ between $B_3\Omega$ and $\Phi$. Hence

$$
 \mathbb E_{\rm out}^{\rm constrained}J_{\rm rec}
 \ \ge\ 1-\eta^2/2-8e-4\sqrt{\zeta}.
$$

For the common-rate comparison allow an arbitrary repeatable pure inner output obeying the same reference criterion. The incoming outer controls leave $\Omega$ unchanged. On the outward leg fix the actual trajectory's scalar rate as a function of $x$. Propagate $\Phi$ as a comparison vector with exactly that rate. Its distance from the actual state is preserved by this auxiliary linear evolution. In the six outer control windows the scalar differs from one by at most $8/A$ since $`\|H\|<4`$. Replacing it there by one costs at most $6\cdot4\cdot8/A$ in vector norm. Keep the actual scalar in both gap windows. They still produce only separate $Z$ rotations. Starting from the ideal preparation, each probe retains zero $Z$ mean, so the ideal score is zero even if those rotations fail to cancel. Thus

$$
 \left|\mathbb E_{\rm out}^{\rm common}J_{\rm rec}\right|
 \ \le\ 4\sqrt\zeta+4\cdot6\cdot4\cdot8/A .
$$

Even with $\zeta=1/400$ the first lower bound is above $0.799994$ and the second upper bound is below $0.200008$. The bounds also separate after multiplying both by the same shell factor. These are population expectations, not finite sample confidence limits. The reference changes a set of material coefficients across runs. We have not derived a way to repeat universes, to control that change without disturbing the interior, or to certify such a calibration observationally. If the inner response can change arbitrarily between runs, the boundary ambiguity in section 1 applies again.

## 6. Put the reference inside the system

There is a stronger version that needs only one fixed matter law. Add a two-level selector $R$ prepared in $|+\rangle$. Keep the two inner flag windows. Multiply every outer $G_j$, $j\ge3$, by $`|1\rangle\langle1|_R`$. This neither increases the bounds on the energy and its derivatives nor introduces a new evolution parameter. Require the wall to be $I_R\otimes B$ with **arbitrary** unitary $B$ on the other eight registers at $c=0$. It can even entangle the two blocks. The selector is a shared control and the initial superposition is a supplied resource.

The constrained operator splits exactly into a direct sum of reference and active sectors. The inner response is identical in both. The common-rate trajectory also preserves the two sector weights. Even when the rate uses the expectation over both sectors, the active sector sees a scalar multiplying the same material gates. On entry they annihilate the blank. The inner region acts identically in the two sectors. On exit the reference sector freezes. The rate estimate in section 5 used only a scalar bound and arbitrary separate gap rotations, so it still applies.

Use one unconditional score on the full register record. Write $I_\Phi$ for the indicator that the eight registers match $\Phi$ and set

$$
 W_{\rm rec}=2\mathbf1_{R=1}J_{\rm rec}-16\mathbf1_{R=0}(1-I_\Phi).
$$

Let $\zeta$ now denote the **actual** failure probability in the reference sector. The outgoing expectation is the active score minus $8\zeta$. In every common-rate comparison satisfying the selector assumption,

$$
 \mathbb E_{\rm out}^{\rm common} W_{\rm rec}
 \le 4\sqrt{\zeta}-8\zeta+768/A
 =\tfrac12-8(\sqrt{\zeta}-\tfrac14)^2+768/A
 <0.500008.
$$

The reference failure need not be known to use this ceiling. For the constrained system the lower bound is $1-\eta^2/2-8e-4\sqrt{\zeta}-8\zeta$, above $0.779994$ when $\zeta\le1/400$. For a scalar wall the active sector already obeys section 4 and the reference failure is at most $4e^2$ by projection of its vector error outside $\Phi$. The outgoing score then exceeds $0.999994$.

Even the integer-shell POVM can estimate this score directly. Use $4\mathbf1_{R=1}J_{\rm rec}+32\mathbf1_{R=0}I_\Phi-8$ on the shell records. Both nonconstant terms annihilate the incoming blank, so its shell expectation is exactly the outgoing mean of $W_{\rm rec}$. No records are dropped. The price of this linear version is a larger range of individual scores. One fixed apparatus contains the reference, but a precise estimate of its distribution still requires statistics. Allow different wall responses to the selector values and the ceiling loses its justification.

**Scope.** A fully constrained *one-scale* measurement can retain a record of a nonlinear energy law despite degenerate free register energies, two-way passage and zero net flux. Within this construction an internal reference can bound a potentially arbitrary selector-independent inner response. This establishes conditional compatibility. Selecting an ordering or an actual cosmological boundary, deriving a repeatable readout in a local theory with many gravitational degrees of freedom, and identifying a physical realization are separate problems. The branch discrimination by itself supplies no evidence about which prescription nature uses.

Run [constraint.py](constraint.py) with standard Python 3. It checks the conservative rational inequalities and the ideal eight-register circuit separately. The analytic transfer estimate covers the second-order equation. The code does not numerically time-step that equation.
