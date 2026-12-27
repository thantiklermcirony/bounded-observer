# A comparison that needs no fitted stiffness

**Daniel John Murray · The Bounded Observer · R240 · Conditional predictions and controls**

[Guide](README.md) · [Derivation](Cones.md) · [Spacetime geometry](Gravity.md) · [Independent calculations](test.py)

## 1 · What the background cannot tell us

Take an event with both null signals present. Work locally in the longitudinal frame where their magnitudes agree. The equalized total squared time gradient is $S=2|K_+K_-|>0$. The two signals have separate components and $Q=0$. The two laws

$$
 V_1(Q)=\sqrt{T(T-Q)},\qquad
 V_2(Q)=\sqrt{T(T-Q)-\eta Q^2},\qquad\eta>0
$$

give identical background waveforms, area growth, pressure, curvature and stored comparison for any such pulse sequence for which the solutions are admissible. A weak extra disturbance probes another derivative of the same action. The predicted difference can be stated without first fitting $a,T$ or either angular radius.

Use infinitesimal high-frequency disturbances in the local rest geometry. The probes must have wavelengths short compared with the variation scales of geometry and profiles and long compared with any microscopic cutoff. Treat measured speeds as wave-normal characteristic speeds in an orthonormal frame. A finite-band or finite-amplitude instrument requires additional estimates.

## 2 · What to measure

Let $R_i$ be the two transverse orthonormal Ricci components in the material axes. In the frame of the timelike clock measure $C=\sqrt{R_{\hat z\hat z}^2-R_{\hat0\hat z}^2}$. [Gravity](Gravity.md) shows $R_i=a L_i^2+bT$ and $C=bS$. This uses exactly the stated matter content and Einstein normalization. The clock contributes to the time component and has no spatial gradient in its own frame. Its contribution can also be subtracted as a tensor to recover the frame where the two signals balance. All speeds below use that balanced frame.

Measure a transverse wave travelling in direction $j$ with rod displacement polarized along axis $i\ne j$. Its squared speed $d_i$ is read from the uncoupled displacement in [Cones](Cones.md). At $Q=0$,

$$
 d_i=\frac{a L_i^2}{a L_i^2+bT},\qquad
 H=(1-d_i)R_i=bT .
$$

Thus each rod must give the same $H$. This avoids division by the difference of the two stretches and works even in exact transverse isotropy. It requires seeing the shear polarization. It does not require direct access to a mark's sign.

Let $r$ be the squared speed of the slower axial signal probe. Put $\mu=-4V''(0)S$ and $\nu=C/H=S/T$. The axial law gives $r=(1-\mu)/(1+\mu)$. The cone condition $-4T V''(0)\ge1$ of Selection gives the measurable inequality

$$
 0<\nu\le\frac{1-r}{1+r}<1 .
$$

**The selected square root requires equality on the left comparison**, equivalently

$$
 \boxed{\displaystyle r=\frac{(1-d_i)R_i-C}{(1-d_i)R_i+C}.}
$$

There are no fitted parameters on the right. With $C/H=1/2$ the predicted **squared** speed is $1/3$. For the second law above with $\eta=0.1$, one has $\mu=(1+4\eta)\nu=0.7$ and the prediction is $3/17$. Both have positive speeds here. The two background records remain identical.

The local meaning of the threshold can also be read off from stress. Subtract the clock and the canonical part of the rods. On the prepared solution the remaining coupled term has rest energy density $b(T+S)$, longitudinal pressure $b(S-T)$ and zero transverse pressures in the balanced frame. Hence $r$ equals longitudinal tension divided by energy density for the selected law. At the limiting load the tension vanishes. Ordinary stress inequalities alone would still allow $S>T$, where the axial characteristic has already failed.

## 3 · A second check, even without a curvature reading

Now propagate transversely **along** axis $i$ and measure the two squared speeds $x_1,x_2$ of the mixing between the rod polarized along that same axis and the signal combination parallel to the time gradient. These differ from the uncoupled shear used in the preceding section. The other signal combination is luminal. Substitution in the symbol gives

$$
 (x-d_i)((1+\mu)x-1)-(1-d_i)\nu x=0 .
$$

Consequently

$$
 2x_1x_2=d_i(1+r),\qquad
 \frac{2(x_1+x_2-d_i)}{1+r}-1=(1-d_i)\nu .
$$

The product holds for the full factored class. The second equation can be combined with curvature by replacing its right side with $C/R_i$. For the selected law the faster mixed mode is luminal and the slower one has squared speed $d_i(1+r)/2$. The full class can fail the first relation only by failing assumptions used to derive it, or through errors in measuring the inputs. A violation of the first relation would therefore be more serious than a violation confined to the extra luminal mode.

## 4 · Separate prediction from fit

1. Calibrate the axes, clock subtraction and balanced frame using independent measurements. Demand that both estimates of $H$ agree. Identify the modes by their polarization before examining the axial speed.
2. Use the shear and curvature data to predict an interval for $r$. Reserve the axial data to check this interval. For the speed-only test reserve the two mixed modes instead.
3. For positive intervals $C\in[C_-,C_+]$, $R_i\in[R_-,R_+]$ and $`0<d_-\le d_i\le d_+<1`$, put $H_-=(1-d_+)R_-$ and $H_+=(1-d_-)R_+$. The square-root prediction lies in

$$
 \left[\frac{H_--C_+}{H_-+C_+},\
       \frac{H_+-C_-}{H_++C_-}\right].
$$

Clip only to the physical range. An empty intersection with the measured axial interval excludes the joint prediction within these error bounds. If the interval for $C$ is inferred from nearly cancelling squares, propagate that uncertainty first. Equally, $d_i$ near one makes this inference poorly conditioned.

For example, using $R_i=2$, $d_i=0.5$ and $C=0.5$ with 1% relative error on $R_i,C$ and absolute error $0.005$ on $d_i$ gives a squared speed interval about $[0.320,0.347]$. A measurement near $3/17$ with absolute error $0.01$ separates the example laws at that precision. This is an illustrative error budget, without laboratory data.

## 5 · A success still leaves a choice

Set $T=1$ and take instead $V_3=\sqrt{1-Q-\eta Q^4}$. Every background and linear probe at $Q=0$ above agrees exactly with the selected law. At a nonzero bias, provided $V_3>0,V_3'<0$, the strict concavity of $V_3^2$ removes one generic luminal polarization. At balanced loads $(E,Z)$ the squared active speed is $(1-\chi Z)/(1+\chi E)$ with $\chi=2V_3''/V_3'$. The [numerical comparison](test.txt) gives specific predictions.

Even a finite list of biases cannot establish an unrestricted function outside the sampled region. For example one may keep $V^2=T(T-Q)$ on the measured interval and subtract a small positive multiple of the fourth power of the positive part of $`Q-q_*`$ above its upper endpoint $`q_*`$. This keeps the square concave and the tested derivatives fixed. It loses part of the uniform load range. The deduction of a single function depends on the interval-wide criterion in Selection.

Nothing in this protocol identifies a known particle, a measured cosmic background or an existing material realizing the setup. It is a way to challenge candidate dynamics if the ingredients are available.
