[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R108/Order.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# What survives when the clock cannot be trusted?

[Guide](README.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R108/index.html) · [One-bit transmitter](Coupled.md) · [Controls](../../../papers/observation-2026-12-24/Inside-R108/Joint/order.py) · [Output](../../../papers/observation-2026-12-24/Inside-R108/Joint/order.txt)

**Read in time order.** A ruler reads 10, then 8, then 12. Could inaccurate timestamps alone explain the dip in a flat homogeneous Einstein universe whose total source satisfies the null energy condition? No. A series 8, 10, 15 might be just as surprising on a calibrated clock. Without reliable timing the latter series can fit perfectly. The distinction can be made exact.

This question concerns the inverse problem for scale observations. The hardware clock in [the experiment](Coupled.md) has a specified law. Here the analyst allows alternative interpretations of the elapsed times. A broken hardware clock might also change the acquisition accuracy. The inverse theorem requires an independent bound on reading error.

## 1. The comparison class

Take a positive reading proportional to the scale $R$, with the same unknown positive gain at all epochs. Let $y_i=\log X_i$ and allow each log reading to be off by at most $\epsilon$. The time coordinate is comoving proper time. In the flat homogeneous Einstein class, with $6\pi G=1$, the two Friedmann equations give
$$
\rho=9H^2/4,\qquad \rho+P=-3\dot H/2,\qquad H=(\log R)^{\cdot}.
$$
See for instance [equations 4 and 5 here](https://arxiv.org/pdf/astro-ph/0501596#page=2), with matter contributions summed. The condition $\rho+P\ge0$ means precisely that $\log R$ is concave. Conversely any smooth concave function $u$ gives an admissible scale $R=e^u$ in this class. Use the displayed equations to define $\rho,P$. Differentiation gives $\dot\rho+3H(\rho+P)=0$, including when $H=0$. Negative pressure, both expansion and contraction, and an otherwise arbitrary total source are allowed. There is no requirement that a constructed rival contain the same hardware, vacuum, stiff field or equation of state.

## 2. Three observations with a bounded clock error

Write $r=(\tau_2-\tau_1)/(\tau_1-\tau_0)$ for positive separations. Define
$$
D(r)=\frac{r y_0+y_2}{1+r}-y_1.
$$
An admissible fit at that timing exists **exactly when** $D(r)\le2\epsilon$. Necessity follows because the weighted average of endpoint errors has magnitude at most $\epsilon$ and the middle error can contribute another $\epsilon$. For sufficiency lower both endpoints by $\epsilon$ and raise the middle by $\epsilon$. Their interpolating quadratic in proper time is concave because the second secant slope is at most the first. Use section 1, including the linear case at equality.

Allow $1/k\le r\le k$ with $k\ge1$. The derivative has the sign of $y_0-y_2$, so choose $r=k$ when $y_2\ge y_0$, otherwise $r=1/k$. Put $l=\min(y_0,y_2)$ and $h=\max(y_0,y_2)$. The exact least worst log error is

```math
\boxed{\epsilon_*(k)=\frac12\left[\frac{k l+h}{1+k}-y_1\right]_+ .}
```

Here $`[x]_+=\max(x,0)`$. This identifies the precise clock ratio required to save a fit. Put $a=y_1-l+2\epsilon$. If $a>0$, the smallest allowed $k$ is $\max(1,(h-y_1-2\epsilon)/a)$. If $a<0$ no positive timing works. If $a=0$ only $h=l$ permits a fit. This last case matters when an infimum requires a zero or infinite time ratio.

## 3. Any number of observations in order alone

Allow any strictly increasing times. For a nonempty finite sequence define

```math
L_i=\max_{j\le i} y_j,\quad R_i^*=\max_{j\ge i} y_j,\quad
d=\max_i\{\min(L_i,R_i^*)-y_i\}.
```

Then the **infimum** worst log error over the whole comparison class and all such clocks is exactly $d/2$. Prefix and suffix maxima compute it in linear time. In ordinary scale units the infimum multiplicative allowance is the square root of the largest ratio of the lower of two flanking readings to the intervening reading, with a floor of one.

For necessity, any concave history lies above the lower of two flanking values. Choose the flanks that attain the displayed maxima for each index. Allowing errors $\epsilon$ gives $d\le2\epsilon$.

For sufficiency, take $`z_i=\min(L_i,R_i^*)-d/2`$. Then $|z_i-y_i|\le d/2$. Up to a chosen global maximum of the record this adjusted sequence is nondecreasing, and after it nonincreasing. To make the construction explicit, choose a peak index $m$, perturb to $z_i-\delta |i-m|$ with any $\delta>0$ and call the perturbed values $b_i$. Use the smooth history
$$
u(t)=b_m-t^2,\qquad
t_i=\mathrm{sgn}(i-m)\sqrt{b_m-b_i}.
$$
These times are strictly increasing and $u(t_i)=b_i$. Translate and rescale time and the quadratic together if needed. Section 1 constructs the source. Sending $\delta$ to zero proves the result. A flat pair followed by a rise, such as $1,1,2$ in ordinary units, shows why exact attainment at the infimum cannot always be required. A concave history cannot have zero secant slope followed by a positive one.

There is even a scalar realization for this particular witness. In the displayed quadratic time units take $`\phi=\sqrt3\,t`$ and potential $V(\phi)=3\phi^2-3/2$. Then $\dot\phi^2=3$, $\rho=9t^2$ and $\ddot\phi+3H\dot\phi+V'(\phi)=0$. The potential can be negative near the turn. Other restrictions on matter or a demand for perpetual expansion change the question.

## 4. Put a stronger question on the wire

Replace just the sender observable in [the joint construction](Coupled.md). Set $k=2$ and $\Gamma=1001/1000$, $\epsilon=\log\Gamma$. For positive bins let $L=\min(X_0,X_2)$, $U=\max(X_0,X_2)$. Set the sign to positive when
$$
1000^6 L^2 U > 1001^6 X_1^3 .
$$
Choose negative on all other inputs. This is precisely $D_{\min}>2\epsilon$. The common gain cancels. A second option for the order-only test is $1000^2 L>1001^2 X_1$. Pick one question before preparation. The local predicate changes, so these are separate devices or settings. All energy, derivative, timing and parity arguments use just the norm and sign structure of the observable at the sending port. They survive this change. The actual loaded metric may depend on the choice of question. The estimates are uniform over the three choices.

If the actual scale is in the flat comparison class, the timing is within the specified allowance and the stated measurement accuracy holds, the test cannot reject it. The acquisition and transmission estimates bound the chance of a false positive by $10^{-8}$ on the allowed smooth histories with the same clock and apparatus bounds. They give no noise guarantee for arbitrary hardware faults or unbounded gains. The geometric inverse result itself uses no waveguide model.

**A nonempty band of guaranteed detections.** In the unloaded B template put $a=|w|$. For the ratio-two test the minimum log gap is
$$
D_{\min}=\frac1{18}\log
\frac{(1+(v-a)^2)^2(1+(v+a)^2)}{(1+a^2)^3}.
$$
For $0\le a\le5/4$ it increases with $v$ and at $v=2$ decreases with $a$. Indeed $(2-a)/(1+(2-a)^2)\ge2/5$, while $(2+a)/(1+(2+a)^2)\le1/2$. Differentiating the logarithm gives the stated sign. At $a=5/4,v=2$ the gap is greater than 0.028. For order alone the limiting gap for $a\le0.9$ is at least $\log(2.21/1.81)/6>0.033$. The acquisition error including clock delay and geometry shift is below 0.00025 in each log reading outside the stated bad event. Either gap loses at most 0.0005. Both still exceed $2\log\Gamma$. Each corresponding device therefore rejects the specified flat class with probability above $1-10^{-8}$ on its indicated B band.

**A failure to keep.** At $v=2,w=1.5$ the template passes the equal-time rejection threshold but fails to reject for $k=2$. Its three readings rise in order. A different interval ratio and a concave history can fit them. At $w=3,v=2$ even equality of the intervals permits a fit. In both cases the first device can still correctly pick B over the restricted stiff E template. Recovering a family label and eliminating all alternative sources are distinct scientific achievements.

Curvature, changing gains, anisotropy, inhomogeneous lines of sight and violations of the stress condition are outside this exclusion. The result gives a test on calibrated local scale readings. An observed redshift series would need its own conversion and noise model before use. No measured violation is claimed.
