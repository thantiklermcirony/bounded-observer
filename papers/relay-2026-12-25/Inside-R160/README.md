# One return detector can test a common geometry

**Daniel John Murray · Bounded Observer · R160 · Local research draft**

[Simulation](index.html) · [Without an entangled tag](NoTag.md) · [Exact checks and examples](return_test.py) · [Numbers](return_test.txt) · [Lean steps](ReturnBand.lean) · [Scope](Checks.md)

A detector returns one bit. Did a system and an idle reference return to the joint state we prepared? Use it at two early times, then repeat it with a randomized delay. Under the conditions below these three probabilities per direction suffice to test a joint law of motion **without resolving a single energy line**.

There is a price. The experiment must represent every relevant state with equal weight. The clock needs a calibrated range of delays. The conclusion applies to a specified sector of a model. In a finite web this is a limiting test, with explicit ways it can fail.

## 1. The exact test for a matrix pencil

Take finitely many systems. For each, the unknown Hamiltonian is a fixed finite Hermitian matrix $H(p)=B+A(p)$ where $A$ is real-linear in the additive setting $p\in\mathbb R^d$. Neither the mass nor a spatial metric is supplied. Use one common timing unit. An independent bound $`\|A(n)\|\le v`$ holds on the tested set of directions $n$. A bound after subtracting scalar terms suffices. Use the basis vectors and their pairwise sums. The choice of basis only specifies settings.

**Preparation and detector.** Entangle the entire $N$-dimensional internal space with a stationary tag of the same dimension, using $\sum_j |j,j\rangle/\sqrt N$. Project back onto the initial state. At $p=rn$ the probability is

```math
S_r(t)=\left|\frac1N\mathrm{Tr}\, e^{-itH(rn)}\right|^2.
```

The trace follows by expanding the initial vector. Adding any scalar to $H$ leaves the bit law unchanged. Repeating this preparation requires operational access to the sector. Only the measurement is binary. An [alternative with no idle quantum tag](NoTag.md) uses two randomized preparations and a binary readout. It gives the same decoded probabilities with an optimal error factor of $(N+1)/N$ among the universally calibrated, single-use, reference-free binary schemes defined there.

**Readings.** Fix $0<2\kappa v<\pi/2$ and $T>0$. For each system and direction take the limits as $r\to\infty$ of

$$
s_r=S_r(\kappa/r),\qquad b_r=S_r(2\kappa/r),\qquad
a_r=\mathbb E S_r(|U-V|),
$$

where $U,V$ are independent uniform times on $[0,T]$. The last number averages one bit per randomly chosen delay. Below we give an equivalent finite grid. Use separate experimental runs.

**Criterion.**

1. The first two limits obey $`1/2<s<1`$ and $b=(2s-1)^2$.
2. The first limit $s$ is common across systems on each tested direction. Reconstruct $g(n)=\arccos^2(\sqrt{s})/\kappa^2$. Form $G$ by $G_{jj}=g(e_j)$ and $2G_{jl}=g(e_j+e_l)-g(e_j)-g(e_l)$. Check that $G$ is positive definite.
3. On the basis vectors the third limit is $1/2$ in every system.

**Theorem.** These conditions hold if and only if, for each system, there are a scalar $\mu$, real-linear scalar drift $\ell$, traceless real-linear Hermitian $C$, shift $z$ and Hermitian $M$ with

$$
H(p)=(\mu+\ell(p))I+C(p+z)+M,\qquad
C(p)^2=G(p,p)I,\qquad C(p)M+MC(p)=0
$$

for one common positive definite $G$. The conclusion includes equal multiplicity for the two signs of each nonzero centered slope. Species-specific scalar drift, shifts and the spectrum of $M^2$ remain free.

## 2. Two early times count the groups

Write $\alpha_j$ for the ordered eigenvalues of $A(n)$. By the eigenvalue perturbation bound, $\lambda_j(H(rn))/r\to\alpha_j$. Set $u_j=e^{-i\kappa\alpha_j}$. The first and second limits are the squared moduli of the averages of $u_j$ and $u_j^2$. Rotate all $u_j$ by one phase so that their mean equals $\sqrt{s}$. Write $X,Y$ for the real and imaginary parts of a uniformly chosen rotated value, and $V_X$ for the variance of $X$. Put $z_2=\mathbb E(X+iY)^2$. Since $X^2+Y^2=1$,

```math
\mathrm{Re}\,z_2=2s-1+2V_X,\qquad
b-(2s-1)^2=4(2s-1)V_X+4V_X^2+(\mathrm{Im}\,z_2)^2 .
```

