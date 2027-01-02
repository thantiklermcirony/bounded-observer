# What a single classical record can contain

**R567 · Mathematical result for review**  
[Fourth-order law](Carriers.md) · [Matrix inputs](Matrix.md) · [Independent checks](records.py) · [Results](records.txt) · [Some scalar steps](Reader.lean)

A pair of questions can agree on every two-point reading and still resist being recorded together. Here we quantify exactly when this resistance disappears. The result does not assume a light cone, a metric on physical space, a field equation or a Gaussian law for the individual carriers.

## 1. The experiment and theorem

Fix two Hermitian matrices $X,Y$ on a finite-dimensional system in its normalized trace state. On a product of copies set

$$
 A=\sum_j w_j X_j,\quad B=\sum_j w_j Y_j,\qquad
 \sum_j w_j^2=1,\qquad \kappa=\sum_j w_j^4,\qquad h=\kappa^{1/4}.
$$

Subscripts specify tensor slots. All slots see the same matrices. The state is the product trace $\tau$. We ask for one classical outcome giving two real numbers. This is estimation of **the two fluctuations in one input**, in a specified mean-square sense. Repeatedly estimating two known state averages would be trivial.

Use any isometry $V$ from the input to an output space and any two jointly measurable, strongly commuting real pointers $P,Q$ there. Define $E=PV-VA$, $F=QV-VB$, $`\|E\|_2^2=\tau(E^\dagger E)`$ and

```math
 e_*=\inf_{V,P,Q}\max(\|E\|_2,\|F\|_2).
```

This is the tracial version of the noise-operator RMS error. For a finite positive operator valued measure $M_o$ with answers $(a_o,b_o)$ the first squared error equals $\sum_o \tau(M_o(a_o-A)^2)$ by expanding the square. Take $V$ with rows $\sqrt{M_o}$ and the two diagonal output tables to realize it. Conversely the joint spectral measure compressed by $V$ gives this expression, with integrals for continuous outcomes. For finite errors the pointer values have finite second moments in the output state. Clipping and then binning changes both errors arbitrarily little by the triangle inequality, so finite records give the same infimum. The required number of bins can grow. The apparatus can depend on the known operators. No assumption of unbiasedness or any particular implementation appears in the lower bound.

Put $D=i[X,Y]$, $v=\tau D^2$, $`d_X=\|[X,D]\|_2`$, $`d_Y=\|[Y,D]\|_2`$. Assume $v$ stays bounded away from zero, and $\tau D^4,d_X,d_Y$ stay bounded. The one-slot matrices, dimensions and weights may vary.

**Theorem.** Uniformly in all such weights,

```math
 c\,h\le e_*\le (v/4)^{1/4} h
```

for some positive $c$ depending only on these one-slot bounds. Set

$$
 r=\frac{\sqrt{\sum_j w_j^6}}{h^3},\qquad
 T=\frac{i[A,B]}{h^2}=\sum_j \frac{w_j^2}{\sqrt\kappa}D_j.
$$

Then $`0<r\le1`$ and

```math
 \left|(e_*/h)^2-\tfrac12\tau |T|\right|\le C\sqrt r.
```

If the largest $w_j^4/\kappa$ tends to zero and $v\to v_0>0$, this gives the sharp limit

```math
 e_*/h\longrightarrow (v_0/(2\pi))^{1/4}.
```

For the two orthogonal unit tests of [Matrix](Matrix.md), $v\to2$, $\tau D^4\to10$, $d_X^2,d_Y^2\to10$ in probability by word expansion through degree eight. The [word check](records.py) evaluates those sums exactly. Thus with probability tending to one the bounds apply uniformly in the weights. For $n$ equal contributions growing to infinity,

```math
 e_*=(\pi n)^{-1/4}(1+o_{\Pr}(1)).
```

This provides a condition on records that selects the Gaussian end of [the carrier family](Carriers.md). Vanishing error is equivalent to no carrier dominating the variance. The stronger condition for the numerical coefficient concerns dominance of the fourth powers. It is unnecessary for the equivalence. For instance squared weights $n^{-1/3}$ on the first slot and $(1-n^{-1/3})/(n-1)$ elsewhere have vanishing collision yet the first slot supplies asymptotically all of it.

