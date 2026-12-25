# A closed round trip that moves its carrier

**R173 · Classical recoil** · [Guide](README.md) · [Numerical checks](carriage.py) · [Numbers](carriage.txt) · [Smooth system](Smooth.md) · [Quantum system](Quantum.md)

This is a deliberately simple stress test. A pulse leaves one end of a free carriage, reaches the other end, changes type and returns. Everything inside is restored. If the system has zero total momentum, can the carriage have moved relative to an untouched reference?

## 1. An exact finite-mass answer in one dimension

Let $X$ be the carriage position, $y\in[0,L]$ the relative pulse position and $P,p$ their canonical momenta. Thus the carriage momentum is $P-p$. On branch $i$ assign

$$
 H_i=(P-p)^2/(2M)+c_i|p|,\qquad M,L,c_i>0 .
$$

At either wall exchange the two channel labels, reverse the relative direction and solve the same energy equation at unchanged $P$. Positions and time are continuous. This is an ideal reversible reflection rule for the two branches. The reduced map at the wall preserves the section variables $X,P,t,E$. In particular the one-form $`P\,dX+p\,dy-H\,dt`$ pulls back to $`P\,dX-E\,dt`$ from either side because $dy=0$ along the section. There is no uncompensated momentum or energy input. No microscopic wall, relativistic rigidity or free real-world conversion is asserted here.

Take fixed $E>P^2/(2M)$ and $|P|/M<\min c_i$ to avoid other branches. On the leg with sign $\sigma=+1,-1$, set $a=c_i-\sigma P/M$ and $e=E-P^2/(2M)$. Then

```math
 v=\sqrt{a^2+2e/M},\qquad p=\sigma\,2e/(a+v),\qquad
 \dot y=\sigma v,\qquad \dot X=(P-p)/M .
```

The leg takes time $L/v$. At zero total momentum, out in type one and back in type two, the displacement per length is

$$
 \boxed{\Delta X/L=\frac{c_1}{\sqrt{c_1^2+2E/M}}
 -\frac{c_2}{\sqrt{c_2^2+2E/M}}.}
$$

At the starting wall the second conversion restores the initial internal state. The displacement is zero exactly when $c_1=c_2$, by strict monotonicity in positive $c$. For $M=10,E=L=1,c_1=1,c_2=3$, it is approximately $-0.07620$. The time-reversed route moves the other way. The cycle exports no net momentum. An isolated reference, or a second copy run in reverse, can detect the displacement.

## 2. An exact connection to phase

At fixed $E,P$ form the reduced action $S=L\sum |p_i|$. Implicit differentiation on each flight gives

$$
 \partial_E S=T,\qquad -\partial_P S=\Delta X.
$$

Indeed $H_p=\dot y$ and $H_P=\dot X$. Integrating $dp/dP=-H_P/H_p$ at fixed energy along the flight gives minus the accumulated motion. The same result holds for a differentiable periodic family of smooth internal orbits by the first variation of the abbreviated action. Endpoint terms cancel on a closed orbit. On section maps any contact action must also be included. The [48 checks](carriage.txt) compare the two derivatives with direct dynamics, including nonzero $P$ and reversed routes.

This suggests a way to detect drift without an absolute position reference. If the reduced action appears as a coherent phase and can be compared at neighboring conserved momenta with the same energy, a change in its slope measures displacement. A phase comparison at fixed travel time uses the corresponding time action. Degeneracies, quantization, unresolved channel phases and failure to control the conserved momentum are experimental obstacles. The statement concerns derivatives of an action. A single closed clock record need not contain them.

## 3. Where the idealization matters

In the weak recoil limit the displacement divided by $LE/M$ tends to $1/c_2^2-1/c_1^2$. More generally, a packet carrying energy $e$ and momentum $`e\,p_i/\omega_i`$ for time $t_i$ gives a leading body displacement $-e B\sum_i t_i p_i/\omega_i$ for inverse inertia $B$. This assumes an unchanged leading carried energy, a common rest response, regular flight times, no additional current at the same order, and negligible or subtracted contact motion. At a common frequency the vanishing leading sum is the same cancellation as the first-order [closed phase test](Phases.md). A change in load at a wall can transfer a moment of energy. The simple finite formula above applies to its specified Hamiltonian.

[Einstein's 1906 discussion](https://sites.pitt.edu/~jdnorton/teaching/1632_Einstein_Almost_Everyone/notes/Einstein_1906_Emc2.pdf) connects the inertia of transported energy to center motion. [Ramos, Rubilar and Obukhov](https://arxiv.org/abs/1103.1654) illustrate why a material medium and field must be accounted for jointly. The [smooth three-particle calculation](Smooth.md) removes prescribed wall switches and the [quantum study](Quantum.md) distinguishes relative displacement from a change of labels. Both retain engineered dynamics. Their lesson is that forbidding closed translation is a genuine extra condition. The [bulk field example](Bulk.md) shows that even a perfectly fixed center may be balancing a conserved mass other than energy.
