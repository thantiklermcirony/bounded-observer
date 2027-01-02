# What one return point can identify

**R574 · Main argument for an observer with a local clock**  
[Exact examples](returns.py) · [Transcript](returns.txt) · [Lean](Returns.lean) · [Axioms](Returns-log.txt)

Imagine two rooms joined at a single point. A walker leaves it. The observer at the join can see the chosen side and count ticks until the walker returns. No lengths, angles, forces or global map need be supplied. What can this record settle?

There are two answers. Three ticks suffice to test a specific relation under matching of the two rooms. A finite list of return probabilities determines a stronger, purely observational equivalence when the number of accessible decay modes is bounded. There is a sharp cost for knowing too little about those modes.

## 1. A dynamics and a local reading

Take a finite irreducible reversible discrete-time Markov chain with port $o$ and nonempty sides $x,y$ meeting only there. A tick includes any stay in place. Let $m_i=\pi_i/\pi_o$ for stationary probabilities $\pi_i$ and let $w_{ij}=m_iP_{ij}=w_{ji}$. Thus $m_o=1$ and $m_i=\sum_j w_{ij}$. This is an operational definition of weights. Reversibility, the physical clock and a reliable way to detect returns are inputs. No Euclidean structure occurs in this definition.

For side $i$ let $a_i$ be the probability of entering it on the next step from $o$. Let $D_i(k)$ be the probability of entering this side and returning for the first time on tick $k+2$. Put $M_i=\sum_{v\in i}m_v$. Mean time on the side per port excursion is $M_i$ by stationary occupation, or by the explicit inverse below. An empty excursion is a hold at the port.

