# Bound states and readout after nonsymmetric disturbances

**Daniel John Murray · The Bounded Observer · R215 · Analytical draft for review**

[Guide](README.md) · [Equations and charge test](Bind.md) · [Limits of the numerical check](Checks.md)

The direct bound with a fixed center in [Bind §3](Bind.md) uses radial symmetry. Here we remove that symmetry near an energy-minimizing set. We pay by allowing the reader to follow the concentration of energy. This argument does not assert that the explicit compact preparation in the numerical test is itself a minimizer.

Use both versions $\ell=0,1$ of the two-field model and the admissible signs defined there. For each sufficiently large fixed signed total charge $q>0$ there are energy minimizers. The entire minimizing set is orbitally stable in the energy space. For trajectories starting sufficiently close, both signs remain readable in a ball of fixed size around a slowly moving center for all positive times. No unique ground state is assumed.

This approach uses the established physics of charge-supported solitary waves. See [Coleman's Q-balls](https://doi.org/10.1016/0550-3213(85)90286-X) and [Benci and Fortunato on energy and charge minimization](https://arxiv.org/abs/1111.1888). We give the details for the two different speeds, the overlap energy and the charge readout used here.

## 1 · Spatial compactness at negative energy relative to the mass term

Write $\Phi=(u,v)$, $`M=\|\Phi\|_2^2`$ and

```math
 K=\tfrac12\int(|\nabla u|^2+4|\nabla v|^2),\quad
 A=\tfrac\ell2\int|u-v|^2,\qquad
 I(M)=\inf_{\|\Phi\|_2^2=M}\big(K+A-\gamma\int W\big).
```

Then $-\gamma M/4\le I(M)\le0$. For the upper bound use equal components spread out by dilation preserving $M$, so $A=0$ and $K\to0$. The function is continuous. For fixed unit profile $\Psi$ put $\Phi=\sqrt M\Psi$. The negative term is concave in $M$ since $M^2/(1+M S_\Psi)$ has second derivative $2/(1+M S_\Psi)^3$. The infimum of concave functions is concave. This finite concave function is continuous on the positive axis and the bounds control zero.

At any $M$ with $I(M)<0$ minimizing sequences are bounded in $H^1$ and their $K$ stays away from zero. Indeed

$$
 \int W\le\int|\Phi|^4/4\le C M^{1/2}K^{3/2}
$$

by interpolation and the three-dimensional Sobolev inequality. For $\theta>1$ replace $\Phi(x)$ by $\Phi(x/\theta^{1/3})$. Mass and both nondifferentiated terms scale by $\theta$ and $K$ by $\theta^{1/3}$. It follows that $I(\theta M)<\theta I(M)$ whenever $I(M)<0$. Hence if $I(M)<0$ and $`0<m<M`$, each of $I(m)/m$ and $I(M-m)/(M-m)$ is strictly larger than $I(M)/M$, including the case when one is zero. Thus

$$
 I(M)< I(m)+I(M-m). \tag{1}
$$

A minimizing sequence has a nonzero weak limit after passing to translations and a subsequence. To see this, tile space by unit cubes. On each cube interpolation of $L^2$ and $L^6$ bounds the integral of $|\Phi|^{10/3}$ by the local $L^2$ norm to power $4/3$ times the square of the local $H^1$ norm times a universal constant. If the largest local $L^2$ norm went to zero, summation and interpolation with bounded $L^6$ would force $L^4$ to vanish. That contradicts the negative limit. Translate a cube of nonvanishing mass to the origin and use local compactness in $L^2$.

Call the limit $\Phi$ and the remainder $R_j$. The three quadratic terms split into their values on the limit and remainder up to $o(1)$ by weak convergence. For the interaction, the uniformly bounded Hessian of $W$ gives

$$
 |W(\Phi+R_j)-W(\Phi)-W(R_j)|\le C|\Phi||R_j|.
$$

This tends to zero in integral by local strong convergence and the small $L^2$ tail of $\Phi$. If the limit had mass $`m<M`$, the energy limit would be at least $I(m)+I(M-m)$ by continuity, contradicting (1). Hence all the mass converges. The interaction and alignment then converge and the gradient norm converges too by minimality. This is strong $H^1$ compactness modulo a **common** translation of both fields.

## 2 · The full dynamics

At fixed spatial profile, charge is the real $L^2$ pairing of the velocity with $(i s_u u,i s_v v)$. Its minimum kinetic energy at charge $q$ is $q^2/(2M)$, with equality only for velocities $i s_\phi(q/M)\phi$. The excess above that value is exactly half the squared distance of the velocity to this minimizer. Hence the constrained energy infimum is

```math
 E_*(q)=\min_{M>0}\left[I(M)+\tfrac12 M+\frac{q^2}{2M}\right].
```

The expression diverges at both ends. The trial data in [Bind §4](Bind.md) give $`E_*<q`$ for all sufficiently large $q$. Every optimal $M$ has $I(M)<0$ because the other two terms sum to at least $q$. The compactness argument applies when masses converge to any optimal $M$ by rescaling the profiles by factors tending to one. Thus every minimizing sequence for the full constrained energy has a strongly converging subsequence modulo common translation. Each component is nonzero since otherwise the attractive term vanishes.

Write $\omega=q/M$ at a minimizer. Variation of the spatial functional yields the stationary profile equation

$$
 -c_\phi^2\Delta\phi+\nabla_\phi V=\omega^2\phi .
$$

There is no extra multiplier from the profile mass because we minimized over it. Differentiating along amplitude rescaling also gives

$$
 (1-\omega^2)M=-2I(M)+2\gamma\int W/(1+S)>0.
$$

The actual motion is $\phi(t)=e^{i s_\phi\omega t}\phi(0)$. The phases can have opposite signs only at $\ell=0$. At $\ell=1$ both phases advance together. In either case the energy density is stationary. The Euler equation holds weakly and gives energy-space solutions by substitution and uniqueness.

**Stability.** If nearby initial states could leave a fixed neighborhood of the minimizing set at some later times, take a sequence with initial distances tending to zero. Their conserved charges tend to $q$ and energies to $`E_*(q)`$. Uniform boundedness follows by coercivity. At the proposed exit times scale both fields and velocities by $\sqrt{q/q_j}\to1$ to correct the charge. This changes the state by $o(1)$ and the energy by $o(1)$ by the bounded potential Hessian. The corrected states are a minimizing sequence, contradicting exit by the compactness just proved. This is orbital stability of the set in $H^1\times L^2$, allowing translations, phases and all minimizing profiles.

## 3 · Reading a moving state without knowing its signs

Put $`d=q-E_*(q)>0`$. Nearby trajectories have actual gap at least $d/2$. The energy density is nonnegative and dominates either absolute charge density separately. For the first use $W\le |v|^2$ to absorb the attraction in the second mass term and conversely for the other one. Also $\gamma W\le e$ since $W\le S/4$ and $\gamma<1/2$. A ball with exterior energy below $d/4$ therefore meets the readout criterion in [Bind §2](Bind.md).

Choose $\epsilon$ smaller than $d/4$ and than one quarter of the minimum energy. Every minimizer has some ball of radius $R/2$ containing all but $\epsilon/2$ of its energy, with $R$ uniform by compactness modulo translations. The energy density is continuous into $L^1$ on bounded sets in the energy norm by the quadratic estimates and the bounded potential Hessian. For any fixed time block of length $T$, continuous dependence and orbital stability therefore give a stationary center $z_j$ for each block, with exterior energy below $\epsilon$ outside that same ball throughout the block. First choose $R$, then $T$, then the permitted initial perturbation. The perturbation tolerance may shrink as $T$ increases. Adjacent centers are within $R$ since at the common endpoint their balls each contain more than half the energy.

Here is one way to select a reader path. At block starts use the energy distribution, independently of any signs. Assume initial acquisition. On a grid with covering radius $R/2$ find a center whose radius-$`R`$ ball misses at most $\epsilon$ of the energy. Such a center exists and is within $3R/2$ of $z_j$ by intersection. A search within $3R$ of the preceding selected center suffices because the grid point nearest $z_j$ lies in that range. During the block move linearly from the preceding selection to the new one. Throughout, the path lies within $5R/2$ of $z_j$, so its radius-$`3R`$ ball contains the core. Its speed is at most $3R/T$. One can wait half the block for collecting the measurements and then move at most $6R/T$. Taking $T$ large gives a speed below both wave limits. This rule assumes energy measurements and a communicated record of them. It is not an apparatus derived from the two fields.

The result guarantees a localized readable sign against sufficiently small nonsymmetric initial disturbances near the minimizing set. It does not promise asymptotic convergence to a chosen minimizer, repair after arbitrarily many disturbances or relaxation of the finite trial in [run.py](run.py) to that set.
