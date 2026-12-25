# Does a low-energy transfer still arrive when the clock is the scale?

**Daniel John Murray · Bounded Observer · R185 · Arrival under two expansion laws**

[Guide](README.md) · [Main](Main.md) · [Exact checks](tail.py) · [Transcript](tail.txt)

One can move a marker across many links with a small mean energy by putting very little probability at very high energies. Under the two dynamical prescriptions in [Main](Main.md), the same marker can give sharply different records of completion.

**A finite comparison.** For every distance $L\ge2$, Section 2 gives an explicit scalar path and a scale window in which the common-rate prescription predicts arrival with probability above $0.999$. Solving the constraint first predicts a probability between $0.41$ and $0.42$. Six ideal independent launches distinguish these two specified models with error below $0.006$ on either side.

**A limit for all nearly optimal block paths.** In the larger class of R184, a three-point law controls the limiting arrival curves. At one fixed scale the common-rate arrival tends to at least $0.9999$ and the reduced arrival stays below $0.52$ in the limit. The latter cannot be made certain even by changing the read time. This result covers the bandwidth and variance optimizations in [Band](Prior.md) and [Rigidity](Prior.md).

The numerical separations are conditional on a fixed calibration. They do not select which expansion law, if either, describes nature.

## 1. Hold the two preparations and the calibration fixed

Take a finite positive marker $K$ with floor zero, an initial unit vector $\psi$ in layer zero and an arrival projector $Q$ on layer $L$. The marker has only diagonal and adjacent blocks. It transfers perfectly in static time $T$. Put
$$
 k=\hbar/T,\quad X=K/k,\qquad Qe^{-iX}\psi=e^{-iX}\psi .
$$
Let $\mu$ be the launch spectral law of $X$ and $\bar x$ its mean. As in [Price](Prior.md), $`m_j=\int x^j e^{ix}\,d\mu=0`$ for $`0\le j<L`$.

Work on a sharp bare shell $E>0$. Use the matter law $M(a)=E/a+K/a^3$ from [Scale](Prior.md), starting at $a=1$ with $\alpha=\kappa/V>0$. After a scalar phase is removed, the two evolutions apply $\exp(-if(X))$ with

```math
 \begin{aligned}
 f_{\rm red}(x)&=\Phi_a(x)
 =\frac{2}{\hbar\sqrt\alpha}\int_1^a
       \left(\sqrt{E+kx/s^2}-\sqrt E\right)\,ds,\\
 f_{\rm aff}(x)&=\Phi'_a(\bar x)x,\qquad
 \Phi'_a(x)=\frac{k}{\hbar\sqrt\alpha}
     \int_1^a\frac{ds}{s^2\sqrt{E+kx/s^2}} .
 \end{aligned}                                                      \tag{1}
```

The prime differentiates in $x$. This follows by integrating the positive square-root generator or its tangent at the conserved mean index. Arrival is $`P(a)=\|Qe^{-if(X)}\psi\|^2`$. Both phases are uniformly Lipschitz in $x$, with constant $k/(\hbar\sqrt{\alpha E})$ for every $1\le a\le\infty$. The integrated phases converge at infinite scale.

The gate dressing of [Price §2](Prior.md) survives either functional calculus on the fixed shell. Each arriving component has applied the same program, so the conditional gate answer can remain correct while the probability of completing the program changes. Only the original $K$ is assumed to have adjacent links. Its square root with a scalar offset can directly couple distant layers.

All comparisons below use **the same fixed units and parameters**
$$
 \hbar=T=1,\qquad E=10^{-4},\qquad \alpha=9 .
$$
The bare shell, launch scale, volume parameter, end projector and marker are identical between prescriptions. The spectral width of the examples is allowed to grow.

## 2. A finite comparison at any distance

Let $n=L-2$, $`M=10^6\,2^n+1`$ and take energies $\pi$ times the ordered integers
$$
 0,\ 1,\ 2,\ 2+M,\ 2+2M,\ \ldots,\ 2+nM .
$$
For $n=0$ use just the first three. Give each integer $z$ weight proportional to $1/\prod_{v\ne z}|z-v|$ over the list. The parities alternate. Lagrange interpolation gives the required moment zeros through degree $L-1$ and orthogonalizing the monomials gives the scalar path, as in [Price §3](Prior.md). Its final layer is one-dimensional. Thus

