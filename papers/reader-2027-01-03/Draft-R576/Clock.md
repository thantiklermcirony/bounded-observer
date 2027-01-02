# How many return detectors test the local clock?

**R576 · Exact criterion and worst-case detector count**  
[Hidden pair](Pair.md) · [Calculation](clock.py) · [Transcript](clock.txt)

An instrument stays at one kind of site on a repeating network. Each time the walker comes back to any copy of that site, the instrument records the elapsed ticks and the displacement measured in whole periods. Which predictions survive when sites disappear from view?

* One instrument determines the slow dispersion band near zero, including the correction at fourth order. It needs the joint record of displacement and time.
* If the local clock rule of R574 holds, the angular average of that correction needs only separate timing and displacement data. Two networks can agree on both separate laws and satisfy that rule, but have different directional corrections.
* Among finite reversible periodic walks on $n$ site types, the rule can be tested by return measurements at **all but one** type. Even all exact visible histories at **all but two** can fail. The indistinguishable pair includes an actual strictly Delaunay Voronoi walk. This is a worst-case statement. Particular graphs may need fewer instruments.

The clock rule is a necessary part of the geometry test in [R574, Shape](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/returns-2027-01-02/Draft-R574/Shape.md). It concerns the relative probability of taking a step at each site. Passing this rule alone cannot establish a geometric realization.

## 1. Definitions without a supplied ruler

Use a periodic graph with $n$ types and finitely many oriented edge orbits per type. An edge $e$ runs from type $i$ to type $j$ with integer winding $z_e$ in $d$ marked periods, and has one-tick probability $P_e$. A true hold has $j=i,z_e=0$. Include both directions of a translated loop and assume pairwise detailed balance $\pi_iP_e=\pi_jP_{\bar e}$ for a strictly positive stationary law on types. Normalize $\sum_i\pi_i=1$. Require the lift to be connected. Write $P$ for the transition matrix after dropping labels.

Choose fractional representatives $y_i$ so that

```math
 p_e=y_j+z_e-y_i,\qquad
 \sum_{e:i\to *} P_ep_e=0.
```

The second equation is the Poisson solve $`(I-P)y=(\sum_{e:i\to *}P_e z_e)_i`$. The right-hand side has stationary mean zero by reversal, and the solution is unique up to translation. Define

```math
 D_i=\tfrac12\sum_{e:i\to *}P_ep_ep_e^\top,\qquad H=\sum_i\pi_i D_i .
```

Every nonzero direction sees positive energy in $H$, since cycles realize all integer periods. No length or angle was used in this construction. It does require the marking, its rank, and a single operational tick including waits. Our question is whether

$$
 \boxed{\quad \mathrm{tr}(H^{-1}D_i)=d\quad\text{for every site type }i .\quad} \tag{C}
$$

For a Voronoi walk with rates per tick $\kappa F_e/(\ell_e V_i)$ and holds completing the rows, cell volume gives $`\sum_{e:i\to *} F_e\ell_e=2d V_i`$. The harmonic position is the physical one in fractional coordinates. If $G$ is the Gram matrix of the periods, the paired-facet identity gives $H=\kappa G^{-1}$ as in R574. Hence (C). Common changes of length units or of the time gain do not determine an absolute scale here.

## 2. A measurement at a port

Start at type $o$ in period zero. Let $T$ be the first positive return tick to **any** copy of $o$, including a hold. Let $Z$ be the net winding on that excursion. The finite irreducible quotient gives an exponentially decaying tail for $T$, and winding per tick is bounded. Time reversal gives $(T,Z)$ and $(T,-Z)$ the same law.

For a function $f$ of type, the expected sum over ticks $0,\ldots,T-1$ is $`\mathbb E_o T\,\sum_i\pi_i f_i`$. Indeed the expected visit vector is stationary by shifting the index one tick, and the count at the port is one. In particular $\mathbb E_oT=1/\pi_o$.

The running harmonic displacement $Y_j$ with steps $p_e$ is a martingale, $Y_0=0$, $Y_T=Z$. Its one-step conditional second moment is $2D_{X_j}$ given current type $X_j$. Summing until $T$ yields **the same matrix at every port**

$$
 H=\frac{\mathbb E_o[ZZ^\top]}{2\mathbb E_oT}.
$$

Now keep one extra mixed moment at each port,

$$
 A_o=\frac{\mathbb E_o[T(ZZ^\top/2-H T)]}{\mathbb E_oT}.
