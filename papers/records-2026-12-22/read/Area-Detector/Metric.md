[All studies](../../ORDER.md) · [Original source](../../collection/Area-Detector/Metric.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much of the metric can the quantum fields determine?

[Chapter guide](README.md) · [Calculations](../../collection/Area-Detector/metric.py) · [Recorded results](../../collection/Area-Detector/metric.txt) · [Earlier constraint reduction](../Local-Clock/Geometry.md)

**Result in the reduced model.** A detector of finite width admits a quantum observable for the change in the logarithm of the lapse. Both signs of the message give exactly the same distribution for this geometric reading. In the specified experiment the root mean square of the change due to matter is below 0.00196 throughout the run, after spatial averaging. The noise of an increasingly short measurement of the rate grows without bound. There is an additional restriction on *any* pair of distinct quantum field states. If they are exactly indistinguishable by every local field measurement on even one open spatial interval, they cannot both have a finite positive exponential moment of the same spatially averaged log change.

The last conclusion is about a precise spectral observable. Section 7 shows just how sensitive it is. Changing the preparation by less than $1.4\cdot10^{-7}$ in trace distance and choosing a weighted rate instead gives a finite exponential expectation below 1.001. It does **not** say a clock takes infinite proper time. It limits what can be inferred about ordinary multiplicative scale factors from an apparently well-controlled additive measure of geometry.

## 1. Reduction and ordering

Use the marked base interval $0\le x\le L=\pi$, area time $1\le t\le5$ and base line element $e^{2\sigma}(-dt^2+dx^2)$. The symmetry ansatz sets the transverse polarization to zero before quantization. The free glide identification reflects $x$ and shifts one orbit angle by $\pi$. Smooth orbit-independent scalars thus extend evenly at each endpoint. The origin is marked. A rigid continuous translation is no longer a residual symmetry of this interval, and there is no independent boundary flux. In the doubled geometry the momentum density is odd. $K>0$ multiplies the gravitational action in the convention of [the previous reduction](../Local-Clock/Geometry.md). The two base scalar kinetic weights are 1 and $W^2$ with
$$
 W(t)=1+t/6,\qquad Z=WF,\qquad h=W'/W=1/(6+t).
$$
The canonical fields $Y,Z$ obey the massless equation in these coordinates after the time boundary term is removed. The momentum entering the original $F$ stress uses $W F_t=Z_t-h Z$. The conformal factor satisfies
$$
 \sigma_t=E/(2K)-1/(4t),\qquad \sigma_x=J/(2K).
$$
This uses the base trace equation and the gravitational area kinetic term. The apparatus stress is part of the source. No additional quantum degrees of freedom representing the absolute conformal normalization and the fixed coordinate period are introduced. Only differences and derivatives will be used.

Quantize both fields with the orthonormal basis $u_0=1/\sqrt L$, $u_n=\sqrt{2/L}\cos(nx)$ for $n\ge1$. At $t=1$ take independent ground-state oscillators of frequency $\omega_n=\max(1,n)$ with coordinate variance $\hbar/(2\omega_n)$ and momentum variance $\hbar\omega_n/2$. The actual zero-mode evolution is free particle evolution $q_0+(t-1)p_0$. Its unit frequency fixes a Gaussian at launch. Write $:\ :$ for symmetric Wick ordering in this one reference state evolved by the free equations. It includes the zero mode and is never adjusted for the sign or amplitude of a message. In particular this is an assumption on finite subtractions in a **reduced** quantum theory, without a claim of a generally covariant four-dimensional renormalization.

Let $E_0=\sum_{U=Y,Z}:(U_t^2+U_x^2):/2$, $J_0=\sum_{U=Y,Z}:U_t U_x:$, $`H_0=\int E_0\,dx`$, and $S=:Z^2:$. Then
$$
 E=E_0-\tfrac12\partial_t(h S),\qquad
 J=J_0-\tfrac12\partial_x(h S),\qquad
 \partial_t J=\partial_x E .
$$
In fact $h'=-h^2$. The identities follow at each Neumann cutoff by the product rule, the free equations and subtraction of their reference expectations. They pass to distributions as below. The sources for variation of area are also consistent at this level. The energy balance is

```math
 \partial_t E-\partial_x J=-h:\!\big[(Z_t-hZ)^2-Z_x^2\big]\!: ,
```

as follows by differentiating $E$ and $J$. Thus the free generator and the physical stress have different roles. The source on the right accounts for the explicit variation of the weight $W^2$. A finite shift of the subtraction must be included consistently throughout these equations.

For an odd flux $J_0$ let $\mathcal I J_0$ denote its primitive with zero spatial mean. On a test $f$ the pairing is against $`-\int_0^x (f(y)-\bar f)\,dy`$, with $\bar f=L^{-1}\int f$. This test extends oddly across both endpoints when $f$ extends smoothly and evenly. Since $\partial_t J_0=\partial_x E_0$ and $\int E_0=H_0$ is constant, a solution is
$$
 \boxed{\sigma(t)=C-\tfrac14\log t
  +\frac{(t-1)H_0}{2KL}
  +\frac{\mathcal I J_0(t)}{2K}-\frac{h(t)S(t)}{4K}.}
$$
A common additive normalization $C$ cancels in a difference with fixed spatial weight. This is a linear reconstruction from quadratic operators. No product of distributions such as the exponential of a point field is used. For related but distinct exact reductions and the importance of metric fluctuations see [Ashtekar and Pierri](https://arxiv.org/abs/gr-qc/9606085) and [Ashtekar](https://arxiv.org/abs/gr-qc/9610008).

## 2. Which expressions are operators?

For a real smooth spatial weight extending evenly to the double, the smeared log expression with fixed real $C$, its two-time difference, the free energy and the smeared square at fixed time are essentially self-adjoint on the finite span of oscillator occupation vectors. Use odd smooth spatial tests for $J_0,J$. For $E$ one can smear also in time with a smooth function of compact support, or integrate over a finite time interval against a fixed smooth spatial weight. A sharp time for $E$ is more delicate.

Here are details of the operator claim. Let $a_n$ denote a launch annihilator, with field label suppressed. On a finite cutoff every expression is a constant plus a number-preserving quadratic with Hermitian one-particle matrix $A$, and a creation pair with symmetric coefficients $B$ together with its adjoint. For every integer $j$ there is a constant $C_j$ such that
$$
 |A_{nm}|\le C_j\sqrt{\omega_n\omega_m}(1+|n-m|)^{-j},
 \qquad \sum_{n,m}|B_{nm}|^2<\infty .
$$
Indeed products of cosines and sines have frequencies $n+m$ and $n-m$. For two positive indices the pair part of $E_0$ has the combination $-\cos(nx)\cos(mx)+\sin(nx)\sin(mx)$ and that of $J_0$ is proportional to $\sin((n+m)x)$ after symmetrization. Only the sum remains. Smooth parity-matched tests give rapid decay, also when one index is zero. For $S$, the additional difference term is bounded by a constant times $(1+|n-m|)^{-j}/\sqrt{\omega_n\omega_m}$. Its squared sum converges by Cauchy–Schwarz on each diagonal. Spatial derivatives are transferred to the weights. The time derivative in $E$ can be transferred to a time weight or integrated as endpoints. The same estimates give convergence in norm on each finite oscillator vector. This proves the operator identities as smeared identities on a common core, including the differential identities tested in spacetime.

For completeness, on a fixed particle sector the diagonal block changes one index at a time. Cut off smoothly at total frequency $R$ using $\chi(\sum\omega_n/R)$ with $\chi=1$ near zero. Its commutator with this block is uniformly bounded at fixed particle number. Each difference of cutoffs costs at most $C|n-m|/R$, and when it is nonzero at least one of the two total frequencies is at most a constant times $R$. Thus $\sqrt{\omega_n\omega_m}/R\le C'(1+|n-m|)$ for $R\ge1$. Row and column sums are bounded by the rapid decay. The commutators tend strongly to zero, first on finite vectors and then by uniform boundedness. Applying the cutoff to a vector in the adjoint domain therefore approximates it in graph norm. This proves essential self-adjointness of each diagonal block.

The norm of the pair block from particle number $m$ to $m+2$ is at most $`\|B\|_2\sqrt{(m+1)(m+2)}`$ by symmetrization. A deficiency vector for the whole operator has each component in the domain of its diagonal block by testing that block alone. Take the imaginary part of the deficiency equation summed up to particle number $M$. Interior terms cancel. The sum of squared component norms through $M$ is bounded by $C(M+2)$ times the sum of squared component norms from $M-1$ through $M+2$. A nonzero vector would require a divergent harmonic sum of squared norms, a contradiction. This proves the claim for the full operator. For broader criteria of this kind see [Falconi](https://arxiv.org/abs/1405.6570). The estimates also cover coherent shifts with sufficient regularity, in particular the launch in §4. Its displaced one-particle vector lies in the domain of multiplication by $\omega_n$, so the additional linear terms have square-summable coefficients.

The cutoff argument preserves the stated **linear differential identities**. It does not show that local energy generators have a commutator without central terms. In one chiral boson oscillator algebra $[\alpha_j,\alpha_k]=j\delta_{j+k,0}$, the two-creation contribution to the squared norm of the stress mode $L_{-m}$ on the oscillator vacuum is $\tfrac12\sum_{j=1}^{m-1}j(m-j)=(m^3-m)/12$. Subtracting the vacuum mean of the stress does not eliminate this effect. Our construction solves for $\sigma$ after reduction. It does not impose a full set of unsolved operator-valued Einstein constraints, establish an anomaly-free unreduced algebra, or remove a possible trace anomaly in a different quantization. On the reflection quotient the interior field algebra has the usual causal propagation with reflected rays. The primitive used to assign a spatial normalization to $\sigma$ is nonlocal. No protocol for instant access to it is presumed.

## 3. An exact resolution law

Put $`1\le a<b\le5`$, $\Delta=b-a$, $\tau_t=t-1$, $h_t=h(t)$, $`Q=\int S\,dx`$ and $r=\Delta\bmod\pi$. With an overbar denoting the spatial mean, define the matter contribution
$$
 D=\bar\sigma(b)-\bar\sigma(a)+\tfrac14\log(b/a)
 =\frac{\Delta H_0}{2KL}+\frac{h_a Q(a)-h_b Q(b)}{4KL}.
$$
This is the spectral observable of an integrated stress. Two successive projective measurements can give a different distribution. The vacuum mean is zero by our ordering. The two zero modes give
$$
 D_0=\frac{\Delta:p_{Y,0}^2:+(h_a-h_b):(7p_{Z,0}-q_{Z,0})^2:}{4KL}
$$
because $p_{Z,0}-h_t(q_{Z,0}+\tau_t p_{Z,0})=h_t(7p_{Z,0}-q_{Z,0})$. Their squared quadratures have variance twice the square of the respective Gaussian variance. Among nonconstant modes only $Z$ creates pairs. For a single $n\ge1$ its creation term is
$$
 B_n(a_n^\dagger)^2,\qquad
 B_n=\frac{\hbar}{8KL n}(h_a e^{2in\tau_a}-h_b e^{2in\tau_b}).
$$
Thus the nonconstant variance is $2\sum |B_n|^2$. Using $\sum_{n\ge1}(1-\cos 2nr)/n^2=r(\pi-r)$, obtained from the cosine series of the quadratic on $[0,\pi]$, gives

```math
 \boxed{
 V_{\rm vac}=\frac{\hbar^2}{32K^2 L^2}
 \left[\Delta^2+(2500+\pi^2/6)(h_a-h_b)^2+2h_a h_b\,r(\pi-r)\right].
 }
```

The last term makes a difference. At small positive $\Delta$,
$$
 V_{\rm vac}=\frac{\hbar^2 h_a^2}{16 K^2\pi}\Delta+O(\Delta^2).
$$
Dividing the observation by the duration sends the variance of the inferred rate to infinity like $1/\Delta$. For the sharper failed alternative differentiate the pair coefficient at $b=a$. Its squared norm contribution is $\hbar^2(4h_a^2+h_a^4/n^2)/(32K^2L^2)$ per positive mode. This shows directly why $\int E(a,x)dx$ at a sharp time has no vector limit on the launch vacuum with this subtraction. Its matrix elements on finite occupation vectors exist. A finite vacuum mean alone would miss this failure.

**The fluctuation is present in a local patch too.** Replace the spatial mean by any smooth real weight $f$ extending evenly, with subtraction of the same deterministic background integrated against $f$. Then the leading variance becomes

```math
 \lim_{\Delta\downarrow0}\frac{\mathrm{Var}\,D[f]}{\Delta}
 =\frac{\hbar^2 h_a^2}{16K^2}\int_0^L f(x)^2dx .
```

In particular a normalized weight confined to length $\ell$ has coefficient at least $\hbar^2 h_a^2/(16K^2\ell)$ by Cauchy–Schwarz. For a derivation put $`f_j=L^{-1}\int f\cos(jx)\,dx`$ for all integers $j$. The nonzero pair part of the square correction has variance
$$
 \frac{\hbar^2}{32K^2}\sum_{n,m\ge1}
 |f_{n-m}+f_{n+m}|^2 \frac{|h_a-h_b e^{i(n+m)\Delta}|^2}{nm}.
$$
Free stress contributions to the increment and terms involving a zero mode have norm $O(\Delta)$ on the vacuum by the rapid spatial decay above. So do the $f_{n+m}$ amplitude and the replacement error from $h_b$ by $h_a$. On each diagonal $k=n-m$ put $j=\min(n,m)$. The sum divided by $\Delta$ of $|1-e^{i(2j+|k|)\Delta}|^2/[j(j+|k|)]$ tends to $`\int_0^\infty |1-e^{2iy}|^2/y^2\,dy=2\pi`$. This follows by Riemann sums with the bounds $|1-e^{ix}|\le\min(2,|x|)$, and the integral also follows from the $k=0$ series. Using $2j+|k|\le(2+|k|)j$ gives a uniform bound $C(2+|k|)$ after summing. Parseval and dominated convergence now give the stated coefficient. The same limit holds after the coherent launch of §4. Its extra centered linear terms have norm $O(\Delta)$ since the classical fields are uniformly in spatial $H^2$ and their time derivatives in $H^1$ over this collar. For example the linear part of the smeared energy pairs first derivatives of the quantum field with $H^1$ coefficients, which is square integrable on the reference state. This variance result does not assert independent increments or Gaussian metric statistics.

## 4. The same quantum launch that carries the sign

Use [the pulse of Room §3](Room.md) and [the joint launch state](Records.md). Let $g_n=\int g u_n$, $a=1$, $b=1+\Delta$. Define $s_n=\sin(n\Delta)/n$, $c_n=\cos(n\Delta)$, with $s_0=\Delta$, $c_0=1$. In both fields the initial momentum mean is $\pm g_n/\sqrt2$. The entire spectral law of $D$, and every statistic built from the reconstructed metric alone, is identical for opposite launches. Simultaneous field parity maps the two states into each other and leaves all the quadratic operators invariant. Their self-adjoint closures inherit this property. This does not erase the odd material signal.

Displacing $D$ by the launch Weyl operator adds a constant and a centered linear term. The latter and the vacuum pair term create orthogonal vectors, so their variances add. Direct substitution gives

```math
 \begin{aligned}
 \langle D\rangle&=\frac{1}{4KL}\sum_{n\ge0}g_n^2
       \left[\Delta-\frac{h_b}{2}s_n^2\right],\\
 \mathrm{Var}\,D&= V_{\rm vac}+
  \frac{\hbar}{16K^2L^2}\sum_{n\ge0}g_n^2
  \left[\Delta^2\omega_n+\omega_n(\Delta-h_b s_n^2)^2
                     +h_b^2 s_n^2 c_n^2/\omega_n\right].
 \end{aligned}
```

Indeed the extra linear observable has coefficients $g_n/(2\sqrt2 KL)$ multiplying $\Delta p_{Y,n}+(\Delta-h_b s_n^2)p_{Z,n}-h_b s_n c_n q_{Z,n}$. The unshifted variances are those of §1. The mean in this equation coincides with the classical log change from the specified data.

For $G=32$, $\delta=1/4$, one has $\sum g_n^2=6144$, $\sum n^2g_n^2=32768\pi^2$ by integrating $g^2$ and $(g')^2$. Thus $\sum\omega_n g_n^2\le\sqrt{6144(6144+32768\pi^2)}<45000$. Since $h_b\Delta\le4/11$, the bracket in the mean is between $9\Delta/11$ and $\Delta$. The variance bracket is at most $(2+1/49)\omega_n\Delta^2$. At $\hbar=1,K=10^6$, throughout $0\le\Delta\le4$ this proves

```math
 0\le\langle D\rangle<0.001956,\qquad
 \mathrm{sd}\,D<0.000097,\qquad
 \sqrt{\langle D^2\rangle}<0.00196 .
```

At $\Delta=4$ the mean exceeds 0.00160. [The calculation](../../collection/Area-Detector/metric.py) checks the inequalities with rational enclosures and evaluates the series separately. These refer to the **spatial mean of a log change**, with the deterministic area term removed. The bounds apply at each fixed time. No simultaneous probability bound on a history of noncommuting observables follows.

For fixed shape and interval the mean scales as $G^2/K$, the coherent contribution to the standard deviation as $\sqrt{\hbar}|G|/K$ and the vacuum contribution as $\hbar/K$. The equal-time field readout has mean proportional to $G$ and fixed standard deviation at fixed $\hbar$. Hence taking $G$ proportional to $\sqrt K$ at fixed $\hbar$ permits increasing accuracy at fixed mean log effect with decreasing log fluctuations. Taking $G\propto K^\alpha$ for $0<\alpha<1/2$ even drives the mean log effect to zero. This changes the action ratio $K$. It is not a conclusion at fixed gravitational parameters.

## 5. A limit on exponentiating the geometry

There is a sharp distinction between a finite variance of $D$ and an upper tail light enough to average $e^{sD}$ with $s>0$. The latter fails here even in the original launch reference.

In a positive $Z$ mode the contribution to $D$ is
$$
 A_n a_n^\dagger a_n+B_n(a_n^\dagger)^2+\overline{B_n}a_n^2,\qquad
 A_n=\frac{\hbar\Delta n}{2KL}+\frac{\hbar(h_a-h_b)}{4KLn}.
$$
For $Y$ only the first term of $A_n$ is present and there is no pair term. For each fixed $`a<b`$, $A_n>2|B_n|$. The underlying classical form is the time integral of $(Z_{n,t}-hZ_n)^2+n^2Z_n^2$ times a positive constant and is strictly positive on nonzero initial data. Normal ordering changes only the constant. Diagonalize the two quadratures by a phase and squeeze. The result is
$$
 \Omega_n b_n^\dagger b_n+\tfrac12(\Omega_n-A_n),\qquad
 \Omega_n=\sqrt{A_n^2-4|B_n|^2},\qquad
 \lambda_n=\tanh r_n=\frac{2|B_n|}{A_n+\Omega_n},
$$
where $r_n$ is the magnitude of the squeezing parameter. Use $b_n=a_n$ for $Y$. The strict decrease of $h$ bounds $|B_n|$ above and below by positive constants times $1/n$. Consequently $\Omega_n$ is comparable to $n$, $\lambda_n$ to $1/n^2$, and the shifts $A_n-\Omega_n$ are summable. The independent squeezes are jointly implementable. Indeed the overlaps of each transformed vacuum with the original one are $(1-\lambda_n^2)^{1/4}$ with positive phase, so the tails of their products approach one. This proves strong convergence of the products and their adjoints first on finite occupation states. Equivalently the partial sums of the nonnegative diagonalized oscillators define a positive operator by the joint spectral theorem. After the summable shifts, the partial sums converge in norm on the original core by §2. The resulting self-adjoint operator equals $D$ there and hence on its full domain by essential self-adjointness. The zero-mode term $D_0$ is bounded below by the finite Wick subtraction and commutes strongly with all these modes.

In the original vacuum each positive $Z$ mode has the diagonalized number distribution
$$
 \Pr(N_n=2j)=\sqrt{1-\lambda_n^2}\binom{2j}{j}(\lambda_n^2/4)^j,
 \qquad j=0,1,\ldots
$$
from the recurrence annihilating the old vacuum by $a_n$. Different $n$ are independent. Whenever $\lambda_n e^{s\Omega_n}\ge1$ the exponential moment of this one contribution diverges by the binomial series. Every $s>0$ has such modes. The remaining contributions are bounded below in sum. Thus
$$
 \boxed{\langle e^{sD}\rangle_{\rm vac}=\infty\quad\text{for every }s>0.}
$$

In fact the reference probability of $D>R$ is bounded above and below by positive constants times $R^{-3}$ at sufficiently large $R$. To see this, the logarithm of the probability generating function in mode $n$ is $\sum_{j\ge1}\lambda_n^{2j}(z^{2j}-1)/(2j)$. The nonnegative oscillator sum is therefore a sum of independent Poisson counts of jumps $2j\Omega_n$ with rates $\lambda_n^{2j}/(2j)$. Their total rate is finite. The single-jump rate above $R$ is at least a constant times $R^{-3}$ by $j=1$ and the lower bounds. For an upper bound use $`\lambda_*=\sup_n\lambda_n<1`$, $\Omega_n\le C n$ and sum

```math
 \sum_{j\ge1}\frac{\lambda_*^{2j-2}}{2j}
       \sum_{n>R/(2Cj)}\lambda_n^2
 \le \mathrm{const}\cdot R^{-3}\sum_{j\ge1}j^2\lambda_*^{2j-2}.
```

Condition on the Poisson total $m$. A sum exceeding $R$ has some jump larger than $R/m$ so the union bound costs at most a constant times $m^4/R^3$. Poisson fourth moments are finite. The lower bound follows from one large jump. The shifted zero-mode squares have exponentially decreasing upper tails and a common lower bound, so they preserve the estimate. The third moment already fails despite the finite second moment.

The failure for this reference state is specific to the spectrum, the state and the observable. A diagonalized vacuum with the same independent zero-mode Gaussians has a finite positive exponential moment for small enough $s$. Also $e^{-sD}$ is bounded for $s>0$ at any fixed positive interval. At finite $K$ the small RMS estimate in §4 cannot justify a power series prediction of a mean multiplicative change. Exponentiating the spatial mean of a log difference is just one spectral operation. Reconstructing a point metric or carrying out two successive lapse measurements would require further work.

## 6. Exact localization forces a tail even if we choose a different state

**Theorem.** Fix any $`a<b`$ in the collar and the same operator $D$ for both states. Consider normal states of the two canonical fields in this representation, allowing mixed states. Suppose both have a finite positive exponential moment of $D$, with possibly different exponents. If they agree on every equal-time Weyl measurement of the two fields and their momenta supported in one nonempty open interval of the interior at a fixed time, they are the same field state.

The assumption is exact equality on a local algebra. Equality of one binary readout, approximate agreement, equality of means alone or restriction to observables even under field reversal is insufficient. This is an analyticity argument related to the general connection between energy tails and localization, as in [chapter 22](../Clock-Network/Silence.md). For broader background on analytic states and related local algebra results see [Strohmaier and Witten](https://arxiv.org/abs/2302.02709). The argument below uses the diagonalization of this particular gravitational observable.

**Step 1.** Write $\mathcal N=\sum_{n\ge1,\ U=Y,Z} n b_{U,n}^\dagger b_{U,n}$. The diagonalization and the zero-mode lower bound imply $D\ge c\mathcal N-C$ for some $c>0$ and finite $C$. Here the two operators strongly commute, so the bound applies to exponentials by the joint spectrum. For both states choose $\epsilon>0$ small enough that $\langle e^{3\epsilon\mathcal N}\rangle<\infty$. No moment of an unbounded zero-mode coordinate is assumed.

**Step 2.** For a purification $\Psi$, let $i$ stand for a nonzero oscillator including its species and $n_i$ its frequency label. One has

```math
 \sum_{i_1,\ldots,i_m}e^{2\epsilon\sum_j n_{i_j}}
 \|b_{i_m}\cdots b_{i_1}\Psi\|^2
 \le\langle\mathcal N^m e^{2\epsilon\mathcal N}\rangle
 \le m!\,\epsilon^{-m}\langle e^{3\epsilon\mathcal N}\rangle .
```

On each occupation vector the frequency removed cannot exceed its weighted occupation. The sum of falling occupation products is at most the $`m`$th power of the unweighted total and hence at most the weighted one to that power. This proves the first inequality. The second uses the exponential series.

For a real quadruple of smearing functions $f$ the Weyl operator splits into $W_0(\eta)$ on the zero modes and $\exp(b^\dagger(v)-b(v))$ on the others. The vector $\eta$ depends on the four spatial integrals. At fixed time $v_i$ is linear over the reals in the cosine coefficients of $f$ with factors of at most polynomial growth in $n_i$, by free evolution and the bounded squeezing parameters. Divide the Weyl expectation by the **diagonalized nonzero-mode vacuum** factor $`e^{-\|v\|^2/2}`$. The result is
$$
 G_\Psi(\eta,v)=
 \langle e^{b(v)}\Psi,\ W_0(\eta)e^{-b(v)}\Psi\rangle .
$$
This factorization follows by normal ordering for finite vectors and extends by the bound above, or by approximation in the exponentially weighted occupation norm. For fixed $\eta$ both series converge absolutely on every bounded set of the weighted norm $`\|e^{-\epsilon n} v\|_2`$. Cauchy–Schwarz bounds the $`m`$th term of either vector series by
$`\langle e^{3\epsilon\mathcal N}\rangle^{1/2}\|e^{-\epsilon n}v\|_2^m/(\sqrt{m!}\epsilon^{m/2})`$.
The function is entire along real lines after complexifying the real test components, extending the bra coefficients and ket coefficients separately. Using the new vacuum factor is essential. Leaving contractions from the old vacuum in the kernels would not justify analyticity.

**Step 3.** Fix arbitrarily the four integrals, and choose a smooth local quadruple $f_0$ supported in the given interval with those integrals. The two functions $G$ agree there and at all local variations $f_0+\sum s_j\partial_x g_j$ with smooth compactly supported $g_j$ in the interval. At fixed $\eta$ every derivative in such directions has a real analytic kernel in the insertion positions. Indeed a point insertion has coefficients polynomially bounded times $\cos(n x)$, a derivative adds at most one power of $n$, and the weighted norms above converge locally uniformly on $`|\mathrm{Im}\,x|<\epsilon`$. This argument is for the kernels of the divided function. No pointwise Weyl operator is required.

The difference of each derivative kernel vanishes on the product of the open interval with itself as many times as there are insertions, hence everywhere by the analytic identity theorem. The corresponding variations may now be supported throughout the interior. Every smooth compactly supported change of zero integral in each component is the derivative of a compactly supported test there. Entire convergence along these lines gives equality of the two divided functions at all such changes.

For tests extending to the endpoints, the primitives of zero-integral variations still vanish at both ends. One may multiply these primitives by interior cutoffs and take a limit. Their derivatives converge in $L^1$ because the primitives vanish linearly at each end, so the nonzero coefficient changes converge in the exponentially weighted norm. The divided function is continuous in this norm. Reinsert the common vacuum factor at the final smooth tests. This proves equality of all Weyl characteristics, including the zero modes. These characteristics determine normal states, for instance by restriction to each finite collection of canonical modes and then density in the Fock representation. This proves the theorem.

**Consequence for the experiment.** The sign preparations differ by opposite local momentum translations. At launch the two states coincide on every field measurement supported outside the source region. They are distinct states and parity intertwines them while preserving $D$. Therefore **both** have infinite positive exponential moments of $D$ for each positive interval. No change of the shared noise state can give two distinct, perfectly localized alternatives with both positive exponential moments finite. This obstruction is independent of the particular pulse shape. It restricts an inference from additive to multiplicative geometry in this reduction. It does not prevent the high-probability sign readout of [Records](Records.md).

## 7. Can timing and finite precision avoid the obstruction?

**Changing only the time weighting cannot restore exact localization with light tails.** For a nonnegative weight $w$ of bounded variation, supported on the collar and of integral one, define

```math
 D_w=\int w(t)\,[\partial_t\bar\sigma+1/(4t)]\,dt
     =\frac{H_0}{2KL}+\frac{1}{4KL}\int h(t) Q(t)\,dw(t).
```

Use zero extension and include endpoint jumps in $dw$. This is a weighted average rate in area time. The integral is well defined on the occupation core by the uniform bounds of §2. The diagonalization in §5 now uses

```math
 z=\int h\,dw=\int h^2 w\,dt,\quad
 A_n=\frac{\hbar}{2KL}\Big(n+\frac{z}{2n}\Big),\qquad
 B_n=\frac{\hbar}{8KLn}\int h e^{2in(t-1)}\,dw .
```

The strict classical positivity still holds, $|B_n|=O(n^{-1})$ and the zero-mode operator is bounded below. The proof in §6 requires these upper bounds only. Thus the same exact localization theorem applies to $D_w$. A positive exponential moment, however, need no longer diverge in the original vacuum.

**An explicit choice that removes the vacuum pairs.** Put $a=1$, $b=1+\pi$ and

```math
 w(t)=\frac{(t+6)^2+(a+6)(b+6)}{C_w}\,\mathbf 1_{[a,b]}(t)
```

with $C_w$ the normalizing integral. Then

```math
 C_w h\,dw=2\mathbf 1_{(a,b)}dt+(a+b+12)(\delta_a-\delta_b).
```

The Fourier integral in $B_n$ vanishes for every positive integer $n$. One can also mix these weights over a smooth distribution of start times inside $(1,5-\pi)$ to remove the sharp ends. Every nonzero mode is now diagonal in its **original** number operator. This adjustment requires the known discrete spectrum.

**A finite-precision trade.** Keep all vacuum modes. Change only the launch mean by setting $g_n=0$ for $n>N=4096$. This is a coherent state with a tiny tail outside the former source. The trace distance of each sign state from its exactly localized counterpart is

```math
 \sqrt{1-\exp\!\left(-\sum_{n>N} g_n^2/(2\hbar n)\right)}
 \ <\ 1.4\cdot10^{-7}\qquad(\hbar=1).
```

Indeed $`g_n=\sqrt{2/L}\,G\pi^2\sin(n\delta)/[n\delta(\pi^2-n^2\delta^2)]`$ for $n>0$. For $n>N$ the squared distance is at most $2G^2\pi^3/(3\delta^6 N^6)$ by integral comparison. Thus any fixed final decision probability changes by less than $1.4\cdot10^{-7}$. Before arrival the absolute difference between the two sign probabilities for a given receiver event is below $2.8\cdot10^{-7}$ wherever the exactly localized launches gave equal probabilities. The evolution law remains causal. The new launch already differs slightly outside the source.

For these two modified preparations, at $K=10^6$ the adjusted weight gives
$$
 \langle e^{D_w}\rangle<1.001.
$$
To check this, put $A^Y_n=n/(2KL)$ and $A^Z_n=A_n$ as above with $\hbar=1$. The positive modes have independent Poisson occupation means $g_n^2/(4n)$ in each species up to $N$ and vanish beyond. Their contribution to the log moment is bounded by
$$
 \sum_{n=1}^N\frac{g_n^2}{4n}(e^{A^Y_n}+e^{A^Z_n}-2)
 \le \frac{6144(2+1/98)}{8KL(1-0.00066)}
$$
using $z\le1/49$, $A_n<0.00066$ and $e^x-1\le x/(1-x)$ in this range. For the zero modes use $\xi=1/(4KL)$, $m=G/\sqrt{2L}$. Their contribution is that of two independent Wick squares with coefficients $\xi,\xi z$, means of the underlying Gaussians $\pm m,\pm7m$ and variances $1/2,25$. For coefficient $c$, Gaussian mean $\mu$ and variance $v$ the log moment equals $-cv-\log(1-2cv)/2+c\mu^2/(1-2cv)$. Both $2cv<10^{-6}$. The sum is bounded above by $\xi(2m^2+1/2+25/49)/(1-10^{-6})$. The two bounds together give log moment below $0.0006$, sufficient for the stated result.

Thus requiring *exact* localization and asking about arbitrarily large readings makes a real mathematical difference. A finite-precision experiment may be extremely insensitive to that distinction. The model pays for the improved moment by changing both the launch and the time weighting. The global geometric quantity is still a spectral observable, with no assumption that a laboratory can measure it instantaneously.
