# Can the observer make and keep both readings?

**R50 · Two commuting records with every spatial mode included**  
[Guide](README.md) · [Clock action](Clock.md) · [Lower bound](Cost.md) · [Digital collection](Counts/README.md) · [Arithmetic](receiver.py)

## A precise claim

In the following linear quantum system an observer can read the early and late signs of a wave by conformal time $\pi$. The apparatus couples to the field throughout a torus of side $2\pi$. The observer reads only the pointers inside a ball of radius $`0<R\le1/2`$. The receiver uses a specified initial state and local pointer dynamics. The final digitizers and communication hardware have the specifications in [Counts](Counts/README.md). The chance of either answer being wrong, tied or lost through overflow is below $2.61\times10^{-9}$. This is a bound under the model assumptions. There are no observed error rates here.

Use the [classical notation](Clock.md) with **prescribed** scale $b=B$, hence $s=u$. The background clock, fluid and metric have no quantum fluctuations in this calculation. We now allow all Fourier components of the six wave fields to fluctuate independently. We do not quantize a reduction to one common amplitude. The earlier exact solution accounts for classical work on matched configurations. Its small change of scale does not justify replacing a fluctuating geometry by this one.

## 1. Write and freeze

Let $\pi_a$ be wave momentum, $p_{ja}=N i_{ja}$ the conjugate of $X_{ja}$, per normalized volume. Canonical brackets use the delta kernel for $d\mu$. With one independent pointer field per component and time slot the generator in conformal time is
$$
 H_s=\frac12\sum_a\int\left[
 b^{-2}\left(\pi_a+\sum_j G_j p_{ja}\right)^2+
 b^2|\nabla\phi_a|^2\right]d\mu.
