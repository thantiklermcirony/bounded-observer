# What an imperfect supply costs

**Daniel John Murray · Bounded Observer R424 · 30 December 2026 · Written result for review**

[Marked-particle machine](../Draft-R423/Flow.md) · [Transport estimate](../Draft-R423/Current.md) · [Calculation](supply.py) · [Output](supply.txt)

The earlier machine had a full left half and an empty right half. What happens if the left has holes and particles on the right can flow back? The experimenter can mark **one fixed site** on the left, with no census of the other particles. The cost separates into a distance penalty and a reliability penalty. As the two densities approach each other the second grows faster.

## 1. The law and the experiment it covers

Keep the fixed R423 hopping machine, with a single marked particle, and read one minus its crossing flag at distance $D\ge1$. Set
$$
 \tau=Jt/2,\quad U=JT/2,\quad h=1/8,\quad R=hU/\pi,\quad M=\lceil100U\rceil .
$$
The chain runs from $-M$ to $M$. Choose an initial tag site $x\le0$ and place the marked particle there with certainty. Fill each other site through zero independently with an ordinary particle with probability $p$. To the right use probability $q$. No preparation is discarded. The tag travels with its particle. It can cross the flag link $(D-1,D)$ in either direction, toggling the initially zero flag each time.

For known $`1/4\le q<p\le3/4`$, write $\Delta=p-q$. The infimum over horizons and fixed tag positions, at error $0<\epsilon\le2^{-40}$, satisfies

```math
 \boxed{JT_{\min}=\Theta\!\left(
     \frac{D}{\Delta}+\frac{\log(1/\epsilon)}{\Delta^2}
 \right).}
```

Constants are uniform over these densities and $0<\delta\le1/8$. The signals are $|d|\le\delta$ and $|d-1|\le\delta$. The error must hold throughout $[3T/4,T]$ for one visitor. Probabilities include the preparation randomness. The lower bound concerns this machine and the specified random supply. Different readouts, designed correlations or an initial tag on the right require separate analysis.

The upper guarantee also tolerates an adversary who sees the launch configuration and changes up to $\lfloor\Delta R/100\rfloor$ ordinary site occupations before evolution. The tag and the apparatus stay intact. The lower bound for a guarantee against that adversary follows by permitting zero changes.

## 2. A net count with two directions

First leave all sites unmarked, including $x$ with its ordinary Bernoulli occupation. Denote the initial and final positive-site counts by $K_+(0)$ and $K_+(t)$. Write
$$
 Q=K_+(t)-K_+(0),\quad
 a=p(1-q),\quad b=q(1-p),\quad V=a+b .
$$
In this comparison calculation the initial positions are classical random variables. Observing their number at the start would leave the ensemble unchanged. No initial measurement is used by the machine.

Let $W$ be the single-particle propagator and $P$ the positive-site projection. Write $\lambda_j$ for the squared singular values of $PW(I-P)$ between the two sides and $\mu=\sum_j\lambda_j$. This $\mu$ is the fully filled left-to-right transmission sum of [Current](../Draft-R423/Current.md). Then
$$
 \mathbb E z^Q=\prod_j
 [1+\lambda_j(a(z-1)+b(z^{-1}-1))]\qquad (z>0).
$$
In particular $Q$ has the law of independent increments taking values $+1,-1,0$ with probabilities $\lambda_j a,\lambda_j b,1-\lambda_j V$. Its mean is $\Delta\mu$ and variance at most $V\mu$.

**Proof.** The initial unmarked ensemble has constant weight within each sector of fixed left and right particle counts. Changes of one-particle basis within either half preserve it and the initial count. Put $P'=W^\dagger P W$. Diagonalize its compression to the left. For a unit eigenvector $u_j$ with $0<\lambda_j<1$,

```math
 P'u_j=\lambda_j u_j+\sqrt{\lambda_j(1-\lambda_j)}\,v_j
```

for a unit right vector $v_j$. The projection identity makes the $v_j$ orthonormal and gives the other column of the two-dimensional block, with diagonal $1-\lambda_j$. A left eigenvalue one pairs with a right zero of $P'$ since $P'$ and $P$ have equal rank. The remaining unchanged directions have zero transfer. This constructs independent pairs of modes for counting on the exterior space used in Flow. Each factor starts with independent occupations of probabilities $p,q$. Zero or two particles give no net transfer. A single particle changes sides with probability $\lambda_j$ in either direction. Because the initial weights factorize and both count observables add over the blocks, multiplication gives the formula.

For any finite chain and any time we also have $\mu\le h\tau$. Indeed $\mu=\mathrm{tr}(P W(I-P)W^\dagger)$ starts at zero. Its derivative in $\tau$ pairs the evolved projection with $i[H_d,P]$, whose only nonzero eigenvalues are $\pm h$ since only the cut link contributes. Its absolute value is at most $h$.

