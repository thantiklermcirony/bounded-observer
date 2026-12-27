# Two deadlines for the same physical record

Daniel John Murray · Bounded Observer · R291 · 27 December 2026 UTC · Research draft

[Guide](README.md) · [Clock construction](edge.py) · [Numerical comparisons](spectral.txt) · [Working observer](Apparatus.md) · [Whole clock](Cycle.md)

A reading is created by motion from a preparation into a distinguishable record. How fast can this happen if we begin with no ruler and grant only a finite energy range and time-independent dynamics? The distance used here is read off the earliest nonzero response. It counts steps of a generator. Identifying these steps with regions of physical space would require more evidence.

## 1. Extracting the distance from returns

Use the programme's [finite trace representation](https://github.com/thantiklermcirony/bounded-observer/blob/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean). Supply two orthogonal questions $P,Q$ with $d=W(P)>0$ and a reversible time law $U(t)=e^{-itH/\hbar}$. The tick, time parameter, generator, questions and the ability to read them remain inputs. Unitary composition for all real times with continuity suffices for such a generator in finite dimension. The signal is

```math
 F(t)=W(PU(t)^* Q U(t)P)/d=\|QU(t)P\|_{\rm HS}^2/d .
```

Let $L$ be the first $k$ with $QH^kP\ne0$. If no such index exists there is no signal. Otherwise Taylor expansion gives

```math
 F(t)=\frac{\|QH^LP\|_{\rm HS}^2}{d(L!)^2}\left(\frac{t}{\hbar}\right)^{2L}+O(t^{2L+1}).
```

Thus $2L$ is the order of the first nonzero term in a measured return. Shifting all energies leaves it unchanged. In a strictly layered apparatus it is at least the number of layers that must be crossed. Cancellations can increase it. These orders can differ sharply from a count of edges in a drawing.

Define $B$ to be the difference between the largest and smallest energy with nonzero launch weight $\mu_E=\mathrm{Tr}(P\Pi_E)/d$. A known upper bound also works. If available, the squared modulus of the normalized complex amplitude $W(PU(t))/d$ has outermost frequency $B/\hbar$ because all pair weights are nonnegative. Inferring its true support from finite noisy samples would require a detectability premise. A tiny extra coupling can similarly change the exact order of a zero. Section 6 gives a finite alternative.

Set $\tau=BT/(2\hbar)$ for a deadline $T$. Take $B>0$ and $L\ge1$. No restriction is placed on hidden dimension except finiteness. Compare models over all allowed generators, including freely engineered couplings.

**Perfect arrival requires $\tau\ge\pi L/2$.** Equality is possible. **For fixed target probability $p$ strictly between $e/(3\pi)$ and one, the earliest possible arrival obeys**

$$
 \tau_p(L)=L+\Theta_p(L^{1/3}).
$$

The leading constants in the times differ by a factor $\pi/2$. This holds even if the construction must use a scalar chain of exactly $L+1$ states between single input and output ports. The upper speed bound needs only the observable zero conditions. For example a 99% arrival can asymptotically take about 63.66% of the time of a perfect one at fixed bandwidth. These are one-shot probabilities at a chosen read time. Neither a persistent record nor a complete cyclic clock follows from this.

## 2. The exact finite problem is a polynomial approximation

Center and rescale the generator on occupied energies to $X$ with spectrum in $[-1,1]$. Work with the unit vector $v=P/\sqrt d$ in the matrix space with Hilbert–Schmidt norm, where operators act by left multiplication. Let $D_L$ be the best uniform error of degree below $L$ for the complex phase.

```math
 D_L(\tau)=\min_{\deg p<L}\ \max_{-1\le x\le1}|e^{i\tau x}-p(x)|.
```

Complex conjugation removes the sign convention for time. Since $Qp(X)v=0$, subtracting the polynomial before applying $Q$ shows $F(T)\le D_L(\tau)^2$.

This bound is sharp for distance at least $L$. Here is a finite construction. A minimizing polynomial exists by compactness of bounded sets of coefficients in fixed degree. At its maximum-error points the real gradients of the squared error with respect to its $2L$ real coefficients have zero in their convex hull. Otherwise strict separation gives a direction of uniform decrease on a neighborhood of the compact maximum set. Off that neighborhood the error has positive slack. This contradicts minimality. Choose a convex combination realizing zero on at most $2L+1$ points by Carathéodory's theorem.

Take those points as eigenvalues of $X$, the square roots of the weights as launch coordinates, and $Q$ the projection perpendicular to $v,Xv,\ldots,X^{L-1}v$. Use a rank-one launch here. Gradient cancellation is exactly complex orthogonality of the weighted residual to that span. Projecting the evolved vector onto $Q$ therefore gives norm $D_L(\tau)$. For positive $\tau$ the residual is nonzero, there are at least $L+1$ distinct occupied points, and the Vandermonde determinant gives distance exactly $L$. The zero-time case is immediate. The construction uses a freely chosen record projector. It need not be a scalar endpoint.

