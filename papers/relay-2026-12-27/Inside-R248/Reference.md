# What if the observer and the signal use the same reference?

**Daniel John Murray · R248 · Comparing a common calibration with a changing one**

[Guide](README.md) · [Walk](Walk.md) · [Separate reference](Phase.md) · [Numerical tests](shared.txt)

The earlier calibration threshold holds when the launch is prepared independently of an unknown phase. An observer made from the same parts as the signal might have access to that phase without knowing its value. Here is a way to test the difference.

## 1 · Static phase differences can disappear exactly

On the unwrapped part of the transverse line let the shift take $|y\rangle$ to $u_y|y+1\rangle$ for arbitrary fixed unit complex numbers $u_y$. Use the same links along the whole trip. Set $D_0=1$, $D_{y+1}=u_y D_y$, and let $D$ act diagonally by $D_y$. The phased shift is $`DTD^*`$, with $T$ the ordinary shift. All the other translations leave $y$ alone. Therefore every step of the full scattering rule intertwines the same $D$, applied to both channels. Starting from $Df$ reproduces every position probability of the zero-phase run starting from $f$. This holds for all internal label states.

This basis change is exact on the sampled interval. Around a complete ring the product of the links can obstruct a single-valued choice of $D$. We did not remove the finite-ring obstruction in [Walk](Walk.md).

**How the preparation could work.** Let $a_j$ be any chosen positive normalized envelope on sites 0 through $W-1$. Define $r_j=(\sum_{i=j}^{W-1}a_i^2)^{1/2}$. Starting with one carrier, at each site split the arriving amplitude by a real rotation with coefficients $a_j/r_j$ and $r_{j+1}/r_j$. Park the first part, advance the second through the same link, and park everything at the last site. Induction gives stored amplitudes $D_j a_j$. No numerical estimate of the link phases was required. This takes $W-1$ advances, access to the links during preparation, coherent parking, known rotations and synchronized release. Those are real assumptions. The unassisted propagation step alone does not implement this preparation.

For one fixed generated profile of irregular phases and a first-sine launch over 242 sites, the [simulation](shared.py) gives paired arrival 0.98979134 with shared links and 0.03789692 if the sender omits their phases. This is an illustration. The exact covariance, independent of these numbers, means the optimized width-242 result above 99% is also available when the same links prepare its optimized envelope.

## 2 · A criterion for an arbitrary sequence of phase changes

Now allow an extra phase $e^{i\theta_j}$ on every transverse advance during tick $j=0,\ldots,t-1$, independent of position. Remove the static $D$ as above. Write

$$
 R=\left|\sum_{j=0}^{t-1}e^{i\theta_j}\right|,\qquad \Delta_t=t-R .
$$

Assume the sender can match the direction of this sum, by a shared reference or advance knowledge. The magnitudes of the changes do not need to be known by the sine preparation. Use $`p_*`$ for the optimal arrival on the entire front or in the matched intervals of even duration.

**Theorem.** As $t$ grows, $`p_*\to1`$ exactly when $W/\sqrt t\to\infty$ and $\Delta_t\to0$. In this regime the sharp loss is

```math
 1-p_*=\frac{\pi^2 t}{4W^2}+\frac{\Delta_t}{2}
       +o(t/W^2+\Delta_t).
```

The error from phase changes is invariant under adding the same angle to every tick. The [separate-reference uncertainty](Phase.md) is a different experiment. There the launch must work even when it cannot match the common angle.

### Why the two conditions are necessary

Subtract the argument of the vector sum, choosing any direction if the sum is zero. Write the resulting angles $\eta_j$ in $[-\pi,\pi]$. At transverse frequency $s$ the probability multiplier at the leading front is

$$
 g(s)=\prod_j\cos^2((s+\eta_j)/2)
 \le \exp[-\Delta_t/2-R\sin^2(s/2)] .
$$

This uses $1-x\le e^{-x}$ and the identity $\sum_j\sin^2((s+\eta_j)/2)=\Delta_t/2+R\sin^2(s/2)$. Even infinite width cannot overcome a deficit bounded away from zero. Also, by the triangle inequality the absolute values of the entries of the fast amplitude matrix are bounded by the zero-phase binomial entries. Apply that matrix to the absolute input amplitudes. The width requirement of [Walk](Walk.md) follows.

### The sharp upper bound on arrival