## 2. A witness applicable to every apparatus

Write $C=i[A,B]$. The one-slot commutators have trace zero. The product trace therefore gives, with $M=\max(\tau D^4,3v^2)$,

```math
 \tau T^2=v,\quad \tau T^4=3v^2+(\tau D^4-3v^2)\sum_j w_j^8/\kappa^2\le M,\qquad
 \|[A,C]\|_2=d_X h^3 r .
```

The last formula uses $`[A,C]=\sum_j w_j^3[X,D]_j`$. The same holds for $B$. Also $\sum_j w_j^6\le\kappa^{3/2}$ by bounding each $w_j^2$ by $\sqrt\kappa$.

Put $e=V^\dagger E$ and $f=V^\dagger F$, both self-adjoint. Since the pointers commute,

$$
 0=[A,B]+[e,B]+[A,f]+E^\dagger F-F^\dagger E.
$$

Indeed expand $(PV)^\dagger QV-(QV)^\dagger PV$. The identity holds as a quadratic form for unbounded pointers of finite error. Test against $iH$ for $H=\psi(T)$ with $|\psi|\le1$. Cycle the linear terms under the trace. In an eigenbasis of $T$, taking a scalar Lipschitz function multiplies the commutator entries by divided differences bounded by its Lipschitz constant. Cauchy–Schwarz gives for $`x=\max(\|E\|_2,\|F\|_2)/h`$,

```math
 \tau(HT)\le (d_X+d_Y)\mathrm{Lip}(\psi)\,r x +2x^2 .
```

For $\psi(t)=\mathrm{clip}(t/R,-1,1)$ one has

```math
 R\,t\psi(t)\ge t^2-\frac{4t^4}{27R^2}.
```

This follows by maximizing $(z-1)/z^3$ on $z\ge1$. Choose fixed $R$ large enough so $v-4M/(27R^2)$ is uniformly positive. Thus $x$ is bounded away from zero. For the orthogonal tests, one may take $R=2$, $v\ge1.98$, $M\le13$, $d_X,d_Y\le3.2$ on a high-probability event. Then $x>1/5$. For a sharper asymptotic lower bound choose $R=\delta=\sqrt r$. Now $t\psi(t)\ge|t|-\delta/4$. With the bounded upper estimate below, this gives $`(e_*/h)^2\ge\tau|T|/2-O(\sqrt r)`$.

## 3. An apparatus attaining the rate

Take an auxiliary continuous coordinate $Q_0$ and conjugate momentum $P_0$, with $[Q_0,P_0]=i$. Couple by $U=\exp(-iA P_0)$ and then read $Q_0$ and $B$ sharply. Initially take a centered real Gaussian wavefunction of position variance $\sigma^2$ so the momentum variance is $1/(4\sigma^2)$. The first squared error is $\sigma^2$ by conjugation. For momentum $p$, $`\|e^{ipA}B e^{-ipA}-B\|_2\le |p|\|C\|_2`$ by integration, giving second squared error at most $v h^4/(4\sigma^2)$. Flip a fair classical coin to exchange the order of the two readings, retaining the labels. Each squared error is at most $\sigma^2/2+vh^4/(8\sigma^2)$. With $`\sigma^2=\sqrt v\, h^2/2`$ this gives an upper coefficient $v^{1/4}/\sqrt2$. Exactly one pointer is sharp per branch.

For any fixed list of observables with the same weights and bounded one-slot commutators, apply a separate Gaussian pointer of width $h$ to each successively. Before the $`j`$th pulse, earlier pulses conjugate the $`j`$th observable. Telescoping their conjugations at fixed momenta bounds its added RMS by $`\sum_{k<j}\|[A_k,A_j]\|_2/(2h)=O(h)`$, where the indices here label the list. The fresh pointer itself costs $h$. If any pair meets the nondegeneracy condition, the order is sharp for that list as well.

