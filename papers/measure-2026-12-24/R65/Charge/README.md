# Three possible readings from all the waves

**R65 · Recovering a record under a cyclic symmetry**  
[Homogeneous experiment](../../R64/Return.md) · [Local material](../../R64/Sound/README.md) · [Lean algebra](Charge.lean) · [Compiler log](Lean-log.txt) · [Checks](check.py) · [Results](results.txt)

When the waves remember which level moved, the memory alone can lose every trace of the signal. Under a precise symmetry, one further measurement with **three outcomes** recovers the answer exactly. It measures how the whole outgoing field transforms under an exchange of the three axes. The measurement can require access to the entire apparatus.

There is a long-wavelength regime where this correction works even with the classical biases. For a fixed band a residual phase can survive. Sections 3–4 separate those cases. All wave calculations here use independent quantum fluctuations on prescribed histories. The waves do not gravitate in this approximation.

## 1. Exact read and exact cost of imperfections

Use residues modulo three, $\omega=e^{2\pi i/3}$ and $|F_m\rangle=\sum_j\omega^{mj}|j\rangle/\sqrt3$. Let $U$ be a known unitary of order dividing three on the accessible wave field. Any unmeasured system can be included with $U$ acting as identity there. The signal label is $`K\in\{-1,0,1\}`$. Suppose the final state is
$$
 |\Psi_K\rangle=\frac1{\sqrt3}\sum_j \omega^{Kj}|j\rangle\otimes U^j e .
$$
Here $e$ is any unit vector, even one entangled with other variables. This formula holds for waves driven by conjugate evolutions $W_j=U^j W_0 U^{-j}$ from a common neutral state $U v=v$, with $e=W_0v$. For the cubic torus use the simultaneous cyclic exchange of spatial coordinates and material indices that takes the level-zero path to level one. The wave band must contain complete cycles and the input vacuum must respect the exchange. The [repaired reference material](../../R64/Sound/README.md) has this symmetry at zero curvature and zero bias. In that case each branch Hamiltonian is the conjugate of the preceding one, including its scalar energy convention.

Call $r$ the cyclic charge when the eigenvalue of $U$ is $\omega^r$. This is a discrete symmetry label. The projectors are
$$
 P_r=\tfrac13\sum_{l=0}^2\omega^{-rl} U^l .
$$
Multiplying the sums gives $P_rP_s=\delta_{rs}P_r$, $\sum_r P_r=I$ and $U P_r=\omega^rP_r$. Adjointing the sum gives $`P_r^*=P_r`$. After outcome $r$, the memory ket is proportional to $|F_{K+r}\rangle$. Read the Fourier label $m$ and **return $m-r$**. The success probability is one regardless of overlaps between the three outgoing states. If $U$ is a product over wave orbits, one can instead measure each orbit's charge and add modulo three.

For general unit vectors $e_j$ in place of $U^j e$, write $v_j=U^{-j}e_j$. The corrected success probability and loss are exactly

```math
 p_K=\frac{\|\sum_j v_j\|^2}{9},\qquad
 1-p_K=\frac19\sum_{j<l}\|v_j-v_l\|^2. \tag{1}
```

Indeed the amplitude in sector $r$ at $m=K+r$ is $P_r\sum_j v_j/3$. Sum the orthogonal squared norms and expand. The [R64 identity](../../R64/Leakage/Leakage.lean) applies on the underlying real Hilbert space. This estimate counts relative phases too. If each rotated vector is within $\delta$ of the same vector, the probability of error is at most $4\delta^2/3$.

**What has to be known?** If the incoming charge is $q$, then $e_j=\omega^{-qj}U^j e$, so return $m-r+q$. A known vacuum phase convention fixes $q=0$. An invariant density matrix may mix charges. Measuring the initial charge and keeping the result makes the rule applicable to that mixture. Without the tag the rule need not work. For example, take an initial eigencharge chosen uniformly, and use $W_0$ mapping the three incoming charge eigenvectors to three orthogonal vectors of final charge zero in a degenerate sector. The final charge is always zero and the Fourier label is uniform. Access to the degeneracy could reveal the missing tag.

