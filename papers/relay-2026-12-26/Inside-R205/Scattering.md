# Can one binary outcome certify a collision?

**Daniel John Murray · The Bounded Observer · R205 · 26 December 2026**

[Guide](README.md) · [Numerical check](scatter.py) · [Output](scatter.txt)

Even after identifying a stable particle, we can ask what changes when two of them meet. The danger is mistaking a temporary overlap of the source fields for an interaction that survives to large times. Here is a one-sided test with a calculable allowance for that overlap.

**Result.** In the massive setting below, the incoming and outgoing two-particle maps agree exactly if and only if every test in the family below obeys its finite-time null bound. Each test uses a single binary effect in a bounded spacetime region. An actual rejection requires adequate control of the effect and its error probability. The family need not have a practical uniform cost. A nonzero relative phase already counts as a departure from identity.

## 1 · Physical inputs and the comparison

Take a translation-covariant isotone local net with strongly continuous translations $U(t,x)=e^{i(tH-x\cdot P)}$, a unique invariant unit vacuum $\Omega$ up to phase, cyclic for the global algebra, and one to three spatial dimensions $d$. Work after the light cone has been determined, in fixed dimensionless units. Use the following sufficient spectrum for the two-particle interpretation,

```math
 \{0\}\ \cup\ \{(\omega(p),p)\}\ \cup\
 \{(E,p):E\ge\sqrt{4m^2+|p|^2}\},\qquad
 \omega(p)=\sqrt{m^2+|p|^2},\qquad m>0 .
```