## 4. Adapting the width gives the sharp coefficient

Use $\delta=\sqrt r$, $s(t)=\max(|t|,\delta)/2$. In momentum coordinates set

$$
 \phi_s(p)=(2s/\pi)^{1/4}e^{-sp^2},\qquad
 (W\xi)(p)=\phi_{s(T)}(p)\xi.
$$

This is an isometry by spectral calculus. There is no preliminary sharp measurement of $T$. The position variance for a scalar width is $s$. The new apparatus is $V=UW$, $U(p)=e^{-ipA/h}$, with final commuting readings $hQ_0$ and $B$. Their leading errors after pulling back $U$ are $hQ_0 W$ and $(p/h) C W$ respectively.

To check the remainders, $U^\dagger hQ_0 U=hQ_0+A$. Thus the additional first error is $AW-WA$. The map $t\mapsto\phi_{s(t)}$ has Lipschitz constant at most $1/(\sqrt8\delta)$ into $L^2(dp)$ since $`\|\partial_s\phi_s\|=1/(\sqrt8 s)`$. Entrywise comparison as in §2 shows that the extra error has norm at most $d_X h r/(\sqrt8\delta)$. The term $BW-WB$ in the second error satisfies the corresponding bound.

The integrated second derivative of $U^\dagger B U$ gives the remaining term $R(p) W(p)$ with $`\|R(p)\|_2\le p^2\|[A,C]\|_2/(2h^2)`$. Further,

```math
 \int p^4\sup_{s\ge\delta/2}|\phi_s(p)|^2\,dp\le C_0/\delta^2.
```

Indeed $\sqrt s e^{-sp^2}\le c/|p|$ and the other exponential is bounded by $e^{-\delta p^2/2}$. Hence the remaining RMS costs at most a constant times $d_X h r/\delta$. The two leading errors divided by $h$ have squared norms

$$
 \tau s(T),\qquad \tau\frac{T^2}{4s(T)} .
$$

Both are at most $\tau|T|/2+\delta/2$. Combining with §2 proves the asserted comparison with $O(\sqrt r)$ accuracy, uniformly with the stated bounds.

The terms $D_j$ on different slots commute and are independent in the product trace. Their normalized coefficients $p_j=w_j^2/\sqrt\kappa$ satisfy $\sum_j p_j^2=1$, $r^2=\sum_j p_j^3$. Hence $r\to0$ exactly when $\max_j p_j\to0$. The sum of the fourth absolute moments of $p_j D_j$ tends to zero in that case. Equivalently, multiplying the scalar characteristic functions, the quadratic term gives $-v u^2/2$ in the logarithm and the total cubic remainder is $O_u(\sum p_j^3)$ by the uniform fourth bound. Thus $T$ tends in law to a centered normal variable of variance $v_0$. Bounded second moments give convergence of absolute first moments to $\sqrt{2v_0/\pi}$. This proves the coefficient and applies conditionally to any sequence of one-slot inputs meeting the bounds. Convergence in probability in Matrix suffices by taking almost surely convergent further subsequences.

## 5. Independent check with spins

Take $X=\sigma_x,Y=\sigma_y$ and $n$ equal weights. Now $D=-2\sigma_z$, so $v=4$ and the predicted coefficient is $(2/\pi)^{1/4}$. This is a different model and a useful check that the coefficient is sensitive to its input.

**Exact small cases.** Refining the output effects to rank one can only improve the optimum since the old answer remains possible. Write these effects as $d p_l|\xi_l\rangle\langle\xi_l|$ in dimension $d$, with $\sum p_l|\xi_l\rangle\langle\xi_l|=I/d$. The best answers are the two vector expectations. The sum of squared errors is $2-\sum_l p_l(\langle A\rangle_l^2+\langle B\rangle_l^2)$. For one spin a unit Bloch vector bounds the subtracted term by one. Four equally spaced equatorial vectors attain one with balanced errors. Thus $`e_*=1/\sqrt2`$.

