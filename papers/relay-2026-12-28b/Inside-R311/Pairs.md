# What does a limit on pair mass actually preserve?

**Daniel John Murray · Bounded Observer · R311 · Paper argument for review**

[Guide](README.md) · [Calculation](pairs.py) · [Results](pairs.txt)

**It preserves the proposed ratio for massive fields too. It fails a third test, even for the original massless scalar.** A change of the longitudinal spatial coordinate alone costs nothing in linearized Einstein gravity about a stationary flat background. The raw sum over pairs assigns it a nonzero cost. For positive spectral weights its magnitude at two derivatives is at least one sixth of the mixed clock and length coefficient.

The difference is a local polynomial. We can specify what has to cancel it. The cancellation leaves freedom to add an Einstein term of arbitrary strength. This answers a question about the **form** of a weak response. It supplies no law for the strength of gravity.

## 1 · Specify the pair calculation

Work in four spacetime dimensions with signature $(+---)$. A weak static real Fourier mode of spatial wave number $k$ and unit direction $n$ couples linearly to a symmetric stress tensor as

$$
 P T^{00}+2R_i T^{0i}+Q_{ij} T^{ij}.
$$

Write $Q$ for a real symmetric spatial matrix. The original two controls are the clock $P$ and an equal squeeze $Q=qI$, with $R=0$. Use the coefficient of $Pq$ in the polynomial, with no extra factor of two. The calculation keeps the **second-order intermediate-state sum**. Local terms from varying the Hamiltonian a second time have not yet been included.

Assume the following.

* The vacuum and the selected set of states admit a Lorentz-covariant spectral decomposition. Use a weight depending only on total invariant mass squared $s>0$, including for example a hard bound $s\le\Lambda^2$. At fixed $s$ keep the rotationally complete sum in the rest frame, including physical polarizations.
* Matrix elements are conserved at the **on-shell** four-momentum $(E,kn)$, with $E=\sqrt{s+k^2}$. In the rest frame they therefore have only spatial components $M_{ij}$. Include all multiplicities and phase space in the rest-frame square brackets below. They are densities per $ds$. The same argument works for measures.
* With the chosen normalization the raw cost is

```math
 K(k)=-\frac12\int\frac{N(k,s)}{s+k^2}\,ds ,
```

where $N$ is the weighted squared matrix element after boosting $M$, averaged over the two signs of the wave vector. One inverse $E$ comes from the invariant density of the total momentum at fixed spatial momentum, the other from the static energy denominator. An overall constant in the density is fixed in §4.

Isotropy gives, for real symmetric matrices $L$,

```math
 [|L:M|^2]_s=\lambda(s)(\mathrm{tr}L)^2+\mu(s)\mathrm{tr}(L^2).
```

Indeed the quadratic polynomial in the three eigenvalues is symmetric. This argument uses only rotation invariance. Positivity requires $\mu\ge0$ and $3\lambda+\mu\ge0$. Two useful densities are

```math
 S=[|\mathrm{tr}M|^2]_s=9\lambda+3\mu,\qquad
 D=[|n^T M n|^2]_s=\lambda+\mu=S/9+2\mu/3 .
```

