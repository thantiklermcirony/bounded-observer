# Return the quantum stretch mode and keep the signal

**R63 · A second model with a different coupling**  
[Full mean gravitational evolution](../Memory/README.md) · [Integral certificate](check.py) · [Transcript](results.txt) · [Algebra in Lean](Echo.lean) · [Log](Lean-log.txt)

The first model uses expectation values to source gravity. What if the difference in stretch between the two measured directions is itself a quantum degree of freedom? The memory can then leave a trace in the stretch mode. Tracing that mode out may destroy the coherence required for the read.

Here is an exactly soluble response to that problem in a **quadratic truncation**. The experiment can be arranged so that at the end the quantum motion of the stretch variable is the same for all three memory levels, for any initial state of that variable. A phase in the memory still distinguishes the three curvature forces. The same design rejects one unknown, time-varying source of bias. Exact cancellation fails as a method of discrimination if the unwanted and wanted forces have the same time dependence.

This is a separate experiment. The volume follows a prescribed common classical evolution. The stretch mode is quantized with a quadratic Hamiltonian. No result here quantizes the full Einstein constraint or controls all discarded terms at high gain.

## 1. What we keep

Use the notation and units of [Memory §§1–3](../Memory/README.md). At zero wave strength, no material bias and zero shear, $V$ evolves from one to two by
$$
 V'=\sqrt{D(V)},\quad D=3V^3(M+LF),\quad
 F=(2-V)^3,\quad M=15/16,\quad L=1/16.
$$
Primes are derivatives with respect to $\tau=\int dt/V$. Let $T$ denote the doubling time in $\tau$. The zero-strength $X$ is $V^{4/3}$. The restoring term at zero strength is $A=3LVF$.

Take the leading curvature drive of [Memory §5](../Memory/README.md) and the shear bias in (2) there with $d_x=\beta\epsilon^4$, $d_z=0$. Their contributions to the shear acceleration are

```math
 S(\tau)=-\epsilon^4[K\,g(\tau)+\beta b(\tau)],\qquad
 g=V^{4/3}\tau^2,\quad b=\tfrac32 VF(V-1)^2.
```

We treat these expressions as the exact forces of the reduced problem. This isolates the bias on the scale at which it competes with curvature. The $d_x=\pm0.15$ nonlinear examples are not covered by taking $\epsilon$ to zero with a bounded $\beta$.