## 3. A fixed tag implements a random threshold

For an initial occupation set $S$ let $K_D$ be the final count at $D,\ldots,M$. Define

```math
 Z=K_D-\#(S\cap[x,M]),\quad
 B=\#(S\cap[x,0]),\quad N=\#\{\text{final particles at }1,\ldots,D-1\}.
```

Thus $Z=Q-N-B$. If $x$ is occupied and marked, $Z\ge0$ means the marked particle is across the flag. The threshold is its rank counted from the right. Particles cannot pass one another. For each fixed launch configuration the ordered-position isometry of [Flow](../Draft-R423/Flow.md) puts the tag at exactly that rank in every occupation basis state and the flag at its present side. The scalar probability calculation therefore applies to the coherent evolution within that configuration. The launch ensemble is a classical mixture of these configurations.

**Insertion bound.** Conditional on $S$, $K_D$ has the law of a sum of independent Bernoulli variables. Their probabilities are the eigenvalues of the compression of $W^\dagger P_D W$ to $S$, with $P_D$ the projection onto $[D,M]$. This follows by the squared Slater minors and Cauchy–Binet, as in Flow. Adding one launch site extends the compression by one row and column. Its ordered eigenvalues interlace the old ones by the min-max principle. Pairing descending eigenvalues gives stochastic domination over the old count. Dropping the largest new eigenvalue gives domination in the other direction by the old count plus one. A common uniform quantile therefore couples the two final counts to differ by zero or one, with the new count larger or equal.

Forcing occupancy at $x$ increases the initial rank threshold by one if the site was empty. Under this coupling the actual marked excess lies between $Z-1$ and $Z$. Each additional occupation change shifts it by at most one in either direction, since a single insertion changes both counts by zero or one with the same sign. These comparisons hold conditional on each initial configuration. They can be iterated after adversarial changes depending on that configuration. No coupling of physical trajectories is assumed.

## 4. An explicit upper guarantee

For the upper bound alone allow any $`0\le q<p\le1`$. Let
$$
 L=\left\lceil\frac{2\Delta R}{5p}\right\rceil,\qquad x=1-L .
$$
Choose $U\ge2\cdot10^7$, $\Delta R\ge100$, $D\le\Delta R/10$. The site exists since $L\le2R/5+1$. In the unmarked comparison $B$ has binomial law with mean in $[0.4\Delta R,0.41\Delta R]$.

During the full read window [Current](../Draft-R423/Current.md) gives $\mu\ge2R/3$ for the low signal and $\mu\le R/5$ for the high signal. Put $w=\Delta R/16$.

* On the low band it suffices that $Q\ge\mu\Delta-w$ and $B\le pL+w$. Then $Z\ge(2/3-0.41-2/16-0.1)\Delta R$. Subtracting one for the tag and $\Delta R/100$ for changes still leaves a positive excess.
* On the high band it suffices that $Q\le\mu\Delta+w$ and $B\ge pL-w$. Then $Z\le(0.2-0.4+2/16)\Delta R$. Even after the allowed changes the excess stays negative.

For either count $Y=Q,B$ and $|s|\le1$,
$$
 \log\mathbb E e^{s(Y-\mathbb E Y)}\le\pi RVs^2 .
$$
Use $\log(1+y)\le y$ and $e^s-1-s\le s^2$ on the product in Section 2. The coefficients are bounded by $\mu V\le hUV=\pi RV$ for $Q$, and by $pL\le0.41\Delta R\le\pi RV$ for $B$. Apply the exponential Markov inequality with either sign and $|s|=\Delta/(32\pi V)$. The sum of the two relevant tail bounds gives

```math
 \Pr(\text{error})\le2\exp\!\left[-\frac{\Delta^2 R}{1024\pi V}\right].
```

There is no independence assumption between $B$ and $Q$. Thus it suffices also to take $R\ge1024\pi V\log(2/\epsilon)/\Delta^2$. These conditions prove the upper order.

## 5. An equilibrium comparison charges only active modes

For the converse take $`1/4\le q<p\le3/4`$ and no adversarial changes. Fix $d=0$ and $t=T$. The marked particle must be on the far side of the flag with probability at least $1-\epsilon$. Its law is that of the unmarked comparison conditional on $x$ occupied, with the crossing event defined by rank. Crossing requires $Q\ge1$. Summing the probabilities of positive increments and dividing by the probability $p$ of initial occupancy gives
$$
 1-\epsilon\le\mu a/p=(1-q)\mu .
$$
In particular $\mu\ge3/4$. Conversely the insertion bound shows that crossing implies $Z\ge0$ in the unmarked coupling. Therefore
$$
 \Pr_{p,q}(Q<0)\le\epsilon .
$$