```math
 P(a)=\left|\int e^{ix-if(x)}\,d\mu(x)\right|^2.                   \tag{2}
```

Multiply the raw weights by $M^n n!$. The first three become
$$
 \frac12\prod_{j=1}^n\frac{jM}{jM+2},\qquad
 \prod_{j=1}^n\frac{jM}{jM+1},\qquad \frac12 .
$$
The weight at $2+jM$ is $\binom nj/[(1+jM)(2+jM)]$. The first three weights lose at most $2n/M$ in total from the list $(1/2,1,1/2)$. The remaining weights contribute at most $2^n/M$ even when multiplied by their integer indices. Thus the normalized probabilities differ in summed absolute value by less than $4\cdot10^{-6}$ from $(1/4,1/2,1/4,0,\ldots)$. The mean obeys
$$
 1\le \bar x/\pi\le\frac{2+2^n/M}{2-2n/M}<1.000002 ,
$$
using the scalar lower bound of Price. This approaches the scalar infimum as the factor $10^6$ is increased. The bandwidth in this construction can be enormous.

For every $274\le a\le276$ the [exact interval checks](tail.py) give $`0.989<\Phi'_a(\bar x)<1`$. For the three reference weights the affine probability is $`\cos^4(\pi(1-\Phi'_a(\bar x))/2)`$. For the reduced rule set $u=\Phi_a(\pi)-\pi$, $v=\Phi_a(2\pi)-2\pi$. Its reference probability is
$$
 3/8+\cos(u)/4+\cos(v)/8+\cos(v-u)/4 .
$$
Using the true phases for both weight lists, the probability perturbation is at most $8\cdot10^{-6}$ by (2). The resulting bounds throughout this window are

```math
 \boxed{P_{\rm aff}>0.999,\qquad 0.41<P_{\rm red}<0.42 .}
```

On six independent launches choose the common-rate rule only if all six arrive. Its false rejection probability is below $6(0.001)$, and the other error is below $0.42^6<0.006$. This assumes ideal preparation, scale selection within the window, and perfect projective readout once per run. It is a test of two specified alternatives. Errors in $K$, other forces or detector failures can also change arrival.

## 3. Which information survives every near-minimal block construction?

Now return to arbitrary block layers at a fixed $L\ge2$. Let $e=\bar x-C\downarrow0$, where $C$ is the general infimum in Price. This is a different limit from the scalar family in Section 2. By [Spread §2](Prior.md), $\mu$ converges weakly to a triangle $`\mu_*`$ at $0,\xi,\eta$ with $0<\xi<\pi<\eta<\xi+\pi$. Write

```math
 v_*=\int xe^{ix}\,d\mu_*,\qquad V_*=|v_*|>0,\qquad
 \int x\,d\mu_*=C-V_* .
```

The missing mean $`V_*`$ is carried by a probability tending to zero. It remains in the common rate $`\Phi'_a(C)`$.

Define two curves using $f=\Phi_a$ or $`f(x)=\Phi'_a(C)x`$ and just these three limiting weights,

```math
 P_{\rm ray}(a)=\left|\int e^{ix-if(x)}\,d\mu_*\right|^2,\qquad
 P_{\rm full}(a)=1-\left|\int e^{-if(x)}\,d\mu_*\right|^2 .
```

**Theorem.** For each member of a nearly minimizing sequence there is a single number $0\le\lambda_e\le1$, independent of the read scale and of which of the two prescriptions is used, such that
$$
 P(a)=(1-\lambda_e)P_{\rm ray}(a)+\lambda_e P_{\rm full}(a)+O(\sqrt e)
                                                                    \tag{3}
$$
uniformly over $1\le a\le\infty$. Every constant limiting mixture is realizable with the same launch laws by a suitable choice of layer spaces. The estimates are for fixed finite link count. No uniform growth of $L$ with $1/e$ is assumed.

**Proof.** On a fixed compact interval $[0,R]$ containing the triangle with $R>2\pi$, the slack $G$ of [Price §4](Prior.md) bounds below a positive constant times the squared distance to the three nodes. The two interior zeros are exactly double by that proof. At zero $G'(0)=1-\cos\theta-B>0$, since $D(\theta)<0$ and $0<\theta<\pi$ imply $B<0$. Outside this interval $G$ has positive infimum. Since $`\int G\,d\mu=e`$, a uniformly bounded Lipschitz function agreeing with zero at the three nodes has $L^2(\mu)$ norm $O(\sqrt e)$.

