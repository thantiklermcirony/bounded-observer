# The physical price of deciding what to ask later

**Daniel John Murray · The Bounded Observer · R240 · Analytical manuscript for review**

[Guide](README.md) · [Numerical checks](memory.py) · [Transcript](memory.txt)

A station watches a scalar field oscillate. The field falls silent. Only then is the station told **which** earlier sign matters. Even perfect access to the subsequent local geometry can leave the station unable to answer. How much must it remember, and how much proper time must it have lived through?

Four results hold under the assumptions below.

* There are smooth sign records with exactly the same local gravitational and proper-time histories for all words. Keeping one chosen sign takes one bit. Choosing one sign after the record closes takes one bit per independent position, even for a perfect quantum memory.
* For this family, the Einstein constraints give a sharp duration bound involving a hyperbolic cosine. The observer's own memory energy enters the bound in a specified gravitating implementation.
* At finite absolute error the entire earlier scalar history can be archived in a number of **bits** linear in inverse error at fixed gravitational budget. A matching order lower bound survives access to every subsequent local derivative. A change of calibration reverses which of two field theories looks cheaper.

* A three-signal test separates a flat scalar with fixed gain from the entire specified paired-turn family even with a smooth time-dependent gain. The gap can survive one percent relative measurement error.

The question here is about the past. The R239 obstruction concerned correcting a future waveform from a distorted trace. The two tasks have different storage costs.

## 1 · A station that cannot read the signs from its geometry

Use $8\pi G_{\rm Newton}=c=1$, signature $+---$ and the expanding family

$$
 ds^2=e^{2\sigma(t,z)}(dt^2-dz^2)-t(dx^2+dw^2),\qquad
 u=\log t,\quad 0\le u\le L .
$$

The transverse periods are one. Include a free real scalar $\Phi$, a free clock scalar $y=\log t$ of kinetic coefficient $B>0$ and the stiff material of section 4 with coefficient $e>0$. The station remains at $z=0$ on a reflection-symmetric solution. Define $X(u)=\Phi(e^u,0)$ with $X(0)=0$. The Einstein constraints are

$$
 \sigma_t=(e+B/2-1/4)/t+\tfrac12 t(\Phi_t^2+\Phi_z^2),
 \qquad \sigma_z=t\Phi_t\Phi_z.
$$

Their compatibility follows from $\Phi_{tt}+t^{-1}\Phi_t-\Phi_{zz}=0$. In particular $\sigma_z(t,0)=0$ and the station is geodesic. Define $a=3/4+e+B/2$, $\sigma_i=\sigma(1,0)$ and the accumulated contribution of the signal to the conformal exponent,

$$
 G(u)=\tfrac12\int_0^u X'(s)^2 ds,\qquad
 H(u)=au+G(u),\qquad
 \sigma(e^u,0)=\sigma_i+H(u)-u .
$$

This is a local geometric budget. It is dimensionless in the chosen units and is not a global mass. Proper time satisfies $d\tau=e^{\sigma_i+H}du$. Normalize elapsed time and the change in the rate of area expansion by

$$
 \Pi=\dot u_i \Delta\tau=\int_0^L e^H du,\qquad
 R=\dot u_i/\dot u_f=e^{H(L)} ,
$$

where dots use station proper time. Both quantities can be read from the station's area clock and its proper clock.

**Realizability.** Every smooth $X$ vanishing near zero can be prescribed on this receiving line over any finite interval, with a subsequent silent interval if it vanishes near the end. For clarity take a longitudinal period larger than twice the observed range of $t-1$, with room for a smooth cutoff. Let $`v=\sqrt t\,\Phi`$. Add and halve two reflected initial data sets $v(1,z)=p(-z)$ and $v_t(1,z)=p'(-z)$ and their reflections. The resulting solution is even. The scaled trace at elapsed area time $r=t-1$ has the form $p(r)+(Kp)(r)$ with $K$ a smooth causal Volterra kernel on every finite triangle $0\le s\le r$.

One direct way to see this is to solve $v_{tt}-v_{zz}+v/(4t^2)=0$ with the velocity propagator

