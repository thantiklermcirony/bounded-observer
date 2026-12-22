[All studies](../../ORDER.md) · [Original source](../../collection/Local-Gravity/Patch.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can the central observer sample a random plateau?

[Guide](README.md) · [Matched data](Excess.md) · [Local information](Locality.md) · [Fluctuating record](Record.md)

Consider drawing the incoming position $q$ from its Born distribution, running the classical Einstein and scalar equations with plateau height $xq$, and subtracting half a unit of the leading response. This predicts a limiting record $q^2-1/2$. There are three separate questions. Is the draw available locally? Does each classical solution have the specified initial gravity? Can the observer approximate the prediction using a local measurement?

## 1. A counterexample with the same gravitational constraints

Use the compact plateau $f$ and radial conjugate test $b$ of [Excess, section 3](Excess.md), with $\int fb=1$. The distinguished signal oscillator has
$$
 Q_s=\widehat U_s(b)/x .
$$
Its definition uses the shell at radii 21 to 23. The [local algebra inclusion](Locality.md) bounds the information accessible to an observer by granting access to this variable. The inclusion runs in only one direction.

Choose two smooth radial bumps $h_1,h_2$ of disjoint closed supports strictly inside the region $b\ne0$, with $\int b h_i=1$. Displace a common centred Hadamard reference by either of the following sets of signal and idle Cauchy data, indexed by $\pm$, with future unit normal $N$.

```math
\begin{aligned}
 \psi_\pm&=xa(h_1\pm h_2),& N\psi_\pm&=0,\\
 d&=\sqrt2\,xf,& Nd&=\frac{\sqrt2\eta b}{x}
 \sqrt{1-\frac{x^4a^2(h_1'^2+h_2'^2)}{2\eta^2 b^2}} .
\end{aligned}
```

Primes are radial derivatives. Extend the fraction by zero outside the bump supports and choose $a>0$ small enough for the root to stay strictly positive. For zero means mix each displacement with its overall negative in equal proportions. The probes have zero displacement.

Under the two-state source law the initial excess density is exactly
$$
 \tfrac12\big(|\nabla\psi_\pm|^2+|\nabla d|^2+(Nd)^2\big)
 =x^2|\nabla f|^2+\eta^2 b^2/x^2 .
$$
The current vanishes since $Nd$ and $\nabla d$ have disjoint supports. Thus the two alternatives have precisely the initial constraint data of Excess. Even their full initial stresses agree with each other. A common short past for the pair is possible since the switches are off and the two signal disturbances remain disjoint for a short time. Until overlap, reversing the sign of just one disturbance preserves its stress.

The restrictions to the entire radius-20 input algebra coincide. The displacements there agree, and all complementary data there can be chosen the same. Yet $Q_s$ is shifted by $2a$ in the plus preparation and by zero in the minus preparation, with random overall sign for the centred mixtures. The two second moments differ by $4a^2$. A rule returning the distribution of $Q_s^2-1/2$ on all such states would distinguish inputs that agree on its whole causal past. This rules out a universal local prescription. The counterexample goes beyond the special product preparations in Excess.

## 2. A strict gap even in the product example

For the particular complementary vacua of [Locality, section 4](Locality.md), let $\nu=\eta/x^2>0$ and let $w$ denote the one or two selected positions accessible in the idealized test. A local effect has a conditional response $m(w)$ in the larger multiplication algebra of that chapter. For these preparations it has a version satisfying
$$
 |m(w)-m(\widetilde w)|\le
 \sqrt{1-\exp\big(-|w-\widetilde w|^2/(2\nu)\big)} . \tag{1}
$$

Indeed the second oscillator in each species has $Q'=q_0(j-b)$ and $P'=p_0^{\rm op}(\ell)$ with $f=\ell=1$ on the available ball. For any local position test $u$, the selected terms in the field are

```math
 (u,f)(xq+\sqrt\eta\, Q').
```

The remaining terms are independent of $q$. Local momentum tests contain no selected $P$ and the second momentum $P'$ is unchanged by translating $Q'$. Thus a translation of $Q'$ by $q/\sqrt\nu$ reproduces the entire dependence of the local generators on $q$. Conjugating by this translation fibre by fibre removes that dependence from the algebra, including its von Neumann closure. A single fixed effect can therefore be evaluated on translated second-oscillator vacua with all remaining factors common. Their squared overlap is $\exp(-|w-\widetilde w|^2/(2\nu))$. The pure-state trace distance gives (1).

For either ideal binary test in [Locality, section 3](Locality.md), use the two ideal densities $A,B$ there. Put $`\Delta=\int(B-A)_+>0`$ and let $\mu_\pm$ be the positive and negative parts of $`(B-A)\,dw`$ each divided by $\Delta$. Averaging (1) over the two probability measures gives

```math
 P_{\rm succ}\le \frac12+\frac{\Delta}{2}
 \iint\sqrt{1-e^{-|w-\widetilde w|^2/(2\nu)}}\,d\mu_+(w)\,d\mu_-(\widetilde w)
 <\frac12+\frac{\Delta}{2}.
```

This proves a strict gap from the respective ideal ceiling at every fixed positive $\nu$ for this choice of complement. For the signal-only bound the idle information must actually be excluded. In particular an exact signal-only record of $Q_s^2-1/2$ would allow the ideal signal likelihood test by thresholding, contradicting this gap. The bound does not assert optimality of any particular local smear.

## 3. Constraints apply to each classical draw

Inside the plateau every constant height with zero normal velocity costs zero initial signal energy. With the switch off, the central initial expansion is therefore $H$ for every draw. Extending these data to a compact signal $xqf$ costs $x^2q^2 f'^2/2$ at the outer taper. For $q^2>2$ this alone exceeds the original total excess density wherever $f'\ne0$. No positive idle contribution can restore the prescribed density there. Born laws of the number states have unbounded tails.

For $|q|\le M$ one may instead choose a common exterior load for this bounded family. Set

```math
 \psi=xqf,\qquad N\psi=0,\qquad
 d=x\sqrt{M^2-q^2}\,f,\qquad Nd=\sqrt2\,\eta b/x .
```

The excess density becomes $x^2 M^2 f'^2/2+\eta^2 b^2/x^2$ and the current is zero. The spherical constraint formula in [Excess](Excess.md) gives identical gravitational data for all the draws at this $M$. The original exterior is recovered at $M=\sqrt2$. Larger bounds change the exterior, which lies outside the domain needed for the central response. The idle field stays constant in that domain. These statements concern a family of classical initial data. A constant numerical offset applied after reading the clock does nothing to the stress in any member of the family.

## 4. A local estimator with the desired limit

Use the product preparations of section 2 and actually measure a central smooth unit-integral position smear,

```math
 X=\widehat U_s(j)/x=Q_s+\sqrt\nu\,Q'.
```

The independent vacuum noise $Q'$ has variance $1/2$. Fix either instrument. Let $Y_{\rm cl}(a)$ be its calculated classical central clock difference for plateau height $a$ at time seven, or the symmetric average in [Excess, section 4](Excess.md). Define
$$
 D=\frac{H^3x^2}{8\pi}(I-8.5E_0),\qquad
 \alpha=x^2/H,\qquad M=\alpha^{-1/4},\qquad
 X_M=\max(-M,\min(X,M)).
$$
Here $D$ is signed and nonzero by [Turning](../Clock-Tail/Turning.md). Apply the following fixed function to the local outcome,
$$
 \widehat R=\frac{Y_{\rm cl}(xX_M)}{D}-\frac{1+\nu}{2}.
$$
The subtraction calibrates the leading untruncated vacuum mean including local smear noise. It leaves finite clipping and propagation errors.

As $H,\alpha,\nu\to0$, the classical approximation is uniform because $\alpha M^2=\sqrt\alpha$. Its error obeys
$$
 \left|\frac{Y_{\rm cl}(xX_M)}{D}-X_M^2\right|
 \le C(H X_M^2+\alpha X_M^4).
$$
For occupations $0,1,2$ the eighth moments of $X$ are uniformly bounded for $\nu\le1$. Thus the right side tends to zero in mean square. Also $\mathbb E|X_M^2-X^2|^2\le\mathbb E X^8/M^4$. In the commuting position representation,

```math
 \mathbb E\big|(X^2-\nu/2)-Q_s^2\big|^2
 =2\nu\,\mathbb E Q_s^2+\nu^2/2.
```

Consequently $\widehat R$ tends in mean square to the [limiting record](Record.md) $Q_s^2-1/2$. For these continuous distributions, probabilities of threshold decisions converge as well.

The operational procedure uses one local smear and classical postprocessing. Interpreting the computed curve as the actual spacetime of that same trial would require additional dynamics. In particular a measurement at the centre cannot install its outcome across a spacelike initial plateau. Preparing such a correlated plateau in advance would require a causal preparation procedure and its own accounting of stress and measurement disturbance.