Compare with independent occupations of the **same** probability $r$ on both sides. The unmarked state is then constant within each total-number sector and stationary under every signal. This is the equilibrium used here. It is a reference ensemble for the net count, without the prepared tag. Choose
$$
 r=\frac{\sqrt{pq}}{\sqrt{pq}+\sqrt{(1-p)(1-q)}},\qquad
 I=-2\log(\sqrt{pq}+\sqrt{(1-p)(1-q)}).
$$
The relative entropy of the equilibrium net-count law with respect to the actual unmarked net-count law is at most $\mu I$. To see this, first sample an activation bit with probability $\lambda_j$ for each pair. If active, sample both occupations and report their difference. Otherwise output zero without sampling occupations. The law is exactly Section 2. For Bernoulli relative entropy $D_{\rm B}$, the cost of comparing these complete lists is

```math
 \sum_j\lambda_j[D_{\rm B}(r\|p)+D_{\rm B}(r\|q)]=\mu I .
```

The equality follows by substitution. The log-sum inequality makes the entropy no larger after reducing the list to the sign of its sum. This calculation charges the occupation contrast in transmitted modes. It does not count the size of unused reservoirs.

At equal density the increment law is symmetric. With $c=r(1-r)\ge3/16$, its characteristic function for the total count is
$$
 \prod_j[1-2c\lambda_j(1-\cos u)] .
$$
Every factor is nonnegative. For half the interval $[-\pi,\pi]$ we have $\cos u\le0$, so the product there is at most $e^{-2c\mu}$. Averaging over the interval extracts the mass at zero. Hence
$$
 \Pr_{r,r}(Q<0)\ge(1-e^{-2c\mu})/4>1/20.
$$
If an event has reference probability $z$ and actual probability at most $\epsilon$, its binary relative entropy is at least $z\log(1/\epsilon)-\log2$, by bounding the binary entropy. Thus
$$
 \mu I\ge \frac1{20}\log(1/\epsilon)-\log 2
 \ge\frac1{40}\log(1/\epsilon).
$$

For explicit constants set $H=(\sqrt a-\sqrt b)^2$. Then $I=-\log(1-H)$ and $H\le1/4$ on the interior square, with its maximum at the opposite endpoint densities. This follows by monotonicity of $\sqrt{p(1-q)}-\sqrt{q(1-p)}$ in each variable for $p\ge q$. Therefore
$$
 I\le \frac43 H\le\frac{4\Delta^2}{3V}<4\Delta^2,
$$
using $V\ge3/8$. Since $\mu\le hU$, this proves $U\ge\log(1/\epsilon)/(160 h\Delta^2)$. Also $\mu\Delta^2/V\ge(3/4)\log2>1/2$.

## 6. Distance also costs more near equal density

For the unmarked comparison, $N$ stochastically dominates a binomial count on $\ell=D-1$ sites at density $q$. Start with the stationary homogeneous product at $q$, add particles on the left to obtain density $p$, and use the insertion bound for the final count on $[1,D-1]$. Thus for $\ell\ge64$ the probability of $N<\ell/8$ is at most $16/\ell\le1/4$ by the binomial variance bound. Also $Q\le\mu\Delta+2\sqrt{\mu V}$ except with probability at most $1/4$ by Chebyshev. These two good events intersect the event $Z\ge0$, since its probability is at least $1-\epsilon$. There $N\le Q$, forcing
$$
 \ell\le8(\mu\Delta+2\sqrt{\mu V})\le8(1+2\sqrt2)\mu\Delta<31\mu\Delta .
$$
For $\ell<64$ use $\mu\Delta\ge V/(2\Delta)\ge3/8$ from Section 5. In all cases $D\le200\mu\Delta$, giving $U\ge D/(200h\Delta)$. Combining with the reliability cost proves the stated order.

At exactly equal interior densities the unmarked comparison is itself stationary. If crossing had probability at least $3/4$, the same argument would force $\mu\ge3/4$ and give at least $1/20$ failure probability. Thus a deterministic marker alone cannot make that stationary supply arbitrarily reliable under these rules. More general departures from equilibrium might encode other useful information.

[The direction test](Exchange.md) strengthens the constant. [A sharp calculation](Symmetry.md) improves the equilibrium floor to $\min(p,1/2)$ and gives the leading correction for this line. [Multiple visits](Visitors.md) retain the time order with ideal copies.

## Checks and scope

[The replay](supply.py) enumerates all initial and final occupation sets for seven sites. It compares the signed-current product with squared Slater minors, checks the two inclusion inequalities, tests the entropy comparison and checks 240 marked-position probabilities. [Synthetic output](supply.txt). These examples test identities at small sizes. The proof supplies the asymptotic statement. It assumes the calibrated static couplings, specified classical preparation and a single read. There is no claim about general thermal machines, the origin of the preparation or a law of nature.