```math
 \tfrac12\mathbf1_{|s|<t-b} F\!\left(\frac{s^2-(t-b)^2}{4tb}\right),
 \qquad
 F(w)=\frac1\pi\int_0^1\frac{dx}{\sqrt{x(1-x)(1-wx)}} .
```

The integral has $F(0)=1$ and obeys $w(1-w)F''+(1-2w)F'-F/4=0$, by the binomial series near zero and continuation for $w<1$. Substitution checks the interior wave equation, the constant characteristic values remove the side terms, and the shrinking integration interval gives the initial velocity. The displacement propagator is the negative derivative in the initial time $b$. Integration by parts in the initial velocity term gives the direct $p(r)$ plus a kernel $-\tfrac12(\partial_b+\partial_s)F(w)$ at $b=1,t=1+r$. Its argument is nonpositive. The earlier restriction $r<1$ used for small-error approximation is unnecessary for existence. A bounded kernel on a triangle of length $T$ has iterated operator norms at most $(T\sup|k|)^j/j!$. Thus invert on the prescribed interval to obtain smooth $p$ with trace $`\sqrt t\,X(\log t)`$, extend through a silent guard and cut the launch off afterwards. Reflection cancels the integrated momentum constraint. These are prepared initial conditions, with no causal feedback from a later query to the launch.

For disjoint smooth pulses of either sign, the functions $G,H,\tau$ are identical for all choices of those signs. More is true on the line. All odd spatial derivatives of the even scalar vanish. The wave equation generates every even spatial derivative from time derivatives of the trace. In a pulse all these derivatives reverse together, and during a silent interval they all vanish. The constraints then give identical metric derivatives of every order there for all words. The histories elsewhere need not agree. The lower bounds below give the station no other worldlines, active probing, off-site archive or rereadable previous outputs. The query arrives during the silent guard.

## 2 · Exact cost of independently readable signs

Choose $n$ ordered disjoint read windows in the interval, of widths $w_i$ in $u$. Require that all $2^n$ sign words can be presented. Throughout window $i$ the corresponding signed value must be at least $A_i>0$ in magnitude. The signal starts and ends at zero. Let $S=\sum_i A_i$ and $`W=\sum_i w_i<L`$. The centers can be optimized.

$$
 \boxed{\displaystyle G(L)\ \ge\ \frac{2 S^2}{L-W}\quad
 \text{for at least one word}.}
$$

Indeed the alternating word requires changes of at least $A_1,A_1+A_2,\ldots,A_{n-1}+A_n,A_n$ in the gaps. Their total is $2S$. Cauchy–Schwarz on the gaps gives the claim. Conversely use a pulse for each window with plateau $A_i$ and two linear ramps of duration $A_i(L-W)/(2S)$ each, changing the sign of the entire pulse as requested. Every word has the same cost. Shorten the ramps slightly, leave silent gaps and smooth without lowering the plateaus. This realizes every strictly larger budget as an upper allowance. Equal amplitudes and zero-width windows give the sharp infimum $2n^2A^2/L$.

The windows protect timing uncertainty within them. An absolute measurement error below $A_i$ still permits a sign decision there. For equal amplitudes and adversarial noise at least $A$ on the value channel, the entire trace can be replaced by zero for this family. That impossibility assumes no additional noiseless sign-sensitive channel. The exact storage lower bound already holds without noise.

A single preassigned position needs two distinguishable states. If any position may be chosen **after** the last pulse, two different words stored in the same state would give identical answers for a position at which they differ. Thus $2^n$ distinct states are necessary, and one threshold bit at each window suffices. This lower bound is about random access to a word. The reader need only answer one question.

## 3 · A sharp proper-time inequality

The conformal factor increases during recording. A bound in area time alone misses this cost. Put

```math
 D=\int_0^L |X'|du,\qquad \vartheta(u)=\sqrt{2a}\int_0^u |X'|ds,
 \qquad \Theta=\vartheta(L)=\sqrt{2a}\,D.
```