Let $q$ be the single quantum coordinate corresponding to $u=\log(a/b_{\rm scale})$, with momentum $p$ and $[q,p]=i\hbar_{\rm eff}$. The kinetic term of the homogeneous shear in $\tau$ is $\mathcal V(u')^2/4$ for initial coordinate volume $\mathcal V$. Indeed the gravitational kinetic term per initial volume in this time variable is $(\sum_i \ell_i'^2-(\sum_i\ell_i')^2)/2$ for $\ell_i=\log a_i$, whose $u'$ coefficient is $1/4$. Set $m=\mathcal V/2$. Couple one memory with $\lambda=L v_c$ to this mode. Passive material may make up the rest of the volume. At level $j$ use
$$
 \mathcal H_j=\frac{p^2}{2m}+\frac{m A q^2}2-m S q+\lambda j w(\tau)q .
 \tag{1}
$$
The old coupling would give $w=VF$. We are free to design a new signed weight here. A weight depending only on $V$ corresponds to the proper-time coupling $w(V)/V$. Neither the sign of the force nor the unknown bias amplitude is an input to that weight.

## 2. Exact return for a whole quantum mode

Take any twice differentiable real $z$ with $z=z'=0$ at both ends. Choose
$$
 \boxed{w=z''+Az.}
$$
For a solution $\psi_0$ of (1) with $j=0$ define
$$
 d_j=-\lambda j z/m,\qquad
 \psi_j(\tau,q)=
 e^{i(m d_j' q+\alpha_j)/\hbar_{\rm eff}}\psi_0(\tau,q-d_j),\quad
 \alpha_j'=\tfrac m2(A d_j^2-d_j'^2)+m S d_j,\quad \alpha_j(0)=0.
$$
Direct substitution cancels the spatial derivative terms. The coefficient of $q$ requires $m(d_j''+A d_j)=-\lambda j w$ and the constant requires the displayed phase derivative. These are the identities checked in [Echo.lean](Echo.lean). The calculation on rapidly decaying smooth states extends by density and unitarity to the oscillator Hilbert space. Equivalently, the common quadratic propagator transports every initial state and these translations and modulations are unitary. The branch propagators at $T$ differ only by the phases

```math
 \alpha_j(T)=\frac{\lambda^2 j^2}{2m}\int_0^T z w\,d\tau
                 -\lambda j\int_0^T z S\,d\tau . \tag{2}
```

Integration by parts used the vanishing endpoints. The joint evolution at $T$ factors into a common driven oscillator evolution and a memory-only diagonal unitary. Even a mixed oscillator state does not reduce memory coherence in this model. The oscillator **can** still carry information about $S$. It carries no final displacement or momentum difference between the $j$ branches for a fixed $S$.

The first term of (2) is a known phase proportional to $j^2$. Include its inverse in the fixed measurement basis. It depends on the total mass parameter and the programmed weight. The read assumes that correction is calibrated, at a potentially stringent precision. It is not a free physical implementation of a gate. The remaining phase per level in the convention $e^{-ij\phi}$ is

```math
 \phi=\frac{\lambda}{\hbar_{\rm eff}}\int_0^T zS\,d\tau .
```

The positive weight of the first model would not give such a return here. At zero initial displacement and momentum, the response to that weight is an integral against the strictly positive forward kernel of [Memory §3](../Memory/README.md). For $j\ne0$ the final displacement relative to $j=0$ cannot vanish.

Closed oscillator displacements leaving a phase on another system are well established. See for example [Uys et al., *Toward Spin Squeezing with Trapped Ions*, §IV](https://arxiv.org/pdf/1111.4792#page=9). The calculation here asks which force survives such a return on the specific expanding background.

## 3. Reject an unknown force without rejecting curvature

Use $s=V-1$, $h=s^4(1-s)^4$ and $`z=h(s-c_*)`$, with the product meaning $h$ times $`s-c_*`$. Choose

```math
 d_i=\int_0^T s^i h b\,d\tau,\quad
 a_i=\int_0^T s^i h g\,d\tau,\quad
 c_*=\frac{d_1}{d_0},\qquad R=a_1-c_*a_0 .
```

Then $\int z b=0$. The signed weight is autonomous on this prescribed background,
$$
 w=D z_{VV}+\tfrac12 D_V z_V+A z .
$$
It and its first derivative vanish at the endpoints. Both directions of its sign are necessary for the closed excursion. The [interval replay](results.txt) gives $`0<c_*<1`$, $|w|<1$ and

```math
 c_*\simeq0.4617925776876,\qquad
 4.20034\,10^{-6}<R<4.20035\,10^{-6},\qquad
 \int z w\,d\tau\simeq-1.298044920266\,10^{-5}.
```

Consequently $\phi=-\Omega K\epsilon^4 R$, independent of $\beta$, with $\Omega=\lambda/\hbar_{\rm eff}$. Choosing $\Omega\epsilon^4=2\pi/(3R)$ gives three orthogonal Fourier states in this model. With rational settings $c=0.46179258$, $\Omega\epsilon^4=498624$, $|\beta|\le1$, the angle error is below $2\cdot10^{-6}$ radians even before taking phase periodicity into account. The probability claim in the transcript assumes ideal removal of the $j^2$ phase for the *actual* programmed weight. Uncertainty in that phase or in the background lies outside that rounding check.

**The general criterion.** Suppose there are finitely many unknown amplitudes multiplying smooth known force profiles $b_i$ and one wanted profile $g$. An endpoint-returning linear test can remove all the nuisance amplitudes and keep the wanted one exactly when $g$ lies outside their real span on this interval. Necessity follows by linearity. For sufficiency choose $h>0$ on the interior with fourth-order endpoint zeros. Project $g$ onto the span in the inner product $`\int h f_1 f_2\,d\tau`$. If the residual is $r_g$, set $z=h r_g$. Then $\int z b_i=0$ and $\int z g=\int h r_g^2>0$. Use the same rule for $w$. The explicit polynomial construction above is a separate two-moment choice that suffices for the given functions. If the reader has an unknown force proportional to $g$, the underlying equation itself depends only on the sum of the two amplitudes. No choice of this weight can then tell which one supplied the signal.

## 4. Checks and the unresolved part

The [replay](check.py) uses $d\tau=dV/\sqrt D$. On every volume interval of width $l$, $\tau$ is enclosed by its starting value plus $[0,l]$ since $D>1$. Arb series compute the antiderivative through order 15 at the start and bound the order-16 remainder on the entire interval, including the uncertain $\tau$. Derivatives are taken after keeping two extra coefficients for $z_{VV}$. The first pass with 64 boxes encloses $`c_*`$. A second pass with that enclosure bounds $R$, the self-phase integral and the coupling. The rounded design is checked independently with 80 boxes, uniformly over $|\beta|\le1$. [Seven Lean statements](Echo.lean) verify algebraic implications in the return, cancellation, gain and indistinguishability arguments. Operator evolution and numerical enclosures are not machine-proved in Lean.

The initial pressure obstruction in [Memory §6](../Memory/README.md) concerns the original interaction with nonzero coupling at launch. This one has zero coupling at launch and nonzero pressure differences during the run. Those differences displace the quantum mode and later return it. The calculation says nothing about whether the same return works for an uncontrolled extra mode.

**What could break the proposal first?** Equation (2) needs the same quadratic oscillator in all branches. In the full system the volume, nonlinear strain response and other fields react. An $O(\epsilon^2)$ change of a coefficient may be small in the classical expansion and still matter after amplification by $\Omega$ of order $\epsilon^{-4}$. A stronger result must bound the reduced final state with those effects present, including the accuracy of the $j^2$ correction, or exhibit a failure that survives reprogramming of the weight. The success bound for this quadratic model cannot be attached to the nonlinear model.
