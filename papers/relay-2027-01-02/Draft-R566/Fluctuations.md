# A measurable Gaussian limit on one equilibrium draw

**R566 · Main extension · Written theorem for independent review**  
[Vector response](Gauge.md) · [Growing equilibrium](Polynomial.md) · [Paper and notation](paper/SharedPole.pdf) · [Finite checks](fluctuate.py) · [Output](fluctuate.txt)

The inverse of a Hessian is a response calculation. Does a random configuration from the original weight carry fluctuations with this covariance? For one specified, filtered measurement the answer is yes. It even suffices to keep one typical equilibrium tuple and vary an ordinary probe direction. A probe is external access to the register. Its choice is an input. The result makes a probability statement about the stated matrix ensemble.

## 1. Prediction

Draw five doors with product Haar reference and density proportional to $e^{-\beta S}|\det\mathcal W_L|$ as in [R560](../Draft-R560/Microscopic.md). Take the [polynomial example](Polynomial.md) with $b=3/4$, $\beta=q^{96}$, $L=\lfloor(3/16)\log_{1/b}\beta\rfloor$ and the certified $m$ of that note. Let $a=m^{-1/10}$, $t=\lfloor m^{1/3}\rfloor$. Use the five left tangent coordinates of [Gauge](Gauge.md) and always use the four relative doors in the word filters. Identify $Q_i$ with conjugation by $U_i U_5^\dagger$.

Take a smooth compactly supported four-component test $f$ on momentum space with $f(-p)=\overline{f(p)}$. Apply the paper's truncated test $\Phi_a$ componentwise. Its Fourier coefficients are real and all its words preserve Hermiticity. For one Hermitian matrix $T$ form the five Hermitian matrices

```math
 Y_f(T)=\frac{\sqrt{J_A}}{2a}\ O^T C_t\,\Phi_a(f)\,T ,
 \qquad X_f(T)=\sqrt{\beta}\,dS[Y_f(T)].
```

Here $\Phi_a(f)$ maps one probe into four components. The return polynomial $C_t$ acts on each. The derivative changes all five doors simultaneously in the specified instantaneous direction. There is no inverse matrix in this readout. It measures the change of the ring cost under a calibrated perturbation. Its filter uses averages of forward and backward routes. A single unweighted return probability does not suffice.

**Theorem.** For any deterministic unit vector $u\in\mathbb C^q$ and $T=uu^\dagger$, the joint law of $X_f(T)$ for any fixed finite list of such tests converges in moments and distribution to a centered real Gaussian vector of covariance

```math
 V(f,g)=\int_{\mathbb R^4}f(p)^\dagger
 \frac{I-pp^T/|p|^2}{|p|^2}\,g(p)\,\frac{d^4p}{(2\pi)^4}.
```

The parity condition makes the integral real. For a **single** equilibrium tuple, average only over a uniform unit vector $u$. Each conditional joint moment and characteristic function converges in mean square over tuples to the corresponding Gaussian value. In particular, write $X_f(T)=\mathrm{tr}(T M_f)$ with $M_f$ Hermitian. Then the frame-independent statistic

$$
 \frac{\mathrm{tr}(M_f M_g)}{q(q+1)}\ \xrightarrow{L^2}\ V(f,g).
$$

Thus the prediction includes the whole finite family of covariances, zero response to a purely longitudinal test, and vanishing higher connected moments in this limit. The covariance formula assumes the displayed normalization. Scalar and spinor responses in the paper have not been proved to have this same fluctuation interpretation.

## 2. Concentration of the directional stiffness

Use the real Hilbert space of Hermitian matrices, whose complexification is the full matrix space. Let $`H=\mathrm{Hess}\, S`$, and use $Y_f$ also for the linear map of the probe into the five tangents at a fixed tuple. Put $`A_{fg}=Y_f^* H Y_g`$ in the real metric. Both $A_{fg}$ and its transpose kill $I_q$. Indeed all words fix $I_q$ and $S$ is invariant under arbitrary independent constant phases of the five doors. Also $`\mathrm{tr}\,M_f=0`$ by the same phase invariance.

Write $P_m$ for possibly different polynomials in $m$ with fixed coefficients. Globally $`\|Y_f\|,\|D Y_f\|,\|A_{fg}\|\le P_m`$ for operator norms based on the Frobenius metric, with $D$ differentiating the coefficients in the left tangent frame. The absolute sum of truncated coefficients is bounded, word lengths are $O(m)$, and differentiating a unitary word costs at most its length times a fixed factor. For the return sum the derivative costs $O(t^2)$. The Hessian bound follows from two trace insertions as in Gauge.

The trace in this real space is the trace of its complexification. Thus

```math
 q^{-2}\mathrm{Tr}\,A_{fg}\ \longrightarrow\ V(f,g)
```

in every fixed finite $L^p$ over the equilibrium law. In the commuting approximation this is exactly the polynomial calculation of Gauge §2, with the two tests on opposite sides. One may replace the two truncated tests by the untruncated product in each sector because their uniform tails decay faster than any power of $m$. On the good event, errors in doors cost at most $P_m\epsilon$. The bounds there are uniform. The exceptional probability from Polynomial kills every $P_m$.