Require $`\int D\,ds/s`$ and $`\int D\,ds/s^2`$ finite. A separate zero-mass pole would need its own analysis. Massless constituents with a continuous two-particle density cause no such problem in the examples below. The usual scalar and spin-two stress decomposition can be compared with [Rosenhaus and Smolkin, equations (3.6)–(3.8)](https://arxiv.org/pdf/1407.2891#page=12). Our normalization refers to the static energy sum.

## 2 · The ratio and the counterexample

Set $u=k^2/s$, $m_n=n^TMn$ and $\sigma=\mathrm{tr}M$. A boost along $n$ gives $T^{00}=u m_n$ and $\sum_iT^{ii}=\sigma+u m_n$. These are transition matrix elements, so conservation uses $E$ even though the applied source is static. Isotropy gives $`[\mathrm{Re}(\sigma^*m_n)]_s=S/3`$. Therefore

$$
 N=q^2 S+\tfrac23 u q(P+q)S+u^2(P+q)^2D .
$$

After subtracting the constant, the result is

```math
 K(k)-K(0)=-\frac{k^2}{6}(2Pq-q^2)\int\frac{S}{s^2}\,ds+o(k^2).
```

In particular $PP$ vanishes and the $qq$ coefficient is minus half the mixed coefficient. If $S=0$, both coefficients vanish and the ratio itself is undefined. Mass and spin enter only through $S$. The argument applies to any timelike part of the spectrum satisfying the hypotheses, including interacting continua. A single species' contribution is covered separately only when its matrix elements satisfy these conditions. Conservation of the **total** stress does not imply separate conservation of interacting pieces.

Now keep only $Q=nn^T$. This perturbation is a coordinate change, since a sinusoidal displacement parallel to $n$ generates it at linear order. Here $T^{nn}=(1+u)m_n$ gives the exact identity

```math
 K_{nn}(k)-K_{nn}(0)=-\frac{k^2}{2}\int\frac{D}{s^2}\,ds .
```

This violates the linearized coordinate symmetry whenever the positive weighted stress spectrum is nonzero. Since $D\ge S/9$, the magnitude is at least $1/6$ of the magnitude of the $Pq$ coefficient at the same order. Pure trace fluctuations attain the bound. Traceless fluctuations can fail this third test while giving zero on both earlier tests.

## 3 · Which local terms must change?

Write $A=\mathrm{tr}Q$, $C=n^T Q n$, $\Pi=I-nn^T$, $Q_\perp=\Pi Q\Pi$, $t=\mathrm{tr}Q_\perp$ and $R_\perp=\Pi R$. Define

```math
 \begin{aligned}
 \mathcal E&=2Pt-t^2+\mathrm{tr}(Q_\perp^2)-2|R_\perp|^2,\\
 \mathcal B&=P(3C-A)+A^2/2-AC-3\mathrm{tr}(Q^2)/2+3|Qn|^2
                 +3|R|^2+(R\cdot n)^2 .
 \end{aligned}
```

The first is the static Einstein quadratic form up to normalization. The second vanishes for the original two controls. Both become local polynomials in the wave vector after multiplication by $k^2$. For the first use $\mathrm{tr}(Q_\perp^2)=\mathrm{tr}(Q^2)-2|Qn|^2+C^2$.

For every $k$, the exact decomposition is

$$
 \frac{N}{1+u}
 =N_0+u\left(\frac S6\mathcal E+D\mathcal B\right)
 +\frac{u^2}{1+u}
 \left[\lambda(P-t)^2+\mu\big(P^2+\mathrm{tr}(Q_\perp^2)-2|R_\perp|^2\big)\right],
$$

where $`N_0=\lambda A^2+\mu\,\mathrm{tr}(Q^2)`$. To check it, put $L=I+(\sqrt{1+u}-1)nn^T$. In the rest frame the spatial source is

```math
 L Q L+uPnn^T\ \pm\sqrt u\,(n(LR)^T+(LR)n^T).
```

Insert this in the rest-frame square and average the signs. Then $N=N_0+uN_1+u^2N_2$ with

```math
 \begin{aligned}
 N_1&=2\lambda A(P+C)+2\mu(PC+|Qn|^2)+4D(R\cdot n)^2+2\mu|R_\perp|^2,\\
 N_2&=D((P+C)^2+4(R\cdot n)^2).
 \end{aligned}
```

Divide the polynomial by $1+u$. The last bracket is $N_0-N_1+N_2$. It is invariant under adding a longitudinal spatial coordinate change or shift. In the cost divided by $k^2$ its contribution is dominated by a constant times $D/s^2$ and tends pointwise to zero. This proves the expansion even when a fourth-order Taylor coefficient diverges.

To keep the original mixed coefficient while restoring the static Einstein form, cancel the constant response at the chosen flat background and **add**

```math
 +\frac{k^2}2\mathcal B\int D\,ds/s^2
```

to the raw cost. This term is the required difference in this convention. It is not separately covariant. It can stand for missing contact terms or a change of subtraction prescription. Subtracting a constant alone fails. A separately invariant Einstein term cannot cure the longitudinal error either. The calculation does not show that a microscopic second variation supplies this correction.

### Why the remaining strength is free

Let $h$ be the symmetric source matrix above and write $q^\mu=(\omega,kn)$. In this paragraph $q^\mu$ is a momentum. Define $J^{\mu\nu}=q^\mu q^\nu-\eta^{\mu\nu} q^2$. A transverse continuation of the same spectral numerator is

```math
 f(\omega)=\frac{\lambda(h:J)^2+\mu\,\mathrm{tr}(hJhJ)}{s^2}.
```

On shell this is exactly the boosted rest-frame square. At zero frequency, dividing $f(0)$ by $s+k^2$ gives just the last term of the decomposition including the factor $1/s$. One can therefore keep the entire transverse spectral part and subtract **all** of the local order-two term. More generally, if $f(\omega)=\sum_{r=0}^4 c_r\omega^r$ and $l$ interpolates $f$ linearly between $-E$ and $E$, then

$$
 \frac{l(\omega)-f(\omega)}{E^2-\omega^2}
 =c_2+c_3\omega+c_4(E^2+\omega^2).
$$

The difference between pole interpolation and that transverse continuation is local. A prescription for the pole data alone cannot fix it.

To restrict the local two-derivative remainder to Einstein form, require a stationary flat background with the one-point variation canceled, a Lorentz-invariant local parity-even metric action with no additional tensors, and invariance under $h_{\mu\nu}\mapsto h_{\mu\nu}+q_\mu\xi_\nu+q_\nu\xi_\mu$. In the basis

```math
 q^2 h_{\mu\nu}h^{\mu\nu},\quad q^2(\mathrm{tr}_\eta h)^2,\quad
 (q^\mu h_{\mu\nu})(q_\rho h^{\rho\nu}),\quad
 (\mathrm{tr}_\eta h)q^\mu q^\nu h_{\mu\nu}
```

the variation forces coefficient ratios $(1,-1,-2,2)$. Indeed for coefficients $a,b,c,d$ the three independent equations are $2a+c=2b+d=c+d=0$. Restriction to static transverse components gives $-k^2\mathcal E$. Its coefficient is free. The actual second metric variation, terms from time ordering derivatives, vacuum subtraction and a renormalization condition must be specified before interpreting a gravitational coupling. On the related ambiguity see [Casini, Mazzitelli and Testé, equation (3) and section 6](https://arxiv.org/pdf/1412.6522#page=17). There is no claim here to derive the nonlinear dynamics.

## 4 · Massive examples and checks

Take a pair of equal masses $m$, define $v=\sqrt{1-4m^2/s}$ and restrict $`4m^2<s\le\Lambda^2`$. In the normalization of the original single real scalar sum, write $S=v W/(32\pi^2)$. At rest the radial measure is $`d^3p/((2\pi)^3\,4E_p^2\,2E_p)=v\,ds/(32\pi^2s)`$ after angular integration. Boosting the invariant two-body phase space and including the energy denominator replaces $1/s$ by $1/(s+k^2)$. The distinguishable Dirac particle and antiparticle carry twice the identical-pair weight.

| Free field | $W$ |
|---|---|
| Real scalar with improvement $\xi$ | $((1-6\xi)s+2m^2)^2$ |
| Dirac field | $4m^2(s-4m^2)$ |
| Real massive vector with three polarizations | $(s-2m^2)^2+8m^4$ |

For the scalar the rest tensor is $2p_i p_j-(1/2-2\xi)s\delta_{ij}$, where $|\mathbf p|^2=s/4-m^2$. The improvement adds $\xi(\eta_{\mu\nu}\Box-\partial_\mu\partial_\nu)\phi^2$. This is an on-shell stress calculation and omits any further metric contact terms. For Dirac the trace matrix element is $m\bar u v$ up to sign. The spin sum gives $4m^2(p\cdot p'-m^2)=2m^2(s-4m^2)$ before the statistical factor. For Proca the trace is $-m^2 A_\mu A^\mu$. Contracting the two polarization sums $-\eta^{\mu\nu}+p^\mu p^\nu/m^2$ gives $4m^4(2+(p\cdot p')^2/m^4)$. The three-polarization limit retains a scalar contribution. The strictly massless free Maxwell trace vanishes. For the related distinction in curved-space renormalization see [Adiabatic regularization for spin-1 fields](https://arxiv.org/abs/2310.11860).

At $\Lambda=1$ the minimal massless scalar has coefficients $(PP,Pq,qq,nn)=(0,-1,1/2,-1/5)$ in units of $1/(96\pi^2)$. Its conformally improved counterpart gives $(0,0,0,-1/30)$. The [replay](pairs.txt) evaluates the scalar directly from boosted individual momenta, checks the other trace sums and checks the contact identity using exact rational polarizations. These are tests of the formulas. The operational question for a finite web is whether its independently specified couplings and contact terms cancel the longitudinal response while leaving the proposed clock and length coefficient intact.