$$

The central identity is

```math
 \boxed{\ \sum_o\pi_o A_o=0,\qquad D_i-H=-\tfrac12[(I-P)A]_i.\ } \tag{1}
```

The observable $A_o$ need not measure the local error at $o$ itself. It measures a potential whose discrete Laplacian is the local error.

### Proof of (1)

Work in any scalar direction $\xi$, writing $Y_j,Z$ for their projections during this proof, $d_i=\xi^\top D_i\xi$, $\alpha=\xi^\top H\xi$. Put $U=\mathbb E_o\sum_{j=0}^{T-1}Y_j^2$. By reversal, $U=\mathbb E_o\sum_{j=1}^T(Z-Y_j)^2$. Since the event $T\ge j$ is known at tick $j$ and the stopped displacement is a martingale, the mixed term $`\mathbb E_o[1_{\{T\ge j\}}Y_j Z]`$ equals $`\mathbb E_o[1_{\{T\ge j\}}Y_j^2]`$. Thus $2U=\mathbb E_o[(T-1) Z^2]$. Telescoping $jY_j^2$ gives

$$
 \mathbb E_o[TZ^2]=U+2\mathbb E_o\sum_{j=0}^{T-1}(j+1)d_{X_j}
 =2\mathbb E_o\sum_{j=0}^{T-1}(2j+1)d_{X_j},
$$

where the second equality also uses $`\mathbb E_o Z^2=2\mathbb E_o\sum_{j<T}d_{X_j}`$. Finite moments justify all stopped sums by truncation.

Set $h_i=d_i-\alpha$. Since $`\sum_{j<T}(2j+1)=T^2`$ and the excursion sum of $h$ has mean zero,

$$
 \xi^\top A_o\xi=\frac2{\mathbb E_o T}\mathbb E_o\sum_{j=1}^{T-1} j h_{X_j}
 =2\sum_i\pi_i h_i t_i^{(o)}.
$$

The last step reverses the excursion, replacing $j$ by $T-j$, and then uses the Markov property. Here $t_i^{(o)}$ is the mean first hitting time of $o$ from $i$, zero at $o$. It satisfies $(I-P)t^{(o)}=\mathbf1-e_o/\pi_o$, by the first-step equation off the port and stationary averaging at the port.

Take the centered solution $(I-P)\phi=h$. Reversibility makes $I-P$ self-adjoint in the stationary inner product. The last sum is $2\langle\phi,\mathbf1-e_o/\pi_o\rangle_\pi=-2\phi_o$. This proves (1) in every direction.

### Consequences

Take the trace against $H^{-1}$. The only harmonic functions on the finite quotient are constants, and (1) centers them. Thus (C) holds **if and only if**

```math
 \boxed{\quad \mathbb E_o[T Z^\top H^{-1}Z]=2d\,\mathbb E_o[T^2]\quad\text{at every tested port}\quad} \tag{2}
```

when at least $n-1$ distinct types are tested and at least one port is available. If $n=1$ the rule holds by definition. For one omitted type the centered sum in (1) forces the missing trace to vanish. Knowledge of the numerical stationary probabilities is unnecessary for this zero test. A single failure disproves (C) as a global law, but does not localize the failure.

In more detail, define the weight of a step at site $i$ to be its squared harmonic displacement in the $H^{-1}$ metric. Condition (C) fixes its mean at $2d$ before the walk starts, regardless of site. Equation (2) says that the endpoint error $Z^\top H^{-1} Z-2dT$ is uncorrelated with the duration of each return, even though the endpoint and the duration can be strongly dependent. It makes no claim that their conditional means agree at fixed $T$.

### Finite horizon of the information

The moment formulas need unbounded return times in their definition. With the promise of at most $n$ types the exact marked return probabilities through tick $2n-1$ suffice. For fixed winding character $k$ replace each transition by $P_e e^{i k^\top z_e}$ and sum into $P(k)$. Write $K_o(k)$ for the matrix deleting row and column $o$. The first-return series is

$$
 F_o(q,k)=\mathbb E_o[q^T e^{i k^\top Z}]
      =1-\frac{\det(I-qP(k))}{\det(I-qK_o(k))}.
$$

