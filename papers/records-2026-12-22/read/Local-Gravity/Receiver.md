[All studies](../../ORDER.md) · [Original source](../../collection/Local-Gravity/Receiver.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A reciprocal field model and an exact receiver

[Guide](README.md) · [Why feedback matters](Causality.md) · [Clock coefficient](Linear.md) · [One-bit phase](Ramsey.md) · [Checks](../../collection/Local-Gravity/checks.txt)

**An identification test.** Can a complete pair of local quantum wave equations on a *prescribed* geometry and a detector with back action reproduce the equal-mean effect? Yes. This gives a constructive realization in a simpler setting and a competing explanation for the same numbers. Observation of those numbers alone would not identify the gravitational source law.

## 1. A signal can arrive after the direct wave

Use exactly the expanding, balanced background of [Linear](Linear.md). Replace the source and controller perturbation by two canonically normalized massless quantum fields $\psi,B$ with an external nonnegative potential
$$
 V=\tfrac{\gamma}{2}\kappa(\tau,y)(\psi-B)^2,\qquad \gamma>0 .
$$
Here $\kappa$ is a nonzero smooth nonnegative function supported in the earlier windows and the unit ball. It is supplied, with its energy cost outside the model. There is no fluctuating Einstein equation. An independent idle field can carry the unused occupation. The equations are
$$
 D_0 B=\gamma\kappa(\psi-B),\qquad D_0\psi=-\gamma\kappa(\psi-B).
$$
Both directions of coupling are retained. The sum obeys a free wave equation and the difference has smooth nonnegative potential $2\gamma\kappa$. The joint propagator is causal and symmetric in the species in the sense of formal adjoints. The full fields commute at spacelike separation by the canonical commutator and uniqueness of the wave problem. This includes their incoming parts.

Use the same selected signal pair, with position profile $xf$ and remote conjugate profile, and a fixed independent regular Gaussian complement as in [Linear](Linear.md). In the classical unit position solution let $C=\psi-B$ with initial amplitude one on the plateau and $B$ initially zero with zero normal derivative. On the switch support $C=1+O(\gamma)$ uniformly for small $H,\gamma$, by the integral wave equation or smooth dependence about the constant solution at $\gamma=0$. Let $b$ be the exact $B$ response for this unit signal averaged with the normalized late inspection weight $w$ about time seven. By the interior kernel,

```math
 b=\gamma\int K_H\kappa C\,dV_0
 =\frac{\gamma H^3}{8\pi}\left[M+O(H+\gamma)\right],\qquad
 M=\int (7+\tau)\kappa(\tau,y)\,d\tau\,d^3y>0.
```

Thus $b>0$ at sufficiently small fixed positive $H,\gamma$. At $H=0$ the retarded massless cone from the receiver misses the **whole** switch support, so $b=0$ exactly for every $\gamma$. The source history inside the windows can be arbitrarily complicated in this flat-space statement.

For the quantum field, the same domain argument excludes the remote partner. Linearity of the **complete** equations gives

```math
 B[w]=xbQ+\sqrt\eta\,B_\perp[w].
```

The complementary operator is Gaussian and independent of $Q$, with finite variance $V_w$ at the chosen settings. The late reading contains incoming receiver noise. Omitting it would spoil the locality argument. Label weights here are converted to spacetime smear densities with the appropriate volume factor.

## 2. Give the detector its own degrees of freedom

Take a canonical memory $X,P$ with $[X,P]=i$ and no free evolution during the pulse. Initially it is independent, with centred Gaussian position variance $v>0$. For a smooth receiver of finite spatial width use the coupling in the interaction picture of the **joint** field equations,

```math
 \mathcal H(s)=P\,F_s,\qquad
 F_s=(xb)^{-1}\int w(s,z) B(s,z)\,d^3z .
```

The generator is in phase units. It includes the gain $1/(xb)$. The coupling can be confined to an arbitrarily small receiver tube. Since $P$ is conserved and the commutator $[F_s,F_t]$ is a scalar, the time-ordered evolution is exactly

```math
 U=e^{-i c_w P^2}e^{-iP F},\qquad
 F=B[w]/(xb),\quad c_w=\frac{1}{2i}\int_{s>t}[F_s,F_t]\,ds\,dt .
```

This follows by the Weyl relations on each momentum fibre of the pointer, first for a finite product of pulses and then by smearing limits. The scalar commutator is state independent. Apply the known inverse memory shear $e^{ic_wP^2}$ after the pulse or measure the correspondingly corrected pointer coordinate. The remaining map gives
$$
 X_{\rm out}=X+F,\qquad P_{\rm out}=P,\qquad
 B_{\rm out}(g)=B(g)+iP[F,B(g)]
$$
for field tests after the pulse. The last term is the detector's back action. It vanishes on spacelike separated complementary tests. The two incoming systems commuted and their outgoing algebras still commute with each other. This last check would fail in general if the detector were used to copy the field with no change in the conjugate variables. The field and memory are not assumed to remain in a product state.

The finite-width construction uses one shared pointer across the receiver, read only after the pulse. A strictly pointlike interpretation needs care. For a smooth time gate on the central timelike worldline, spatial mollification to that line gives a finite smeared two-point limit. The conormal covectors of a timelike curve are spacelike and the Hadamard singular covectors in each slot are null, so restriction in both slots exists. Equivalently, the smeared one-particle vectors are Cauchy by the mixed two-point limit. The unit response converges to the same point-inspection formula, nonzero for these settings. Thus the **shear-corrected** Weyl interaction converges strongly by the regular field representation and dominated convergence on pointer momentum fibres. The uncorrected $c_w$ need not have a finite point limit. This limit describes a calibrated operation. It supplies no finite energy bound for a point detector or for producing and undoing its self-interaction.

## 3. The same numbers, and an easier competing measurement

The pointer position obeys $X_{\rm out}=Q+Z$ in distribution, with independent normal noise of variance
$$
 w_N=v+\frac{\eta V_w}{x^2b^2},\qquad t=(1+2w_N)^{-1}.
$$
The following comparisons use the pure middle preparation and the fair endpoint mixture throughout. They are exact for this channel. The squared record is $X_{\rm out}^2-(1/2+w_N)$. It is calibrated for all three number inputs. A local rotation of the register after the pulse can apply the quadratic phase with area $2t$ and the phase offset of [Ramsey](Ramsey.md). From [Calibration](Calibration.md), the entire difference of the two densities in standardized position is the fourth Hermite term times $t^2$. Hence every fixed decision in standardized position has its ideal contrast multiplied by that factor.

| Decision on this receiver | Absolute difference of click probabilities |
|---|---:|
| Positive squared record after subtraction | $`0.241970725\ldots\,t^2`$ |
| Quadratic Ramsey phase with area $2t$ | $`0.200622091\ldots\,t^2`$ |
| Best single linear phase | $`0.270670566\ldots\,t^2`$ |
| Best position event from section 3 of [Calibration](Calibration.md) | $`0.350075038\ldots\,t^2`$ |

For the linear phase couple opposite register arms with $\pm\lambda/2$ to the position. The difference of the two characteristic functions at $\lambda$ is $-c^2 e^{-c/t}$ for $c=\lambda^2/4$, from integrating the position densities. Choose the final sign of the register to give a positive gap, half that magnitude. The maximum is $2e^{-2}t^2$ at $c=2t$. One may couple the opposite arms **directly** to $F_s$ instead of using the memory. The squared arm couplings agree, so the two time-ordering phases cancel without a calibrated shear. In that case set $v=0$ in the noise budget. The point limit concerns relative phases and field displacements, not the absolute self-energy.

For a fixed apparatus, Gaussian noise and gain must be measured independently. At fixed $H,\gamma,x$ the squared record approaches the ideal law as $\eta$ and $v$ tend to zero. Narrowing the memory raises its momentum variance to at least $1/(4v)$. At fixed $\eta$ and bounded $V_w$ away from zero, making the geometric tail arbitrarily small destroys contrast. The field contribution to $w_N$ grows like $\eta/(x^2\gamma^2H^6)$ when the small-parameter estimate in section 1 holds with bounded nonzero variance. A large gain does not remove that noise.

## 4. What this settles

This model contains a complete reciprocal quantum field channel, incoming fluctuations, a late receiver and its disturbance. It can copy the proposed limiting clock statistics without any dynamical response of geometry to a quantum state. That fact rules out using the contrast alone as evidence for quantum gravity or for a unique observer principle. A mechanism test must account for the actual carriers, switches and energy sources and exclude direct signal transfer. Replacing the externally held geometry and switches by a joint system subject to local gravitational constraints, while retaining this measurement law, remains open.

For related local field and probe constructions see [Fewster and Verch](https://arxiv.org/abs/1810.06512). For the underlying timelike restriction of Hadamard correlations see [Fewster's worldline analysis](https://arxiv.org/abs/gr-qc/9910060). The particular transfer coefficient, memory calibration and [signal-reversal comparison](Reversal.md) above are calculations in the stipulated models. Those references do not establish this apparatus or its experimental feasibility.
