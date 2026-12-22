[All studies](../../ORDER.md) · [Original source](../../collection/Adaptation/Transfer.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Do the rotations survive in the full wave equations?

[Learning rule](Learn.md) · [Current equations](Geometry.md) · [Two-channel calibration](Merge.md) · [Interval calculations](../../collection/Adaptation/bounds.py) · [Log](../../collection/Adaptation/bounds.txt)

**Claim.** The cue, probe and answer operations in the [rotation argument](Learn.md) can be realized to absolute error below 0.005 in a local, dimensionless readout of finite-width waves, with gravitational response. The construction is classical. It is expensive and uses a specially prepared input sequence.

We give two realizations. The first specifies what arrives on two incoming light rays. The second specifies all pulses on one spacelike initial slice, with **identical initial stress and geometry for all sign choices** of a given format. They solve the same equations with different data. The smaller cost of the first construction cannot be transferred to the second.

## 1. Common pulse convention

A signed rotation about a given axis of angle $\alpha\ne0$ uses a pulse on an interval of length $\ell$,

```math
 q_0(\xi)=\frac{\alpha}{\ell}(1-\cos(2\pi\xi/\ell))\,e_{\rm axis},\qquad 0\le\xi\le\ell.
```

Its integral is $\alpha$, its peak magnitude is $2|\alpha|/\ell$ and its squared integral in the energy sense is $3\alpha^2/(2\ell)$. Pulses are disjoint, back to back, and joined to zero with zero first derivative. These profiles are $C^1$ as currents, sufficient for a classical solution. One can use smooth tapers arbitrarily close to the displayed ones, preserving area and the reference direction at the read. For example use a small smooth mollification of each extended pulse, move the pulses apart by the width added, and slightly rescale the peak or width. Strict error margins allow this variation on any of the stated finite runs. The quantitative bounds below are for the displayed profiles.

For identical blocks set $\ell=2|\alpha|$. Use the [five pulses](Learn.md) in order with $\delta=\pi/8,\ \beta=\pi/16$. A complete example has total absolute rotation area $J=\pi+2\beta+\delta=5\pi/4$ and duration $2J$. Read at the peak of the first positive reference pulse. The answer has not arrived. The ideal reference does not disturb the observed component and its return undoes the reference rotation. In both realizations, the output is obtained from the actual two current vectors. For a unit vector $`x_*`$ and a nonzero $x$,

```math
 |x/|x|-x_*|\le 2|x-x_*|.
```

Thus when the ideal memory and reference have unit norms the error in their normalized dot product is at most twice the sum of the two vector errors. The same argument works in the direct sum of two blocks with squared norm the mean of the block squares.

## 2. Incoming light rays

Use $T=1$, $r=-u\in[0,w]$, $w=10^{-4}$, $a=1+v/2=e^s$, $t=a+r/2$, $`p=\sqrt a\,P`$, $q=2aQ$. The exact equations become

```math
 p_s=q\times p+\frac r{4t}p+\frac{\sqrt a}{4t}q,\qquad
 q_r=\frac{q\times p}{\sqrt a}+\frac{2\sqrt a\,p-q}{4t}. \tag{1}
```

On $v=0$ take $p(r,0)=f(r)e_X$ with $0\le f\le1$, zero near the edges and one on the middle third. On $u=0$ prescribe $q(0,s)=q_0(s)$ with no input until $s=S=14$, then the pulses above. The signal memory thus enters separately from every cue and label. Initial currents on the two intersecting rays determine the group field by integration from their common corner and the metric by its null constraints. Equation (1) is a pair of characteristic integral equations. Iteration on small rectangles is contractive on bounded sets by local Lipschitz continuity. The bounds below permit continuation on any finite strip. All predictions below hold for any ray in the plateau, not just its leading edge. Future input data cannot affect an earlier collision.

**Uniform comparison.** Set $M=1.51,N=1.001,K=1$. As long as $|q|\le N$ and $|p|\le M$, the cross products drop out of each norm derivative. The remaining terms give

```math
 |p|\le e^{w/4}(1+N/2)<M,\qquad |q|\le K+wM/2<N .
```

For the first bound use $\int_0^\infty e^{-s}ds=1$ and $\int_0^\infty e^{-s/2}ds=2$. The second discards a nonpositive term. The strict inequalities close by continuation. Substitution in the second equation of (1) gives
$$
 |q(r,s)-q_0(s)|\le w C e^{-s/2},\qquad C=M(N+1/2)+N/4.
$$
Let $\bar p_s=q_0\times\bar p$ with the same starting value. The homogeneous evolution is a rotation, so perturbations accumulate by the integral of their norm without an exponential growth factor. Before $S$ the only incident signal is the small change from $q_0=0$. For the forcing term proportional to $q$ split the integral at $S$. For every later time
$$
 |p-\bar p|\le w(2MC+M/4)+\tfrac12Ne^{-S/2}+w C/4.
$$
The four contributions are the altered rotation, the $r$ term, the incident forcing after $S$, and the early induced wave. The [calculation](../../collection/Adaptation/bounds.txt) puts the readout error below 0.00314. This estimate is uniform in the sign history and the duration. It bounds deviations from the ideal response, including its eventual wrong signs.

**Energy.** On each ray $\sigma_s=(t/a)|q|^2$. Relative to the incoming value the integrated difference is bounded by
$$
 wN^2/2+2wC(N+K)<0.003.
$$
The log area growth from the start through $n$ complete rounds differs from $S+2nJ$ by at most $w/2$. The incident rise in $\sigma$ is $3nJ/4$. At the end of four rounds, the ratio of the local area clock rate to its initial rate along the chosen ray lies between $1.4429\times10^{-25}$ and $1.4461\times10^{-25}$. This is a ratio at two events measured by the local area-normal clocks, not travel time on a null path. It exposes a severe resource problem. Normalizing a tiny physical signal does not make it easy to measure.

For fixed pulse axes, small deviations of their time profiles that leave their areas unchanged implement the same ideal map. A total change $`\int |q_0-\tilde q_0|\,ds`$ in the driver changes the unit ideal memory by at most this amount. The same strip comparison applies if the new train retains its norm cap, delay and unit, correctly oriented peak reference.

## 3. All examples on a single initial slice

On $t=T=10^8$ choose the memory pulse $P_0$ in $[-w,0]$, $w=10^{-5}$, with a smooth plateau of unit height on the middle third pointing along $X$. Set $Q_0$ equal to the prescribed train starting at spatial position 1, with $v$ now the pulse coordinate. Set both currents to zero off their supports. Twelve rounds and an extra query fit below $L=100$.

Integrate $W_x=iW(P_0+Q_0)$ from a common initial frame at zero, and set $A_0=Q_0-P_0$. No boundary closure is required on the line. The constraints give $\sigma_x=2T(|Q_0|^2-|P_0|^2)$ and $\sigma_t=2T(|Q_0|^2+|P_0|^2)$. Initial stresses and gravitational data coincide across histories with the same envelopes and integration constant. The source encodes input signs in the directions without computing their product. The causal past of a read at $(u,v)$ meets the initial line on $[u,v]$ only.

Let $M$ bound both initial current magnitudes, here 1. They remain at most $M$. At $|P|=M$ the derivative of its norm along its ray is nonpositive if $|Q|\le M$, and conversely. Equivalently integrate both equations with their damping factors and take a common supremum. For $0\le u\le v$ there was no initial $P$, so $|P(u,v)|\le M(v-u)/(4T)$. Follow $Q$ inwards from $u=v$, using the global bound over the last width $w$. For $-w\le u\le0$ and $u\le v\le L$ this gives
$$
 |Q(u,v)-Q_0(v)|\le E_Q=M^2w+M^2 L^2/(8T)+M(L+w)/(2T).
$$
Compare $P$ on a memory ray to the rotation driven by $Q_0$ starting from $P_0(u)$. Rotations cannot magnify a difference. Including the interval before $v=0$ gives
$$
 E_P\le M(L+w)/(2T)+M(L+w)E_Q.
$$
For $M=1$ integrate the pointwise bound with $v$ instead of $L$ on the positive segment and the width bound on the negative segment,
$$
 E_P\le (L+w)/(2T)+w(L+w)+L^3/(24T)+(L^2/4+wL/2+w^2/2)/T .
$$
Then $2(E_P+E_Q)<0.004$. The estimate includes rotation of incoming signals by the memory, with sign-reversed, balanced and continued-training controls.

The price of the large initial area time is extreme. Between $v=0$ and the end of the twelfth complete example, $`\Delta\sigma=\int2t|Q|^2\,dv`$ exceeds seven billion. The incident squared integral is $12(3J/4)$, the change in it is at most $2LE_Q$, and $2T\le2t\le2T+L+w$. The comparison establishes a solution of the classical equations. It supplies no laboratory design or guarantee of a detectable quantum signal.

## 4. Two calibrated blocks

For the [two-block version](Merge.md) replace the identical $W$ blocks by independent $SU(2)$ blocks. The trace averages their squared currents. Both see the same area time and metric. In §2 use initial heights $\lambda_1,\lambda_2$ defined there, $M=1.82$ and the same $N,K,w$. Replace 1 by $\lambda_1$ in the bound on $|p|$. The two ideal plateau memories together have unit length in the root mean square norm. At a probe peak the two reference amplitudes are $1,\lambda_2/\lambda_1$, with combined norm $1/\lambda_1$. Multiply the reference error by $\lambda_1$ before the normalized comparison. The combined score error is below 0.00411.

In §3 take $M=1.31$, $L=45$, sufficient for four examples and the next read. The general bound using $L+w$ and the same reference normalization gives an error below 0.003. Initial stresses again agree for every choice of signs within this format. The formats have different energy costs. [Check the constants](../../collection/Adaptation/bounds.py)
