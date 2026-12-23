# The minimum power of the radius

**R50 · A two-sided estimate for an early local decision**  
[Derivation on the unit torus](Noise/README.md) · [Achievable experiment](Receiver.md) · [Guide](README.md)

## Question

Take the six evenly distributed standing waves with the momentum-only coherent displacement of the [receiver experiment](Receiver.md). Hide the fair sign at launch. Let a device interact with the wave within $|x|\le R$ during $0\le s\le0.6R$. Require that a decision with success at least $0.9991$ be possible from **that early record alone**. Processing and transport can take longer, with no new signal input. Side information correlated with the sign is excluded.

Under the vacuum preparation and ideal readout assumptions below, the infimum incident excess energy for this task grows as $R^{-4}$. The exponent holds even if both an early and a later reading are required, provided the early record must pass on its own. It would not follow for a device that can wait until the second window to infer the first answer.

## 1. Support puts a limit on any device

All wave data reaching the first record lie in the backward ball of radius $1.6R$ at launch. Independent auxiliary systems and causal processing can be included. For the distributed apparatus, all other sources in this cone are sign independent at launch. The upper bound uses equality of the local incident states for suitably chosen comparison signals. It does not assume a product vacuum across a sharp surface.

Change coordinates to the unit torus of the [local measurement lemma](Noise/README.md). The applicable ball radius there is $r=1.6R/(2\pi)\le1/4$. Its comparison displacement has zero mean and squared inverse-frequency norm

```math
 B_O\le P^2\,C_r/(1-e_r),\qquad
 C_r=\pi^3r^4/4,\qquad e_r=51r^4/[8(1-2r)^4].
```

It agrees with the original momentum displacement in the ball. Leave the field coordinate means zero and the common covariance unchanged. Hence the locally accessible Weyl states agree for each sign, and every decision using that local algebra has identical outcome probabilities in the comparison experiment. For a closed boundary, first enlarge the comparison ball and take the decreasing radius limit in the estimate.

The actual field preparation allows expansion before launch. For each nonzero mode let $T_k$ carry $(k\phi,\phi')$ from the initial flat segment at $b_i$ to $b=1$. The squared pair norm $Q$ is nonincreasing and
$$
 (b^4 Q)'=4b^3 b' k^2\phi^2\ge0.
$$
Consequently $`\|T_k^{-1}\|\le b_i^{-2}`$. Pull a comparison displacement $`(0,s'_k)`$ back to that segment. Its contribution to the exponent of the opposite-sign overlap is $`b_i^2\|T_k^{-1}(0,s'_k)\|^2/k`$, at most $`|s'_k|^2/(b_i^2 k)`$. This follows from the vacuum covariance $k/(2b_i^2)$ in these coordinates. Summation gives exponent $B\le B_O/b_i^2\le2B_O$. The pulled-back displacement is a legitimate coherent vector by this bound. A global unitary implementer relating instantaneous vacua at different times is unnecessary.

For equal priors the pure-state discrimination bound is $p\le(1+\sqrt{1-e^{-2B}})/2$. Thus a target $`p_*>1/2`$ requires $`B\ge b_-=-\log[4p_*(1-p_*)]/2`$. In units of $\omega_i$ the initial excess is $\mathcal E=P^2/2$, giving

```math
 \boxed{\displaystyle
 \frac{b_-(1-e_r)}{4 C_r}\le\mathcal E_{\min}(R)
 \le\frac{2048^2}{2R^4},\qquad p_*=0.9991.}
```

The upper side uses the first of the two [explicit writes](Receiver.md) and the specified [digitization](Counts/README.md). It only needs the early frozen coordinates. Those commute with the post-write generator because their momenta have dropped out. Delaying collection therefore does not add signal information. One may also transport the first packet immediately. The two readings fit the joint budget.

## 2. What the exponent means

Halving the radius multiplies the energy of this particular construction by 16. The lower and upper constants are far apart. Optimality of the exponent does not prove optimality of that exact factor at finite radii. The energy is that of the signal, excluding state preparation, the clock and network. In $H_0$ units multiply by $w$. The geometric and gravitational parameters are choices. Sending $R$ to zero in the classical family of [Clock](Clock.md) also requires increasing $N$ in the sufficient condition used there.

There is a strong failure of any universal interpretation. In the static problem an incident wave concentrated near the receiver changes the best scaling to $R^{-1}$ within the larger momentum-only coherent class. [The explicit profile and converse](Noise/README.md) give that result for a single local reading. The concentrated source sacrifices spatially uniform energy. No theorem here prices every possible observer or preparation.
