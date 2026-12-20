# When a pause in curvature fixes a gravity law

[Guide](What-a-Sky-Can-Tell-Us.pdf) · [Previous pair](TwoSkies.md) · [Checks](SkyPause.py) · [Results](SkyPause.txt) · [Lean](SkyRecord.lean) · [Six measurements](SixRates.md) · [Wave amplitudes](SkyWaves.md)

A clock records one history. Even knowing the whole expansion history usually leaves several laws of gravity compatible with it. Here is one circumstance in which that ambiguity disappears. **It is the rate of change of spacetime curvature that must reach zero. The expansion itself can continue.**

## 1. The question and the answer

**[P]** Work on a connected expanding interval in a homogeneous isotropic spacetime. Allow any constant spatial curvature parameter $K$. Use smooth metric $f(R)$ gravity with matter minimally coupled and a known positive load history $S=\rho+p$ up to a constant multiplier. Fix the matter content up to this multiplier, including the convention for vacuum energy. Suppose at one interior time

```math
 \dot R=0,\qquad -\frac{\dot S}{HS}\notin\{4,16/7\}.
```

Then **at most one** such law and load normalization can yield the specified expansion and spatial curvature, up to multiplying both the gravitational Lagrangian and the matter densities by the same positive constant. The statement covers only the interval of scalar curvatures visited. It neither guarantees existence nor fixes an extension outside that interval. A measurement of the coupling at a visited curvature with nonzero response would set the common scale.

Pressureless dust has the ratio 3. A known mixture of positive dust and radiation has ratio between 3 and 4, excluding 4. An unknown mix is a larger problem. The two excluded values are where steps in the proof lose force. We make no claim of nonuniqueness there.

