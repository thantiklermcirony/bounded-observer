[All studies](../../ORDER.md) · [Original source](../../collection/Return-Field/Clock.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When the clock turns back, what keeps time?

[Guide](README.md) · [Oscillating solution](Repair.md) · [Check](../../collection/Return-Field/clock.py)

**The same scalar that bounds the error in the cosmic density is a local clock.** Its gradient is timelike throughout the example, including the instant the original phase stops. This result concerns an exact homogeneous solution. A functioning quantum device to measure it has yet to be supplied.

## 1. A local observable from first derivatives

The three spatial coordinates of $S=e^{-i\alpha}U$ have independent gradients everywhere locally on the spatial three-sphere. Use any regular target chart for the three. Their common kernel has a unique future unit timelike direction $n$ in this solution. In cosmic coordinates it is the comoving normal. A choice of time orientation is assumed. No preferred coordinates on the three-sphere or externally synchronized stations are required.

Within the first well take $\alpha=\mathrm{Arg}(\det U)/2$ and $v=n^\mu\partial_\mu\alpha$. Evaluate
$$
 e=(v^2+m^2\sin^2\alpha)/2,\quad H_e=\sqrt{A+2e/3},\quad
 b=e+\tfrac32 H_e\alpha v .
$$
All these quantities use the local field, its first derivatives, the metric and the calibrated law. The expanding branch and the curvature cancellation are essential for $H_e=H$. No readout of a fitted redshift enters this prescription. The square root does not choose a branch for an observer who has no reason to know whether the universe is expanding.

With $\epsilon=3\cdot10^{-7}$, [Repair §3](Repair.md) proves $b>0$ and
$$
 (3-8\epsilon)H\le -n^\mu\partial_\mu\log b\le(3+8\epsilon)H .
$$
The spatial derivative of $b$ vanishes by the solution, so $\nabla\log b$ is timelike. In particular $b$ works even at $v=0$ where $\dot e=0$ and $\alpha$ fails as a time coordinate. The pair consisting of $b$ and the three local $S$ coordinates has full differential rank throughout. This is a clock on a solution using derivatives of matter. Replacing a canonical configuration field with $b$ in a quantum constraint is a different operation and has not been assumed.

For two visits, $|\log(b_1/b_2)-3\log(a_2/a_1)|\le 8\epsilon\log(a_2/a_1)$ in time order. Independent additive errors bounded by $\eta$ in each log reading preserve their order when $\log(a_2/a_1)>2\eta/(3-8\epsilon)$. At relative precision about one part in a thousand, many cycles are indistinguishable while macroscopic expansion can still be ordered.

## 2. How many distinct turns can be told apart?

Use the positive angular velocity of $\psi$ in Repair §4. Its formula and the bounds on the first well give
$$
 (1-10^{-6})m<\dot\psi<(1+10^{-6})m .
$$
Define a turn marker as a fixed value of $\psi$ modulo $2\pi$. The number of such visits between $y=10600$ and today depends by at most one on endpoint conventions. The proper duration is bounded by the integrals for $A+C_\pm y^3$ with $C_\pm=C(1\pm0.00003)$. For either endpoint the integral is

```math
 \frac{2}{3\sqrt A}\left[
 \mathrm{arsinh}\,\sqrt{A/C_\pm}
 -\mathrm{arsinh}\,\sqrt{A/(C_\pm\,10600^3)}
 \right].
```

It lies between 28.531 and 28.534 ruler light-travel times by numerical evaluation. The looser rational bounds in [clock.py](../../collection/Return-Field/clock.py) suffice to place the number of visits strictly between $2^{38}$ and $2^{39}$. Thus a noiseless symbol naming **which** visit among the calibrated list needs at least 39 binary digits, and 39 suffice for an ideal encoded index. This is a capacity bound, not a constructed counter or an energy estimate.

For two consecutive occurrences of that marker the difference in log clock readings exceeds

```math
 (3-8\epsilon)\sqrt{A+C}\,
 \frac{2\pi}{(1+10^{-6})m}>6.35\cdot10^{-12}.
```

Here $H\ge H_{\rm today}=\sqrt{A+C}$ follows from $\dot H=-v^2$. Over the entire interval $0\le\log(b/e_0)<27.9$. A uniform 42-bit quantization of this range has cell width below that separation. Every visit at a fixed phase can therefore have a different code even without a running counter. The origin $e_0$ and the allowed range are supplied. The 42-bit example is an upper bound for uniform quantization, with no extra error or uncertainty in the parameters. Assigning correct visit indices would additionally require a calibrated list or a model accurate on that scale.

The construction distinguishes finite information from available information. Even a memory with enough bits needs sufficiently precise local measurements and knowledge of the law. We have not shown that either is affordable at this resolution.