For two spins, split each effect between singlet and triplet. The targets are block diagonal, so this can preserve both errors before optimizing each answer. On the singlet both vanish. On the triplet $A=\sqrt2 J_x,B=\sqrt2 J_y$. For populations $u,v',w$ in the $J_z$ basis,

$$
 |\langle J_+\rangle|^2\le2v'(\sqrt u+\sqrt w)^2\le4v'(1-v').
$$

The conditional mean of $v'$ is $1/3$. By concavity the subtracted term is at most $(3/4)\cdot2\cdot8/9=4/3$. Four equal conditional weights on $(e^{-i\phi},1,e^{i\phi})/\sqrt3$ with $\phi$ running through the quarter turns attain the bound and balance the errors. Thus $`e_*=1/\sqrt3`$. Extrapolating $1/\sqrt{n+1}$ from these two points would get the exponent wrong.

**Independent finite calculation.** For a uniformly random sign list $z$ let $t=-2\sum z_j/\sqrt n$ and $u$ the value after flipping the first sign. Put $s=s(t)$, $a=s(u)$ and $\rho=\sqrt{2\sqrt{sa}/(s+a)}$. The explicit apparatus of §4 gives

```math
 \begin{aligned}
 e_A^2&=n^{-1/2}\mathbb E s +2\mathbb E(1-\rho),\\
 e_B^2&=2\mathbb E[1-\rho e^{-1/(\sqrt n(s+a))}]
 +\tfrac12\mathbb E[(t^2/4-1)(1-e^{-2/(\sqrt n s)})].
 \end{aligned}
```

The $A$ terms come from one spin flip and the Gaussian overlap. There is no cross term between the momentum derivative and the flip since one is diagonal. For $B$ conjugation rotates each spin by $2p/n^{1/4}$. The mixed term uses the Gaussian overlap times the cosine of that angle integrated over momentum. The diagonal of the rotated $B^2$ is $\cos^2(2p/n^{1/4})+(t^2/4)\sin^2(2p/n^{1/4})$. This gives the last term. An initial calculation dropped it by presuming the channel preserved the second moment. Direct finite matrix quadrature caught that mistake. The corrected formulas agree in all ten cases tested.

For the lower estimate in §2 use the **actual** commutator norm $d=\sqrt{\mathbb E(\psi(t)-\psi(u))^2}$ for either collective spin and $H=\psi(T)$. Then $`e_*\ge(\sqrt{d^2+2\mathbb E[t\psi(t)]/\sqrt n}-d)/2`$. The [script](records.py) uses $\delta=n^{-1/8}$ for both bounds and stable binomial recurrences within $10\sqrt n+O(1)$ of the center. Its [table](records.txt) is floating arithmetic, not interval certification. At $n=2^{28}$ the scaled lower and upper evaluations are 0.86053 and 0.89425, with predicted limit 0.89324. No tensor of that size was stored.

## 6. Scope and literature

[A separate finite implementation](Route.md) achieves the order of the error without calibrating to the unknown doors. It does not yet attain the sharp coefficient. The theorem concerns one joint outcome on a tracial product input. It allows arbitrary calibrated apparatus. The controlled route of [Pulse](Pulse.md) reads an interference probability with unknown doors. That route does not implement the optimal apparatus of §4. No bound on its calibration, costs, resets or record lifetime has been derived here. A different state, an encoded input, correlated slots, a vanishing signal or a different error criterion may change the conclusion.

For context see [Ozawa on mixed-state error and disturbance](https://arxiv.org/abs/1404.3388), [Chen et al. on simultaneous approximations](https://arxiv.org/abs/2310.11925), [Poulin on finite accuracy at macroscopic scale](https://arxiv.org/abs/quant-ph/0403212), [Ogata on commuting approximations of spatial means](https://arxiv.org/abs/1111.5933), and [Conlon et al. on collective measurements for parameter estimation](https://arxiv.org/abs/2205.15358). Here we normalize fluctuations to retain nonzero variance and optimize the larger of two tracial RMS errors. These sources provide context. The proof above is self-contained and we make no priority claim.