**Why three outcomes?** For the protocol of measuring the Fourier label and a fixed classical side label, a universal perfect correction must distinguish all three charges. Choose $e$ separately in each eigencharge. At fixed $m$ the three cases require three different answers. This lower bound assumes all sectors are present and concerns side information for that protocol.

**Two failures.** Take $e=|0\rangle$ and $U|j\rangle=|j+1\rangle$ on a three-dimensional wave register. The memory alone is maximally mixed for every $K$. Charge correction works. Now apply the same late operation $Z|j\rangle=\omega^j|j\rangle$ to the waves in every branch. Using the old charge returns $K+1$ with certainty. If $Z$ is known, measuring $ZUZ^\dagger$ restores the result. More generally an unknown phase ramp can mimic a different law even if the final covariances of all waves are correct.

## 2. What small departures from symmetry do

Use the sixth-order profile, permanent stiffness $1/256$ and fixed amplitude $1/4096$ of R64. Fix $\hbar_{\rm eff}$ and initial volume $\mathcal V=\hbar_{\rm eff}/(\gamma\epsilon^4)$ along the calibrated torus sequence. Take complete nonzero Fourier modes of the three material perturbations, with both sine and cosine components. Each independent real block $b$ has three polarizations. Its launch wave number is $\kappa_b$. Put a fixed finite upper bound on these numbers. Assume a product of instantaneous launch vacua. Quantize the quadratic material action in a fixed label basis with Weyl ordering, including its vacuum phase. Use volume time for all histories. Compare the flat unbiased trajectory for each branch at the **same** $\epsilon$, with vacuum evolution $W^0_{jb}$, to the actual classical branch at $K,\beta$, with evolution $W_{jb}$.

The homogeneous quantum branches of [R64](../../R64/Return.md) multiply these wave kets in the approximation. We neglect dependence of the wave evolution on the fluctuations of the homogeneous packet and all backreaction from the waves. Omitting modes means a model with those modes absent or carrying a common factor. Tracing out further branch-dependent modes would require an additional estimate.

**Uniform bound for a block.** In fixed material-label variables the kinetic and gradient matrices are smooth functions of strain and clock rate. The label shifts exclude an undifferentiated field term. There are no time-space cross terms in the comoving frame. Write a mode Hamiltonian in units with wave commutator $[q,p]=i$ and scale the canonical variables to $`Q=\sqrt{\kappa_b}\,q,\ P=p/\sqrt{\kappa_b}`$. The volume-time generator is
$$
 H_{jb}=\tfrac{\kappa_b}{2}(P^\top A_j P+Q^\top B_j(\widehat k_b) Q).
$$
The matrices include the volume-to-proper-time conversion. The [sound bounds](../../R64/Sound/README.md) and the compact stretch interval give bounded coefficients and a uniformly positive launch quadratic form after dividing by $\kappa_b$. At launch the bias term $F s^2 X_{11}$ and its relevant second derivatives vanish at $s=X=0$. The designed correction has vanishing derivatives there through order two. Thus the initial normalized vacuum is common. Use a three-component basis to avoid any choice of eigenvectors at an acoustic degeneracy.

The [classical estimates](../../R64/Stiffness/README.md) give changes $O(\epsilon^4)$ in shape and shear momentum. Scalar momentum changes by $O(\epsilon^3)$ about $\epsilon$, so the scalar kinetic change is $O(\epsilon^4)$. Both the winding contribution to the radicand difference and the change in clock rate are $O(\epsilon^4)$. The explicit bias has this order too. By smoothness, the matrix differences are uniformly $O(\epsilon^4)$ in all directions, including near $\kappa_b=0$. This uses the material sector alone. Other fluctuating fields can have larger changes.

