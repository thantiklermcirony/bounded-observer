# How much can a clock show before the opening?

**Daniel John Murray · The Bounded Observer · R197 · Finite readings**

[Guide](README.md) · [Interactive chart](index.html) · [Formal inequalities](Reading.lean) · [Replay](reading.py) · [Results](reading.txt)

The exact low-band theorem assumes infinitely precise agreement on a set with an accumulation point. Here are two finite experiments. The first needs a calibrated coupling. The second needs a bound on how the unobserved bare clock can vary. Free fitting can evade both kinds of inference.

## 1 · A finite upper limit even with arbitrary bare retuning

Let $w_a(p)=\sqrt{1+a^2p^2}$. At total momentum $P$ compare the proposed line $E=w_2(P)$ with the three outgoing particles

$$
 W=w_2(P-y-z)+w_1(y)+w_1(z).
$$

Use one input, a free continuum with measure $`dy\,dz`$, and a fixed square-integrable source of magnitude at least 0.30 on the square $[0,1.5]^2$. A plateau there with rapidly decreasing tails suffices. This specific calibration is part of the example. A different profile was used in the R196 numerical integration. Changing to normalized momentum measures requires rescaling the source. The energy kinematics is unchanged.

Write $\mu=\min W-E$. For $1.4\le P\le1.735$ the minimum occurs at $y=z=p$ with recoil $q=P-2p$ determined by $4q/w_2(q)=p/w_1(p)$. The two sides are strictly increasing in their own momenta. The minimizing $p$ increases with $P$ and $`1/2<p<1`$, by substitution at the ends. The first opening is $`P_*=1.723064542\ldots`$ from the equal-mass formula with $`z_*=2/(1+\sqrt2)`$ and $`P_*=(2+z_*/4)\sqrt{(1+z_*)/3}`$.

Take a disk of radius $1/2$ around the minimizing pair. On that disk the Hessian of $W$ is bounded below by $I/6$ from the two emitted particles alone, since $(1+1.5^2)^{-3/2}>1/6$. The recoil contributes a positive matrix of norm at most 8. The full Hessian is bounded above by $9 I$. On each ray from the minimum, $r/6\le\partial_r W\le9r$. Each ray covers the full energy range from the bottom through at least $h=1/48$ above it. The Jacobian $r/\partial_rW\ge1/9$ gives a lower bound on the coupling density throughout this interval,

$$
 \rho=2\pi(0.30)^2/9 .
$$

For a normalized port $b$, take $G=\langle b,(E+i\eta-H)^{-1}b\rangle$ and score $`A=-\eta\,\mathrm{Im}\,G`$. It lies in $[0,1]$ and includes the weight of any spectral atom exactly at $E$. Eliminating the complement yields

```math
 \frac{\mathrm{Im}\,(1/G)}{\eta}=1+X,\qquad
 X=\int\frac{|v|^2\,dy\,dz}{(W-E)^2+\eta^2}.
```

Writing $`Y=\mathrm{Re}\,(1/G)/\eta`$ gives $A=(1+X)/(Y^2+(1+X)^2)$. Any real choice of the bare energy must satisfy

$$
 A\le C(\mu,\eta)=\left[1+\frac{\rho}{\eta}
 \left(\arctan\frac{\mu+h}{\eta}-\arctan\frac{\mu}{\eta}\right)\right]^{-1}.
$$

Below threshold the atom weight is bounded by $[1+\rho h/(\mu(\mu+h))]^{-1}$. For $-h\le\mu\le0$ that limit is zero. Positive finite resolution leaves a nonzero possible signal.

| Momentum | Gap | Width 0.01 | Width 0.001 |
|---:|---:|---:|---:|
| 1.700 | +0.030146 | 0.556969 | 0.540208 |
| 1.720 | +0.004001 | 0.164665 | 0.072152 |
| First opening | 0 | 0.124105 | 0.010344 |
| 1.730 | −0.009050 | 0.090337 | 0.005373 |

Ceilings in the table are rounded up. **Location uncertainty** of at most $\epsilon$ in the probe energy replaces the ceiling by the larger of $C(\mu-\epsilon,\eta)$ and $C(\mu+\epsilon,\eta)$. This follows since the integral over a sliding interval of an even density decreasing away from its center is smallest at one extreme. At $P=1.72$, $\eta=0.001$ and $\epsilon=0.0005$ the larger ceiling is about 0.0815841. A lower experimental confidence bound above **0.082** would therefore reject the specified model. Other errors in coupling, momentum, mass, resolution and the estimated response must be covered separately. Passing under the ceiling does not establish a speed difference.

The [calculation](reading.txt) also integrates the actual disk directly. The rigorous bound can be conservative because it uses a uniform curvature estimate and ignores most of the available energies.

## 2 · An exact low interval and any finite list are different

Here is a separate scalar example with flat coupling density $0.09$ over a unit energy interval whose lower end is $u>0$ above a trial line. At the trial line the necessary bare shift is

$$
 I(u)=0.09\log(1+1/u).
$$

No bare shift analytic through $u=0$ agrees exactly with that function on an open positive interval reaching the same connected analytic region. Yet for any finite list of distinct positive $u$ there is an interpolating polynomial giving the correct answer at every point. Even uniform approximation on a compact interval away from zero is possible. For example use Taylor series for $\log(1+u)-\log u$ about the interval midpoint. The nearest singularity is farther from that midpoint than either endpoint. The finite list cannot establish analytic identity.

An independently known affine bare shift makes three equally spaced tests informative. Take $u=0.02,0.06,0.10$. If each eigenvalue misses the target by at most $\epsilon=0.002$, the required shift differs from $I(u)$ by at most

$$
 L(u)=\epsilon\left[1+\frac{0.09}{(u-\epsilon)(1+u-\epsilon)}\right],
$$

using the mean value theorem on $e+I(u-e)$ for energy error $|e|\le\epsilon$. The second difference of the required central values is 0.05277255, whereas $L_1+2L_2+L_3$ is only 0.02536261. No affine bare adjustment can fit all three within that error. This is a restriction on calibration, independent of the three-body numbers in section 1.

[Reading.lean](Reading.lean) verifies the scalar inequalities and propagation of errors. The density, integrals and numerical evaluations are analytical and computational. The [finite current test](Current.md) gives a different route when two polarizations mix.