This argument adapts the established max-min relation for normal matrices described by [Liesen and Tichý](https://arxiv.org/abs/1310.5880). The physical interpretation includes the launch weights, the time and the earliest permitted record. It does not identify a unique Hamiltonian from a single return.

## 3. Exact transfer fixes the energy distribution at the minimum width

If $F(T)=1$ the evolved launch lies wholly in $Q$. Hence its scalar product with every earlier power vanishes. In phase units $\theta=ET/\hbar$ this gives

```math
 \sum_E\mu_E\,e^{i\theta_E}p(\theta_E)=0,\qquad \deg p<L.
```

The condition is unchanged by adding a constant to every phase. Put the lowest at zero. Suppose the highest is at most $L\pi$. The imaginary part using the polynomial below is an average of a nonnegative function,

```math
 \sin\theta\,\prod_{j=1}^{L-1}(j\pi-\theta)\ge0,\quad 0\le\theta\le L\pi.
```

Only grid points $j\pi$ can be occupied. If the phase width is smaller than $L\pi$, shift up by a sufficiently small positive amount and apply the same test. The lowest occupied point now has strictly positive integrand. [Lean](Record.lean) checks nonnegativity, concentration on the grid and the contradiction from a shift in clock_width.

At equality the $L$ independent moments on $L+1$ nodes force the unique weights $2^{-L}\binom Lj$ by the finite-difference identity. Conversely these weights on a uniform energy ladder give exact transfer at $\tau=\pi L/2$. A realizing scalar chain in the centered units has adjacent couplings $\sqrt{(j+1)(L-j)}/L$, $`0\le j<L`$. It is the symmetric subspace restriction of $L$ independent bit flips each of strength $1/L$. Its arrival probability is $\sin^{2L}(\tau/L)$. See [Christandl and colleagues](https://arxiv.org/abs/quant-ph/0309131) for this engineered transfer mechanism.

If the full launch space transfers at the deadline, the same argument holds for **every** pure state within that space. Polarization then gives $P\Pi_jP=2^{-L}\binom Lj P$ at each occupied level. After taking out those scalar weights, the level maps are isometries on the whole launch space. The cyclic subspace generated from the launch is a uniform ladder tensored with that space. This fixes an effective transfer law at equality. Other sectors are unconstrained. Nothing selects equality as a law of nature.

## 4. How little probability a slightly faster transfer has to lose

For **fixed** $L$ write $\eta=\pi L/2-\tau\downarrow0$. The sharp loss satisfies

$$
 1-D_L(\tau)^2=2^{1-L}\eta^2+o(\eta^2).
$$

The width-minimizing ladder from Section 3 would lose $\eta^2/L$ to leading order if simply read too soon. Retuning the spectrum matters.

For the upper bound on possible success use the phase interval $[\eta,L\pi-\eta]$ and approximate $e^{i\theta}$ by $i\eta g(\theta)+\eta^2 q(\theta)$ where

```math
 g(\theta)=\prod_{j=1}^{L-1}\left(1-\frac{\theta}{j\pi}\right),\qquad
 q(j\pi)=\frac{(-1)^j}{2}\left(2^{1-L}-\mathbf 1_{\{0,L\}}(j)\right).
```

The $`L`$th finite difference of the prescribed $q$ values is zero, since the binomial average of the endpoint indicator is $2^{1-L}$. Hence $q$ can have degree below $L$. The squared error is uniformly

```math
 1-2\eta\sin\theta\,g(\theta)
 +\eta^2\left(g(\theta)^2-2\cos\theta\,q(\theta)\right)+O_L(\eta^4).
```

Away from grid points the nonnegative first-order penalty dominates. Near an interior grid point the second-order coefficient tends to $-2^{1-L}$. Near either endpoint the penalty function $`\sin\theta\,g(\theta)`$ equals the distance to the endpoint times $1+o(1)$, at least $\eta(1-o(1))$. The second-order coefficient tends to $2-2^{1-L}$. Taking a convergent subsequence of putative violating maxima exhausts the compact interval and proves the claimed upper bound on success.

For the matching lower bound use phase nodes $0,\pi,\ldots,L\pi$ moving only the two endpoints inward by $\eta$. For nodes $x_j$ in increasing order let $w_j$ be proportional to $1/\prod_{k\ne j}|x_j-x_k|$. Their normalized signed sum with alternating signs kills every polynomial of degree below $L$ by interpolation. Thus the endpoint amplitude can be taken as the weighted sum of the alternating phases. In detail, orthonormalizing polynomials in the discrete weights gives a tridiagonal multiplication matrix. The last orthogonal polynomial has values $(-1)^{L-j}$, by the same cancellation and unit norm. This is the inverse spectral construction used in [Vinet and Zhedanov](https://arxiv.org/abs/1110.6474). The amplitude here has magnitude $1-2w_0(1-\cos\eta)$ near the deadline and $w_0\to2^{-L}$. Squaring proves the formula. The [calculation](spectral.txt) checks both parities including one link.

## 5. The large-distance frontier

Let $c_j$ be the Fourier coefficients of $e^{i\tau\cos t}$. Truncating at order $L-1$ gives a polynomial through $T_j(\cos t)=\cos jt$. Shifting the contour down by $ia$ for $a>0$ gives

```math
 |c_j|\le e^{b-ja} B_0(b),\qquad b=\tau\sinh a,\qquad
 B_0(b)=\frac1\pi\int_0^\pi e^{-b(1-\cos t)}\,dt .
```

For $\tau=\alpha L$ and fixed $0<\alpha<1$, take $a=\mathrm{arcosh}(1/\alpha)$. Even using $B_0\le1$, the amplitude is at most

$$
 \frac{2}{1-e^{-a}}e^{-L(a-\sqrt{1-\alpha^2})}.
$$

It is exponentially small. Exact silence outside a cone does not hold in this finite continuous model.

The transition is sharper. For real $x$ the Chebyshev terms with even indices are real and the odd terms are imaginary. Bound the two scalar tails separately **before** applying the spectral theorem. This extends the scalar endpoint estimate in [edge.py](edge.py) to all systems of Section 2. The uniform error is bounded by

$$
 D_L(\tau)\le
 2 B_0(b)e^{b-La}\frac{\sqrt{1+e^{-2a}}}{1-e^{-2a}}.
$$

The right side is increasing in $\tau$ since $e^b B_0(b)$ is the average of $\cosh(b\cos t)$. Use $a=hL^{-1/3}$, $h=3^{1/3}$, and the elementary Gaussian estimate $B_0(b)\le(1+o(1))/\sqrt{2\pi b}$ proved in the script. For fixed real $s$,

$$
 \limsup_{L\to\infty} \sup_{\tau\le L+sL^{1/3}} D_L(\tau)^2
 \le \frac{e}{3\pi}\exp(2hs).
$$

The supremum is over nonnegative times. Any fixed target $p>e/(3\pi)$ needs excess time at least $(\log(3\pi p/e)/(2h)+o(1))L^{1/3}$.

For attainability take $\tau=(1+\delta)L$, $0<\delta\le\pi/2-1$. The [constructive proof and checks](edge.py) give

$$
 P_{\rm endpoint}\ge1-2560\exp(1/2-L\delta^{3/2}/10)
 \quad\text{if }L\delta^{3/2}\ge100 .
$$

Here is the construction. Begin with $L-1$ Chebyshev extrema, indexed from $-(L-2)/2$ to $(L-2)/2$, so $y_j=\sin(\pi j/(L-2))$. Replace a central band $|j|\le r$ by $\pi j/\tau$, where $r$ is the largest grid index at most $L\sqrt\delta/5$. Insert two more values at $\pm\pi(r+1)/\tau$. This makes exactly $L+1$ nodes. Central transfer phases agree after accounting for the alternating signs. In the reciprocal product weights the compressed central region gains exponentially. The inserted pair suppresses the total outer weight enough to avoid a logarithmic factor in the deadline. For all constants, the ordering of the nodes and the two parity cases see the proof in the script.

Taking $L\delta^{3/2}$ to be a sufficiently large constant depending only on the desired error finishes the order estimate. The optimal coefficient remains open. The much smaller examples in [spectral.py](spectral.py) use a simpler alternative without the inserted pair. Their reported probabilities come from the finite products. The asymptotic bound need not be informative at those lengths.

Ballistic transmission is well established, including [chains with tuned boundaries](https://arxiv.org/abs/1203.5516). The optimization here fixes total occupied spectral width, permits general engineered couplings and uses a single inspection. The earlier R249 calculation used a bound on individual links and allowed collection across a tail. Neither bound silently substitutes for the other.

## 6. What an observer can test without certifying a zero

Suppose a proposed generator has been scaled to $[-1,1]$, and a finite set of independent tests gives upper bounds $\varepsilon_j$ on $`\|Q T_j(X)v\|`$ for $`j<L`$. A proposed polynomial $`q(x)=\sum_{j<L}a_j T_j(x)`$ then gives the finite statement

```math
 \sqrt{F(T)}\le\|e^{i\tau x}-q(x)\|_\infty+
 \sum_{j<L}|a_j|\varepsilon_j .
```

A lower confidence bound exceeding the right side falsifies the joint premises. The $\varepsilon_j$ need certified controls or independent model bounds. They do not follow from one small-time data point. An unobserved spectral tail also needs to be included or bounded. These limitations matter before interpreting an experimental discrepancy.

For instance [cert.py](cert.py) checks a degree-eight polynomial with amplitude residual below 0.986 at $\tau=4\pi$ by rational arithmetic and interpolation bounds. At distance at least nine the perfect-zero model implies success below 97.2196% for arrival alone. In contrast, eight ideal layers can arrive perfectly at that same time. [The decision experiment](Apparatus.md) applies this separation with every late trial charged.

The result begins with the return law and an additional stationary unitary. There is no chosen spatial dimension, lattice metric or observer-independent speed in the hypothesis. The count $L$ is relative to the generator and the questions. Its conversion to a spatial separation, a shared physical clock, a relativistic cone or gravitational dynamics is still open. The width $B$ must stay controlled in any family used for a speed claim.