The linear canonical flow of a block and its inverse are bounded by $\exp(C\kappa_b)$ over the fixed interval. This follows by integrating the linear equations and bounding the matrix series. Pulling back a quadratic polynomial through the reference evolution therefore bounds its action on the initial vacuum by its coefficient size times a uniform Gaussian moment bound. In particular, with $v_b$ the initial vacuum, variation of constants gives

```math
 \|(W_{jb}-W^0_{jb})v_b\|\le C\kappa_b\epsilon^4 . \tag{2}
```

The same proof bounds two successive insertions by $C\kappa_b^2\epsilon^8$ using fourth-degree polynomials on the initial vacuum. This argument deals with unbounded quadratic operators on Gaussian states. It uses no small operator-norm assumption on the full oscillator Hilbert space.

## 3. A regime where correction works and the memory alone fails

Retain the annulus $\Lambda/2\le\kappa_b\le\Lambda$, where $\Lambda=\epsilon^\alpha$ and $0<\alpha<4/5$. This describes longer and longer waves in larger and larger boxes. Write $L_{\rm box}=\mathcal V^{1/3}$. Lattice spacing in wave number is $2\pi/L_{\rm box}=o(\Lambda)$. The number $N$ of real blocks is therefore of order $\mathcal V\Lambda^3$, also for any fixed cone with nonempty interior. This follows by enclosing the scaled annulus in a box and enclosing a smaller box in the cone.

A telescoping sum of products of unit kets in (2) bounds the distance to the exact reference orbit by $O(N\Lambda\epsilon^4)=O(\Lambda^4)$. This estimate includes phase. The homogeneous read theorem adds $O(\epsilon)$ in vector norm. Applying (1), the charge-corrected probability of error is
$$
 O\big((\epsilon+\Lambda^4)^2\big).
$$

The [axial calculation](../Axis/README.md) gives a nonzero first derivative in $\kappa$ at zero of the symmetrized position-momentum covariance difference for each pair of branches in the zero-strength limit. Its magnitude exceeds $10^{-9}$ by the [enclosures](../Axis/results.txt). The launch impedance scaling used there leaves this covariance unchanged. The finite-time flow with generator proportional to $\kappa$ is smooth through zero in the normalized variables. The covariance is common there. Continuity in direction and strength then gives, for each pair, an open cone where some fixed quadrature has variance difference at least $c\kappa$ in absolute value. To see this, choose a vector on which the nonzero derivative of the symmetric matrix has nonzero quadratic form. The cone for one pair need not serve the others. The actual perturbations of §2 preserve this bound for sufficiently small strength by the same flow estimate.

The expectation of the unitary exponential of that quadrature is $\exp(-\mathrm{variance}/2)$ in a centered Gaussian. The variances are bounded, so the expectations differ by at least $c'\kappa$. This difference is at most twice the distance between the kets aligned by their best global phase. Squaring shows that one block's absolute overlap is at most $1-c''\kappa^2$. Multiplying over the cone bounds each branch pair's absolute overlap by
$$
 \exp(-c_1\mathcal V\Lambda^5)\ \longrightarrow\ 0 .
$$
Consequently all off-diagonal entries of the memory tend to zero. Each label has the same limiting memory matrix $I/3$, so any memory-only decision has success tending to one in three with equal priors. For $\alpha=1/2$ the exponential has exponent of order $-\epsilon^{-3/2}$ and the corrected failure is $O(\epsilon^2)$.

This separation concerns a specified moving band. Keeping all waves below a fixed cutoff changes the phase argument.

## 4. Fixed-band test for an unknown bias

Let the band be fixed, bounded, invariant under the cycle and sign, with boundary of measure zero. At fixed drive the number of modes is now $O(\epsilon^{-4})$. The triangle estimate (2) permits an order-one phase. One can isolate it.

Write $\Delta H=H-H^0$. In the reference interaction picture let

```math
 \theta_{jb}=-\int_1^2\langle W^0_{jb}(V)v_b,\Delta H_{jb}(V)W^0_{jb}(V)v_b\rangle\,dV .
```