By the arithmetic-geometric mean inequality, writing $z=\sin^2(s/2)$,

$$
 g(s)\le (1-\Delta_t/(2t))^t(1-cz)^t,
 \qquad c=\frac{t-\Delta_t}{t-\Delta_t/2}.
$$

For small $\Delta_t$ and large $t$, $c\ge1/2$. Uniformly in $z\in[0,1]$, the difference between $(1-cz)^t$ and $(1-z)^t$ is at most $2(1-c)=O(\Delta_t/t)$. Indeed the magnitude of the derivative at $u\ge1/2$ is $tz(1-uz)^{t-1}\le1/u$ by maximizing over $uz$. Integrating against any normalized launch spectrum leaves at most the nominal whole-front optimum $\lambda_1(t,W)$ for the $(1-z)^t$ term. The prefactor is $1-\Delta_t/2+O(\Delta_t^2)$. The sharp bound of [Walk](Walk.md) gives the asserted lower bound on loss for both receivers.

### A matching preparation

Choose the real first sine envelope in the centered convention. At even $t$, after shifting the receiving interval by $t/2$, the amplitude multiplier up to a common phase is $\prod_j\cos((s+\eta_j)/2)$. Let $A$ be its mean under the even launch power. The paired arrival is at least $A^2$ by projection onto the same envelope. Using $1-\prod a_j\le\sum(1-a_j)$ for real $|a_j|\le1$ and $1-\cos x\le x^2/2$ gives

```math
 1-A^2\le 2(1-A)\le \tfrac14\left(t\,\mathbb E s^2+\sum_j\eta_j^2\right).
```

The odd cross term vanishes by symmetry. For the whole front at any duration the same bound follows directly from $1-g(s)\le\sum_j\sin^2((s+\eta_j)/2)$.

For the sine envelope $\mathbb E[4\sin^2(s/2)]=2-2\cos(\pi/(W+1))$. Its fourth difference moment $\mathbb E[16\sin^4(s/2)]$ is $O(W^{-3})$. To check this, apply $2I-T-T^{-1}$ to the zero-extended vector. Inside the interval the squared norm is $(2-2\cos(\pi/(W+1)))^2$ and the only outside entries have squared magnitudes totaling $4\sin^2(\pi/(W+1))/(W+1)$. Since $s^2-4\sin^2(s/2)=O(\sin^4(s/2))$ on $[-\pi,\pi]$, it follows that $\mathbb E s^2\sim\pi^2/W^2$. Also $\sum(1-\cos\eta_j)=\Delta_t$ implies $\sum\eta_j^2=2\Delta_t+O(\Delta_t^2)$ as $\Delta_t\to0$. These estimates prove attainment to leading order.

## 3 · A drifting reference

Take $\theta_j=j\beta$ with phase increment $\beta$ reduced to $[-\pi,\pi]$. Then $R=|\sin(t\beta/2)/\sin(\beta/2)|$, with its continuous value at zero. If $(t-1)|\beta|\le\pi$ the exact infinite-width supremum is

$$
 \prod_{j=0}^{t-1}\cos^2\left(\frac{(j-(t-1)/2)\beta}{2}\right)
 \le e^{-\beta^2t(t^2-1)/48}.
$$

Pair the factors at opposite centered angles $a,-a$. The product before squaring is $(\cos s+\cos a)/2$, maximal in absolute value at $s=0$ because $\cos a\ge0$. An unpaired middle factor is maximized there too. The supremum can be approached by concentrating the input power. Use $\cos^2(x/2)\le e^{-x^2/4}$ on this interval and the [formalized sum of squares](Record.lean) for the bound.

Outside this range, for $t\ge3$, $R\le1/\sin(\pi/(2(t-1)))\le(t-1)/\sqrt2$ by concavity of sine on $[0,\pi/4]$. Therefore high delivery requires $|\beta|t^{3/2}\to0$. Together with sufficient width this condition works **even when the sender matches only the initial phase**. Apply the preceding sine estimate with angles $j\beta$ before centering. The extra term is bounded by $\beta^2t(t-1)(2t-1)/24$.

Thus sharing the static links removes the need to estimate a common phase. A slow change during flight can still dominate the entire experiment. This identifies a cost to investigate for internally built clocks. It does not equate the link phases to gravitational curvature or identify the walk with a material vacuum.