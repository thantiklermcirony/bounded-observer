[All studies](../../ORDER.md) · [Original source](../../collection/Local-Gravity/Calibration.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Does a limit on the observer select a record?

[Guide](README.md) · [Independent field derivation](Record.md) · [Causal restriction](Locality.md) · [Replay](../../collection/Local-Gravity/checks.txt)

**Conditional answer.** If only the signal reaches the decision, the three calibration means and the smallest possible spread at the middle input select the *entire* limiting record law. Even a randomized quantum measurement cannot improve that spread. The hypothesis of minimum noise is consequential. The observation bound alone does not require nature to attain it.

## 1. A minimum and a uniqueness statement

Use signal occupation $n=0,1,2$ in the matched experiment. Require a real record $Y$ in units of the signed leading response for one excitation, with $\mathbb E_nY=n$. Here $Y$ denotes a normalized report. The idle species is excluded from the decision, including all indirect channels carrying its occupation. Alternatively one may hold it fixed and use the common central data before the exterior can arrive. The same apparatus must be used in all three cases.

Under the conditions of [Locality, sections 1–2](Locality.md) a signal-only record is described by one conditional probability kernel $K(dy|q)$ on the signal position. To see this for a real-valued measurement, slice its effects on rational half-lines with the common complement. Outside a common null set these are monotone, have limits zero and one at infinity and have their required right limits by normality. The resulting cumulative distributions define the kernel. The true set of accessible kernels may be smaller. No assumption that $q$ is measured exactly in the laboratory is needed.

Let $p_n$ be the three position densities, with $p_1=2q^2p_0$ and $p_2=(2q^2-1)^2p_0/2$. Write $r=q^2-1/2$. Then
$$
 rp_0=(p_1-p_0)/2,\qquad rp_1=p_2+(p_1-p_0)/2. \tag{1}
$$
The target $r$ itself has means $0,1,2$. Integrating $y-r$ against the right sides gives zero by calibration. With finite second moments one obtains the exact identities

```math
 \boxed{\mathrm{Var}_0 Y=\tfrac12+\mathbb E_0(Y-r)^2,\quad
 \mathrm{Var}_1 Y=\tfrac32+\mathbb E_1(Y-r)^2.} \tag{2}
```

Equivalently the cross terms in the two squared errors vanish. For the first identity only the first two calibration means are needed. Equality in either forces $Y=r$ almost surely under **all three** inputs, since the densities are mutually absolutely continuous. This also fixes the endpoint mixture by affinity. The lower limits are sharp as $\eta/x^2\to0$ by the central smear in section 3. At positive noise the ideal kernel can be inaccessible.

There is stability. If the excess variance over either bound tends to zero along a calibrated sequence, its probability of $|Y-r|>\epsilon$ vanishes under that input by Chebyshev. It vanishes under the other inputs by absolute continuity, splitting the likelihood ratio at a large constant and using the fixed integrable tail. Thus every fixed threshold probability tends to that of $r$. For mean errors $e_i=\mathbb E_iY-i$, the exact mean square deviations $\mathbb E_i(Y-r)^2$ at zero and one respectively are

```math
 \mathrm{Var}_0Y-\tfrac12+e_0^2-e_1+e_0,\qquad
 \mathrm{Var}_1Y-\tfrac32+e_1^2+e_1+e_0-2e_2 .
```

The conclusion persists when the calibration errors vanish. These identities allow a check against imperfect apparatus.

## 2. Let the idle field in and the optimum changes

At ideal position access to both species the record $1+(q^2-d^2)/2$ is calibrated on the same three inputs. At $n=1$ its variance is $3/4$, half the signal-only minimum. The information restriction matters even for a species that does no work in the central region. Its occupation is correlated with the preparation.

One can solve a different two-species design problem exactly. Minimize the average variance for $n=0,2$ subject to all three means. Let $A,B$ be their joint densities in that order, $M=(A+B)/2$, $L=(B-A)/(B+A)$, and $h=\mathbb E_M L^2$ with $`0<h<1`$. Set $L=0$ at common zeros. For any calibrated report,

```math
 \mathbb E_M[(Y-1)L]=1,\qquad
 \tfrac12(\mathrm{Var}_0Y+\mathrm{Var}_2Y)
 =h^{-1}-1+\mathbb E_M(Y-1-L/h)^2 .
```

By exchange symmetry $1+L/h$ has the required middle mean, and its endpoint means follow from the definitions. It uniquely minimizes the displayed objective almost surely. This bounded response is distinct from $r$. The hypotheses of the [bounded effect lemma](Mixtures.md) are absent here since calibration uses only three states.

## 3. A finite local measurement with a precise contrast

Use the local position smear $X=Q+\sqrt\nu Q'$ of [Locality, section 4](Locality.md), with independent vacuum $Q'$ and $\nu=\eta/x^2$. Measure
$$
 Y_\nu=X^2-(1+\nu)/2,\qquad z=\sqrt{2/(1+\nu)}X,\qquad t=1/(1+\nu).
$$
This is an ordinary local field measurement with classical postprocessing. It is calibrated for all three inputs and adds $(2n+1)\nu+\nu^2/2$ to the ideal variance. The normalized densities relative to standard normal $\phi(z)$ are
$$
 1,\quad 1+tH_2,\quad 1+2tH_2+\tfrac12 t^2H_4,\qquad
 H_2=z^2-1,\quad H_4=z^4-6z^2+3.
$$
This follows by conditioning the original vacuum position on its noisy observation. The conditional original standardized position has mean $`\sqrt t\,z`$ and variance $1-t$. The probabilities in $n=1$ and the fair endpoint mixture $c$ differ only in the fourth polynomial. For the positive sign, integrating $-t^2 H_4\phi/4$ over $|z|>1$ gives
$$
 \boxed{\Delta_{\rm sign}(\nu)=P_1(Y_\nu>0)-P_c(Y_\nu>0)=
 \frac{1}{\sqrt{2\pi e}(1+\nu)^2}.} \tag{3}
$$
The antiderivative uses $(\phi(z)(z^3-3z))'=-\phi(z)H_4(z)$. The *best* binary event for the two equal-mean preparations given this smear accepts $n=1$ on $`a<|z|<b`$ with $a=\sqrt{3-\sqrt6}$ and $b=\sqrt{3+\sqrt6}$. Its probability gap is $t^2\sqrt6(a\phi(a)+b\phi(b))/2$. Equal-prior success is half of one plus the gap.

The contrast for an initial smear follows from ordinary oscillator statistics. It is a positive control. A test of the gravitational coupling needs a second experiment in which the recorded bit comes from the two clocks, without first reading the signal, and with a demonstrated resolution and noise model. Equation (3) at finite $\nu$ describes the smear only. [Record](Record.md) gives the same limiting contrast for a distinct proposed field observable. A law adding extra gravity noise need not follow either finite-noise curve.