The two-insertion estimate in §2 gives $\langle W^0_{jb}v_b,W_{jb}v_b\rangle = e^{i\theta_{jb}}+O(\kappa_b^2\epsilon^8)$, with the inner product linear in its second slot. The difference of the two products of these complex numbers is at most the sum of the differences, since all moduli are at most one. Thus after removing $\sum_b\theta_{jb}$ the product wave ket differs from the reference by $O(\epsilon^2)$ in norm, as its squared distance is twice one minus twice the real part of the aligned overlap. No such conclusion follows about the phase itself.

For the R64 classical paths the response has the form
$$
 \theta_{jb}=\epsilon^4[K f_j(k_b)+\beta g_j(k_b)]+o(\epsilon^4)
$$
uniformly on the band. To see the dependence, rescale the classical scalar variables by $\sigma=\epsilon u,\ P=\epsilon w$. The equations for $u,w$ have smooth expansions in $\epsilon^2$ with initial values $0,1$. Curvature first changes $w$ at order $\epsilon^2$ by a term linear in $K$, using $f_K(\sigma)^2=1-K\sigma^2+O(\sigma^4)$ in the notation of R64. The shape equations and the clock depend on $w$ through $\epsilon^2 w^2$ and on $u$ through the winding potential. Their first changes relative to the reference are at order $\epsilon^4$, linear in $K,\beta$. Higher curvature terms cost at least $\epsilon^6$. Smooth dependence over the compact classical tube gives the same expansions in the wave coefficients. The reference wave flow at zero strength then supplies the expectations defining $f_j,g_j$. These depend continuously on nonzero $k$ and are $O(|k|)$ at zero. Include the phase of any additional scalar energy term separately if a different ordering is used.

There are two real blocks per pair $`\{k,-k\}`$. The torus Riemann sums therefore give

```math
 \sum_b\theta_{jb}\to K D_j+\beta E_j,\qquad
 (D_j,E_j)=\frac{\hbar_{\rm eff}}{\gamma(2\pi)^3}
             \int_{\rm band}(f_j(k),g_j(k))\,d^3 k.
```

These integrals remain to be evaluated for any chosen fixed material band. They are not the homogeneous bias moment. For example, a term common across branches at the generator level can have different expectations on the three driven histories.

**Sharp criterion.** After charge measurement and multiplication of the memory amplitudes by $\omega^{-rj}$, the limiting normalized memory vector has components
$$
 c_j(K,\beta)=3^{-1/2}(\omega^j e^{iD_j})^K e^{i\beta E_j}.
$$
This description holds in the average over sectors, without dividing an error estimate by a rare outcome's probability. Equivalently apply the fixed controlled $U^{-j}$ before reading, which leaves a common wave factor up to a norm error tending to zero. R64 supplies a common homogeneous factor too. In this model a fixed read can have success tending to one for every $K$ and every unknown $\beta\in[-1,1]$ **if and only if**

1. $E_j$ is independent of $j$.
2. The three points $z_j=\omega^j e^{i D_j}$ form an equilateral triple on the unit circle.

Indeed, perfect discrimination requires orthogonality between the spans for distinct $K$. A measurement with error tending to zero implies the same in the limit, by Cauchy–Schwarz applied separately to the correct outcome and its complement. All three nonempty spans must be lines in dimension three. Within a line the amplitude ratios are constant through the entire bias interval, forcing the first condition. Orthogonality then requires $\sum z_j=0$. Three unit vectors summing to zero have pairwise real inner product $-1/2$ by taking the squared norm of each pair's sum. Conversely, an equilateral triple also satisfies $\sum z_j^2=0$, giving orthogonality. With three entries the phases differ from the desired order by a common rotation and possibly a reversal. The known reversal is corrected by changing the sign of the decoded label. An unknown response can erase all separation, as when $D_j=-2\pi j/3$.

The criterion holds for the above product model with no external information about $\beta$. A separate calibration record changes the discrimination problem.

## 5. What a three-outcome measurement can cost