Interpolate any bounded Lipschitz function on those nodes by a linear combination of $1,e^{ix},e^{-ix}$. The three evaluation vectors are independent by the Vandermonde determinant. Interpolant coefficients stay bounded for a uniformly bounded family. The interpolant has the same mean under both laws by $m_0=0$. The preceding estimate therefore gives an $O(\sqrt e)$ error in means. This applies to the two amplitudes above by (1). Replacing $\bar x$ by $C$ in the affine phase changes its state by $O(e)$ on the compact interval by smoothness, and at most $O(\sqrt e)$ in norm on the tail by its probability.

In the cyclic spectral representation the launch is the constant one and the perfect output is $e^{-ix}$. These are orthogonal, with $Q$ zero on the first and identity on the second. Complete them to an orthonormal triple by taking the residual direction of $e^{ix}$. It exists for small $e$ by convergence to the nondegenerate triangle. The evolved state lies within $O(\sqrt e)$ of this span by interpolation. Set $\lambda_e$ equal to the squared norm of $Q$ on the third unit vector. The first two directions have no cross terms with it in the projection probability. Resolving the three components gives (3).

**Why the two endpoints are sharp.** For the full target in [Price §2](Prior.md), the complement of the end layer is the space of polynomials of degree below $L$. Every unit polynomial $P=\sum_{j=0}^{L-1}c_j x^j$ in this space orthogonal to the constant has coefficients $O(\sqrt e)$. To check this, put $N=\max_j|c_j|$ and use for $k=L-2,\ldots,0$ the vanishing phase integral of $P_k=\sum_{j=k}^{L-1}c_j x^{j-k}$. On $x>R$ write

```math
 P_k=x^{-k}P-\sum_{j<k}c_j x^{j-k}.
```

The absolute tail integral is $O(\sqrt e+Ne)$ by the unit norm of $P$ and the $O(e)$ tail mass. On $[0,R]$ the constant coefficient multiplies a phase integral $O(e)$ and the linear coefficient $c_{k+1}$ multiplies an integral tending to $`v_*\ne0`$. Higher integrals are bounded. Descending in $k$ gives $c_1,\ldots,c_{L-1}=O(\sqrt e+Ne)$. Orthogonality to one gives the same bound for $c_0$. Absorb the $Ne$ term for small $e$. Thus every bounded unit-modulus function projects onto this polynomial space outside the constant with norm $O(\sqrt e)$, by taking the supremum over such $P$. This proves the full curve for the standard constructions, including the spectra in Band and Rigidity.

For the ray target, keep only the perfect output direction in the last layer and move its orthogonal complement there into layer $L-1$. The last layer previously had no coupling to layers before $L-1$, so the allowed adjacent structure survives. Equation (2) now holds exactly. Direct sums with the same spectral law and arbitrary launch weights realize intermediate mixtures.

## 4. A separation that survives optimizing the read time

The [rational replay](tail.py) certifies the following bounds on the minimizing triangle,

```math
 \begin{aligned}
 2.9813<\xi<2.9815,\qquad &5.7197<\eta<5.7199,\\
 0.360<p_0<0.362,\qquad 0.491<&p_\xi<0.493,\qquad 0.146<p_\eta<0.148.
 \end{aligned}
```

At scale 275, $`0.999<\Phi'_{275}(C)<1`$ and $`\Phi'_{276}(C)>1`$. Thus the limiting affine ray probability at 275 exceeds $0.9999$, since the phase error across the low nodes is below $0.001(2\pi)$. The exact affine transfer at slope one occurs between 275 and 276 for all sufficiently small $e$.

For that whole scale window the limiting reduced probabilities satisfy

```math
 0.26<P_{\rm ray}<0.29,\qquad 0.49<P_{\rm full}<0.52 .
```

Moreover **even the limiting full arrival stays below $0.98$ over the entire expansion**. For the proof put $u=\Phi_a(\xi)$ and $r=\Phi_a(\eta)/u$ when $a>1$. The ratio of instantaneous phase increments is
$$
 \frac{\eta}{\xi}\frac{\sqrt{z^2+\xi}+z}{\sqrt{z^2+\eta}+z},
 \qquad z=a\sqrt E ,