To connect to [R573](https://github.com/thantiklermcirony/bounded-observer), make one further hypothesis. The two interiors are matched, every nonport mass on side $y$ is $r$ times its mate, and all off-diagonal conductances on that side, including contacts with the port, are $t$ times their mates. Holds fill the remaining row probabilities. Assume all entries are admissible. Let $K_i$ denote the killed interior matrix, obtained by deleting the port and the other side. Then

$$
 a_y=t a_x,\qquad M_y=r M_x,\qquad
 I-K_y=(t/r)(I-K_x),\qquad D_y(0)=(t^2/r)D_x(0).
$$

The last equality follows by summing each outward probability times the immediate inward probability. The missing information is exactly the change of clock $t/r$ in the interior. The port entry ratio alone does not determine it.

## 2. Three ticks, including which way the error points

Give an entry to $y$ sign $+1$, an entry to $x$ sign $-1$ and a hold at $o$ sign zero. Start at $o$. If tick one leaves the port and tick two is back at the port, multiply the first sign by the new departure sign at tick three. Otherwise return zero. The Markov property at the return gives

$$
 \mathbb E T=(a_y-a_x)(D_y(0)-D_x(0))
    =a_xD_x(0)(t-1)(t^2-r)/r .
$$

The formula does not need stationary initialization on the whole graph. At $t^2=r$ the positive and negative scores have equal probabilities. The other trivial zero is $t=1$. The directed test uses one three-tick trial on a chain prepared at $o$. For an independent series on one continuing walk start each new block on a return after its predecessor. The gaps until those starts have no fixed bound. The [mesh example](Mesh.md) uses disjoint pairs of excursions.

For the specific flat Voronoi model on each arm, a length dilation by $s$ gives geometric mass ratio $r=s^d$ and conductance ratio $t=s^{d-2}$ at equal coupling. For $d>2$ and $s\ne1$, the sign of the trial mean is that of $d-4$ in **either** order. The example of [Shape](Shape.md) shows that a change in coupling can fake the zero. The calculation for the geometric case imports the area, length and volume laws. It does not derive the dimension or a Lorentzian signature from a finite observer. Tick count is fresh information beyond an untimed list of departures.

**Three is minimal for this directed expectation with only port and side readings.** Consider the three-state subclass with no port hold. The two-step events are return after $x$, miss after $x$, return after $y$, miss after $y$. A statistic with randomization and stopping by tick two is a fixed linear combination of their probabilities. At balance the two return probabilities agree, and each of the probability vectors proportional to $(1,1,1,1),(1,2,1,1),(1,1,1,2)$ occurs. The launch probability into each side is its pair sum and the inward probability is the return entry divided by that sum. Equal return entries give $t^2=r$ for the one-site rooms. Vanishing on the three vectors forces the two miss coefficients to vanish and the return coefficients to be opposite. The remaining expectation changes sign on swapping the rooms. This argument includes the equal-scale limit by continuity. It leaves tests with a known order, multiple preparations or new instruments open.

## 3. An observer who waits longer

On one side omit the subscript. Write $K$ for the interior transition matrix, $e$ for the port launch row and $b=(I-K)\mathbf1$ for the return column. Then $D(k)=e K^k b$. With inner product weighted by the $m_v$, the killed operator is self-adjoint, $e_v=m_v b_v$, and the probability of staying away on this side through tick $n+1$ is

$$
 S_n=e K^n\mathbf1=\langle \mathbf1,(I-K)K^n\mathbf1\rangle_m .
$$

Finite connectedness gives a positive chance of return within a fixed finite block from every state, hence spectral radius below one. Use orthogonal spectral projectors $\Pi_\theta$ of $K$ in that inner product. For every visible atom define

```math
 \lambda=1-\theta,\qquad z=a\lambda,\qquad
 \nu(z)=\lambda\|\Pi_\theta\mathbf1\|_m^2/a .
```

These are positive weights summing to one. Distinct eigenvalues with zero projection leave no atom. In particular positive weights do not require nonnegative $\theta$. We obtain

$$
 S_n=a\sum_z\nu(z)(1-z/a)^n,\qquad
 D(k)=S_k-S_{k+1}=\sum_z\nu(z)z(1-z/a)^k,\qquad
 M=a^2\sum_z\nu(z)/z .
$$

The mass identity also follows from $\sum_n S_n=M$. For related spectral methods see [Aldous and Fill, chapter 3](https://www.stat.berkeley.edu/users/aldous/RWG/Book_Ralph/Ch3.S4.html). The same calculation applies to some measured quantum systems with a self-adjoint transfer on a larger space. A dark sector can then have zero observable mass. See [Quantum](Quantum.md).

Call the rescaled return laws equal when their probability measures $\nu_x,\nu_y$ on $z$ agree. At balance in matched rooms the matrices $a_i(I-K_i)$ are identical and the normalized weights agree as well. Conversely equality of these laws implies $M_y/M_x=(a_y/a_x)^2$. This converse does not require matching. It sets a stronger test than equality of the two inverse moments alone.

If $a_y=t a_x$ and $t\ge1$, equality gives the whole held-out prediction

$$
 D_y(n)=\sum_{j=0}^n {n\choose j} (1-1/t)^{n-j}t^{-j}D_x(j).
$$

Indeed $1-z/a_y=1-1/t+(1-z/a_x)/t$. Every later return probability on the more frequently entered side follows from the other side and the observed launch ratio. No geometric exponent is fitted. The formula also holds algebraically for $t<1$ but then exchanging the labels gives a convex combination. The [exact example](returns.txt) tests all sixteen predictions on irregular three-site rooms.

**What equality identifies.** On the cyclic subspace generated by the normalized launch vector $(I-K)^{1/2}\mathbf1/\sqrt a$ and $a(I-K)$, a basis of normalized nonzero projections has one vector per atom. In that basis the latter operator is diagonal with entries $z$ and the former vector has components $\sqrt{\nu(z)}$. Equal laws are exactly orthogonal equivalence of these two marked cyclic representations. Unseen subspaces, extra links and a unique global geometry do not follow.

In the lazy case with $\theta\ge0$, put one leaf at each atom, launch it with probability $a\nu(z)$, and let it return with probability $z/a$ and otherwise hold. This is a reversible star. Its leaf mass is $a^2\nu(z)/z$. Thus all such one-port data have an explanation with **no links between the hidden sites**. Equal laws admit a pair of these stars with conductances scaled by $t$ and masses by $t^2$. This constructive equivalence limits any claim to have inferred the actual spatial geometry from this record.

## 4. Sharp horizon for an exact probability table

The normalized moments are port observables. Write $J_0=1$ and, for $j\ge0$,

$$
 J_{j+1}=a^j\sum_{k=0}^j(-1)^k {j\choose k} D(k)=\sum_z\nu(z)z^{j+1}.
$$

This follows from the binomial theorem. A first-return table through tick $2N$ gives $J_0,\ldots,J_{2N-1}$. If each of two candidate laws has at most $N$ visible atoms, equality of these moments forces equality of the measures. Subtract the two laws and use their union of at most $2N$ points. Every single-point indicator on the union is a polynomial of degree at most $2N-1$ by interpolation. All the signed weights therefore vanish.

The [Lean argument](Returns.lean) proves the finite moment implication by eliminating one point at a time. It derives the binomial transformation from the atomic likelihood, proves equality of all later return probabilities and of mass at fixed launch probability, and proves the cross-room mass identity for equal transformed moments. It takes the finite spectral representation as input. The geometric, operator and sharpness arguments are written proofs.

**One tick less can conceal arbitrarily much mass.** Fix $a_x=1/4,a_y=1/2$. Choose $2N$ distinct numbers $`0<z_1<\cdots<z_{2N}<1/8`$. Define

$$
 c_i=1\big/\prod_{j\ne i}(z_i-z_j).
$$

Polynomial interpolation and extraction of the leading coefficient give $\sum_i c_i z_i^k=0$ through $k=2N-2$ and one for $k=2N-1$. The signs alternate. Separate the positive and negative parts and divide both by their common total to obtain two probability laws of $N$ atoms. Build the two lazy stars of §3. One world uses the positive law on both sides. The other changes only side $y$ to the negative law. The launch probabilities and every return probability through tick $2N-1$ agree, including the remaining survival probability. Excursions regenerate at $o$, so even full censored **port and side histories** from this start agree through that horizon. The first difference occurs at tick $2N$.

As $z_1$ decreases to zero with the other points fixed, the weight on this smallest atom has a positive limit and its contribution to the negative law's inverse moment diverges. The positive law has bounded inverse moment. Thus even the ratio of masses is unbounded across indistinguishable alternatives with only one missing tick. The [rational check](returns.txt) realizes this for one to six atoms. At six atoms the mass factor exceeds 49 million while the first probability difference is below $6.3\cdot10^{-15}$. The exact horizon gives no guarantee of a useful sample size.

## 5. A lower bound before identification

For any polynomial $Q$,

$$
 M/a^2-\mathbb E_\nu[2Q(z)-zQ(z)^2]
 =\mathbb E_\nu[(1-zQ(z))^2/z]\ge0 .
$$

If $z\ge\delta>0$ is separately known, the same residual is at most $\mathbb E_\nu[(1-zQ(z))^2]/\delta$. With no such guarantee the counterexample in §4 applies. For degree less than $k$ the best lower bound uses $v_i=J_i$ and $H_{ij}=J_{i+j+1}$ for $`0\le i,j<k`$. When at least $k$ points occur, $H$ is positive definite by the polynomial root bound. Maximizing $2v^\top b-b^\top H b$ over coefficients gives $v^\top H^{-1}v$. When $k$ reaches the number of points the interpolant of $1/z$ gives equality. In the three-site example the lower bounds rise from 1.15163 to 1.89354 to the exact $23/12$ in port units.

Moment inversion near coincident or very slow rates can be ill conditioned. The signed sums can amplify experimental errors. An independent estimate of the number of **visible** modes or a lower rate bound is additional information. [Stopping](Stopping.md) quantifies a separate route with visible state identities and shows why an exact random volume bit under a hard deadline is generally impossible. A signed test of a relation can be easier than sampling the two quantities it compares.

## 6. Connection to the fluctuation law

If the observer also recognizes a fixed marker $j$ in a room, the chance $h_j$ of visiting it before port return is the effective conductance between $o$ and $j$ in units $m_o=1$. Indeed the probability of hitting $j$ before $o$ is harmonic between the two boundary values zero and one. The net current leaving the port under that unit voltage difference is the first-step hit probability. This is the classical [escape and resistance identity](https://arxiv.org/abs/math/0001057). A second side attached only at $o$ draws no current in the first side's boundary problem.

Conditional on success at either marker, the odds for the $y$ marker are therefore $R_x/R_y$, using effective resistances and matched targets. This is exactly the fluctuation comparison of R573 without making Gaussian draws. The occupation odds are $M_y/M_x$. These odds come from two aspects of a single dynamics. They are not independent bits if read from the same excursion. Use independent blocks, or account for dependence as in [Stopping](Stopping.md).

A count-based version recovers the full covariance. Let $N_i$ count visits before return to each nonport site, including stays. Put $A$ equal to the pinned conductance Laplacian, $G=A^{-1}$ and $D=\mathrm{diag}(m_i)$. The killed fundamental matrix is $(I-K)^{-1}=GD$. Multiplying on the left by the launch row gives $\mathbb E N_i=m_i$. Ordered pairs of visits with the second at or after the first give expectation $m_i G_{ij}m_j$. Adding the reverse order counts a coincident visit twice, so

$$
 \mathbb E[N_iN_j]+\mathbf1_{i=j}\mathbb E N_i=2m_im_jG_{ij}.
$$

There is even a signed field with this covariance using independent fair marks on visits. Keep each visit with probability one half and write $L_i$ for the resulting count. Multiply all sites by the same independent fair sign $\sigma$ and set $`Z_i=\sqrt2\,\sigma L_i/m_i`$. Conditional thinning gives $\mathbb E[L_iL_j\mid N]=(N_iN_j+\mathbf1_{i=j}N_i)/4$. Thus the mean of $Z$ is zero and its covariance is exactly $G$. Independent normalized sums of these finite-variance vectors converge in law to the corresponding Gaussian. A single field sample is generally non-Gaussian. The operation needs the stationary ratios and fresh randomization.

[LocalTime](LocalTime.md) recovers the same matrix using just single and joint hit probabilities, and obtains masses using a flag for exactly one visit per excursion. [Mesh](Mesh.md) checks both routes against a separately assembled angular Hessian. [Shape](Shape.md) supplies the winding and gain checks that the port alone lacks. In this sense one substrate can furnish both kinds of records. Its selection by nature and the physical interpretation of the reconstructed covariance remain independent questions.