Here is an implementation and a matching worst-case lower bound in a separate local circuit model. Regulate the apparatus by an $n\times n\times n$ cubic array of identical finite registers at fixed spacing. Assume that $U$ is the permutation of the three coordinates with a fixed on-site cycle of components. Unused registers must be in a neutral factor if the read is meant to refer to a restricted band. Assume the records are held during collection. Each time step permits disjoint bounded-range gates and communication at most one edge per step. An answer must reach a specified site. Constants below assume controlled swaps have bounded depth on neighboring sites.

* Prepare a qutrit in an equal superposition of the three residues. Coherent modular additions down a nearest-neighbor spanning tree of height $O(n)$ with bounded degree prepare the control $\sum_t |t,\ldots,t\rangle/\sqrt3$ using one qutrit per site.
* Conditional on the control, apply $U^t$. Apply one cycle for $t=1,2$ and another for $t=2$. Two transpositions of axes give a cycle. To transpose $x,y$ modulo $n$, send $x$ to $x+y$, then $y$ to $x-y$ using the new $x$, then $x$ to $x-y$ using the new $y$. Each stage acts along disjoint lines. A shift by $d$ is two reflections $j\mapsto-1-j$, then $j\mapsto d-1-j$. A reflection $j\mapsto c-j$ with $`0\le c<n`$ reverses the two segments $[0,c]$ and $[c+1,n-1]$. On a segment of length $m$ swap disjoint neighboring pairs starting with even left endpoints in local coordinates, then odd, alternating for $m$ steps. A token first moves right from an even site or left from an odd site, waits one step at the end and reverses direction. It finishes at the reflected site.
* Undo the control tree. The control at the root is entangled with $U^t$ applied to the field. Its Fourier outcome $r$ projects the field by $P_r$. Combine with the memory Fourier read.

The circuit uses $O(n)$ depth, $O(n^3)$ ancillary qutrits and at most $O(n^4)$ local gate applications. This is a model upper bound under ideal control. A short classical answer need not be cheaply obtained.

For a lower bound place one localized excitation at three alternative sites related by the cycle, all outside the backward cone of the output. Such a triple exists for depth below $n/4$ and sufficiently large $n$. The three inverse images of the cone occupy at most $`3(2\lfloor n/4\rfloor+1)^3<n^3-n`$ sites, and only $n$ sites are fixed by the cycle. The three outside records are orthogonal. Tracing out the exterior leaves the same memory and interior state for every $K$. Local gates cannot distinguish those inputs at the output site in this time. Hence a universal read requires depth $\Omega(n)$ even with input-independent ancillary entanglement. At fixed spacing and drive, $n$ grows as $\epsilon^{-4/3}$. This argument covers arbitrary orbit states. It gives no matching lower bound restricted to band-limited Gaussian inputs, and the digital circuit is not supplied by the R64 material.

## 6. Reproduction and limits

The [seven Lean statements](Charge.lean) verify spectral and Fourier algebra, the rejection of wrong sectors, and two elementary error inequalities. The propagation estimates and locality arguments are written proofs. The [Python checks](check.py) use NumPy to compare the joint measurement with (1), including random broken orbits, a common late operation, initial offsets and two charge registers. They verify the routing permutations for grid sizes 2 through 13.

For a transparent scaling check the script uses $\Lambda=2^{-p}$, $\epsilon=\Lambda^2$, $N=2^{5p}$ and an illustrative two-state wave factor $(\cos\Lambda,\omega^j\sin\Lambda)$ per block. Each block acquires an additional scalar phase $j\Lambda\epsilon^4$. The pair overlap modulus is $|\cos^2\Lambda+\omega\sin^2\Lambda|^N$. The residual phase per level is $\Lambda^4$, yielding charge error $1-[(1+2\cos\Lambda^4)/3]^2$. The [numbers](results.txt) illustrate the scaling. They are independent of any fit to the elastic material.

The results make no prediction of a laboratory accuracy at a given $\epsilon$. Quantized metric disturbances, wave stress, high-frequency completion, a causal collection interval, and physical implementation of the charge measurement remain open.