For a uniform unit vector independent of the tuple, the second tensor moment of $T=uu^\dagger$ is $(I+\mathrm{Swap})/[q(q+1)]$. This follows by unitary invariance on the symmetric square and trace one, or by normalizing a complex Gaussian vector. Consequently at fixed tuple, for $A=A_{fg}$,

```math
 \mathbb E_u\langle T,A T\rangle=\mathrm{Tr}\, A/[q(q+1)],\qquad
 \mathrm{Var}_u\langle T,A T\rangle\le 4\|A\|^2/q .
```

For the bound, the function of $u$ is a real quartic with spherical gradient at most $`4\|A\|`$. Subtract its mean. The restriction now has only spherical harmonic degrees two and four. Indeed a homogeneous quartic splits into harmonic parts of degrees four, two and zero multiplied by the corresponding even powers of the radius, by successively taking its Laplacian. The polar Laplacian gives eigenvalues $k(k+2q-2)$ for the negative spherical Laplacian. Integration by parts therefore bounds variance by the squared gradient integral divided by $4q$. This gives the inequality.

For two independent uniform probes $T,T'$ the cross form $\langle T,A T'\rangle$ has conditional mean zero and second moment at most $`\|A\|^2/[q(q+1)]`$ by the same second tensor moment. Since $m=O(\log\log q)$, the polynomial bounds upgrade both concentration estimates to every finite $L^p$. Simultaneous conjugation preserves the law of the tuple and transports the readout and Hessian. Thus the same single-probe conclusion under equilibrium holds for **any fixed** rank-one projector. The mixed estimate uses independent probe directions.

## 3. Integration by parts for the actual ensemble

It suffices first to treat one test or a fixed real linear combination, including combinations evaluated at two independent probe directions on the same tuple. Denote the corresponding linear combination of directions by $Y$, the reading by $X$ and $H[Y,Y]$ by $D$. Section 2 gives $D\to v$ in every finite $L^p$, where $v$ is the target variance, with cross terms between independent probes zero.

Write $B=\log_{1/b}\beta$ and take a smooth cutoff $\chi$ equal to one for $S\le Mq^2B/\beta$, vanishing above twice this level, with $M$ large as in [Window §3](Window.md) and Polynomial. The excluded tail has probability at most $e^{-q^2B}$. On the entire support the logarithm of the determinant modulus $w$ is smooth. In fact the low-action approximation there gives distance $O(q^3 B^{1/4}\beta^{-1/4})$ from commuting, and the open inverse bound $O(b^{-L})$ survives by a Neumann series. The first log derivative is bounded by $CLq^2 b^{-L}$ per unit tangent.

Integrate the divergence of $`\chi\,\psi(X)Y`$ against the equilibrium density, using a product of invariant frames on the five unitary groups. These frames individually have zero divergence for Haar measure. Differentiating along $Y$ yields $`dX[Y]=\sqrt\beta\{D+dS[D_Y Y]\}`$, where $D_Y Y$ denotes the ordinary directional derivative of the coefficients of $Y$. The constant-coefficient path is precisely the exponential path used in the Hessian. Hence

```math
 \mathbb E[\chi X\psi(X)]=
 \mathbb E[\chi\,\psi'(X)(D+dS[D_Y Y])]
 +\beta^{-1/2}\mathbb E[\psi(X)\{\chi\,\mathrm{div}\,Y+
 \chi\,d\log w[Y]+d\chi[Y]\}].
```

On the support $`\|\nabla S\|\le C\sqrt S\le Cq\sqrt B/\sqrt\beta`$ since $S$ is a sum of squared residuals with bounded first derivatives. Thus $|dS[D_Y Y]|\le C q\sqrt B P_m/\sqrt\beta$. The divergence term has at most $5q^2$ diagonal derivatives bounded by $P_m$. After division by $\sqrt\beta=q^{48}$, its contribution and that of the log derivative ($b^{-L}\le q^{18}$) are $o(1)$ times the absolute test moment. The cutoff derivative after the same division is bounded by $C P_m/(q\sqrt B)$ and is supported on the exceptional tail. Globally $|X|\le C\sqrt{\beta q}P_m$ by the ring bound. This polynomial growth and the exponential tail allow removal of cutoffs from moments of $X$ and $D$.

For each $n\ge1$ use $\psi(X)=X^{2n-1}$. Hölder's inequality and the bounded $L^n$ norm of $D$ bound the even moment $R=\mathbb E X^{2n}$ by

$$
 R\le C_n(1+R^{1-1/n})+o(1)(1+R^{1-1/(2n)}).
$$

In particular every even moment is bounded. Returning to any fixed polynomial $\psi$ gives

```math
 \mathbb E[X\psi(X)]=v\,\mathbb E[\psi'(X)]+o(1).
```

The mean tends to zero and Gaussian moments follow inductively, including zero variance. The Gaussian law is determined by its moments, for example by the convergence of its exponential moment series. Linear combinations and polarization prove joint convergence. The two independent probe directions therefore give independent limiting vectors despite sharing the tuple.