This is an inverse question. [Two skies](TwoSkies.md) fixes the law and finds different densities at the same present curvature. Here we fix the entire geometry history and let the law vary. [Song, Hu and Sawicki](https://arxiv.org/abs/astro-ph/0610532) and [He and Wang](https://arxiv.org/abs/1208.1388) discuss reconstructing gravity for a specified background. [Carloni, Goswami and Dunsby](https://arxiv.org/abs/1005.1840) discuss the use of an invertible curvature history. We use the consistency conditions at a stationary curvature directly. We make no priority claim.

## 2. Geometry without a spatial flatness choice

Use signature $(-+++)$, speed of light one, cosmic proper time, $a_0=1$, $H=\dot a/a>0$, $C=K/a^2$, $B=H^2+C$ and $D=\dot H-C$. Now

$$
 R=6(D+2B),\qquad \dot B=2HD,\qquad \dot R=6(\dot D+4HD).
$$

Homogeneity, isotropy and a common metric for clocks and photons are assumptions. In this geometry the [redshift drift](https://arxiv.org/abs/2001.11964) and the present Hubble rate give $H(z)=(1+z)H_0-dz/dt_0$. For calibrated transverse comoving distance $M$, one has $M=\sin(\sqrt K\chi)/\sqrt K$ for positive $K$, $M=\chi$ at zero and the corresponding hyperbolic sine for negative $K$, with $\chi=\int_0^z dz/H(z)$. Hence $K=(1-(H M')^2)/M^2$ where $M\ne0$, with prime here a redshift derivative. Compare [Clarkson, Bassett and Lu](https://arxiv.org/abs/0712.3457). Fitting $K$ in a cosmology that already enforces a particular gravity law would prejudge the inverse problem.

In units with the overall coupling absorbed in the densities, put $F=f_R$. The two metric equations in these conventions are

$$
 3FB=\rho+\tfrac12(FR-f)-3H\dot F,\qquad
 \ddot F-H\dot F+2DF=-S . \tag{1}
$$

These follow by inserting $R_{00}=-3(B+D)$ and $\Box F=-\ddot F-3H\dot F$ into the [metric equation of De Felice and Tsujikawa](https://arxiv.org/abs/1002.4928), taking the time component and adding the time and one orthonormal space component. Conservation gives $\dot\rho=-3HS$. Fixing $\rho$ given $S$ requires the stated vacuum convention. On a monotone branch with $\dot R\ne0$, solving the second equation and defining $f$ from the first is consistent, since direct differentiation gives $\dot f=F\dot R$. This explains the usual freedom to choose initial conditions. [An exact pair](SkyWaves.md) shows it survives positive $F$ and $f_{RR}$.

## 3. Proof at the pause

All quantities in this section are evaluated at the stationary time unless specified. Normalize each candidate by its own positive value $`S_*`$ at this time. Write $`U=F/S_*`$, $`s=S/S_*`$, $h=H$, $d=D$, $\ell=-\dot s$, $r=R^{(2)}$, $j=R^{(3)}$. The function $s$ is common to both candidates. Let $u=U$ at the event, $`b=f_{RR}/S_*`$ and $`c=f_{RRR}/S_*`$. Smoothness of the same single-valued function of $R$ gives $\dot U=0$ and

$$
 br=U^{(2)}=-2du-1,\qquad
 bj=U^{(3)}=6hdu+\ell-h . \tag{2}
$$

Indeed $\dot D=-4hd$. Eliminating $b$ gives

$$
 (6hr+2j)du+(\ell-h)r+j=0. \tag{3}
$$

The first parenthesis cannot vanish. Otherwise $j=-3hr$ and $(\ell-4h)r=0$, so $r=j=0$. Substitution into (2) would require $\ell=4h$. This also covers a stationary point with $r=0$.

**Ordinary case.** If $d\ne0$, (3) determines $u$, even without knowing the gravity law. In particular a measurement of $F$ in matter units would give the load directly. Small $|d|$ or a small denominator can make this inversion unstable.

**Exceptional case.** If $d=0$, (2) forces $r\ne0$ and fixes $b=-1/r$, $j=(h-\ell)r$. Let $V$ be the difference of two normalized solutions. It satisfies the homogeneous equation in (1). Since $D=\dot D=\dot V=0$, we have $V^{(2)}=V^{(3)}=0$ and

$$
 3V^{(4)}=-rV,\qquad 3(V^{(5)}-hV^{(4)})=-(j-4hr)V. \tag{4}
$$

Here $6\ddot D=r$ and $6D^{(3)}=j-4hr$. Independently, the difference of the two $b$ values is zero. Composing both functions with $R(t)$ gives $`V^{(4)}=3\Delta c\,r^2`$ and $`V^{(5)}=10\Delta c\,rj`$. Thus $3r V^{(5)}=10jV^{(4)}$. Inserting (4) gives

$$
 r(7j+9hr)V=(16h-7\ell)r^2 V=0 .
$$

The other excluded ratio is exactly the one that could cancel this coefficient. Hence $V=0$ here as well.

**From the point to the history.** Both normalized solutions have identical value and zero velocity there. Uniqueness for the regular second-order linear equation (1) fixes $`F/S_*`$ everywhere on the connected interval. The first equation fixes $`f/S_*`$ for the curvature values visited. No inverse of $R(t)$ and no division by $f_{RR}$ was used. A return to a previously visited curvature guarantees a stationary point by Rolle's theorem. A momentarily stationary curvature need not reverse direction.

**What the machine checks.** [SkyRecord.lean](SkyRecord.lean) proves the algebraic implication from the jet equations and the sampling steps. Its $p,q$ are common terms remaining in (4) before taking differences. In the exceptional case they are $3[(\ell-h)h-2\dot H-\ddot s]$ and $3[3\dot H(\ell-h)-3\ddot H-s^{(3)}]$. The field equations, chain rules and extension by ODE uniqueness are paper arguments. [SkyPause.py](SkyPause.py) independently generates exact local histories from the constraint, including curved cases with $D=0$, and checks these derivatives.

## 4. What a finite observer can certify

Put $x=a^4$ and $X=x H^2+K\sqrt{x}$. Since $\dot x=4Hx$, geometry alone gives

$$
 \frac{dX}{dx}= B+\frac{D}{2}=\frac{R}{12}.
$$

**[P]** With four increasing $x$ values, form the slopes of the three successive chords of $X$. If the middle slope exceeds both others, or lies below both, some interior time has $\dot R=0$. The mean value theorem realizes the three slopes as ordered samples of $R/12$. By continuity, the middle excursion requires an interior extremum. Apply the same argument to $-X$ for a trough. Interval bounds can make this conclusion independent of the observational errors. [Six radial measurements](SixRates.md) test this criterion and all the longer chords together.

This test can certify a hypothesis of the theorem. Four readings do **not** determine a continuous expansion history or its derivatives. With dust in Einstein gravity and a constant cosmological term one has $R=4\Lambda+\kappa\rho$ and $\dot R=-3\kappa H\rho$, strictly negative for a positive coupling and density. A secure excursion would therefore also challenge that matter and geometry model. It would not identify which of its assumptions failed.