Use ordinary commuting observables at spacelike separation. For the scattering isometries we use [Dybalski and Gérard, §2.1](https://arxiv.org/pdf/1308.5187#page=6) and [§6, Theorem 6.5 and Proposition 6.6](https://arxiv.org/pdf/1308.5187#page=18). The incoming construction uses the opposite time limit, equivalently the outgoing construction on the conjugate Hilbert space with translations $\overline{U(-t,-x)}$. No time-reversal symmetry of the original theory is required. The finite tail estimate itself needs only isolation on the chosen spectral patches, locality and the smooth smearings below.

Write $\alpha$ for translation of operators. Choose two local contractions $C_i$ supported in $`|z|_* = |z^0|+|\mathbf z|\le R`$. For finite settings require $`\|\alpha_z C_i-C_i\|\le \lambda_i |z|_*`$. Such contractions are available by averaging a bounded local contraction against a compactly supported smooth probability density. This slightly enlarges the room. An $L^1$ bound on the gradient of the averaging density gives $\lambda_i$ by translating the density. Approximate identities converge strongly, so this restriction preserves density of the vacuum vectors up to scaling and linear span.

For each source take a Schwartz function $b_i$ with smooth compact Fourier support near the positive isolated shell, meeting the spectrum only there. Use the sign $`\widehat b(E,p)=\int b(z)\exp(i(Ez^0-p\cdot\mathbf z))\,dz`$. For smooth compact momentum envelopes $a_i$ put

```math
 f_a(t,x)=(2\pi)^{-d}\int a(p)e^{i(p\cdot x-\omega(p)t)}\,dp,\qquad
 B_i(t)=\iint f_{a_i}(t,x)b_i(z)\,\alpha_{(t,x)+z}(C_i)\,dx\,dz .
```

In the cited Haag–Ruelle convention the adjoint of the operator smeared with $b_i$ is the annihilation operator. Take the Fourier support in a sufficiently small compact positive timelike neighborhood, so the adjoint has energy-decreasing transfer. The vacuum vector $u_i=B_i(t)\Omega=a_i(P)\widehat b_i(H,P)C_i\Omega$ is independent of time. Choose disjoint compact velocity supports $`V_i=\nabla\omega(\mathrm{supp}\,a_i)`$ with distance $8\rho>0$. The pair $\Psi(t)=B_1(t)B_2(t)\Omega$ has limits $\Psi_\pm=W_\pm(u_1\otimes_s u_2)$ in the future and past, with the normalized symmetrization convention of the cited theorem. Set $`\Delta=\|\Psi_+-\Psi_-\|`$.

**Where the collision enters.** Each factor alone has zero vacuum derivative. The pair therefore satisfies the exact identity

$$
 \frac{d}{dt}\Psi(t)=[\dot B_1(t),B_2(t)]\Omega .
$$

Thus the full vector change is an integral of a commutator over time. A temporary nonzero commutator may cancel in the integral. The following bounds make that cancellation testable.

## 2 · Computable errors from separating packets

Put $q=|t|\ge1$ and $`V_i^\rho=\{y:\mathrm{dist}(y,V_i)<\rho\}`$. For each integral retain its **core** $x/t\in V_i^\rho$ and $`|z|_*\le \rho q`$. When $q\ge R/\rho$, the two cores commute, including for the differentiated integrals below. The nominal centers are $8\rho q$ or more apart in space at equal time. Deviations for both insertions in the $`|\cdot|_*`$ norm cost at most $4\rho q+2R$, leaving strict spacelike separation.

For source $i$ and an envelope $a$ supported in $`\mathrm{supp}\,a_i`$, define

```math
 \mathcal D_y a=\nabla_p\cdot
 \left(\frac{y-\nabla\omega}{|y-\nabla\omega|^2}a\right),\qquad
 J_i(a)=(2\pi)^{-d}\int_{y\notin V_i^\rho}\|\mathcal D_y^9 a\|_1\,dy ,
```

```math
 M_i(a)= (2\pi)^{-d/2}|V_i^\rho|^{1/2}\|a\|_2+J_i(a).
```

All norms of scalar functions here use ordinary Lebesgue measure. The denominator is separated from zero on the support in the indicated integral. At large $|y|$ each application costs a factor $O(1/|y|)$ on compact momentum support. Nine integrations by parts with $x=ty$ give a spatial $L^1$ tail bounded by $J_i(a)q^{d-9}\le J_i(a)q^{-6}$. On the core, Cauchy–Schwarz and Plancherel give the first term of $M_i$ times $q^{d/2}$. Thus the whole packet has $L^1$ norm at most $M_i(a)q^{3/2}$.

For each term $f_a c$ in an integral use the two coefficients

```math
 C(a,c)=M_i(a)\|c\|_1,\qquad
 L(a,c)=J_i(a)\|c\|_1+
 M_i(a)\rho^{-9}\int |z|_*^9 |c(z)|\,dz .
```

The operator and its core each have norm at most $C(a,c)q^{3/2}$. Their difference has norm at most $L(a,c)q^{-6}$ by the spatial tail estimate and the ninth moment bound for the discarded $z$. Denote the sums of coefficients by $C_{ir},L_{ir}$ for the following lists.

| Order $r$ | Terms $(a,c)$ |
|---|---|
| 0, the operator | $(a_i,b_i)$ |
| 1, its time derivative | $(-i\omega a_i,b_i)$ and $(a_i,-\partial_0 b_i)$ |

Differentiation in norm follows by moving the time translation onto the Schwartz kernel. The differentiated core is defined by cutting down these integrals **after** differentiating the full operator, so there are no moving-boundary terms in the estimate.

Subtract the zero core commutator from the derivative. The commutator norm bound gives $2K_d q^{-9/2}$ with $K_d=L_{11}C_{20}+C_{11}L_{20}$. Integrating from $T$ to infinity on either time ray costs at most $(4/7)K_d T^{-7/2}$. Replacing the two endpoint factors by their cores costs at most $K_e T^{-9/2}$ in the product, where $K_e=L_{10}C_{20}+C_{10}L_{20}$.

## 3 · Finite displacements and a single effect

Take $T\ge\max(1,R/\rho)$. For each core at $t=\pm T$, partition the bounded integration region into finitely many cells on which the total translation varies by at most $h=T^{-6}$ in $`|\cdot|_*`$. Take a representative from each nonempty cell. Weight its translated contraction by the integral of the scalar kernel on the cell. The norm error of that sum is at most $h\lambda_i C_{i0}T^{3/2}$ by the assumed continuity. The sum of absolute weights is at most $C_{i0}T^{3/2}$. The product error is bounded by $K_g T^{-3}$ with $K_g=(\lambda_1+\lambda_2)C_{10}C_{20}$.

Write $P_\pm$ for the two finite endpoint products. The bounds give

```math
 \|P_\pm\Omega-\Psi_\pm\|\le
 \beta_T=\tfrac47 K_d T^{-7/2}+K_eT^{-9/2}+K_gT^{-3}
 \le B T^{-3},\qquad B=\tfrac47 K_d+K_e+K_g .
```

Let $L_0=\max(1,2C_{10}C_{20})$, $L_T=L_0T^3$ and $D_T=P_+-P_-$. By the absolute weight bounds $`\|D_T\|\le L_T`$. The operator $`F_T=D_T^*D_T/L_T^2`$ is a binary effect in any one bounded room containing all translated supports. With its vacuum probability $p_T$, the reverse triangle inequality yields

$$
 \boxed{\left|L_T\sqrt{p_T}-\Delta\right|\le 2\beta_T}.
$$

In particular **$L_T\sqrt{p_T}>2\beta_T$ certifies a change in the pair**. This is a coherent difference with the same calibrated phase convention at early and late times. Merely comparing separate detection rates at the two times would discard interference. The effect is in the local algebra. Physical access to such effects, including their relative phases and the precision of the scalar weights, is a substantial extra assumption.

Conversely every fixed pair with $\Delta>0$ passes this strict inequality for sufficiently large $T$. The disjoint packets span densely in the symmetric two-particle space. Indeed, use the packet density in the cited Proposition 6.6, approximate the local vacuum vectors as above, and take smooth shell cutoffs equal to one on the compact packet patches. Hence the entire family obeys the null bounds exactly when $W_+=W_-$ on that space. Equivalently the two-particle block $`W_+^*W_-`$ is identity there, since both maps are isometries. This conclusion requires no assumption of asymptotic completeness.

## 4 · Counting actual outcomes

At a fixed $T$, allow absolute probability bias $\epsilon_T$, and let $N$ fresh independent vacuum trials give $k$ successes. Under identity scattering the per-trial probability is at most

$$
 p_0=\min\left(1,(2\beta_T/L_T)^2+\epsilon_T\right).
$$

The upper binomial tail at $k$ for $N,p_0$ bounds the false-positive probability for the preselected test. Precision floors must be included. A lone success has little force when the bias or the trial count is large.

There is an explicit asymptotic schedule for a fixed packet pair. Suppose the instrument bias obeys $\epsilon_T\le\eta T^{-12}$. At integer $T$ take $T^7$ trials. Under the null the chance of even one success is at most $C T^{-5}$ by a union bound, with $C=4(B/L_0)^2+\eta$. For dyadic times $T_0,2T_0,4T_0,\ldots$, the total false-positive probability is at most $C T_0^{-5}/(1-2^{-5})$. Choose $T_0$ accordingly. Searches over different packet pairs require separate allocations of the error budget.

For any fixed $\Delta>0$ the observed success probability is at least $\Delta^2/(8L_0^2T^6)$ at sufficiently large $T$. This follows by taking $2\beta_T\le\Delta/2$ and allowing the stated bias. With independent resets, the chance of zero successes at that stage is at most $\exp[-\Delta^2T/(8L_0^2)]$. The schedule proves existence. It demands increasing control accuracy, larger rooms and potentially enormous trial counts. A finite null result cannot establish the absence of scattering.

## 5 · Two worlds with identical single-particle content

For an exact example in **one spatial dimension**, compare the free neutral scalar of mass $m$ to a factorizing scalar model of the same mass with

$$
 S_2(\theta)=\frac{\sinh\theta-i}{\sinh\theta+i}.
$$

This is the regular function in [Lechner, Eq. 3.25](https://arxiv.org/pdf/math-ph/0601022#page=10) at $b=\pi/2$. Its denominator has no zeros in a slightly enlarged physical strip. We use the inverse-scattering construction, independent of any proposed Lagrangian identification. See [Alazzawi and Lechner, Theorem 5.3 and the diagonal case](https://arxiv.org/pdf/1608.02359#page=37) for the locality input. The two-particle scattering operator multiplies by $S_2(|\theta_1-\theta_2|)$ in rapidity coordinates, by [Lechner, Proposition 6.2 and Theorem 6.3](https://arxiv.org/pdf/math-ph/0601022#page=35).

In fact the **entire connected Poincaré representations** of these two models are equivalent. The outgoing map from the free symmetric Fock space is unitary by asymptotic completeness in this example. Its rapidity multiplier depends only on ordering and rapidity differences. It commutes with common rapidity shifts and with translation phases, hence intertwines the two representations by [Eq. 3.32](https://arxiv.org/pdf/math-ph/0601022#page=11) and [Eq. 6.139 and the argument following it](https://arxiv.org/pdf/math-ph/0601022#page=35). This identification cannot also transport the full local nets, as the following contrast and §6 show.

Take nonzero packets supported in rapidity $[0.2,0.4]$ and $[-0.4,-0.2]$. On this support $|S_2-1|=2/\cosh(|\theta_1-\theta_2|)$. Thus, with $v=u_1\otimes_s u_2$,

```math
 1.49 < \frac{2}{\cosh(0.8)}\le\frac{\Delta}{\|v\|}\le
 \frac{2}{\cosh(0.4)}<1.86 .
```

The free value is zero. Both cases preserve momentum probabilities for these asymptotic packets. The relative phase is visible to the coherent test. For example, if $`2\beta_T\le 0.25\|v\|`$, then $`L_T\sqrt{p_T}/\|v\|`$ is at most $0.25$ in the free case and exceeds $1.24$ in the interacting case. Each theory uses its own calibrated bounds and probes. The [replay](scatter.py) checks the analytic bounds and a smooth example, including loss of the distinction if the phases are discarded. It does not implement the local filters or measure a collision. This lower-dimensional example illustrates the logical distinction between the spectrum and the interaction.

## 6 · What exact observer agreement would preserve

Suppose the full R204 laboratory comparison succeeds with shrinking rooms and a common future. In corresponding calibrated coordinates it supplies a vacuum-preserving unitary $J$ intertwining local algebras and translations. Transporting each finite smeared product through $J$ and taking strong limits on the vacuum gives $`J W_\pm=W'_\pm\Gamma(J_1)`$, where $J_1$ is the shell restriction and $\Gamma(J_1)$ its symmetric tensor action. This applies on the indicated scattering sectors, with the same argument for more than two disjoint packets under the cited theorem. Thus all corresponding collision amplitudes agree. In particular, different scattering forbids that full comparison in this regime.

The finite effect uses more than single-particle measurements. Its expectation expands into ordered four-operator correlations. This is a concrete place where a theory of records would have to supply richer information to fix the interactions. Which interaction nature realizes remains an independent question. Massless radiation, hidden charge sectors and long-range scattering are outside this test.