$$
This formula specifies a linear flow via the equations below. Vacuum constants can be discarded in a finite Fourier truncation. We use limits of smeared observables, without assuming an infinite total Hamiltonian is a well-defined operator on one fixed Fock space. In each component
$$
 p_j'=0,\quad X_j'=G_j\phi',\quad
 \pi=b^2\phi'-\sum_j G_j p_j,\quad
 (b^2\phi')'-b^2\Delta\phi=\sum_jG_j'p_j .
$$
The last source is the disturbance from measurement, including the first write's influence on the second. The canonical zero-mode momentum is conserved even during switching. Use zero winding and zero initial wave charge in that mode. No homogeneous angle operator is required.

There is a pointer at every material location. The wave has speed one and pointer transport speed zero in comoving coordinates. The change of $X_j$ at a point uses the past cone of that point. To see finite propagation for the free part, integrate $\tfrac12(\phi'^2+|\nabla\phi|^2)$ over a ball shrinking at unit speed. Its derivative is nonpositive because boundary flux is bounded by boundary energy density and $2b'/b\ge0$. Differences with no source on that cone therefore stay zero there. Smooth approximation gives the same support property on tests. Devices outside the aperture can disturb the later reading through ordinary causal propagation. Their stored data are unavailable to the observer. An apparatus physically absent outside the ball would require a different noise estimate.

Both output coordinates are evaluated at the same final time. They commute because they are the images of commuting canonical coordinates under the same symplectic flow. The first has been constant since its pulse ended. In a finite number of modes this is immediate. The bounds below give convergence in second moment of the real smeared linear observables and hence convergence of their covariance and symplectic pairings. This defines consistent Gaussian statistics for any finite list of frozen tests. In particular one need not assign simultaneous values to a free wave and its conjugate.

For related local field and probe constructions see [Fewster and Verch](https://arxiv.org/abs/1810.06512). Here the zero-speed material pointer, prescribed sensitivities and explicit disturbance budget are modeling choices.

## 2. The incident state and the blanks

Use real orthonormal Fourier modes for $d\mu$, counting two real modes per nonzero pair $`\{n,-n\}`$. Write $k=|n|$. On a flat preparatory segment with $1/\sqrt2\le b_i\le1$, take the free vacuum for $k>0$. Its symmetric covariance in $(k\phi,\phi')$ is $k/(2b_i^2)$ times the identity. Propagate through a smooth nondecreasing prehistory joining $b(0)=1$ before the write. For instance extend the reference solution a short distance back from zero, then smoothly turn its derivative down to zero farther back, choosing the interval short enough to keep $b_i>1/\sqrt2$. The preparatory history is a choice of state for the prescribed background. In the resulting state displace the means at launch by

```math
 \langle\phi_a(0)\rangle=0,\qquad
 \langle\phi_a'(0)\rangle=d\,P h_a/\sqrt3,\qquad P=2048/R^2.
```

Here $d$ is an initially unknown fair sign independent of the apparatus. **All signal means, variances, Gaussian laws and tail estimates are conditional on a fixed preparation $d$.** Mixing the two preparations gives zero signal mean and adds the squared conditional mean to the variance. The error bounds hold for each sign separately and hence also after averaging their failure probabilities.

The free evolution contracts the norm of $(k\phi,\phi')$ since the derivative of its square is $-4(b'/b)|\phi'|^2$. Thus a normalized positive time average of the free velocity has variance at most $k$ in each mode. Its row acting on the initial pair has norm at most one. The zero mode has no free velocity noise.

Use independent centered Gaussian blank pairs, including their zero modes, with symmetric covariance

```math
 V_n=\mathrm{Var}\,p_{j,n}=\frac{\nu}{(1+k^2/L^2)^2},\qquad
 \mathrm{Var}\,X_{j,n}=\frac{1}{4V_n},\qquad
 \mathrm{Cov}_{\rm sym}(X_{j,n},p_{j,n})=0,
 \quad \nu=\frac1{2R},\quad L=\frac6R .
```

The spatial correlations of the prepared blank are a resource. These are minimum uncertainty pairs. Point values of $X_j$ are not used.

## 3. Noise and signal

For the first cosine component use the frozen record $Z_j(h)=X_j(h)/I$ for real tests $h$ with square integrable derivatives up to order two. It is called $X(h)$ in the [digitization note](Counts/README.md). This record integrates kinetic velocity. During switching $\phi'-\pi/b^2=\sum_jG_jp_j/b^2$ has zero conditional mean, but the pointer momenta fluctuate. The sign error estimates concern the frozen pointers. Put $`(S_0,S_1,S_2)=(\|h\|^2,\|\nabla h\|^2,\|\Delta h\|^2)`$ in the normalized volume. Then

```math
 \boxed{\mathrm{Var}\, Z_j(h)\le
 \sqrt{S_0 S_1}+8\nu S_0+
 \frac{S_0+2S_1/L^2+S_2/L^4}{4\nu I^2}.}
```

Indeed, the free contribution is bounded by $\sum k|h_n|^2\le\sqrt{S_0 S_1}$. Each unit pointer momentum drives a mode by $G_j'/b^2$. Contraction bounds its velocity response by $\int|G_j'|\le2$ for all times, also for $k=0$. A positive normalized average preserves that bound. Two independent momenta contribute at most $8\nu S_0$. Finally the blank position gives the last term by Parseval. Its covariance with its own momentum vanishes in the symmetric sense. The two output slots need not be statistically independent.

Choose the normalized aperture

```math
 f(x)=\frac{315\pi^2}{8R^3}(1-|x|^2/R^2)_+^3 .
```

Integration gives $`\int x_1^2 f\,d\mu=R^2/11`$, hence $`\int f\cos x_1\,d\mu\ge1-R^2/22`$. The mean uses the unforced solution of [the sign estimate](Clock.md) with $s=u$. On the ball the two mean signs are $d,-d$. The mean magnitude for $f$ exceeds $330/R^2$ at both slots and the mean density is bounded everywhere by $P/\sqrt3<1200/R^2$. At $R=1/2$ the respective $S_i$ are below $1392,75136,6511786$. The three noise terms each scale as $R^{-4}$, so $`R^4\mathrm{Var}\, Z_j(f)\le3062.5`$. The [sharper integration](Counts/README.md) gives $R^2$ times standard deviation below 54.90.

Even with an added deterministic error up to $10/R^2$, either sign failing without overflow requires a Gaussian excursion beyond $5.7$ standard deviations in the adverse direction. The two-tail union bound $2e^{-5.7^2/2}<2\times10^{-7}$ needs no independence. With the actual smaller rounding errors, [the 30-bit design](Counts/README.md) gives the stronger bound stated at the start, including overflow. It evaluates 22,209 overlapping, weighted cell tests and routes their packets by $s=3.140104<\pi$. This includes the time to cross each cell.

A person who knew these signs always came in opposite pairs could infer the second from the first. [A separate control](Control/README.md) changes the later signal while preserving all early observations. That control changes the incident preparation. It tests what the receiver measures.

## 4. Finite additional energy

Compare expectations to the same unforced evolution on the same geometry, with no incident displacement. This subtraction removes the common vacuum. The coherent wave starts with excess $wP^2/2$ in $H_0$ units. The individual pointer momentum variances sum to
$$
 S=\sum_{n\in\mathbb Z^3}V_n\le\nu\left[1+\sum_{j=1}^{m}(24j^2+2)+26L^4/m\right],
 \qquad m=\lfloor L\rfloor.
$$
Group by maximum absolute component $j$ and bound the tail by $\sum_{j>m}j^{-2}\le1/m$. This is at most 60,553 for $R=1/2$ and is $O(R^{-4})$ in general. Relative to the same coherent input with switching disabled, the response estimate for the full pair $(k\phi,\phi')$ bounds the extra mean wave energy from pointer momenta by $4wb S$ per component in $H_0$ units. Relative to the undisplaced unforced state, also include the propagated coherent energy. Contraction of the free pair bounds that contribution by $wbP^2/2$ across all six fields. The centered independent pointer momenta give zero cross term with the incident field.

For the work due to switching, each of the two source terms contributes $wG_j'\langle p_{j,n}\phi_n'\rangle/b$ per mode. The absolute covariance is at most $2V_n$ by independence and the response estimate. Thus the integral of the absolute **mean work rate** per component is bounded by $8wS$. It is not an upper bound on every individual work outcome. Multiply both component bounds by six for the full apparatus.

Finite excess and finite mean work do not provide a quantum battery, a covariant stress tensor for the prepared devices or the energy of the digital network. This model still has an external specification of the metric and clock. A physical account of state preparation, backreaction and storage in the same system remains open.
