# A round front in the decoded walk, with a different exact reach

**R566 · Coherent tally propagation · Written proof for review**  
[Physical encoding and decoder](Packets.md) · [Checks](packets.py) · [Transcript](packets.txt)

The record of how many times each door was used can propagate even when all phase labels remain fixed. In the coherent five-door walk the long-time velocity distribution has support the **entire four-ball of radius $2/\sqrt5$** in the centered tally coordinates. Outside any larger ball the ideal walk probability is exponentially small. Yet some paths at radius $\sqrt2$ in velocity units have nonzero amplitudes at every finite time. A macroscopic front and strict microscopic reach measure different things.

## 1. What moves

Use five integer tallies $n_i$ with $\sum_i n_i=0$. Each round trip moves by $e_i-e_j$, including a possible zero step. Start at zero in the uniform port vector $s=\mathbf1/\sqrt5$. Apply the local scatterer $G=2ss^\dagger-I$ at both sides as in [R561](../Draft-R561/Walk.md). Under Fourier transform with positive exponential the ideal round-trip matrix is

$$
C(\theta)=Z G Z^\dagger G,\qquad Z=\mathrm{diag}(e^{i\theta_1},\ldots,e^{i\theta_5}).
$$

Only angle differences matter. Integrate over independent uniform angles, equivalently fix $\theta_5=0$. All gradients in what follows use the symmetric five-component convention and sum to zero. Pair velocities with real zero-sum directions by the usual dot product of counts. The sum of squares is the permutation-invariant quadratic form on this space up to scale, since every invariant matrix has constant diagonal and constant off-diagonal. This fixes the convention for the reported speed, with time in round trips. The input is permutation symmetry of the five ports. No continuous rotational symmetry of the walk is assumed.

After one round trip the total probability of staying at zero is $9/25$ and every one of the 20 directed roots has probability $4/125$. For integer $t\ge1$ the endpoint $t(e_i-e_j)$ for $i\ne j$ has exactly one path. The first scattering fixes $s$. Every other scatter changes between the two specified ports. Its probability is therefore $(4/25)^{2t-1}/5$. In particular the strict maximal Euclidean tally length is $`\sqrt2\,t`$, with a polyhedral convex hull of reachable points.

## 2. The weak limit

Write $p=\sum_i e^{i\theta_i}$ and $\omega=2\arccos(|p|/5)$. Outside the null sets $`|p|\in\{0,5\}`$ the two reflections in $C$ preserve the plane spanned by $s$ and $Zs$. The eigenphases there are $\pm\omega$. The initial $s$ is entirely in that plane, with squared projection $1/2$ onto each branch, because $\langle s,Cs\rangle=2|p/5|^2-1$ is real. The complementary eigenspace is stationary and unoccupied.

Let $N_t$ be the measured tally with the port unobserved. For each real $y$ the characteristic function of $N_t/t$ is

```math
\mathbb E e^{iy\cdot N_t/t}
=\int\langle C(\theta)^t s,C(\theta+y/t)^t s\rangle\,d\theta
\longrightarrow\int\cos(y\cdot\nabla\omega(\theta))\,d\theta .
```