## 4. One tuple and the limits of the inference

For a product of readings or a joint characteristic function $F$, the equilibrium second moment of the conditional probe average is $\mathbb E[F(T)\overline{F(T')}]$ with the two probes independent at fixed tuple. By the joint limits it tends to the squared modulus of the Gaussian prediction. The first moment tends to that prediction. This proves the asserted mean-square convergence. The trace statistic follows by the second tensor moment in §2 and $`\mathrm{tr}\,M_f=0`$. This statistic is unchanged by the choice of the two site bases.

The finite script checks the second tensor identity, the variable-direction derivative, the Hessian and the integration-by-parts formula in a tractable circle example including a nonconstant weight. The growth limit is a written proof. No sample from the claimed asymptotic regime was produced. The guaranteed resolution grows extremely slowly, and the theorem does not say the finite system is exactly Gaussian.

**What was supplied.** We chose the microscopic action, the equilibrium density, a high-penalty path, the probe, the derivative, the common tangent metric and a return filter. In particular a force multiplied by the return sum is a constructed response. Its Gaussian covariance is a testable consequence of these choices. A bare physical photon, the interaction of a charge with this mode and a time evolution realizing the probe have yet to be derived.

## 5. Two controls that separate the assumptions

**Freeze the doors into exact commutation.** Use the four-angle uniform grid with $q=\ell^4$ and $2m<\ell$. Every tested nonconstant Fourier coefficient is zero. The responses of [Gauge](Gauge.md) have the advertised limit in this sequence. But every triangle difference vanishes, so $dS=0$ and $X_f(T)=0$ identically for every finite size and every filter. Thus the static Fourier and Hessian tests alone cannot imply the fluctuation result. The tiny deviations from commutation in the full ensemble carry essential information. Replacing the sample by its commuting approximation *before* taking the derivative destroys it.

**Change what the instrument accumulates.** In a commuting mode of eigenvalue $\lambda$ a scalar filter $c(\lambda)$ gives directional stiffness $K |c(\lambda)|^2/4$ on the transverse sector in the normalization of §1. Omitting the return sum leaves $K/4$, which vanishes as momentum goes to zero. Using $c=4/K$ produces $4/K$. The singularity is sensitive to this experimental choice.

A restricted uniqueness statement is available. Ask for a causal sum of repeated returns in which each fresh injection contributes $4/25$ times the input and each existing contribution advances by one averaged round trip per tick. Starting at zero forces $C_{t+1}=4I/25+WC_t$ by linearity. This has exactly the finite sum used here, with infinite-time multiplier $4/K$ for $\lambda<1$. The recurrence is an additional operational premise. It explains the normalization and also exposes the question a physical derivation still has to answer. What actual information channel in the model would implement these injections and retain the result?

## 6. A small check that retains the determinant

Take $q=2$, one layer, $b=3/4$, $U_1=e^{i\theta X}$, $U_2=i Z$, other doors identity, with Pauli matrices $X,Z$. Integrate only the single angle with weight $e^{-\beta S}|\det\mathcal W_1|$ against uniform angle. This restriction replaces the full equilibrium law and has no growing momentum grid. It isolates the order-of-limits issue in §5.

Use $T=(I+X)/2$, three terms of the return sum and a constant four-component test with $O^T f=e_1-e_3$. Drop the common scale $\sqrt{J_A}/a$. Then $Y_1=C_3T/2=-Y_3$ and all other tangents vanish. Conjugation gives $WX=(9/25)X$, so $C_3 X=cX$ with $c=(1-(9/25)^3)/4$. Each triple containing door 2 contributes $4\sin^2$ of the angle difference of the remaining two doors. Therefore

$$
 S=12\sin^2\theta,\qquad dS[Y]=4c\sin(2\theta).
$$

At either minimum the determinant is smooth and strictly positive. Rescaling the angular deviation by $\sqrt{24\beta}$ gives a unit normal limit by the elementary quadratic expansion, with tails dominated by a Gaussian since $\sin^2\theta$ bounds the squared distance to the two minima from below up to a constant. Thus $`Z_\beta=\sqrt\beta\,dS[Y]/((c/3)\sqrt{24})`$ also tends to a unit normal. The scale comes from the derivatives above.

| Penalty | Mean ring cost | Second moment of the reading | Fourth moment |
| ---: | ---: | ---: | ---: |
| 4 | 0.173989 | 1.333013 | 4.911420 |
| 64 | 0.007971 | 1.018261 | 3.102013 |
| 1,024 | 0.000489 | 1.001131 | 3.006296 |
| 4,096 | 0.000122 | 1.000283 | 3.001573 |
| Set the angle to zero first | 0 | 0 | 0 |

The [direct quadrature](fluctuate.txt) uses the complete 32 by 32 matrix at each angle. Halving the 16,384-point grid changed the three reported moments by less than $10^{-9}$. This checks a one-angle mechanism. It cannot test transverse propagation or the large-$`q`$ theorem.