Thus equality in the first test forces $V_X=0$. The real coordinate of every point is $\sqrt{s}$. The imaginary coordinate takes the two opposite nonzero values $\pm\sqrt{1-s}$. Its mean vanishes, so the counts agree. The phase bound excludes aliases. The slopes therefore have two values, each of multiplicity $N/2$, and their separation is $2\arccos(\sqrt{s})/\kappa$.

Subtract the normalized trace $\ell(p)=\tau A(p)$ to obtain $C$. Its square equals $g(n)I$ on each sampled direction. Polarize on pair sums to obtain $C(p)^2=G(p,p)I$ everywhere. Conversely such a square with zero trace and positive $G$ gives equal counts and the stated early limits. One must check positivity of the reconstructed table. Positivity on the sampled rays alone could hide an untested null direction.

## 3. A random delay tests the widths

Use $\mathrm{sinc}(x)=\sin(x)/x$ with value one at zero. Independent averaging gives

$$
a_r=N^{-2}\sum_{j,l}\mathrm{sinc}^2((\lambda_j-\lambda_l)T/2).
$$

Separate the ordered energies into the two slope groups. Cross-group gaps grow proportionally to $r$, so their contribution $D_{\rm cross}$ vanishes. There are exactly $N^2/2$ within-group ordered pairs. Their kernels lie in $[0,1]$ and can tend to one only when the corresponding gap tends to zero. Thus $a_r\to1/2$ **exactly when the widths inside both groups tend to zero**. Counting pairs costs no knowledge of the identity of each energy line.

A finite estimate is also possible when the group assignment and a lower bound $L>0$ on cross-group gaps are justified. If $a_r\ge1/2-\epsilon$ and $w$ is the larger internal width, then

$$
\min((wT/2)^2,1)\le\frac{15N^2}{4}
  \left(\epsilon+\frac{2}{L^2 T^2}\right).
$$

Indeed the mean within-group loss, normalized by $N^2$, is at most $\epsilon+D_{\rm cross}$ with $D_{\rm cross}\le2/(L^2T^2)$. Two ordered pairs realize a positive maximum width. For $|x|\le2$ the alternating sine bound gives $`0\le\mathrm{sinc}\,x\le1-2x^2/15`$. Outside this interval $`|\mathrm{sinc}\,x|\le1/2`$. Thus $1-\mathrm{sinc}^2x\ge(2/15)\min(x^2,1)$. The estimate is conservative and becomes uninformative when the right side reaches one.

### A finite clock

Choose two independent integers uniformly from $0,\ldots,M_c-1$. Wait their absolute difference times $T/M_c$. For a gap $\Delta$, write $x=\Delta T/2$. The kernel becomes

```math
K_{M_c}(x)=\left|\frac1{M_c}\sum_{j=0}^{M_c-1}e^{2ijx/M_c}\right|^2
 =\left(\frac{\mathrm{sinc}\,x}{\mathrm{sinc}(x/M_c)}\right)^2 .
```

Use the continuous extension at removable values. A spectral diameter bound $\Delta_{\max}$ permits $M_c\ge T\Delta_{\max}/\pi$ and $M_c\to\infty$. In the pencil model $`\Delta_{\max}=2(\|B\|+rv)`$ suffices with the stated norm bounds. Then $|x/M_c|\le\pi/2$. On bounded $x$ the kernels converge uniformly to the continuous kernel. For diverging $|x|$ the bound $K_{M_c}(x)\le\pi^2/(4x^2)$ holds. Together these give the same limiting criterion for every gap sequence. The finite estimate just above is for continuous sampling. A fixed small grid can have aliases. The [code](return_test.py) exhibits 50 such failures.

The number of time settings grows. Each trial uses one delay. The maximum delay stays below $T$. Timing error, including jitter during preparation and detection, must be controlled relative to the growing spectral diameter. For example a uniform delay error $o(1/r)$ suffices for the pencil. The initial setting and common time calibration are still inputs.

## 4. Widths finish the equivalence

On any axis let $\Pi_\pm$ be the two slope projections. Write the slope gap as $\gamma>0$. The upper group's eigenvalues, after subtracting their common leading slope times $r$, are within $`\|B\|^2/(r\gamma-2\|B\|)`$ of the ordered eigenvalues of the compression of $B$ to $\Pi_+$. Indeed interlacing gives one bound and the off-diagonal quadratic form is at most

```math
\frac{\|B\|^2\|x\|^2}{r\gamma-2\|B\|}+(r\gamma-2\|B\|)\|y\|^2
```