Use normalized Haar measure. At each regular angle the crossed eigenprojections tend to orthogonal projections and the same-branch phase difference times $t$ tends to its directional derivative. The integrand is bounded by one. Thus the limiting velocity is the equal mixture of $\pm\nabla\omega$ with uniform input angle. This is the spectral method for [Grover walks on crystal lattices](https://arxiv.org/abs/1401.0154). See also [two-dimensional limit regions](https://arxiv.org/abs/1708.03222). No claim of priority for a general walk limit is made.

## 3. Why the support is exactly a ball

Put $\phi_i=\theta_i-\arg p$. Differentiating gives

```math
v_i=\partial_i\omega=\frac{2\sin\phi_i}{\sqrt{25-|p|^2}},\qquad
\|v\|^2=\frac{4(5-\sum_i\cos^2\phi_i)}{25-(\sum_i\cos\phi_i)^2}\le\frac45.
```

The inequality is Cauchy–Schwarz. Conversely fix any unit vector $y$ of zero sum. Set $\sin\theta_i=\tau y_i$ for $0<\tau\le1/\max_i|y_i|$, at first taking all cosines nonnegative. The sum $p$ is real and positive. The cosines cannot all vanish simultaneously, as five equal absolute components cannot sum to zero with signs. As $\tau$ increases from zero the gradient stays parallel to $y$ and starts in the limit at $(2/\sqrt5)y$ since $p=5-\tau^2/2+O(\tau^4)$.

At the largest $\tau$ choose one maximizer of $|y_i|$, let its cosine turn negative and decrease $\tau$ to zero. This is continuous since that cosine vanishes at the turn. Each other cosine is at least as large in magnitude as the flipped one, so $p$ stays positive. At the end $p=3$ and the gradient vanishes. Every speed in between occurs by continuity. Interior velocities have neighborhoods of positive preimage measure by continuity at a regular angle and the boundary follows by closure. This proves the support assertion. A round support does not imply a uniform or rotationally invariant density.

By the bounded strict reach, the rescaled second moment also converges to $`\int\|\nabla\omega\|^2`$, strictly positive. The spread is ballistic. In contrast, independently and uniformly sampled doors give $`\mathbb E\|N_t\|^2=(8/5)t`$ since the independent centered increments have mean square $8/5$. The same count labels support both behaviors.

## 4. Exponential suppression outside the ball

Fix a real unit centered $y$, $a>0$ and $D_a=\mathrm{diag}(e^{a y_i})$. Multiplying the amplitudes at $n$ by $e^{a y\cdot n}$ conjugates the Fourier step to $Z D_a G D_a^{-1} Z^\dagger G$. Its operator norm is independent of $\theta$ and equals

```math
\exp(\mathrm{arcosh}\, b_a),\qquad
b_a=\sqrt{\left(\tfrac15\sum_i e^{2a y_i}\right)
             \left(\tfrac15\sum_i e^{-2a y_i}\right)} .
```

Indeed $D_a G D_a^{-1}=2uv^\dagger-I$ with $u=D_as$, $v=D_a^{-1}s$, $\langle v,u\rangle=1$ and $`\|u\|\|v\|=b_a`$. In an orthonormal frame starting with $`u/\|u\|`$, the two-dimensional block has diagonal $1,-1$ and upper off-diagonal $2\sqrt{b_a^2-1}$. Its largest singular value is $b_a+\sqrt{b_a^2-1}$. The remaining directions act by minus identity. Thus by Parseval and exponential Markov,

```math
\Pr(y\cdot N_t\ge ct)\le
\exp[-2t(ac-\mathrm{arcosh}\, b_a)] .
```

Since $b_a=1+2a^2/5+O(a^4)$, any $c>2/\sqrt5$ permits a small $a$ making the exponent negative. For a radius $r>2/\sqrt5$ take $c$ strictly between that speed and $r$. Finitely many centered unit directions suffice so that every vector of norm at least $r$ projects to at least $c$ on one of them, by compactness of the unit sphere. Summing proves exponential decay. For a general framework see [exponential tail estimates for quantum lattice dynamics](https://arxiv.org/abs/2408.02108).

## 5. Finite and physical interpretation

Use [the commuting embedding](Packets.md) for $t\le m$. Every event probability for the decoded state differs from ideal by at most $3\delta$ from a zero launch. The weak limit therefore applies along $t\to\infty$ inside the growing window with $\delta\to0$. With the deterministic protected seed in the maximizing model the error is even exponentially small in $q^{1/4}$, so the exterior probability bound survives with modified constants. Random preparation or imperfect doors can instead contribute larger tails. The microscopic nonzero endpoint probability is a statement about the ideal walk. A larger absolute readout error need not resolve it.

Momentum here labels simultaneous eigenphases and position labels coherent counts. The comparison supplies no interactions among distinct eigenlabels, no four-dimensional spacetime and no identification of this second-moment or velocity law with a measured speed of light. Exact scatterers, coherent access, preparation, decoding time and the ordered equilibrium limit all remain explicit inputs.