Indeed the diagonal entry of the resolvent sums all closed paths at the port, hence is $1/(1-F_o)$ by renewal. The displayed identity follows by the cofactor formula. Two such series agree identically if their first $2n-1$ coefficients agree, since the cross difference has degree at most $2n-1$, vanishes at zero, and its next $2n-1$ coefficients vanish. This holds for every $k$ given the finitely supported marked distributions at these ticks. A denominator nonzero near $(1,0)$ follows from the killed chain's exponential decay. This is an identification result for exact probabilities. It supplies no precision guarantee for extrapolating from noisy data.

## 3. The observer-independent fourth-order correction

In direction $\xi$ set $X=\xi^\top Z$, $\alpha=\xi^\top H\xi$ and

$$
 S_o(\xi)=\frac{\mathbb E_o X^4}{24\mathbb E_o T},
 \qquad C_o=\frac{\mathbb E_o[T(T-1)]}{2\mathbb E_o T}.
$$

Let $\lambda(t)$ be the eigenvalue of $I-P(t\xi)$ starting at zero. The simple zero and reversibility give a real even analytic branch near zero. By the determinant identity, $F_o((1-\lambda)^{-1},t\xi)=1$. Use reversal to replace the exponential by a cosine. Expanding this scalar identity gives

```math
 \lambda(t)=\alpha t^2-B(\xi)t^4+O(t^6),\qquad
 B(\xi)= S_o(\xi)-\alpha\,\xi^\top A_o\xi-\alpha^2 C_o. \tag{3}
```

In particular the mixed term includes a correction for the physical tick. Specifically $(1-\lambda)^{-T}$ has fourth-order coefficient $-TB+\alpha^2T(T+1)/2$. Multiplication by the cosine contributes $X^4/24-\alpha T X^2/2$. Their expected sum vanishes. All orders in the slow band are port independent although the separate moments in (3) are generally port dependent.

A second calculation checks the sign. In the harmonic gauge use $p_e$ in place of $z_e$ in the phases. The matrices are diagonally similar. The first-order action on the constant vector vanishes. Normalize the eigenvector to stationary mean one. Its coefficient at $t^2$ solves $`(I-P)u_2=-(d_i-\alpha)_i`$, so $u_2=-\phi$ from §2. Taking the stationary mean of the fourth-order equation gives

```math
 B(\xi)=\frac1{24}\sum_{i,e:i\to *}\pi_iP_e(\xi^\top p_e)^4
   +\langle h,\phi\rangle_\pi.
```

The last term is the nonnegative Dirichlet form of $\phi$. Hence $B>0$ in every nonzero direction. This is the eigenvalue of $I-P$ in stationary norm. For the per-tick logarithmic decay rate $-\log(1-\lambda)$ the fourth-order coefficient is instead $\alpha^2/2-B$. The ordinary vertex norm in [R572, Contour](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/scales-2027-01-02/Draft-R572/Contour.md) is another choice.

## 4. A test without pairing each duration and displacement

Average over $\xi=H^{-1/2}u$ with $u$ uniform on the ordinary unit sphere. This is a contraction of the measured matrix, requiring no independent physical angles. The second and fourth spherical moments give

$$
 J_o=\frac{\mathbb E_o[(Z^\top H^{-1} Z)^2]}{8d(d+2)\mathbb E_oT}-C_o
 =\overline B+\frac{\mathrm{tr}(H^{-1}A_o)}d .
$$

Thus **$J_o$ is the same for all ports if and only if (C) holds.** The proof uses the centered sum of the traces. This version needs all types if only differences of the separate quantities are available. At one port passing (C) as a premise, $J_o$ recovers $\overline B$. In general $\sum_o\pi_o J_o=\overline B$. With separate timings and displacements at **all** ports, (1) and (3) even give the full directional correction as $\sum_o\pi_o (S_o-\alpha^2 C_o)$, with $\pi_o=1/\mathbb E_oT$.

[The examples](Pair.md) show the distinction between testing a premise and using it. [The script](clock.py) solves the killed first-step equations over rational numbers and checks them against the independent eigenvector perturbation. This is written mathematics and synthetic verification. No physical evidence for the proposed substrate follows.

## Related results

The derivation builds on [periodic graph spectral analysis by Korotyaev and Saburova](https://arxiv.org/abs/1502.02989), [Voronoi conductances and harmonic walks by Bou-Rabee and Gwynne](https://arxiv.org/abs/2405.11673), the static [R573 hidden-site calculation](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/returns-2027-01-02/Draft-R573/Hidden.md) and the return identities of R574. The determinant identity is ordinary first-return renewal and Schur reduction. No priority claim is made.
