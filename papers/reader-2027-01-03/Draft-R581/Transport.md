# What a clock can report before it arrives

**R581 · Daniel John Murray · 2 January 2027 · Research draft**  
[Reproduce the examples](transport.py) · [Transcript](transport.txt)

**Two geometries can agree on every light ray and every freely falling clock read at the boundaries, even at all launch energies. One pulse sent during a crossing separates the pair.** In the example below, a clock sends the pulse after 5/16 of its previously measured crossing time. It arrives back at the starting station at 2.924965 in one geometry and 2.777041 in the other. Both geometries satisfy the dominant energy condition with suitable sources. The signals and numbers are calculated, with no experimental data.

This asks what we could infer *after* observers have agreed on their relative rates. First we separate rate, clock setting and direction of travel on a finite network. Then we grant the observers much more information and see how much of the interior it identifies.

## 1. Three different questions about a loop

Give each station a stable clock, allowing an unknown unit and time origin. Assume a connected finite graph with both directions of every edge. Immediate relays are reproducible. Write a link's arrival reading as

$$
 F_{ij}(t_i)=a_{ij}t_i+b_{ij},\qquad a_{ij}>0.
$$

This affine response is an assumption to test over repeated launches. Two pulses give a slope, and further pulses can reject the model. A stationary delay description would have readings $t_i=N_i s+\theta_i$ in terms of a common parameter $s$, with $N_i>0$ and positive directed transit times. The parameter need never appear on a dial.

**Rate.** The interval scales fit $a_{ij}=N_j/N_i$ precisely when every directed loop has slope product one. For sufficiency multiply along a path from a root, closing competing paths with the same return path. This fixes all rates up to a common factor. A loop product of 1.01 makes the returned pulse interval 1% longer, whatever the offsets. Motion, propagation changes or clock drift can all produce this. It does not by itself locate a gravitational effect.

There is an independent check if a signal interface has been shown to satisfy $U_{ij}H_iU_{ij}^\dagger=a_{ij} H_j+c_{ij}I$ with unitary $U_{ij}$ and nonzero finite spectral widths $w_i$. Taking largest minus smallest eigenvalue gives $a_{ij}=w_i/w_j$. Thus $N_iw_i$ is constant. Identifying this *interface* ratio with a measured *propagation* slope is a separate physical hypothesis. One can compare the two on each edge. Label agreement alone need not guarantee it.

**Setting and direction.** Divide each reading by $N_i$. The link adds $h_{ij}=b_{ij}/N_j$. Set

$$
 L_{ij}=(h_{ij}+h_{ji})/2,\qquad A_{ij}=(h_{ij}-h_{ji})/2.
$$

