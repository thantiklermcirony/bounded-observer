# What a finite wall clock can learn about curvature

**Bounded Observer R584 · Written minimax argument and synthetic checks**  
[Identical boundary records](../Draft-R581/Transport.md) · [Interior pulses](../Draft-R583/Interior.md) · [Calculation](clock.py) · [Results](clock.txt)

**A separate volume result in section 8** covers a variable sphere radius. Two light transits and a successful massive transit can bound a hidden static volume under radial null convergence. Remove that condition and smooth interiors of arbitrarily large volume can match any fixed finite list of crossings on a particular reference. An exact open family of crossing times restores volume uniqueness. The appendix bounds the integrated defocusing required to hide extra volume.

A freely moving reflector need carry **no clock**. A station can send flashes after it, let each flash bounce straight back and infer the longitudinal metric with its own clock. The question is how much of this survives if there are finitely many send times and the receiving clock has only a finite energy range.

In the comparison model below, resolving a whole profile of curvature averaged at scale $\sigma$ to vanishing uniform error requires and suffices that

$$
 N\sigma\longrightarrow\infty,\qquad B\sigma^4\longrightarrow\infty.
$$

Here $N$ counts distinct scheduled send times, and $B$ is a summed bound on the angular frequencies used to encode the echoes. Halving the averaging width at a fixed small error scale costs a factor of two in the cadence requirement and **sixteen** in the frequency budget, up to constants. The exponent four comes from three powers in one small timing change and one more from the number of places to check. The model permits shared coherent phase measurements. Summing independent timing error bars gives a weaker result.

## 1. The radar experiment

Use the static product class and fixed units of [R583, sections 4–5](../Draft-R583/Interior.md). Light speed and $\hbar$ are one. The metric and longitudinal scalar curvature are

$$
 ds^2=f(x)(-dt^2+dx^2)+\tfrac{1}{500}d\Omega^2,
 \qquad R_2=-(\log f)''/f .
$$

Assume $0\le x\le4$, $1\le f\le2$, $f(0)=f(4)=1$, $f\in C^2$, $|R_2|\le1000$. Thus $f$ has a uniform $C^2$ bound, by the second derivative bound on $\log f$ and Rolle's theorem. These geometries can satisfy the dominant energy condition with the separately inferred sources of [R581](../Draft-R581/Transport.md). No common matter action is supplied.

Grant the ordinary boundary geodesic records of R581 for free. Launch a massive radial reflector from the near wall at time zero with conserved energy per unit mass $E=2$, immediately reflecting any outgoing radial tag back to the station. Assume a reproducible free trajectory with no recoil, delay or losses. For the reflection event write $u=t-x$ and $v=t+x$. These are now **both readings at the same wall**, at sending and receiving. Let $T$ be the known coordinate crossing time, $U=T-4$ the latest outgoing tag time, and $X(u)$ the reflection position. Geodesic motion gives

$$
 u(x)=\int_0^x\big[(1-f(y)/4)^{-1/2}-1\big]dy,\quad
 X=u^{-1},\qquad v(u)=u+2X(u).
$$

The delay density $u'(x)$ is between $2/\sqrt3-1$ and $\sqrt2-1$. Thus $U$ is in $[0.61,1.66]$, $X$ has uniformly bounded derivatives through order three, and $S=X'$ is positive and bounded away from zero. In particular

$$
 \boxed{f(X(u))=g(S(u)),\qquad
 g(s)=4(1+2s)/(1+s)^2.}
$$

An exact radar trace therefore suffices. Only a radial path is being reconstructed. If the sphere radius were unknown and variable, the same radial experiment would be blind to it.

## 2. What the frequency budget buys

Choose at most $N$ distinct send times in $[0,U]$ by a deterministic schedule set before any radar returns. The schedule may depend on the prior boundary data. It can be reused on reproducible launches. End values $X(0)=0$, $X(U)=4$ are known. For send time $u_j$ write $v_j=v(u_j)$. The only extra information available to the observer enters finite quantum registers by phase evolution. A batch $b$ acts on basis labels $a$ as

$$
 |a\rangle\mapsto \exp\left(-i\sum_j\omega_{baj}v_j\right)|a\rangle,\qquad
 b_{\rm cost}=\max_a\sum_j|\omega_{baj}|,\qquad
 \sum_b b_{\rm cost}\le B .
$$

Allow arbitrary finite preparations, coherent control, memories and readouts otherwise independent of the interior. Subsequent coefficients may depend on earlier results, with fixed worst-case batch caps. No observer can also read out an exact arrival time for free. The index $a$ can include prior outcomes. Thus coherent choices and an adaptive sequence of measurements are both covered.

**One realization.** The returned tag operates a switch at the station. On branch $a$ run a diagonal clock level of frequency $|\omega_{baj}|$ from launch to reception for a positive coefficient, or from reception to a common known end time for a negative one. In the latter case remove the known end-time phase. The instantaneous recording Hamiltonian is nonnegative and bounded by $b_{\rm cost}$ in that batch. Each term is counted every time it is used, including repeated interrogation. A single finite register can carry all labels. The construction below allows all frequencies to be integer multiples of one common frequency. This accounting is tied to the particular phase couplings. It does not equate a generator range with work spent or exclude other ways of sensing gravity.