Define $U=e^{H+\vartheta}$ and $V=e^{H-\vartheta}$. Both increase weakly, because $H'\pm\vartheta'=(|X'|/\sqrt2\pm\sqrt a)^2$. Their product of derivatives is an exact square,

$$
 U'V'=e^{2H}(G'-a)^2 .
$$

Integrating and using Cauchy–Schwarz gives

$$
 \boxed{(R-1-2a\Pi)^2
 =\left(\int_0^L e^H(G'-a)du\right)^2
 \le (R e^\Theta-1)(R e^{-\Theta}-1)
 = R^2+1-2R\cosh\Theta .}
$$

This is a Lorentzian interval identity followed by a length inequality. In the plane with coordinates $(U+V)/2,(U-V)/2$, the squared interval is $`dU\,dV`$. Those coordinates summarize the measured time and total variation. They add no physical dimensions to the model.

At fixed $R>1$ the allowed range has $\Theta\le\log R$ and

$$
 \frac{R-1-\sqrt{R^2+1-2R\cosh\Theta}}{2a}
 \le \Pi \le
 \frac{R-1+\sqrt{R^2+1-2R\cosh\Theta}}{2a}.
$$

**Sharpness for free final area.** For $0<\Theta<\log R$ set $P=R e^\Theta-1$, $Q=R e^{-\Theta}-1$. On $0\le s\le1$ use straight paths $U=1+sP,V=1+sQ$. Recover $Y=\sqrt{UV}=e^H$ and $\vartheta=\tfrac12\log(U/V)$. Choose either branch

$$
 \frac{du}{ds}=\frac{Y_s\mp\sqrt{PQ}}{2aY},\qquad
 \left|\frac{dX}{ds}\right|=\frac{\vartheta_s}{\sqrt{2a}} .
$$

Both give $u_s>0$ because $Y_s^2-PQ=Y^2\vartheta_s^2>0$. This identity also gives $H_u=a+X_u^2/2$. The elapsed times attain the two endpoints. At $\Theta=\log R$ take $Q=0$, giving the common limiting branch. At zero variation the original equations give $\Pi=(R-1)/a$. For sign words divide the accumulated variation into segments of lengths $A_i,A_i$ and climb and descend on each, with either sign. This fixes $D=2S$. The extrema refer to freely chosen sampling times and zero window widths. Finite windows and a prescribed $L$ can narrow the interval.

With smooth pulses these are limiting bounds. The piecewise profiles can be smoothed with short zero gaps and plateaus at the peaks, keeping the peak heights and converging in the norm of the first derivative in $L^2$. To preserve a fixed terminal $R$ in the strict interior, stretch the resulting time interval by a factor $b$ close to one. Its total exponent is $abL+G(L)/b$. At the limiting optimum its derivative at one is nonzero since $G'-a$ has fixed nonzero sign. Thus a nearby factor restores the endpoint. At the boundary $\Theta=\log R$ only constant absolute speed gives equality, so smoothing can require a slightly higher $R$.

Without a terminal rate constraint, use $`\sqrt{R^2+1-2R\cosh\Theta}<R-\cosh\Theta`$ for $\Theta>0$. The lower endpoint tends to its infimum as $R$ increases without bound. For a full alphabet of late signs the alternating word therefore requires

```math
 \boxed{\displaystyle
 \Pi > \frac{\cosh(2\sqrt{2a}\,S)-1}{2a}
      =\frac{\sinh^2(\sqrt{2a}\,S)}{a}.}
```

The lower endpoint approaches this value only with an increasingly large terminal change in clock rate. There is no assumption of free unbounded compression at finite stress. For a finite rate budget the stronger two-sided inequality applies. For example, set $`e_*+B/2=1/4`$ and $\kappa=0.01$ as in the memory model below. Eight independent signs of amplitude $0.08$ require $\Pi>1.9942$ for two available modes and $\Pi>1.0968$ for four. The examples use the shell sizes in the [transcript](memory.txt). Proper time itself always increases.

## 4 · An internal memory with an explicit energy law

For zero-error quantum reading, any two words disagree at some query, so an effect with probabilities zero and one puts their states on orthogonal supports. The memory needs Hilbert dimension at least $2^n$. For error probability at most $p<1/2$ per requested position, independently uniform bits instead require $\log_2 d\ge n[1-h_2(p)]$ for memory dimension $d$, with $h_2$ binary entropy. This is the [quantum random access bound of Nayak](https://arxiv.org/abs/quant-ph/9904093). Indeed each bit has mutual information at least $1-h_2(p)$ with the register by data processing and binary decoding. By the chain rule, independence and strong subadditivity, their sum is at most the mutual information of the whole word with the register, which is at most $\log_2 d$. There is no external correlated register available to the reader.

Use this concrete constitutive law to see when the energy matters. Supply $m\ge2$ equal internal oscillator modes at a material element and restrict the usable memory to **exactly** $q$ total excitations with zero-point costs included in the baseline. Its dimension is $d_q=\binom{m+q-1}{q}$ by counting occupations. Let

```math
 q_n=\min\{q:d_q\ge2^n\},\quad
 e=e_*+\kappa q,\quad
 a_n=\tfrac34+e_*+B/2+\kappa q_n,\qquad e_*,\kappa>0 .
```

The energy law is an input. In particular the excitation energy per particle is proportional to the material density in this example. A fixed proper oscillator frequency independent of density would give a different stress. The sharp zero-error proper-time infimum above applies with $a_n$ since the hyperbolic expression increases with $a$ by its power series. At fixed $m$ the required excitation grows at least as $`[(m-1)!\,2^n]^{1/(m-1)}-(m-1)`$. Conversely, allowing $m=2^n$ gives $q_n=1$. This is not a universal cost per bit.

### Check the writing mechanism

Use a future timelike vector density $j$, number current $j/\sqrt{-g}=n_d U_d$, potential $\phi$ and a unit internal amplitude $Z$ in that shell. On a $2^n$ dimensional subspace choose the ordinary two-level $\sigma_y$ on bit $i$, denoted by $J_i$, zero on the orthogonal complement. Choose smooth nonnegative clock weights $b_i(y)$ supported in the corresponding plateaus, each integrating to one. The apparatus density is

```math
 \mathcal L_d=j^a\left(\partial_a\phi+
 \tfrac i2[Z^\dagger\partial_aZ-(\partial_aZ^\dagger)Z]
 -Z^\dagger\mathcal A_a Z\right)
 -(e_*+\kappa q)\frac{g_{ab}j^aj^b}{\sqrt{-g}},
 \qquad
 \mathcal A=\sum_i\frac{\pi}{4A_i}J_i\,\Phi\, b_i(y)\,dy .
```

The clock controls an internal rotation that depends on the local scalar value. Start in the all-zero real basis state. The transport equation $ij^a\partial_aZ=j^a\mathcal A_a Z$ preserves reality and norm since $-iJ_i$ is real antisymmetric. Hence $Z^\dagger J_i Z=0$ and $Z^\dagger dZ=0$. Variation gives no source for the signal or clock on this sector. With $j^a=(1,0,0,0)$, $\phi=2e\log t$ the current is conserved, $n_d=e^{-\sigma}/t$ and $2en_d U_d^\flat=d\phi$. The trace-reversed material stress is $`2e\,dt^2/t^2`$, exactly the contribution used in section 1. The internal term does not depend explicitly on the metric.

For $X=\pm A_i$ on the support of the gate, factor $i$ finishes at $(|0\rangle\pm|1\rangle)/\sqrt2$. The two alternatives are orthogonal. An error bounded by $\eta$ in the integrated field reading gives wrong probability at most $(\pi\eta/(4A_i))^2$ for the ideal projective test. The observer can postpone the choice of factor to read. A single preassigned position can use one factor and one gate. No other sample need be stored.

This achieves the sharp zero-error dimension in the specified shell up to the shell multiplicity. The limit of short read windows allows unbounded control strengths. The implementation counts the material stress of a chosen shell and assumes engineered gates inside it, a prepared state, and an available terminal measurement. It does not bound the energy of control fabrication, the cost of resetting, storage outside that shell or disturbances off the real invariant sector. The matter and spacetime solution is classical with a finite unitary internal interpretation. It does not quantize the full system or establish stability of all coupled perturbations.

## 5 · An arbitrary earlier sample, with finite sensor precision

Now choose any earlier time after recording is over and request the real value to absolute tolerance $\epsilon>0$. Fix $L$ and a bound $`G(L)\le G_*`$. Write $s=u/L\in[0,1]$ and $`M=\sqrt{2G_*L}/\epsilon`$. There is a sharp **order** result for worst-case bits as $M$ grows.

**Lower bound.** For any integer $`n<M/2`$, choose a common amplitude just above $\epsilon$ and short windows in section 2. Answering within tolerance reveals all requested signs and needs at least $n$ bits. Thus even allowing arbitrary precision in the past sensor and the later local geometric data does not avoid a linear storage cost. If the time is specified beforehand, one sample needs only $O(\log(2+M))$ retained bits by rounding, since $|X|\le M\epsilon$.

**One-pass upper bound.** Here the digital algorithm assumes a known sampling clock and bounded input error $\epsilon/32$, including any digitization error. Its bit count is separate from the particular shell implementation in section 4. Choose $K$ the smallest power of two at least $\max(2,16M)$. Sample at ticks of size $K^{-2}$ including both endpoints. Between any two points of one tick the true change is at most $\epsilon/16$ by Cauchy–Schwarz, because $\int_0^1 |X_s|^2ds\le M^2\epsilon^2$.

Keep a level, initially zero, in units $d=\epsilon/4$. Whenever a sample differs from the level by at least $d$, step exactly once by $d$ toward that sample. Store the time and direction of this event. After a non-event the actual error is at most $9d/8$. At the next event, the true displacement from the old level lies between $7d/8$ and $11d/8$. The post-step error is thus at most $3d/8$. These statements follow by induction from the per-tick and input bounds. Successive event values differ by at least $d/2$, also true for the first event relative to zero.

Let $\Delta_i$ be consecutive event gaps in normalized time, including the initial gap, and $J$ the number of events. Applying Cauchy–Schwarz on every gap yields

$$
 \sum_{i=1}^J 1/\Delta_i\le64M^2,\qquad J\le8M .
$$

Simply writing each time in full could waste a logarithmic factor. Instead choose for event $i$ the least nonnegative depth $b_i$ with

```math
 1/(K\,2^{b_i})\le\tfrac14\min(\Delta_i,\Delta_{i+1}).
```

For the last event use only the preceding gap. The finest required depth is at most $\log_2 K$ since each gap is at least $1/(64M^2)$ for $M>0$. Round the time **down** to this grid. Its shift is less than a quarter of either neighboring gap. All shifts therefore change the replayed level at any instant by at most one step. The error including intra-tick movement is at most $19d/8=19\epsilon/32$. Rounding a query to a fine tick adds at most $\epsilon/16$. For $M=0$ simply return zero.

To count bits, record the nondecreasing coarse indices $\lfloor Ks_i\rfloor$ as differences in unary. The total length is at most $K+J$. Append the refinement depth in unary, the corresponding $b_i$ low-order bits and one direction bit per event. Since $\lceil\log_2 x\rceil\le x$ for $x\ge1$,

$$
 \sum_i b_i\le (8/K)\sum_i 1/\Delta_i\le32M .
$$

The total payload is at most $K+88M$ bits plus a logarithmic header for the event count. Only the most recent event needs an uncompressed pending timestamp during the scan. Tick counters and the live level also take logarithmic space. This proves $\Theta(M)$ retained bits for large $M$ under the specified sensor budget, using $O(M^2)$ samples. The construction does not demand real-valued storage with infinite precision.

The sampling order is also necessary **for passive value sampling alone** up to constants. In the all-zero transcript of a deterministic adaptive sampler taking $N$ samples there is a gap of length at least $1/(N+1)$. Insert a positive or negative tent there with height just above $\epsilon$, smoothed within the gap. Both respect the budget when $`N+1<M^2/4`$. Both have the same samples, incompatible answers at the peak, and identical geometry to one another. The all-zero scheduling argument does not cover a sampler that also uses a continuously observed energy monitor.

### Reconstructing the earlier incoming profile

For $e^L-1<1$ the kernel in section 1 has norm at most $1/16$ on the supremum norm. Indeed its prefactor after differentiation is $[(1-s)^2-(1+r)^2]/[8(1+r)]$, of magnitude at most $1/4$, and $F'(w)\le F'(0)=1/4$ on the triangle. Thus the inverse from the received $X$ to $p$ has norm at most $16\sqrt2/15$. The archived function before query rounding has error $19\epsilon/32$, leaving margin for inversion to absolute tolerance $\epsilon$. This counts retained bits, allowing subsequent numerical evaluation of the known inverse to sufficient precision. Conversely at the peaks in the sign construction, $|p-\sqrt t X|\le\sqrt2 A/15$ for equal height $A$. Choosing $A=2\epsilon$ gives even the earlier **launch** samples a linear lower bound for every $`n<M/4`$ with small enough windows. This distinguishes retrospective access to a past launch from correcting future samples in real time.

## 6 · Can the memory cost select the field dynamics?

Compare the preceding flat scalar with two undistorted angular signals in the scalar target

```math
 B\,dy^2+e^{-y}\sum_{\pm} f_\pm^2 d\theta_\pm^2,\qquad y=\log t .
```

Take equal radii and mirrored profiles $\theta_\pm=\theta(t\mp z)$ so the two fluxes balance. Set $`Z_0=\sqrt{2(f_+^2+f_-^2)}\,\theta`$ on the receiving line with a continuous lift. Use small amplitudes within a common angular chart. The angular fields solve their equations because $te^{-y}=1$ and their gradients are null. In the Einstein constraint their excess contribution is

$$
 G_{\rm turn}=\tfrac12\int_1^{e^L} (\partial_t Z_0)^2 dt.
$$

All comparisons subtract the same prepared clock and material background. The sign records in this model also have identical geometry across words because the moduli of the derivatives are the same. If the archive uses the coordinate value $Z_0$ as the standard, the optimal zero-window sign cost at equal amplitude $A$ is $2n^2 A^2/(e^L-1)$. Relative to the flat cost $2n^2 A^2/L$, its ratio is $L/(e^L-1)<1$.

Now calibrate the signal by its instantaneous kinetic length, with the same fixed normalization at launch, so the requested value is $X=e^{-u/2} Z_0$. For zero endpoint values,

$$
 G_{\rm turn}=\tfrac12\int_0^L (X'+X/2)^2du
 =G_{\rm flat}+\tfrac18\int_0^L X^2du .
$$

The ordering reverses. The lower envelope for $n$ arbitrary signs of equal magnitude at optimally placed instant windows is

```math
 G_{\rm turn,min}= n m A^2\coth\!\left(\frac{mL}{2n}\right),\qquad
 m=1/2.
```

To see this, insert a zero between consecutive opposite signs in the alternating word. Each of the $2n$ arcs must run between zero and magnitude at least $A$. The minimum of $\tfrac12\int(X'^2+m^2X^2)$ on an arc of length $d$ is attained by the normalized hyperbolic sine $A\sinh(mu)/\sinh(md)$ or its reverse, costing $m A^2\coth(md)/2$. This follows by integration by parts against a zero-endpoint variation. Convexity in $d$ gives equal arc lengths. Independent pulses with these profiles and their reflections attain the infimum after the same smoothing limit. The ratio to flat cost is $x\coth x>1$ with $x=L/(4n)$, approaching one as the number of positions grows.

This is a measurable distinction **conditional on a declared calibration**. No ranking of field laws follows from the ability to recall signs alone. The observer must specify what its sensor holds fixed. The proper-time formulas of section 3 use the flat trace cost and cannot be transferred unchanged to the kinetic-length angular comparison.


### Eliminate an unknown gain with three prepared signals

There is a stronger test using the shape of the recorded waveform and the expansion rate at two endpoints. It avoids assuming that the sensor gain is constant in the angular model. Take three runs on the **same area interval** $u_0\le u\le u_0+L$ with the same constitutive law, material energy and sensor. Subtract a blank of the same duration. The observable for a real trace $f$ is

```math
 Q[f]=\log(\dot u_{\rm start}/\dot u_{\rm end})_{\rm run}
      -\log(\dot u_{\rm start}/\dot u_{\rm end})_{\rm blank}.
```

This subtraction removes the term $aL$ even if the proper durations and initial rates differ. Use pulses beginning and ending at zero. In the flat candidate the actual field trace is $g(u)f(u)$. In the angular candidate the actual $Z_0$ is $g(u)f(u)$. Allow each candidate its own smooth positive gain law, fixed over all three runs. Separate the weight from the gain,

$$
 Q[f]=\tfrac12\int e^{-b u}[(g f)']^2du,\qquad
 b=0\ \text{for the flat scalar},\quad b=1\ \text{for the paired turns}.
$$

Here $u$ retains its absolute area origin. These formulas rely on reflection for the flat pulse and a known mirrored directional preparation for the angular pulses. The runs are compared by their measured input traces. They can require different launch preparation and should be kept in a common angular chart.

With $\Omega=\pi/L$, repeat the trace $f$ modulated by $\cos(\Omega(u-u_0))$ and $\sin(\Omega(u-u_0))$, calling the results $f_c,f_s$. The difference of the three readings removes the derivative of the gain. Write $w=e^{-bu/2}gf$.

```math
 \begin{aligned}
 Q[f_c]+Q[f_s]-Q[f]&=\tfrac12\Omega^2\int w^2du,\\
 Q[f]&=\tfrac12\int \big[(w')^2+b^2w^2/4\big]du .
 \end{aligned}
```

The first line follows by summing the two rotated squares. The second uses zero endpoints. The sine-series bound $\int(w')^2\ge\Omega^2\int w^2$ now gives a statistic for any nontrivial test,

$$
 \boxed{\displaystyle
 C[f]=\frac{2Q[f]}{Q[f_c]+Q[f_s]}-1
 \ \ge\ \frac{b^2}{8\Omega^2+b^2}.}
$$

This bound is the **exact infimum over shapes for every fixed smooth positive gain**, since $f=e^{bu/2}\sin(\Omega(u-u_0))/g(u)$ attains it. A shape can have a smooth extension on both sides of the measurement interval, taking $u_0>0$. If silent boundaries are required, compact smooth approximations approach the same infimum. The gain must remain finite and nonzero on the closed interval.

For the flat scalar with constant gain, a simple sine gives zero. **No smooth time-varying multiplicative gain in the angular model can replicate that triple of readings.** The minimum in the latter model is $L^2/(8\pi^2+L^2)$. A single low value rules it out under the preparation assumptions. A large value does not rule out the flat scalar with unknown gain. Finding the infimum experimentally could require many choices of shape.

For $L=2$ the gap is about $0.0482$. If every blank-subtracted $Q$ has a bounded relative error $\eta<1$, then $1+C$ is multiplied by a factor between $(1-\eta)/(1+\eta)$ and its reciprocal. The ideal flat sine and the entire angular class have disjoint reading intervals if $[(1+\eta)/(1-\eta)]^2<1+L^2/(8\pi^2+L^2)$. At this duration even 1% relative error meets the condition. This requires the indicated profiles to be reproduced exactly in the reported trace coordinate. Uncontrolled shape error, detector memory, independently changed gains, extra stress or inaccessible directional components can invalidate the comparison. No empirical field identification follows from this calculation.

## 7 · Reproduction and restrictions

Run **python -B memory.py** with NumPy. The [transcript](memory.txt) checks 32 equal-geometry histories, both extremal elapsed-time branches for several terminal rates, the curved-target arc energies, a one-pass encoder with bounded noise and decoding from its bit stream, shell dimensions, independent orthogonal record states and the three-trace statistic for six combinations of response and gain. The pulse check uses sixth powers of sine with finite endpoint regularity. The smooth history argument uses compact smooth approximants. Numeric examples test the formulas. The sharp bounds are analytical.

The local field equations, symmetry reduction, initial conditions, admissible observer, mark scale, calibration, memory spectrum and choice of post-record query are all inputs. The exact geodesic construction concerns a station seeing a prescribed signal and assumes a controllable shell. Observers with different modes, distributed storage, a different equation of state or access to the earlier trajectory through other agents need separate accounting.

