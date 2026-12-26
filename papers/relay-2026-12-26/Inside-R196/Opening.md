# The first exit opens earlier than equal sharing predicts

**Daniel John Murray · The Bounded Observer · R196 · Optimized threshold**

[Guide](README.md) · [Speed test](Transport.md) · [Lean algebra](Opening.lean) · [Numerical search](opening.py) · [Results](opening.txt) · [Interactive calculation](index.html)

At total momentum **1.8**, equal sharing puts the three-particle channel 0.1581 above the proposed clock line. The optimal distribution puts it 0.1000 **below**. A clock with the coupling in the worked example would already have lost its sharp reading where the simpler test still sees no difficulty.

Threshold analysis by minimizing final energy is established. See [Mattingly, Jacobson and Liberati](https://arxiv.org/abs/hep-ph/0211466) on threshold configurations and asymmetric momentum sharing. Here we solve the specific three-particle problem used to test [Transport](Transport.md) and then check what happens to the clock at the endpoint itself.

## 1 · Exact threshold

Use zero drift, or subtract a common linear drift since total momentum is fixed. The incoming particle and its recoil have rest energy $M>0$ and limiting speed $a$. The emitted pair each have rest energy $m>0$ and speed $b$. Assume $a>b>0$. With $R=b^2/a^2$ and $D=a^2-b^2$, let $`z_*`$ be the unique positive root

```math
 z_*^2[1+R(1+z_*)]=(M/m)^2.
```

Then the very first total momentum at which this channel is kinematically possible is

```math
 p_*=m\sqrt{\frac{1+z_*}{D}},\qquad
 q_*=R z_* p_*,\qquad
 P_*=(2+R z_*)p_* .
```

The recoil takes $`q_*`$ and each emitted particle takes $`p_*`$. At equal rest energy $`z_*=2/(1+\sqrt{1+4R})`$ since the cubic factors by $`1+z_*`$. At $a=2,b=1,M=m=1$ this gives

| Recoil | Each of the pair | Total | Equal-share trial |
|---:|---:|---:|---:|
| 0.161686038 | 0.780689252 | 1.723064542 | 1.949358869 |

The optimized opening is 11.60865% earlier. All numerical values are in the stated model units.

## 2 · Why this is the first opening

At fixed $P>0$ strict convexity makes the emitted momenta equal in the minimizing configuration. Write $q=P-2p$, $U=\sqrt{M^2+a^2q^2}$, $V=\sqrt{m^2+b^2p^2}$ and $E=\sqrt{M^2+a^2P^2}$. Minimize $U+2V$ over $q$. Its derivative is negative at zero and positive at $P$. The unique minimizer has $q,p>0$ with equal group velocities $a^2q/U=b^2p/V$. Putting $z=U/V$ gives

$$
 q=Rzp,\qquad z^2(m^2+RDp^2)=M^2,\qquad
 (U+2V)^2-E^2=4[m^2(1+z)-Dp^2].
$$

The first two identities imply $z$ decreases with $p$ and $zp$ increases. Therefore $P=2p+Rzp$ increases strictly from zero to infinity. The last expression decreases strictly from positive to negative, with a single zero. Eliminating $p$ at zero gives the cubic above. All energies are positive so the comparison of squares is exact. Above the crossing the energy shell exists by continuity and unbounded growth of the energy at fixed total momentum.

For $a\le b$ replacing $b$ by $a$ can only lower outgoing energy. In the all-equal-speed case the minimum is $\sqrt{(M+2m)^2+a^2P^2}>E$ by the triangle inequality applied to the rest-energy and momentum pairs, attained for momenta proportional to rest energies. Thus there is no finite crossing there.

[Opening.lean](Opening.lean) checks the ratio and margin identities, root substitutions, monotonic comparisons and signs in emitted-rest-energy units. Convex minimization, rescaling and existence of the positive root are analytical steps. [The numerical check](opening.py) solves the original minimization by bisection on its derivative and then searches separately over total momentum, without using the closed form to bracket the search.

## 3 · What happens exactly at the edge?

In one spatial dimension, after fixing total momentum there are two independent outgoing variables. At $`P_*`$ the free energy has a nondegenerate minimum at the optimal split. Its excess over $E$ is comparable to $r^2$ near the minimum, where $r$ is coordinate distance there. In the single free continuum of [Window](Window.md), a line with nonzero port weight requires

```math
 \int\frac{|v(k)|^2}{(E-W(k))^2}\,dk<\infty .
```

If the first nonzero Taylor term of the smooth source has degree $l$, the radial test is $`\int_0^\epsilon r^{2l-3}\,dr`$. A nonzero homogeneous term has positive squared angular integral. Constant and linear sources at the minimum thus fail, the latter logarithmically. A quadratic zero suffices locally. In that case a true line still needs the scalar energy matching condition and convergence elsewhere.

The specified positive coupling in [the worked example](Transport.md), continued at other total momenta by the same function of $q,u$, fails the test right at $`P_*`$. Below threshold a suitable real bare energy gives an isolated line at the requested energy. Above it the positive source has nonzero weight along the energy curve. Thus **even allowing a new bare energy at every momentum, a visible line at the proposed energy is possible exactly below the opening** in this model. No such endpoint claim is made for every profile or for a fixed material's bare dispersion.

Changing dimension changes the radial power. At a nondegenerate minimum in $d$ independent relative coordinates the criterion is $2l+d>4$. The one-dimensional three-body endpoint cannot be transferred unchanged to three spatial dimensions.