Timing of the outgoing grid is a resource too. For the upper bound a uniform grid $jU/n$ can use $2n$ levels of frequencies $\pi k/U$ for $0\le k<2n$. Equal-amplitude preparation gives orthogonal states at those ticks by the finite geometric sum. Its range is $O(n)$ and can be included once per pass in the upper budgets below. The lower bounds remain valid if scheduling is free. The grid needs calibrated actuation at its ticks. This discrete clock construction presumes access to those instants and ideal switching at returns. It is **not** a proof that a time-independent isolated device emits infinitely sharp flashes. There is no constraint here on bandwidth of the tags, actuator dynamics, backreaction, number of internal states or complexity of preparing and measuring the register. In particular, replacement by a finite noisy autonomous emitter is a separate problem.

## 3. Four sharp rates

For each target ask for the smallest error radius achievable with probability at least $0.9$ **for every admissible profile**. Use absolute error on scalars and the supremum norm on entire profiles. For the two averaged targets put

```math
 \begin{aligned}
 \chi(x)&=x^2(4-x)^2,\qquad
 k(y)=\tfrac{315}{256}(1-y^2)_+^4,\qquad
 k_\sigma(y)=\sigma^{-1} k(y/\sigma),\\
 I&=\int_0^4\chi fR_2\,dx,\qquad
 J_\sigma(z)=\int_0^4 k_\sigma(x-z) f(x)R_2(x)\,dx ,
 \end{aligned}
```

with $1/2\le z\le2$, $0<\sigma\le1/4$. The subscript $+$ denotes positive part. The following orders hold for large $N,B$ with constants independent of the averaging width.

| Target | Worst-case radius up to constant factors |
|---|---:|
| Metric factor $f$ | $N^{-2}+B^{-1/2}$ |
| One smooth curvature integral $I$ | $N^{-3}+B^{-1}$ |
| Pointwise curvature profile $R_2$ | $1$ |
| Entire profile $J_\sigma$ | $`\min\{1,(N\sigma)^{-3}+(B\sigma^4)^{-1}\}`$ |

These are separate estimation problems. The last line concerns simultaneous recovery across all centers. A request for a single known center can be cheaper. The proof below treats the probability of a uniform error event directly. It does not assign the confidence level separately at each position.

## 4. A finite clock for several linear combinations

We need a useful fact about the readout model. Given a finite list of real vectors $c_i$, estimate all $c_i\cdot v$ to respective positive tolerances $e_i$ with simultaneous success probability at least $0.98$. One batch costs at most a universal constant times

```math
 \sum_i \|c_i\|_1/e_i .
```

Known offsets are free. The same conclusion holds for linear functionals of $X(u_j)$ since $2X(u_j)=v_j-u_j$.

**Construction.** Divide each target by $`\|c_i\|_1`$, skipping zero vectors and requests looser than the known bound $|v_j|<10$. The normalized value is in $[-10,10]$ and its tolerance is $`d_i=e_i/\|c_i\|_1`$. Round all normalized coefficients toward zero to a sufficiently fine common rational denominator $Q$, giving matrix $A$. This can consume at most $d_i/4$ of each allowance and keeps the row norms at most one. Treat answers as positions on a circle of period $P=64U$. The chosen period allows unambiguous decoding of successful estimates.

As an intermediate mathematical tool choose a unit function on each circle, supported on $[-a_i,a_i]$ with $a_i=d_i/4$. Take $a_i^{-1/2}\cos(\pi y/(2a_i))$ there and zero elsewhere. Its weak derivative has norm $\pi/(2a_i)$. The product of the functions is a target wavefunction supported on a small box. In its squared Fourier amplitudes, Parseval and Cauchy–Schwarz give

$$
 \mathbb E\sum_i |2\pi k_i/P|\ \le\ \sum_i \pi/(2a_i).
$$

Keep only those integer vectors $k$ where the sum of frequencies is at most 50 times this bound. At least $0.98$ of the squared norm remains by Markov's inequality. Prepare the **normalized finite projection** in the frequency basis. Each branch now uses

$$
 \omega_j=(2\pi/P)\sum_i k_i A_{ij},
$$

so its cost is at most the retained cutoff and its frequencies are multiples of $2\pi/(PQ)$. This also accommodates the sender's tick frequencies. If the pilot determines the later coefficients, one denominator can be used for every branch since we use finitely many binned pilot outputs.

The phases translate the projected function to $Av$. Its squared overlap with the translated original is the retained mass. By Cauchy–Schwarz, the probability in the translated box is at least this mass. A **finite** measurement suffices. Partition each coordinate circle into bins of diameter at most $d_i/4$, compress the multiplication projectors for joint bins to the retained Fourier space and report the bin centers. The compressed operators are positive and sum to identity. Rounding, width and binning then fit in the stated tolerances. No infinite clock is used. The finite space and the number of bins may be very large. This joint truncation avoids paying a separate high-confidence penalty for each entry.