for vectors in upper and lower blocks. The enlarged lower block remains below the smallest upper reading, so min–max gives the other bound. Reverse the matrix for the lower group. Thus the late test is equivalent to both compressions being scalar on each axis.

Let $\mu=\tau B$. In the two equal-sized slope blocks $C(n)$ has opposite scalar values. The anticommutator with $B-\mu I$ kills the off-diagonal blocks. The diagonal blocks are equal scalars, so by linearity

```math
\{C(p),B-\mu I\}=2\tau(C(p)B)I.
```

Solve $G(p,z)=\tau(C(p)B)$ and take $M=B-\mu I-C(z)$. Polarization gives the desired anticommutator. Conversely that anticommutator and the scalar-square law force both diagonal compressions of $B$ to be scalar, giving the late test. This proves both directions without a sign convention for the energies.

## 5. Which part can be done on a finite web?

Use the finite-hop assumptions and notation of [R159, Scale](https://github.com/thantiklermcirony/bounded-observer/blob/ffd108ac45eb369673b9b77d527885f00a60d45e/papers/relay-2026-12-25/Inside-R159/Scale.md). Entangle the **rest** low subspace $P$ uniformly with a fixed tag. The return amplitude at momentum $p$ is $N^{-1}\mathrm{Tr}(P e^{-itH_a(p)})$. This is a weighted sum over the entire spectrum. The weight of a normalized eigenstate $u$ is $`\|Pu\|^2/N`$.

At a central eigenvalue the high component has norm at most $K/(\Gamma-B_0-2K)$ by the high block equation, where $`K=v\|p\|_\infty`$. Thus the sum of the weights missing from the uniform central average is at most the square of this ratio. Exactly this mass sits outside the central group since $`\mathrm{Tr}\,P=N`$. The amplitude error is at most twice the mass and the probability error at most four times the mass, **uniformly in time**. If there is no high sector the error is zero.

* For the iterated limit, first take $a\to0$ at fixed $r$ along a converging subsequence of the low matrices, then take $r\to\infty$. R159 shows convergence to the pencil at every bounded delay. The above equivalence applies to that limit.
* For a simultaneous sequence with $h=a+\Gamma^{-1}$ and $rh\to0$, the early limits still read the slopes by the ordered estimate of R159 divided by $r$. For a **sufficient** test, take the late averages at both signs of each axis at $m$ distinct fixed positive multiples of $r$. Require them all to tend to $1/2$ and $r^{2m}h^{2m-1}\to0$. The central groups then have vanishing widths by Section 3. Apply the interpolation proof in [R159, Width](https://github.com/thantiklermcirony/bounded-observer/blob/ffd108ac45eb369673b9b77d527885f00a60d45e/papers/relay-2026-12-25/Inside-R159/Width.md) from Section 2 onward. The early test already supplied the common squared slopes. Finite approximants can converge too slowly for the converse.
* The [two local packets](https://github.com/thantiklermcirony/bounded-observer/blob/ffd108ac45eb369673b9b77d527885f00a60d45e/papers/relay-2026-12-25/Inside-R159/README.md) recover this particular return probability with a vanishing bound when the stated hopping, buffer, phase and preparation conditions hold. For the random delay use independent packet sign and delay choices. The same bound works uniformly on a bounded time window. The signed estimator and its sampling error still apply. Rings must supply the phases or one needs a controlled interpolation. For direction sums the rectangular version applies.

## 6. What fools it?

For a concrete synthetic example take three blocks $r Z+X+yI$ with Pauli matrices. Compare $y=(0,0,0)$ to $(1/2,-1/4,-1/4)$. Both have the same early limits. At $T=8\pi/3$ the different shifts contribute the same phase, so **even the return at that exact late time is identical** for both models at every $r$. With randomized delay the first mean tends to $1/2$. The second tends to $(1^2+2^2)/6^2$ per slope group, hence $5/18$ in total. The intercept splitting is visible with no energy labels. [Replay](return_test.txt).

A tag supported on just one block misses that splitting in every run. Unequal unknown preparation weights can conceal unequal multiplicities. With unbounded rank, a single displaced level can have vanishing normalized weight. Adding any scalar to the Hamiltonian cannot be detected by this measurement. A clock that changes rate independently at each direction can counterfeit a proposed table. The mathematical result isolates the work now required of the observer's preparation, reference and clock.

The examples use no physical data. This is a measurement criterion for a family of laws with given access. It does not establish that the Hamiltonian of nature is in that family.