$$
in the fixed units. It increases with $z$ by logarithmic differentiation. The cumulative ratio is a weighted average, increasing from at least $\sqrt{\eta/\xi}$ to the infinite-scale value. Thus every scale lies in
$$
 0\le u\le5.585,\qquad 1.384\le r\le1.479 .
$$
The replay bounds $1-|p_0+p_\xi e^{-iu}+p_\eta e^{-iru}|^2$ strictly below $0.98$ on this closed rectangle. This covers the initial point by continuity. The uniformity in (3) ensures the bound on the limiting supremum even if a different scale is chosen for every member of the sequence.

## 5. A nonuniform limit at launch

The mean-rate model also exhibits a subtle change of onset. For every fixed finite ladder the affine arrival amplitude is $O((a-1)^L)$ at launch, by the vanishing of $QX^j\psi$ for $`j<L`$. For a ray target take the cheap-mean limit first. Its affine amplitude is then

```math
 \int e^{ix-i\Phi'_a(C)x}\,d\mu_* =
 -i(a-1)\frac{k\,v_*}{\hbar\sqrt\alpha\sqrt{E+kC}}
 +O((a-1)^2).
```

Thus the initial derivative and the low-mean limit do not commute. The missing first moment changes what can be inferred from the onset.

For the reduced rule the corresponding derivative involves $`\int \sqrt{E+kx}\,e^{ix}\,d\mu`$. It converges to the triangle integral, since bounded first moments make the square-root tails uniformly negligible in this integral. The limiting derivative is nonzero. On a noncollinear triangle, a real reweighting preserving a zero phase sum must be constant, whereas $\sqrt{E+kx}$ is strictly increasing. This is consistent with a nonlocal scale generator even when $K$ is a path.

The variance of the reduced generator itself remains bounded. At each fixed scale its limit is

```math
 \frac4\alpha\left(\mathrm{Var}_{\mu_*}\sqrt{E+kx/a^2}
                   +\frac{kV_*}{a^2}\right).
```

Indeed the first square-root moment converges and its square inside the second moment retains the full mean $C$. For the affine generator the variance is proportional to $`\mathrm{Var}_\mu X`$ and diverges at fixed scale by Spread. Large energy fluctuations alone therefore cannot predict which apparatus completes its task.

## 6. Checking the numerical claims

Run **python tail.py**. The [transcript](tail.txt) records outward inequalities. For the triangle the script tightens the upper example and lower certificate in Price §6 using rational Taylor bounds. Its trial slack is

```math
 G_0(x)=x(1-\cos(x-\theta_*))-m(1-\cos x)-B_*\sin x .
```

The same half-angle choice gives $G_0>-10^{-12}$ throughout $[0,2\pi]$ and $G_0>3\cdot10^{-10}$ on $[0.1,2\pi]$ outside the two indicated phase boxes. The actual triangle satisfies $`\int G_0\,d\mu_*\le C-m<1.2\cdot10^{-12}`$ by the defining objective.

To see why this localizes both nodes, $`C\ge\int x(1-\cos x)\,d\mu_*`$ gives
$$
 \pi-C\le p_\xi(\pi-\xi)(1-\cos\xi)\le 2p_\eta .
$$
The last step uses $p_\xi\sin\xi=-p_\eta\sin\eta$ and $(\pi-\xi)\tan(\xi/2)\le2$. Hence both positive nodes have weight above $0.01$, using also the middle bound $2\pi p_\xi$. And $\xi>0.1$ follows from $1-\cos\xi\le\xi^2/2$. Either node outside its box would violate the integrated bound.

For the phases in the numerical examples use
$$
 \Phi_a(x)=\tfrac23\left[
 \sqrt{x}\big(\mathrm{asinh}(100\sqrt{x})-
             \mathrm{asinh}(100\sqrt{x}/a)\big)
 -\sqrt{x+E}+\sqrt E+\sqrt{x+Ea^2}-a\sqrt E
 \right].
$$
The script bounds square roots by integer arithmetic, logarithms by their convergent series after range reduction and cosine by Taylor bounds and interval subdivision. It verifies the scalar weights and cancellations directly at sample lengths through 64. The all-length and limiting arguments are analytical.

These results concern scale-conditioned records in the prescribed homogeneous model. They assume a known energy origin and an external specification of what counts as arrival. They leave the physical preparation of large bandwidths and a detector resolving the stated scale window open.