For background on measuring linear combinations with quantum sensors see [Eldredge et al.](https://arxiv.org/abs/1607.04646). Their physical accounting differs. Here the total absolute phase coefficients on each branch are charged.

## 5. Upper bounds from two passes

Use a fine dyadic grid of $n$ intervals with $n$ of order $\min(N,B^{1/3})$, and a nested pilot grid of mesh $h$ of order $\max(N^{-1},B^{-1/4})$. Round counts down to powers of two, leaving room for the endpoints and the clock. Take sufficiently small fixed multiples of the budgets in each construction. In particular $n^{-3}=O(N^{-3}+B^{-1})$, $h^4=O(N^{-4}+B^{-1})$. No pass requires more than $O(n)$ distinct tags.

### The pilot

Apply section 4 to estimate all pilot positions to $h^3$ simultaneously at cost $O(h^{-4})$. Fix the two true endpoints. Use a continuous piecewise cubic Hermite interpolant $X_0$ of the pilot values with centered slopes and three-point one-sided slopes at the ends. The slopes are shared between adjacent intervals. Put $S_0=X_0'$. On the success event, Taylor expansion through second order gives

```math
 \|X-X_0\|_\infty=O(h^3),\quad
 \|S-S_0\|_\infty=O(h^2),\quad
 \|S_0'\|_\infty=O(1).
```

For details the slope errors are $O(h^2)$ by the bounded third derivative and the $O(h^3)$ value errors. Subtract the quadratic Taylor polynomial on one cell. In unit cell coordinates the residual endpoint values and rescaled endpoint derivatives are all $O(h^3)$. The fixed cubic Hermite basis and its derivatives are bounded. Rescaling gives the three estimates, with second derivatives taken inside cells. The interpolant is continuously differentiable. It is increasing for small $h$ and $S_0$ stays uniformly away from zero. Reject a pilot outside the fixed safe bounds on these quantities or on its second derivative, returning a default result. This keeps the second-pass resource limit valid even for a failed pilot.

The estimate $f_0(X_0(u))=g(S_0(u))$ has uniform error $O(h^2)$, using the true profile's bounded derivative to move from $X$ to $X_0$. This proves the first upper estimate. The curvature bound itself supplies the constant upper estimate for pointwise curvature. For a smoothed profile with $\sigma$ less than $h$, the trivial uniform bound suffices as well, up to the fixed constants in the mesh choice. Henceforth take $\sigma\ge h$.

### Why measuring a combination beats differentiating noisy times

Use the symbol $w$ for $\chi$ or for the translated smoothing kernel. Both $w,w'$ vanish at the walls. Write $H(s)=s\log g(s)$. Two integrations by parts in $x$ give the functional

```math
 J_w(X)=-\int_0^4 w''(x)\log f(x)\,dx
       =-\int_0^U w''(X(u))H(S(u))\,du.
```

Let $e=X-X_0$. Taylor expand at the pilot. Integrate the linear term containing $e'$ by parts. There is no boundary term since $e$ vanishes at both ends and $S_0$ is continuous. The result is

```math
 \begin{aligned}
 J_w(X)&=J_w(X_0)+\int_0^U L_w(u)e(u)\,du+\mathcal R_w,\\
 L_w&=w'''(X_0)[S_0 H'(S_0)-H(S_0)]
       +w''(X_0)H''(S_0)S_0'.
 \end{aligned}
```

For a translated kernel $`\|L_w\|_1=O(\sigma^{-3})`$. The remainder obeys

$$
 |\mathcal R_w|\le C\left(h^6\sigma^{-4}+h^5\sigma^{-3}
                           +h^4\sigma^{-2}\right)
                =O(h^4\sigma^{-2}).
$$

Indeed the two position errors cost a fourth kernel derivative, the mixed error a third and the two slope errors a second. The support in $u$ enlarged by the pilot error has length $O(\sigma)$ and $w'''$ is Lipschitz, so the piecewise fourth derivative is enough. For $w=\chi$ the coefficient norm is bounded and the remainder is $O(h^4)$.

Use the piecewise quadratic interpolant $X_n$ through the true fine-grid positions on successive pairs of intervals. It has error $O(n^{-3})$. Its value at any parameter is a linear combination of fine-grid positions with absolute coefficient sum bounded by a constant, using the three quadratic basis polynomials on $[-1,1]$. Consequently

```math
 \int L_w(X_n-X_0)\,du
```

is one linear combination of the unknown positions plus a known pilot term. Its coefficient sum is bounded by $`C\|L_w\|_1`$. **The fine-grid positions never have to be read individually.** Replacing $X$ by $X_n$ in the linear term costs at most $`C n^{-3}\|L_w\|_1`$. The coefficients are computable from known data. Finite integration errors can be made smaller than a fixed fraction of the requested tolerance, with no cost in the specified phase budget.

For the single scalar $I$, section 4 reads this correction to error $O(B^{-1})$. The total error is $O(n^{-3}+h^4+B^{-1})$, proving the scalar upper bound. The smaller order compared to the raw pilot comes from measuring the linear error directly.

### Simultaneous recovery over a continuum of averaging centers

Write $L_z$ for the coefficient function for center $z$. For $`0<d\le\sigma`$ the central detail satisfies

```math
 \left\|L_z-\tfrac12(L_{z-d}+L_{z+d})\right\|_1
 \le C\sigma^{-3}(d/\sigma)^2.
```

To verify this, change variable to $X_0(u)$, absorbing bounded factors. For any function $b$ whose distributional second derivative is a finite measure, the second difference is its convolution with the triangular function $`(d-|x|)_+`$. The $L^1$ norm is bounded by $d^2$ times the total variation of that measure, by integration. Apply this to $b=k_\sigma'''$ and $b=k_\sigma''$. The respective measures have total variations $O(\sigma^{-5})$ and $O(\sigma^{-4})$. Indeed $k'''$ is continuous and piecewise polynomial with a piecewise smooth first derivative having at most finite jumps. This accounts for the edges of the smoothing window.

Interpolate the desired linear correction as a function of $z$ on an initial grid of step at most $\sigma$ and comparable to it. Then halve intervals successively. At depth $j\ge1$ request only the new midpoint value minus the average of its endpoints. Include the initial grid values at $j=0$. There are $O(2^j/\sigma)$ requests at depth $j$, each with coefficient sum $O(\sigma^{-3}2^{-2j})$. This follows from the last estimate and the bounded fine-grid interpolation map. The same estimate bounds the size of an omitted detail since $X_n-X_0$ is bounded. The piecewise linear reconstructions converge uniformly by continuity. Their differences at each depth are triangular functions on disjoint interval interiors, so the maximum detail error at a depth bounds the entire error at that depth.

For a target error $\delta$ take finitely many levels until the geometric tail is below $\delta$. Request each detail at depth $j$ with tolerance proportional to $\delta 2^{-j/2}$. By section 4 the second pass costs at most

$$
 C\sum_{j\ge0}\frac{2^j}{\sigma}
 \frac{\sigma^{-3}2^{-2j}}{\delta 2^{-j/2}}
 \le \frac{C'}{\delta\sigma^4}.
$$

Thus take $\delta=C''/(B\sigma^4)$, or return the trivial bounded estimate when this is large. Adding the pilot value, deterministic interpolation error and Taylor remainder gives a uniform error bounded by a constant times

$$
 n^{-3}\sigma^{-3}+h^4\sigma^{-2}+(B\sigma^4)^{-1}
 \ \le\ C\left[(N\sigma)^{-3}+(B\sigma^4)^{-1}\right].
$$

The pilot and the final batch each fail with probability at most $0.02$ when the earlier data are good. Their joint success probability exceeds $0.9$. This argument charges all linear measurements, including correlations between different averaging centers.

## 6. Why even coherent clock strategies cannot do better

### Flips undetectable at the boundary

Keep $f=2^{\sin^6(\pi x)}$ in $[0,1]$ and $[3,4]$, and $f=1$ elsewhere except for chosen disjoint cells of a common width $a$ inside $[1,1.5]$. In local coordinate $y\in[0,1]$ set

$$
 \log f=\gamma c a^2 b(y)\quad\text{or}\quad
 \gamma c a^2 b(1-y),\qquad
 c=\tfrac14\log2,\qquad 0<\gamma\le1,
$$

where $b(y)=\sin^6(2\pi y)$ up to $1/2$ and zero thereafter. As in [R583](../Draft-R583/Interior.md), these are $C^5$ joins, with $|R_2|/2\le60\pi^2 c<500$ in the cells. Each orientation has the same integral of every function of $f$ over a complete cell. The fixed outer maxima turn or trap every geodesic incapable of crossing. Crossing records depend only on complete integrals and the independent fixed-sphere motion. All prior boundary data therefore agree, including $U$.

Changing one cell affects the echo only on that cell's interval of **send times**, with the interval itself fixed under all flips. At a fixed position inside the cell the change of $u(x)$ is at most $C\gamma a^3$, by integrating a Lipschitz function of $f$ over length $a$. The positive lower bound on $u'(x)$ gives

$$
 |\Delta v(u)|\le C\gamma a^3 .
$$

The following differences in the targets survive a flip.

* At the first quarter, $f$ changes by at least $c\gamma a^2$ and the curvature by $24\pi^2 c\gamma e^{-c\gamma a^2}$.
* The weak integral $I$ changes by $(5c/64)\gamma a^4|\chi'''(x_c)|$ with the same sign for all left-to-right flips. Here $x_c$ is the cell center. The bump mass in local units is $5/32$, with center of mass $1/4$ shifting to $3/4$. Since $\chi''$ is quadratic its even terms about $x_c$ cancel.
* If the whole cell lies between $z+\sigma/4$ and $z+\sigma/2$, the change of $J_\sigma(z)$ has magnitude at least $C_0\gamma a^4/\sigma^4$ for a fixed $C_0>0$, again with a common sign. Use the same first moments and the strictly positive lower bound of $k'''(s)=(315/256)48s(1-s^2)(3-7s^2)$ on $[1/4,1/2]$.

### Cadence lower bounds

Take $M=2N$ equal cells filling the half interval and $\gamma=1$. At least half have no scheduled reflection strictly inside. Flip every such cell. The two worlds give exactly the same phase maps for all batches. This yields the lower orders $N^{-2}$ for the metric, one for point curvature and $N^{-3}$ for $I$.

For $J_\sigma$ take $M=\lceil\max(2N,8/\sigma)\rceil$, $a=1/(2M)$. Each untouched cell has a set of admissible centers for the last bullet of length $\sigma/4-a\ge3\sigma/16$. All these centers lie within the allowed range. Integrate their count over $z$ to find a center with at least a constant times $M\sigma$ eligible untouched cells. Flip only these. The resulting separation is at least a constant times $\min(1,(N\sigma)^{-3})$. Identical output distributions cannot be accurate to less than half the separation with probability above one half in both alternatives. This argument uses the deterministic preselected grid assumption, including for nonuniform schedules.

### Frequency lower bounds

Use all $2^M$ possible orientations of $M$ cells, indexed by bit strings $s$. Denote by $s^i$ the string with bit $i$ flipped. For a target separated on every neighboring pair, a successful estimator with error radius less than half the minimum separation distinguishes each pair with individual error at most $0.1$. In a purified implementation the final states of a neighboring pair must have inner product of magnitude at most $0.6$. Indeed the binary success event and its complement give a bound by the sum of the square roots of the products of the two probabilities, at most $2\sqrt{0.1\cdot0.9}$. This follows from Cauchy–Schwarz on the two measurement branches.

Initially the sum of the real parts of all oriented neighboring overlaps is $M2^M$. All operations independent of the geometry can preserve these overlaps in a purification with stored outcomes. Before a batch write the state for $s$ as $\sum_a |a\rangle z_{s,a}$ with $`\sum_a\|z_{s,a}\|^2=1`$. A basis label's phase difference for flip $i$ is bounded by

```math
 C\gamma a_{\rm cell}^3 d_{a,i},\qquad
 d_{a,i}=\sum_{j:\,u_j\ \text{in cell }i\text{'s time interval}}
              |\omega_{baj}|,\qquad
 \sum_i d_{a,i}\le b_{\rm cost}.
```

Here $a_{\rm cell}$ denotes the spatial width formerly called $a$, and only strict interiors count. The last inequality uses disjointness of the time intervals. Multiply the phase bound by $`\|z_{s,a}\|\|z_{s^i,a}\|`$ to bound the contribution to change of overlap, using $|e^{iy}-1|\le |y|$. Replace the product by half the sum of squares, sum over $s,i,a$, and relabel $s^i$ by $s$ in the second half. The total change in a batch is at most $C\gamma a_{\rm cell}^3 b_{\rm cost}2^M$. Thus in the original width notation a necessary condition for distinguishing every neighboring pair is

$$
 0.4 M\le C\gamma a^3 B .
$$

This argument allows shared superpositions and feedback. It uses the overlap method of [Ambainis](https://arxiv.org/abs/quant-ph/0002066), with a continuous phase cost for the localized timing perturbations.

* For the metric and point curvature take $\gamma=1$ and $M$ a sufficiently large constant times $B^{1/4}$ rounded up, filling the half interval. The necessary condition fails. Hence the radii are at least of order $B^{-1/2}$ and one, respectively.
* For $I$ use one cell of fixed width $1/4$ and $\gamma$ a sufficiently small positive constant times $1/B$. The gap is of order $1/B$.
* For $J_\sigma$ take width $a=\sigma/8$ and $M=\lfloor4/\sigma\rfloor$ cells. Choose $\gamma=c_1\min(1,1/(B\sigma^4))$ with a sufficiently small constant $c_1>0$. The necessary condition again fails. Every neighboring pair differs by at least a constant times $\gamma$ in the profile, by choosing $z=x_c-3\sigma/8$ for its changed cell. Other cells need not have disjoint smoothing windows since they are identical in that pair.

Each target must satisfy both families of lower bounds. Their maximum is comparable to the stated combined rate. In the frequency proof the competing clocks receive exactly the same prior boundary data. The only difference available to a receiver is the small timing displacement. The wall's own frequency scale and switching rules never change between the worlds.

## 7. Checks, implications and limits

Run **python -B clock.py** with NumPy and assertions enabled. The [transcript](clock.txt) records the following checks.

* The finite two-output clock uses a diamond of signed Fourier indices. At cutoff 96 its numerical evaluation of the joint arc formula gives success about $0.99950$ for the selected window. The retained squared norm gives a conservative lower bound of $0.99906$. The calculation also checks 64 signed schedules and the orthogonality of 65 grid readings.
* In an independent smooth radar profile, a pilot of 128 intervals produced a raw scalar error about $9.11\times10^{-6}$. Applying the measured-functional formula to synthetic fine-grid values reduced it to about $3.61\times10^{-7}$. The script supplies these values directly to check the deterministic correction. It does not simulate the exponentially large joint register for this example.
* Halving a cell while also halving the averaging width reduced its echo displacement by about eight while preserving the smoothed-profile separation. The midpoint coefficient calculation checks the second-difference scaling. A separate test checks the one-batch overlap estimate on 72 small random cubes.

The fixed common clock answers a question about **resolution through a specified cut**. No finite radius of what exists behind an arbitrary cut follows. Even here the boundary data already fix the proper volume $`(4\pi/500)\int_0^4\sqrt f\,dx`$ for this flip family, while saying nothing about the ordering of the bumps. A cost for recovering detail and a rule forbidding a large hidden world are logically different. In particular, this argument has no implication that reflection positivity holds or fails at a small combinatorial wall.

The stipulated clock range is experimentally meaningful only if the phase couplings, timing calibration and exclusions in section 2 are realized. The result neither derives Einstein dynamics nor gives a natural cutoff, a closed model of clock manufacture or a measurement of nature. It quantifies how the answer changes when the records of a known spacetime model must be carried by a finite quantum clock. All rates and protocols are written arguments under these assumptions. No priority claim is made.

## 8. A different question about hidden volume

Here allow a **variable sphere radius** and change the data model. We ask which finite boundary crossings constrain the amount of space between two observed spherical walls. A short answer is available even if the individual metric functions cannot be reconstructed.

Use a positive smooth static spherical metric

$$
 ds^2=f(x)(-dt^2+dx^2)+r(x)^2d\Omega^2,\quad
 0\le x\le L,\quad f(0)=1,\quad f,r>0 .
$$

Use static slice volume $`V=4\pi\int_0^L r^2\sqrt f\,dx`$. Calibrate both boundary radii. Use a common near-wall time convention, e.g. the far wall immediately returns a radial tag upon each arrival, adding the same $L$ to all crossing times. The far wall can be an array. Radial light out and back supplies $2L$. Test particles are ideal and all mentioned crossings are strictly monotone. Define

```math
 G=f/r^2,\qquad \Lambda=\int_0^L f\,dx,\qquad A=\int_0^L G\,dx,\qquad
 r_*=\min(r(0),r(L)).
```

For conserved energy $E=f\dot t$, angular momentum $\ell=r^2\dot\varphi$ in an equatorial plane, and impact $b=\ell/E$, the normalization of a causal geodesic gives coordinate transit time

$$
 T(p,q)=\int_0^L(1-p f-q G)^{-1/2}dx,\qquad
 p=\kappa/E^2,\qquad q=b^2 ,
$$

where $\kappa=0$ for light and $1$ for a massive geodesic. This is the usual static spherical propagation integral, cf. [Perlick](https://arxiv.org/abs/gr-qc/0307072). Use the following three trajectories.

1. Send radial light to measure $L$.
2. Observe a successful massive crossing with energy per unit mass $E$ and positive impact $b_+$. Its transit time is $T_+$.
3. Send light at a smaller impact $`0<b<b_+`$. Measure its excess time $D=T(0,b^2)-L>0$.

**Extra physical condition.** Assume radial null convergence $R_{\mu\nu}k^\mu k^\nu\ge0$. This follows from the null energy condition if Einstein's equation with positive gravitational coupling is supplied. We do not derive this hypothesis. Parameterize radial null rays by $d\lambda=f dx$ so the null tangent $k$ has unit Killing energy. The area is $4\pi r^2$. The spherical radial rays have vanishing twist and shear. Substituting expansion $2r_\lambda/r$ into the [null Raychaudhuri equation](https://arxiv.org/pdf/2308.05009#page=5) gives $r_{\lambda\lambda}=-(r/2)R_{\mu\nu}k^\mu k^\nu\le0$. Equivalently the radial metric's own two-dimensional Ricci term is proportional to the metric and drops out on a null tangent, leaving the sphere warping term $-2r_{\lambda\lambda}/r$.

**Finite upper bound.** Put

```math
 s=\sqrt{1-(b/b_+)^2},\quad
 A_-=s(1+s)D/b^2,\quad
 \Lambda_+=E^2\{L[1-(L/T_+)^2]-b_+^2 A_-\}.
```

Then

```math
 \boxed{\displaystyle
 \max r\le\frac{\Lambda_+}{r_* A_-},\qquad
 V\le4\pi\sqrt{L\Lambda_+}
       \left(\frac{\Lambda_+}{r_* A_-}\right)^2.}
```

**Proof.** The massive crossing gives $f/E^2+b_+^2 G<1$ everywhere. In the light integral $\sqrt{1-b^2G}\ge s$. Rationalizing the extra time gives $D\le b^2 A/[s(1+s)]$. Jensen's inequality for $(1-y)^{-1/2}$ on the massive crossing gives

$$
 \Lambda/E^2+b_+^2 A\le L[1-(L/T_+)^2].
$$

Hence $A\ge A_-$ and $\Lambda\le\Lambda_+$. Even if $T_+$ is discarded, $\Lambda\le E^2 L$ suffices. Write $R=\max r$, attained at $\lambda_0$. Concavity puts $r$ above the two straight chords from its maximum to the ends. Integrating their reciprocal squares yields

```math
 A=\int_0^\Lambda\frac{d\lambda}{r^2}
 \le\frac{\lambda_0}{r(0)R}+
     \frac{\Lambda-\lambda_0}{r(L)R}
 \le\frac{\Lambda}{r_*R}.
```

This also holds for a maximum at an endpoint, omitting a zero-length segment. Cauchy–Schwarz gives $`\int\sqrt f\,dx\le\sqrt{L\Lambda}`$. This proves both claims.

**Finite precision.** It suffices to have an upper bound on $L$ and $E$, a positive lower bound on $`r_*`$, a positive lower bound on $D$, and strictly separated calibrated impact intervals. Use $E_{\max}^2 L_{\max}$ and bound $s$ below using the highest possible $b$ and lowest possible $b_+$. Use these and the lowest allowed $D$ in $A_-$, dividing by the largest $b^2$. This remains finite. The difference $D$ can be encoded directly by opposite phase signs on the two light returns, with cost $O(1/e)$ for absolute precision $e$ by section 4 given a known unwrapping range. If the lower confidence limit of $D$ reaches zero this certificate is inconclusive. The bound need not be tight. The test requires a second accessible boundary and a successful traversing trajectory. It gives no cap for an arbitrary dead end, time-dependent region or unobserved side branch.

### What happens without focusing?

In the broader class with no field equation, no convergence or curvature bound and no common positive lower bound on $G$, there is a reference whose **entire radial radar record and any finite list of strict boundary crossings** are matched exactly by smooth interiors of unbounded proper volume. This is stronger than adding a disconnected spectator.

Let $L=4$, $f=1$, $r_0=1+x(4-x)/4$, $G_0=1/r_0^2$. The reference is concave in $\lambda=x$ and has unit boundary radii. Every strictly inward causal launch has $1-p-q>0$ and crosses whenever $`0<G\le1`$. Radial radar is independent of $G$. For a finite list of launches form a real vector function $F(y)$ consisting of the constant one and both functions

$$
 (1-p-q y)^{-1/2},\qquad y(1-p-q y)^{-1/2}
$$

for each launch. Preserving $`\int F(G)\,dx`$ preserves length, all transit times, affine durations and angular advances, even including windings. Indeed the affine duration is $T/E$ and the angular advance is $b\int G(1-p-qG)^{-1/2}dx$ for $f=1$. The endpoint tangents follow from the initial constants and endpoint metric. Launches from the opposite wall obey the same integrals.

These functions are bounded and real analytic on a neighborhood of $[0,1]$. The span of the vectors $F(G_0(x))$ on any interior interval where $G_0$ varies already equals the full span of $F(y)$ for $0\le y\le1$. Any linear functional vanishing on the smaller set vanishes identically by analyticity. Choose independent columns forming a basis there, then replace point evaluations by small smooth nonnegative bump averages $C_j=\int \eta_j(x)F(G_0(x))dx$. Independence persists for sufficiently narrow unit-mass bumps.

On a disjoint interval of small fixed length $d$, smoothly change $G_0$ to $\epsilon>0$ on its middle third by convex interpolation. Call the result $G_\epsilon$. The moment error is $O(d)$ uniformly for $0<\epsilon<1/4$. Cancel it exactly by a linear combination of the columns $C_j$ with coefficients $a_j=O(d)$. Stretch the optical coordinate according to

$$
 y(x)=\int_0^x\left(1+\sum_j a_j\eta_j(t)\right)dt,\qquad
 G_{\rm new}(y(x))=G_\epsilon(x).
$$

Choose $d$ small enough that the derivative stays positive uniformly in $\epsilon$. The constant moment forces $y(4)=4$. Integrating in $y$ adds exactly the required counterterms, since their supports miss the modified interval. The **new metric uses $f=1$ in the coordinate $y$**. This reassigns physical lengths to the profile and changes the metric itself. Both boundary neighborhoods are unchanged. Nevertheless $V\ge4\pi d/(3\epsilon)\to\infty$. Every candidate is smooth at fixed positive $\epsilon$. Such profiles must eventually violate the focusing assumption by the bound above. No assertion is made that ordinary matter realizes them.

For any deterministic finite interrogation of this type, run it on the reference and apply the construction to the resulting list. Every next decision is unchanged. The same fixed-list indistinguishability holds for noisy or quantum readout of those identical data. This argument does not match all possible skew launches at once.

### Exact data from an open family determine the volume

In contrast, the function $T(p,q)$ for all sufficiently small positive $p,q$ uniquely fixes $V$ even without convergence. For each pair of proposed smooth positive interiors the expansion near the origin is uniformly convergent in a common neighborhood. The coefficient of $p^i q^j$ is

```math
 4^{-m}\binom{2m}{m}\binom{m}{i}
       \int_0^L f^i G^j\,dx,\qquad m=i+j.
```

All these positive multipliers are known. Sufficiently energetic, near-radial massive launches allow the two parameters to vary independently. Equal crossing functions give every mixed moment. On a compact rectangle containing both ranges with $G>0$, polynomials approximate the continuous function $f^{3/2}/G$ uniformly. Thus the integrals agree and $`V=4\pi\int f^{3/2}/G\,dx`$ is fixed. This argument identifies the joint distribution of values in optical length. It need not determine their order, as R581 shows. Exact analytic continuation offers no uniform stability when the minimum of $G$ is unknown.

**Numerical check.** The [script](clock.py) uses the reference above with $b=0.79$, $b_+=0.95$, $E=4$. The lower bound on $A$ is about $0.945$ versus $1.623$ directly. The reference volume is $144.09$ and the upper certificate about $43,130$. With the focusing requirement removed, five compensating integrals suffice for this list. At plateau value $10^{-12}$ the computed volume exceeds $10^8$ while the relative length adjustment stays below $0.001$. The reported residual tests the linear system on numerical quadratures. Exact equality is supplied by the span argument, independently of floating precision.

## Appendix · The cost of hiding extra volume

The volume bound in section 8 survives some local **defocusing**. The issue is how much the area radius can bend below its straight chords as light crosses. A narrow region of negative null Ricci curvature can make the radius smaller along part of the trip. That lets the light acquire the measured angular delay while most of the interior is much wider. There is a quantitative cost for making this discrepancy large.

Keep the same geometry, rays and wall normalization $`d\lambda=f\,dx`$ of section 8. Use a dot here for the affine derivative. Define

```math
 a(\lambda)=\tfrac12[-R_{\mu\nu}k^\mu k^\nu]_+,\qquad
 K=\int_0^\Lambda a(\lambda)\,d\lambda,\qquad
 \Phi(z)=\frac{2\exp(\sqrt{1+z}-1)}{1+\sqrt{1+z}} .
```

This $K$ counts only the negative part of the null contraction along the radial light ray. A signed average allowing positive and negative parts to cancel is insufficient for this argument. Let $`R_0=\Lambda_+/(r_*A_-)`$ and $`V_0=4\pi\sqrt{L\Lambda_+}\,R_0^2`$ be the original upper limits. Then

```math
 \boxed{\max r\le R_0\,\Phi(\Lambda_+ K),\qquad
 V\le V_0\,\Phi(\Lambda_+ K)^2.}
```

An independently known upper bound on $K$ may replace $K$ throughout. At zero the multiplier is one. It increases as $1+z/4+O(z^2)$ near zero. Any common finite budget for integrated negative null curvature thus rules out the arbitrarily large family of section 8. Conversely, if $V>V_0$, then

$$
 \boxed{\Lambda_+ K\ge \log(V/V_0)+\tfrac14[\log(V/V_0)]^2.}
$$

Indeed $\Phi(z)\le\exp(\sqrt{1+z}-1)$. The exact inverse of $\Phi$ gives a stronger necessary condition. For example, increasing the original cap by a factor of $3000$ requires $\Lambda_+K>24$ already by the simpler bound. This is a conditional geometric inference about any proposed interior with the stated volume. The three crossings alone do not measure $K$.

### Comparison on one segment

Take either side from a wall to a maximum of $r$, orienting affine distance $t$ from that wall. Write $d$ for the segment length, $r_w$ for its initial radius and $R$ for the maximum. Skip any zero-length segment. Then $\ddot r\le a r$ from the radial equation. Let $h$ solve $h''=ah$ with the same two endpoint values. This boundary solution exists uniquely because the initial-value solution $S''=aS$, $S(0)=0$, $S'(0)=1$ has $S(d)>0$. It is increasing from zero by convexity while positive. The minimum principle gives $r\ge h>0$. For instance multiply $-(r-h)''+a(r-h)\ge0$ by the negative part of $r-h$ and integrate to rule out a negative region. The same argument gives $h\ge0$, and any interior zero would have zero derivative and force the identically zero solution.

By differentiation $S(t)=h(0)h(t)\int_0^t h(u)^{-2}du$ solves that initial-value problem. Therefore

```math
 \int_0^d r(t)^{-2}dt\le \frac{S(d)}{r_w R}
 \le\frac{d\,\Phi(d K_d)}{r_w R},
 \qquad K_d=\int_0^d a(t)\,dt .
```

The last inequality is proved below. Add the two segments, using monotonicity of $\Phi$ and $dK_d\le\Lambda_+ K$. This replaces the chord bound on $A$ by $`A\le\Lambda\Phi(\Lambda_+K)/(r_*R)`$. All transit estimates in section 8 are independent of focusing. The two new bounds follow.

### Why this multiplier appears

The sharp scalar endpoint bound is a form of [Aldana, Caillau and Freitas, Theorem A](https://www.numdam.org/item/10.5802/jep.128.pdf#page=4) on the maximal one-dimensional Schrödinger determinant. Here is a direct comparison proof in the affine variables. Sharpness refers to this scalar problem. The combined volume certificate also uses estimates on transit times and the two sides of a maximum, and can be loose.

Set $c=(1+\sqrt{1+dK_d})/d$. As a reference choose $a_0=c^2$ on $[1/c,d-1/c]$ and zero elsewhere. Its integral is $c^2d-2c=K_d$. The solution $S_0$ is $t$ up to $1/c$, then $e^{ct-1}/c$ over the middle and then linear with the final middle slope. Hence $S_0(d)=2e^{cd-2}/c=d\Phi(dK_d)$. For $K_d=0$ the middle has zero length.

Write $p=S'/S$, $p_0=S_0'/S_0$ on $(0,d]$ and $w=S_0(t)^2\int_t^d S_0(u)^{-2}du$. Then

$$
 (p-p_0)'=a-a_0-2p_0(p-p_0)-(p-p_0)^2,\qquad
 w'=2p_0w-1.
$$

The weight is $t-ct^2/2$ on the initial linear segment, $1/(2c)$ on the middle and $(d-t)-c(d-t)^2/2$ on the last segment. Integrate the derivative of $w(p-p_0)$. At $d$ the weight vanishes. At zero both logarithmic derivatives are $1/t+O(t)$ for bounded potentials, so the boundary term vanishes there too. The result is

```math
 \log\frac{S(d)}{S_0(d)}
   =\int_0^d w(a-a_0)\,dt-\int_0^d w(p-p_0)^2\,dt\le0 .
```

The first integral is nonpositive because $a_0$ places the entire common mass where $w$ is largest. This proves the claim and exhibits equality for the central pulse. Smoothing its two jumps and preserving the mass approaches equality for smooth coefficients, by continuous dependence in the integral equation $S(t)=t+\int_0^t(t-u)a(u)S(u)du$.

The [control calculation](clock.py) propagates constant segments by their hyperbolic transfer matrices. It checks the central pulse at five budgets, tests 250 other profiles of the same respective masses, and integrates $h^{-2}$ by separate numerical quadrature. For $dK_d=4$ the maximizing endpoint is about $2.12731$ times the free value. The endpoint formula and its use on the two segments are written arguments.