Require $L_{ij}>0$. Resetting the origins by subtracting $p_i$ in these units leaves $L$ fixed and sends $A_{ij}$ to $A_{ij}+p_i-p_j$. Sending two pulses from one station around a circuit $C$ in opposite senses gives a difference $2\sum_C A$ in normalized time. Every such difference vanishes exactly when origins can be chosen to make each edge reciprocal. This follows by integrating $A$ along paths. A nonzero difference can coexist with perfect rate agreement. Its cause could include asymmetric hardware. Compare [Minguzzi on synchronization and the Sagnac effect](https://arxiv.org/abs/1009.3005) and [Philipp et al. on stationary redshift potentials](https://arxiv.org/abs/1702.08412).

**How large a directional effect is unavoidable?** For context see [Minguzzi on minimax synchronization](https://arxiv.org/abs/1009.3005). In this finite network the best possible worst fractional time asymmetry is

```math
 r_*=\min_p\max_{ij}\frac{|A_{ij}+p_i-p_j|}{L_{ij}}
     =\max_C\frac{|\sum_C A|}{\sum_C L}.
```

On the right simple directed cycles suffice, including out-and-back pairs. Summing around a cycle gives the lower bound. For the converse take $r$ equal to the right side. Give a directed edge weight $A_{ij}+rL_{ij}$. No cycle has negative weight. Let $p_j$ be the shortest total weight from a root. Removing cycles shows these finite minima exist. Then $p_j-p_i\le A_{ij}+rL_{ij}$ and the reverse edge supplies the other inequality. This proves equality. In particular, $`r_*<1`$ is necessary and sufficient for a setting in which all directed delays are strictly positive. The example triangle returns in 14 and 10 normalized units, with minimum fractional asymmetry $1/6$.

The proof fixes the rate convention. An arbitrary monotone relabelling can turn a dilation $t\mapsto 2t$ on $t>0$ into translation in $\log t$. A calibrated nonzero phase gap tracked continuously rules out that freedom if both descriptions require a constant phase rate. Equality of two phases modulo $2\pi$ on an interval makes the integer winding difference constant and the time change affine. Finite samples alone leave aliasing possible.

## 2. A pair of interiors with identical boundary records

Grant a Lorentzian metric, geodesic test probes, no recoil and ideal local proper clocks. These are additional assumptions. Use units with light speed one. Consider a static product spacetime on $0\le x\le4$,

```math
 g_n=f_n(x)(-dt^2+dx^2)+g_{\Sigma},\qquad
 f_n(x)=2^{\sin^6(\pi k x)},\qquad
 k=\begin{cases}1 & 0\le x\le1\ \text{or}\ 3\le x\le4,\\
 n & 1<x<3.\end{cases}
```

Here $n$ is a positive integer and $\Sigma$ is the same round two-sphere of curvature $K$ for each member being compared. The joins are $C^5$. The local stationary lapse is $\sqrt{f_n}$. Both boundary clocks have unit rate. The exterior cells stay fixed while the two interior cells carry more, shorter copies of exactly the same profile. In particular for any continuous function $B$,

```math
 \int_0^4 B(f_n(x))\,dx=4\int_0^1 B(f_1(u))\,du.
```

This follows by substitution on each period. The identity retains the distribution of values and forgets their order and spatial derivatives.

**Boundary data.** Launch from any boundary point with any future-directed causal tangent aimed into the region. Record which boundary is reached next, the event, outgoing tangent, elapsed proper time for a massive clock, and even the affine duration for a ray with fixed launch normalization. Include trajectories that never return. These data are identical for every $n$ at common $K$.

**Proof.** A dot denotes an affine derivative, using proper time for a massive probe. Write $g(\dot\gamma,\dot\gamma)=-\kappa$ with $\kappa=1$ or $0$. Time translation conserves $E=f_n\dot t>0$. The sphere component follows its own geodesic with constant speed $P$ because the metric is a direct product. Put $m^2=\kappa+P^2$. Then

```math
 f_n^2\dot x^2=E^2-m^2 f_n,\qquad
 dt=\frac{E\,|dx|}{\sqrt{E^2-m^2 f_n}},\qquad
 d\lambda=\frac{f_n\,|dx|}{\sqrt{E^2-m^2 f_n}} .
```

For $E^2>2m^2$ both integrals across the channel are independent of $n$. The same sphere geodesic advances by the same affine duration, and the endpoint $x$ velocity follows from the first identity. For $`m^2<E^2<2m^2`$ the first turn occurs within the identical first half-cell from either side. At equality with $2m^2>0$ the denominator vanishes linearly in distance to the first maximum, so the trajectory approaches it forever. A tangent with $E^2=m^2$ stays at the boundary since $`f'_n=0`$ there. This exhausts the possible launches. Radial light always crosses in four units.

Any finite sequence of these tests, even one choosing the next launch from earlier records, has the same transcript by induction. The data include clocks remembering only total elapsed proper time. They exclude interactions between probes, timing marks inside the region, accelerations commanded en route, wave scattering and carried records of local tides. The trapping and repeated profiles matter. For other inverse problems and rigidity hypotheses see [Stefanov on lightlike scattering](https://arxiv.org/abs/2212.13213) and [Muñoz-Thon on timelike scattering](https://arxiv.org/abs/2404.09449).

## 3. These geometries differ even under an energy constraint

Use the curvature convention with sphere scalar curvature $2K$. Put $\phi=\frac12\log f_n$. The nonzero Christoffel symbols of the two-dimensional factor are $\Gamma^t_{tx}=\Gamma^t_{xt}=\Gamma^x_{tt}=\Gamma^x_{xx}=\phi'$. Its Ricci components are $\phi''$ and $-\phi''$, so

$$
 R_2=-2\phi''/f_n,\qquad R_4=R_2+2K.
$$

In the interior the maximum of $R_2$ is $n^2$ times the positive one-cell maximum. The range of $R_4$ changes. No coordinate choice identifies the two geometries.

With $8\pi G=1$ and zero cosmological constant, the source required by Einstein's equation in an orthonormal frame is

$$
 (\rho,p_x,p_1,p_2)=(K,-K,-R_2/2,-R_2/2).
$$

Indeed each two-dimensional Ricci tensor is half its own scalar times its metric. Subtracting half the total scalar gives the displayed tensor. Since $|(\sin^6 u)''|\le30$, $|R_2|/2\le15\log(2)\pi^2 n^2$. Choose $K=500$ for $n=1,2$. The dominant energy condition $\rho\ge\max_i|p_i|$ holds throughout, with equality longitudinally. For any finite pair one can choose a common sufficiently large $K$. See [Maeda and Martínez on energy conditions](https://arxiv.org/abs/1810.02487).

The source is inferred separately in each geometry. It is anisotropic. No shared matter action, dynamical stability or cosmological relevance has been established. The result rules out uniqueness from these transport records plus this energy inequality.

## 4. One extra pulse distinguishes the pair

Use a radial massive probe with $E>\sqrt2$, launched at $t=x=0$. Measure the full coordinate crossing time $T$ and carried time $D$ in a calibration run. One can recover $T$ from half the elapsed starting-station time for immediate reversal at the far end. Read $D$ from the returned record. The outbound trajectory is reproducible. A second clock sends a light pulse straight back when its carried time reaches $5D/16$. The starting station reads $v=t+x$ when the pulse arrives.

**Prediction.** For $n=2$, $v=5(T+4)/16$. For $n=1$, $v>5(T+4)/16$.

**Proof.** The first cell costs $D/4$ in carried time and $T/4$ in coordinate time. In the second cell, the $n=2$ probe completes a half-period at $x=1+1/4$, spending exactly $D/16$ more by symmetry. The additional coordinate time is $T/16$. For $n=1$ the corresponding half-period extends to $1+1/2$. On that rising half, let $s$ be the carried time measured since $x=1$. Then

$$
 \frac{dv}{ds}=\frac{E+\sqrt{E^2-f_1}}{f_1}
$$

decreases strictly as the profile rises. The first half of that interval in carried time, of duration $D/16$, therefore accumulates strictly more than half the total $v$ increment of the rising half. That half increment is exactly what $n=2$ accumulates, because the entire rising profile there is compressed by two. This proves the strict inequality.

For $E=2$ the [calculation](transport.txt) gives $T=4.886529951$, $D=3.193831921$, a send reading of $0.998072475$ and a reception separation of $0.147924208$. Under these fixed model parameters, equal absolute error budgets below half that separation leave disjoint prediction intervals. Calibration, launch and relay uncertainties must be included in a real comparison.

## 5. What a whole pulse stream can determine

In the same static product class let the positive longitudinal factor $f(x)$ now be unknown, with $f(0)=1$ and $E^2>\sup f$. The radial clock broadcasts its proper time $\tau$ continuously in the ideal limit. The same station receives the readings at $v=t+x$. Define $q=d\tau/dv$. Then

```math
 q=E-\sqrt{E^2-f},\qquad
 f(x(v))=q(2E-q),\qquad
 x(v)=\int_0^v\frac{E-q(w)}{2E-q(w)}\,dw .
```

These follow by inverting $dv/d\tau$ above and dividing $dx/d\tau$ by it. Even $E$ follows from $q(0)$ as $(1+q(0)^2)/(2q(0))$. The reconstructed $x$ is strictly increasing. Thus one radial crossing recovers the longitudinal metric factor in the stated optical coordinate, without synchronizing distant clocks. It gives no transverse metric or field equation. At fixed $E$, two admissible rate traces differing by at most $\epsilon$ change the reconstructed $f$ at matched reception times by at most $2E\epsilon$, and $x$ by at most $v\epsilon/E$, by differentiating the two functions of $q$. Precise timestamps alone do not guarantee such a derivative bound.

**Finite cadence can miss everything.** Fix any positive integer $J$. Compare $n=J$ and $n=2J$. Send at every fraction $m/J$ of the total carried duration. In the common outer cells the trajectories agree. In the middle, $x=4m/J$ lands on period boundaries for both profiles. The integrals up to there are the fraction $m/J$ of their full values, hence all scheduled pulse times and receptions agree exactly. The curvatures differ. This concerns the stated uniform schedules, with $K$ chosen for each pair. An ideal continuous stream and a finite archive have different resolving power.

## 6. Can adaptive timing always finish?

**No exact finite procedure for this measurement class.** Grant all the boundary data of section 2 for free. In addition, launch radial crossing clocks at chosen energies and ask them to emit radial pulses at chosen elapsed proper times. Allow choices based on all previous replies. A deterministic protocol that always terminates after finitely many such pulses cannot identify every unknown profile, even in the static product class with $K=500$. There is no need to prescribe a maximum pulse count.

**Proof.** Retain the outer cells and use the original single-period profile on $[2,3]$. Partition $[1,2)$ into adjacent cells of lengths $L_j=2^{-j}$ for $j=1,2,\ldots$ starting from 1. On each cell use its local coordinate $0\le u\le1$ and set

$$
 f=2^{a_j\sin^6(\pi u)},\qquad a_j=2^{-6j}.
$$

Define rival $j$ by replacing just that cell's sine by $\sin(2\pi u)$. All functions are $C^5$. Indeed the logarithm and its first five derivatives vanish at the cell ends and are bounded on each cell at derivative order $k\le5$ by a constant times $2^{(k-6)j}$, tending to zero at the accumulation point. The curvature bound of section 3 acquires the factor $4a_j/L_j^2\le1$ even on a doubled cell. The outer barriers still control every first turn. All full-cell integrals of functions of $f$ agree before and after doubling, so the complete boundary data agree.

Run the protocol on the original profile. Only finitely many cells contain an emission event in their interior. Choose an untouched cell $j$. On rival $j$ each previously requested pulse has the same emission coordinates. Up to the cell, the trajectory is unchanged. Beyond it, the integrated time and proper time are unchanged. A radial signal crossing the altered cell still takes exactly its optical length. Thus every reply is identical, and induction preserves the adaptive choices and stop decision.

The profiles are physically distinct even with a fixed boundary labelling. Follow the same radial launch to half the carried duration of cell $j$. In both geometries this event has $u=1/2$ by symmetry. The original $R_2$ there is positive and the rival's is zero. An isometry preserving the launch data would preserve that scalar along the geodesic.

The argument also limits randomized **exact identification of an unknown member**. Couple the random choices between the original and each rival. If the protocol stops almost surely on the original, its probability $\delta_j$ of touching cell $j$ tends to zero by bounded convergence. The two outputs agree except on an event of probability at most $\delta_j$. Their two correct-identification probabilities therefore sum to at most $1+\delta_j$. No uniform guarantee strictly above $1/2$ is possible. This leaves room for highly accurate finite approximations, for distinguishing a specified pair as in section 4, and for other probe types. The allowed pulses carry timestamps only. They are not triggered by a local curvature sensor.

## 7. Reproduction and limits

Run **python transport.py** for the exact triangle, crossing and turn checks, single pulse, finite aliases and a discretized inversion. The inversion illustration samples at equal spatial steps in a simulated trajectory and supplies the estimator only with timestamp and reception intervals plus $E$. Its numerical convergence on one profile is illustrative. The arguments here, including the infinite-family proof, are on paper and the examples are synthetic. No general reconstruction from finite measurements or uniqueness of physical dynamics follows.
