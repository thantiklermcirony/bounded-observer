# Reading two masses from the shape of a photon spectrum

[Try two rulers](../Demo/backwards.html) · [Formal inversion](../Inverse/Inverse.lean) · [R93 overview](../README.md) · [Replay](check.py) · [Checked values](results.txt)

Imagine plotting photon counts per unit energy. Draw a horizontal line across the peak. **The two crossings obey a mass relation even if we have no formula for the strength of the decay.** A second horizontal line can then determine both masses. The condition is that the squared amplitude depends only on the invariant mass of the photon pair. Exchange symmetry alone gives a counterexample.

This is a prediction for a hypothetical three-body decay in its rest frame. It assumes ordinary relativistic phase space and an unbiased spectrum. There is no detection claim.

## The mirror

Let a spinless parent of mass $M=m+\Delta$ decay to a daughter of mass $m>0$ and two photons of energies $E,F$. Take $\Delta>0$ and $c_{\rm light}=1$. Use positive timelike invariant mass squared here. If the photon opening angle is $\theta$, momentum conservation gives

$$
u=\frac{M^2-m^2}{2M},\qquad
s=(k+k')^2=2EF(1-\cos\theta)=2M(E+F-u).
$$

The daughter energy is $R=\sqrt{m^2+E^2+F^2+2EF\cos\theta}$. After momentum conservation and angular orientation integration the remaining phase-space factor is proportional to $`EF\,dE\,dF\,d\cos\theta\,\delta(M-E-F-R)/R`$. The absolute derivative of $R$ with respect to $\cos\theta$ is $EF/R$, so the two-energy measure is flat. From $0\le s\le 4EF$ and positive daughter energy, the interior is

```math
0<E<u,\qquad u-E<F<T(E),\qquad
T(E)=\frac{u-E}{1-2E/M}.
```

Indeed the recoil system against either photon has invariant mass at least $m$, giving the individual bound $`u<M/2`$. Over the strip above $F\le u$, so $M-E-F>0$ automatically. The normalization absorbs both the identical-photon factor and the choice to count one random photon or both.

Assume the spin-summed squared amplitude is $W(s)\ge0$, integrable on $[0,\Delta^2]$ with positive integral. For instance a scalar coupling to $F_{\mu\nu}F^{\mu\nu}$ gives $s^2$ times a constant, and a form factor depending on $s$ alone can change that weight. At fixed $E$, $dF=ds/(2M)$. The **count density per unit linear energy** is

```math
H(E)=\frac{C}{2M}\int_0^{Q(E)}W(s)\,ds,\qquad
Q(E)=2M[E+T(E)-u]=4ET(E),
```

where $C>0$ is constant. The two photons used to define $T$ are back to back at the boundary. Two equal-height crossings of the marginal spectrum need not be photons from the same event.

The identity

$$
\boxed{(M-2E)(M-2T(E))=m^2}
$$

makes $T$ a decreasing involution exchanging $0$ and $u$. Since $Q(T(E))=Q(E)$, **$H(T(E))=H(E)$**. Set $c=\Delta/2$. The only fixed point is $c$, and

$$
\Delta^2-Q(E)=\frac{4M(E-c)^2}{M-2E}.
$$

Thus $Q$ rises to $\Delta^2$ and falls again. The largest height occurs at $c$. It occurs **only** there if every interval ending at $\Delta^2$ carries positive integrated weight. Losing support near that end produces a flat top. If every open subinterval carries positive weight, both flanks are strictly monotone. The conclusion concerns counts per $dE$. Multiplying by $E$ to count per $d\log E$ or to measure energy flux can move the peak.

There is a simple geometric picture. Write $\omega=u+s/(2M)$. At given $s$ with nonzero rate, $F=\omega-E$ and $E$ is uniform on

$$
\left[\frac{\omega-\sqrt{\omega^2-s}}2,\ \frac{\omega+\sqrt{\omega^2-s}}2\right].
$$

These intervals shrink inside one another down to $c$. The unknown weight changes how much each interval contributes. The two ends of an interval belong to precisely the same collection of larger intervals. Recording both photons would also allow a test of this conditional uniformity.

## What can be recovered

For each of two different horizontal levels with unique left and right crossings $E_i^-, E_i^+$, set $p_i=E_i^-+E_i^+$ and $q_i=E_i^- E_i^+$. Every such pair must lie on a common straight line,

$$
p_i=u+\frac{2q_i}{M},\qquad
\boxed{M=\frac{2(q_2-q_1)}{p_2-p_1},\quad
u=p_1-\frac{2q_1}{M},\quad m=\sqrt{M(M-2u)},\quad \Delta=M-m.}
$$

Distinct levels give distinct $q_i$ because $4q_i=Q(E_i^-)$. A unique peak supplies the pair $(c,c)$ if desired. Further levels test the line and its physical domain $`0<2u<M`$. A flat segment offers many crossings at one height, so omit that height or use the outermost crossings of the whole superlevel set. If support extends to $s=0$ and the peak is unique, the endpoint and the peak alone give $m/M=u/c-1$.

If all photon energies are multiplied by the same unknown factor $b>0$, this procedure returns $bM,bm,b\Delta$. The ratios survive. An independent energy or redshift reference is needed for source masses. A spread of redshifts, direction-dependent Doppler shifts, backgrounds, event selection and detector response can spoil the mirror. In the small-recoil regime $\Delta/M\ll1$, differences of the pair sums are tiny, so the absolute mass inference is poorly conditioned. The limit $m=0$ is excluded because the upper boundary then becomes constant.

Within the postulated class the shape even determines $C W(s)$. On either open flank, at almost every $s=Q(E)$, it equals $2M H'(E)/Q'(E)$. Differentiating noisy data would require a separate error analysis.

## A test that avoids estimating the height

With masses known in the same energy units, define $x=\log[(M-2E)/m]$. The partner corresponds to $-x$ and the Jacobian is $|dE/dx|=m e^x/2$. A random photon has density in $x$ proportional to $e^x$ times an even function. Consequently

$$
\boxed{\Pr(x>0\mid |x|=r)=\frac{1}{1+e^{-2r}},\qquad
\left\langle\frac{m^2}{(M-2E)^2}\right\rangle=1 .}
$$

The first equality holds almost everywhere with positive density. The second follows by reversing $x$ under the integral. The lower-energy side has more counts at equal absolute $x$ because its energy interval is wider. For one randomly chosen photon per independent decay, conditional on the observed magnitudes, the sides are independent binary trials with known individual probabilities. Counting both photons as independent would misstate the uncertainty. If masses are fitted from these data, use separate test events or account for the fit.

## How exchange symmetry breaks the prediction

Consider instead the weight

$$
W_\xi(E,F)=s^2\left[1+\xi\frac{(E-F)^2}{M^2}\right]^2,\qquad \xi>0.
$$

To realize this weight, multiply the same gauge-invariant two-photon amplitude by the factor in brackets. If $P$ is the parent momentum then $(E-F)^2/M^2=[P\cdot(k-k')]^2/M^4$ is a Lorentz scalar, symmetric under photon exchange. It is polynomial in momenta and consistent with a derivative contact interaction.

Put $L=\Delta^2$ and $D(E,s)=2E-u-s/(2M)=E-F$. The integral for $H_\xi$ now includes the explicit $E$ dependence. At $E=c$, $Q'=0$ but $D=(L-s)/(2M)$. Differentiating gives

$$
H_\xi'(c)=\frac{2C\xi}{M^4}\left(\frac{L^4}{12}+\frac{\xi L^6}{240M^2}\right)>0.
$$

In fact for any partners $E_+>E_-$, the two squared differences at a common integration point obey

```math
D(E_+,s)^2-D(E_-,s)^2=\frac{2(E_+-E_-)}{M}(Q-s)>0
\quad (0<s<Q).
```

Every interior partner on the high side is brighter. All global maxima are above $c$. At $M=1$, $m=0.4$, $\xi=20$ the [direct energy integral](results.txt) gives $H_\xi(0.32)/H_\xi(0.30)=1.180133$ and $H_\xi(0.32)/H_\xi(T(0.32))=1.332458$.

## The converse also fails

Even a perfect match to the entire spectrum cannot prove that the amplitude used $s$ alone. Use dimensionless $e=E/M$, $f=F/M$, $t=s/M^2=2(e+f-u/M)$ and $v=4ef-t$. Here $0\le t,v\le1$. Form a different symmetric weight

$$
\widetilde W=t^2+\frac{1}{256}\partial_e\partial_f(t^4v^2).
$$

The mixed derivative is $t^2 h$, where

$$
h=48v^2+16tv(v_e+v_f)+t^2(2v_e v_f+8v).
$$

Since $|v_e|,|v_f|\le2$, $|h|\le128$ and the weight is nonnegative. It can use the real symmetric form factor $\sqrt{1+h/256}$. At fixed $t$ the quantity $v$ varies with energy sharing. Yet integration in $f$ removes the extra term exactly. Its primitive $\partial_e(t^4v^2)$ vanishes at the lower boundary $t=0$ and at the upper boundary $v=0$. Exchange symmetry guarantees the same result for the other marginal.

The mirror is therefore a falsifiable restriction on a class of decay laws. The mass inference is conditional on that class or on an independently justified mirror. Coincidence of one-photon spectra leaves real freedom in how energy is shared within each decay.

The [edge calculation](../Edges/README.md) gives a different inverse that survives the shifted-peak example and shows exactly which paired data suffice beyond both models.

Run **python -B check.py** with the Python standard library. The replay uses exact fractions for inversion, integrates directly in the unobserved photon energy, and tests the two counterexamples. These are calculations on specified models.
