[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R139/Rule/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# A threshold you can read from the resting body

[Formal identities](../../../../papers/signal-2026-12-25/Inside-R139/Rule/Rule.lean) · [Report](../../../../papers/signal-2026-12-25/Inside-R139/Rule/Rule-log.txt) · [Five models](../../../../papers/signal-2026-12-25/Inside-R139/Rule/check.py) · [Results](../../../../papers/signal-2026-12-25/Inside-R139/Rule/check.txt)

The conversion strength of a weak clock depends on how the body holds itself together. In the canonical units of this model, two independent calibrations predict which regime the mixed channel reaches.

* Measure the cubic vertex $\mu=V_{har}(0)$ from the mixed derivative of the weak-wave force. For two unit cosine inputs the sum-frequency source coefficient in the $h$ equation is $-\mu/2$. The input amplitude, field orientation and kinetic normalization must be calibrated.
* Measure the energy $E$ of a resting family of weak clocks and the inverse width $\alpha$ of its leading sech profile, then estimate $D=\lim_{\alpha\to0}E/\alpha$. With the stated width convention one can instead estimate $\alpha$ by $\sqrt{m^2-\Omega^2}$ under the indicated dispersion of the fundamental tail. A width in another convention would change the numerical constants.

For a leading sech clock of small amplitude with $m^2=8$ and a second field with squared mass 4, the answer is

$$
\rho^2=\frac{\mu^2 D}{64},\qquad
\boxed{\ \mu^2 D=16\ \text{ at the threshold.}\ }
$$

Here $\rho$ is the magnitude of the integrated coupling divided by $\pi$. Its sign can be changed by changing the phase convention. Below this product the limiting transport is uniformly bounded. At equality its finite-packet norm grows linearly. Above it there is an exponentially growing packet. These claims refer to the [mixed envelope equations](../Gain/README.md), with the [fixed-slow-time qualification](../Packets/README.md) when transferring their predictions to the fields. Growth of a norm does not say every packet grows.

## 1. Derivation and scope

Assume the two transverse fields vanish on the isolated clock and the normalized leading clock has the form

$$
h_0=\alpha H_0\mathrm{sech}(\alpha x)\sin(\Omega t)+O(\alpha^2),\qquad
\Omega^2=m^2-\alpha^2.
$$

Assume uniform localization and derivative control so that the remainder contributes $o(\alpha)$ to the energy. At a zero of the leading sine the kinetic integral gives $D=m^2 H_0^2$. At the mixed resonance $m k=2$. The resonant force supplies the factor $\mu H_0/2$ and the time derivative of the wave operator supplies $2k$. Thus $\rho=|\mu H_0|/(4k)$, proving the formula. The identical-field pair has $m k=4$ instead. The two thresholds coincide exactly when the magnitudes of the two vertices satisfy $|\lambda|=2|\mu|$. The R138 construction makes that choice. Other interactions can split them.

There is a wider reason to consider a sech profile. Suppose the scalar clock equation on its invariant branch is

$$
\Box h+m^2 h+b h^2+d h^3+O(h^4)=0 .
$$

For an expansion with leading term $\alpha H(X)\sin\tau$, $X=\alpha x$, $\tau=\Omega t$, the forced second-order correction in units of $\alpha^2$ is

$$
-bH^2/(2m^2)-bH^2\cos(2\tau)/(6m^2)
$$

up to fundamental harmonics. Cancellation at third order in the fundamental gives

$$
H''=H+C H^3,\qquad C=3d/4-5b^2/(6m^2).
$$

For a nonzero decaying solution, multiply by $H'$ to get $(H')^2=H^2+C H^4/2$. Thus $C<0$ and, up to a sign and translation, $`H=\sqrt{-2/C}\mathrm{sech}\, X`$. At $m^2=8$ this gives $D=-16/C$. The scalar expansion is related to the small-amplitude construction in [Hertzberg, Section II](https://arxiv.org/pdf/1003.3459#page=3). Cancellation of secular terms is a necessary condition in this expansion. It gives no general existence theorem for exact nonradiating periodic solutions. If $C=0$, the scaling itself may change.

## 2. Falsify the shortcut using exact clocks

Hold $g=1/8$ fixed. For any $F>0$ take a potential

$$
V_F=2(a+gr^2)^2+\frac{8}{F^2}\left[1-\cos\big(F(h+g(r^2+ar))\big)\right].
$$

All members have the same quadratic and cubic Taylor coefficients. They agree on the gaps, all nine resonance balances and their leading mixed responses. In the pure clock sector $Fh$ satisfies the very same sine-Gordon equation for every $F$. The rest frequency at any specified inverse width and the ratio between moving and resting rates are identical.

Yet the energy is $16\alpha/F^2$. The calibrated product is $16/F^2$ and $\rho=1/(2F)$. A single measurement of energy as well as width supplies the information that was missing from all the frequency balances. In this exact family $E/\alpha$ is independent of width. A single finite-amplitude reading would not establish that property for an unknown theory.

| $F$ | $E/\alpha$ | Envelope regime | Field response at $\alpha=1/32$ | Predicted limiting response |
|---:|---:|---|---:|---:|
| 0.50 | 64 | Above | 6.66736 | 6.64445 |
| 0.80 | 25 | Above | 1.47105 | 1.46929 |
| 1.00 | 16 | At threshold | 0.94091 | 0.94013 |
| 1.25 | 10.24 | Below | 0.65624 | 0.65583 |
| 2.00 | 4 | Below | 0.35575 | 0.35559 |

The calculation uses the same mixed packet and window with slow duration 12 throughout. On this background the two transverse force coefficients are $\lambda\sin(Fh)/F$ and $\mu\sin(Fh)/F$. Hence using the existing transverse solver with argument $g/F$ and $\kappa=0$ evaluates the exact first variation without changing the underlying calibrated $g$. The full nonlinear potentials are distinct. All rows are synthetic. A useful discriminating test would calibrate the vertex and clock separately before measuring the outgoing packet at several widths. If the product interval straddles 16, the regime is unresolved.
