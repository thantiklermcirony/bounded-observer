# How much of the world shares the clock?

**Daniel John Murray · Bounded Observer · R186 · Locality and scale constraints**

[Guide](README.md) · [Rational replay](cells.py) · [Transcript](cells.txt)

Keep the four control pulses of R185 fixed. Put a second cell beside the active cell. Its energy follows the same history as the blank preparation, and its matter never couples directly to the active bits. Which region supplies the scale reading?

* With one expanding scale per independent cell the active experiment still wins **over 98%** of trials.
* With one scale governing both cells the ideal win rate drops to **40.20%**. For any number of cells greater than one, including control errors and either of the specified second-order prescriptions, the upper bound is **50.071%**.

The difference is already present with sharp spectator energies. It tests the physical extent of a shared degree of freedom. We give an exact criterion for a subdivision to preserve the phases, a way to recover the grouping from weak probes, and the scaling needed to avoid dilution.

## 1. Which constraint is imposed?

Take finitely many physical regions $i$ with reference volumes $v_i>0$ and finite matter systems. Items carried by different regions commute. Let $m_i(a_i)$ be a channel energy at scale $a_i$ and $\rho_i=m_i/v_i$ the energy per reference volume. The physical volume is $v_i a_i^3$. Use positive energies on the channels in question. Within the free intervals we work in a common eigenbasis. Set $\beta=8\pi G_{\rm N}/3$ and $k(a)=2\sqrt{a/\beta}$.

A partition $\mathcal P$ groups the regions into blocks $C$. For each block give its scale its own conjugate momentum, lapse and constraint, with
$$
 V_C=\sum_{i\in C}v_i,\qquad
 \mathcal C_C=-\frac{\beta p_C^2}{4 a_C V_C}+\sum_{i\in C}m_i(a_C)=0 .
$$
There are no gradients, boundary matches, signal carriers or direct interactions across blocks. These constraints commute because they use disjoint degrees of freedom. Reduce on each expanding branch as in R185. At a comparison of the same scale reading $a_C=a$ in each block, the generators add,
$$
 H_{\mathcal P}(a)=k(a)\sum_{C\in\mathcal P} V_C\sqrt{\rho_C(a)},\qquad
 \rho_C=\frac{\sum_{i\in C}m_i}{V_C}.                                    \tag{1}
$$
Indeed evolution in the separate readings factorizes, and restriction to the diagonal sums their derivatives. The comparison need not occur at equal elapsed proper times. The state of an active block at its own scale is independent of when the others are read, provided they are ignored and the preparation of the active block is held fixed.

For one shared scale the kinetic terms have been summed before varying a single lapse. Only the total constraint is imposed. Restricting a system of independent constraints to a common scale **after** reduction gives (1) with the original blocks. This distinction survives quantization. Both are deliberate truncations of the dynamics. In particular a global scale coupled to inhomogeneous matter imposes an averaged constraint and omits the local gravitational equations.

**Coordinates and physical changes.** Replacing $a$ by $\tilde a=s a$ and $v_i$ by $v_i/s^3$, while transporting every $m_i$ and the endpoints to the same physical events, leaves $`\sqrt{a V_C \sum_{i\in C}m_i}\,da`$ unchanged. A coordinate relabelling changes no phase. Likewise, dividing the bookkeeping of a single block into smaller pieces while keeping its one constraint changes nothing if its total energy and volume are preserved. Adding physical matter and volume, or adding independent gravitational degrees of freedom to an existing region, changes the problem.

## 2. A sharp subdivision test

Merge a set of blocks with $V=\sum_C V_C$, $w_C=V_C/V$ and $\bar\rho=\sum_C w_C\rho_C$. The change at one scale in one channel is exactly

```math
 H_{\rm merged}-H_{\rm separate}
 = k(a)V\frac{\mathrm{Var}_w(\sqrt{\rho_C})}
                 {\sqrt{\bar\rho}+\sum_C w_C\sqrt{\rho_C}}.               \tag{2}
```

Multiply $\sqrt{\bar\rho}-\sum_C w_C\sqrt{\rho_C}$ by $\sqrt{\bar\rho}+\sum_C w_C\sqrt{\rho_C}$ to obtain the variance. The change is nonnegative and vanishes precisely at equal densities.

**Theorem.** Assume continuous densities, coherent access to the channel comparisons and one reference channel homogeneous across the merged blocks at every scale. The two free prescriptions give the same relative phases on every subinterval exactly when *each* occupied channel has the same energy density across these blocks at each scale.

The reference channel has zero defect by (2). The integrated defect relative to it must be an integer multiple of $2\pi\hbar$ on every subinterval. Continuity and the zero-length interval force zero, so the defect vanishes pointwise. The converse follows from (2). Without a homogeneous reference the exact criterion is a channel-independent defect at each scale. A single fixed interval can also hide multiples of $2\pi$.

This gives a counterexample to the idea that sensitivity to physical enlargement is inevitable under every subdivision. A single logical alternative distributed over many pieces in proportion to their volumes has the same density in every piece on that branch. If this holds for every alternative, subdivision preserves the free phases. Such a code already ties the pieces together. Independently variable local occupations need not have that property.

## 3. Recover the blocks from weak readings

A weak clock in region $i$ measures the derivative $t_i=\partial H_{\mathcal P}/\partial m_i$ of the scale generator, by a small calibrated energy gap. Assume that infinitesimal local changes of the background energies are available independently. About a homogeneous positive density $\rho$ define the dimensionless response to changing the density in region $j$,
$$
 P_{ij}=-\frac{4\rho^{3/2}}{k(a)}
            \frac{\partial t_i}{\partial\rho_j}.
$$
Since $t_i=k(a)/(2\sqrt{\rho_{C(i)}})$, equation (1) gives

```math
 P_{ij}=
 \begin{cases}
 v_j/V_{C(i)} & j\in C(i),\\
 0 & j\notin C(i).
 \end{cases}                                                             \tag{3}
```

The first derivatives at equal density agree for every partition. Their response to a local perturbation identifies the partition completely. For instance a shared scale over $N$ equal regions gives identical rows $1/N$ whereas independent scales give the identity. For arbitrary volumes the sum of each row is still one. A distant perturbation in the shared block has the same effect per unit added energy as a nearby one.

**Converse at the level of this response.** A real matrix has form (3) for the specified positive volumes if and only if
$$
 P_{ij}\ge0,\qquad \sum_jP_{ij}=1,\qquad
 v_iP_{ij}=v_jP_{ji},\qquad P^2=P .                                      \tag{4}
$$
Necessity follows by averaging twice. Conversely the relation $P_{ij}>0$ is symmetric by weighted symmetry and transitive by idempotence. Every row has a positive entry, so each index is related to itself. On a resulting block all entries are strictly positive. A fixed vector of the block is constant there, since at a maximum a positive average can attain that maximum only if every entry does. Each column of $P$ is fixed, so the rows within a block coincide. Weighted symmetry and normalization give the volume fractions in (3).

Thus a nonnegative weighted-symmetric response with the right total sensitivity can still rule out **every** fixed partition. For example $(I+P)/2$ for a nonidentity partition obeys the first three requirements but fails the fourth. Such a response follows from averaging the two generators with equal weights. Passing (4) certifies only the form of this linear response. Higher derivatives and dynamics can still differ.

## 4. Where can a mixed phase survive refinement?

For two binary alternatives at a fixed scale let $x_i,y_i$ be their additive **density** shifts. Assume all four corner densities lie between fixed positive bounds. For each block write $x_C,y_C$ for the volume averages. With $\Delta$ defined by the negative integral of the mixed generator difference divided by $\hbar$, two integrations of the second derivative of the square root give

```math
 \Delta_{\mathcal P}=\frac1{4\hbar}\int k(a)
  \sum_C V_C x_C y_C
   \int_0^1\!\!\int_0^1
    (\rho_C+u x_C+v y_C)^{-3/2}\,du\,dv\,da .                            \tag{5}
```

There is zero mixed phase between disjoint blocks. If all $x_C y_C$ have one sign, the unwrapped phase is nonzero exactly when some block carries both averaged changes on a set of scales of positive measure. Entanglement on an equal product superposition further requires $\Delta_{\mathcal P}\notin2\pi\mathbb Z$. Signs can cancel in general.

Take continuous density profiles on a compact region of finite reference volume and a compact interval of scales. Use their volume averages in each block. If the maximum block diameter tends to zero, uniform continuity makes the averaged densities converge uniformly to the profiles, and the positive lower bound controls the denominator. The sum in (5) converges to the volume integral of the same expression with pointwise $x,y,\rho$. In that limit even interleaved profiles with $xy=0$ everywhere give zero mixed phase. For separated supports the result is already exact once the blocks are narrower than their separation. A single shared scale instead uses the product of averages over the entire region. It can couple disjoint supports, irrespective of their separation.

A fixed energy concentrated into a shrinking volume need not obey the assumed density bounds. Likewise, a signal using shared or interacting matter escapes the disjoint-block hypothesis. These are statements about the specified conditional generator. A scale reading shared across an entire region is itself a joint physical condition. A nonzero response in (3) alone gives no route to faster-than-light signalling.

## 5. A finite experiment with no retuning

Take $N$ physical regions of the same reference volume $v$. Keep the couplings of the R185 active region fixed, with $\lambda=2\sqrt{gv/\beta}/\hbar=165325$. The free energies in the active region are $(g/a)(q_0+l d)$, where $l=0,1,2$ counts the ones on two logical bits and
$$
 q_0=\frac{16561}{2088}+\frac{159049/14964+6}{a}
                    +\frac{1531441}{363636 a^2},\qquad
 d=1-3/a+2/a^2 .
$$
Every other region has the sharp energy $(g/a)q_0$ throughout, including during the pulses. Each copy retains its local normalization. A single delocalized mode at fixed integer momentum in a changing Fourier box would have a different energy law.

Use the initial and final scales $3/4$ and $9/4$. In the control intervals $[3/4,1]$ and $[2,9/4]$, the R185 local counterterm cancels $l d$. The four disjoint pulses are specified below. On $[1,2]$ the dimensionless frequencies of a **single constraint over all regions** are
$$
 \omega_l=N\lambda\sqrt{q_0+l d/N}.
$$
One factor $\sqrt N$ comes from the volume in the gravitational term, the other from the extensive baseline energy. Independent constraints instead leave the active frequencies at their $N=1$ values. Spectators supply at most a common phase when restricted to the same readings.

### Free evolution

Define

```math
 T(t)=\lambda\int_1^2\sqrt{q_0+t d}\,da,\quad
 L_N=N[T(1/N)-T(0)],\quad
 \Delta_N=N[2T(1/N)-T(0)-T(2/N)] .
```

For equal input amplitudes, in binary order the reduced state after removing a common phase is
$$
 \tfrac12(1,e^{-iL_N},e^{-iL_N},e^{-2iL_N+i\Delta_N}).
$$
With equal probability measure the Pauli pair $X,Z$ or $Z,X$. Score a win when the two signs agree. The ideal probability is
$$
 p_N=\tfrac12+\tfrac14[\cos L_N-\cos(L_N-\Delta_N)]
     =\tfrac12-\tfrac12\sin(L_N-\Delta_N/2)\sin(\Delta_N/2).              \tag{6}
$$
An independent setting and trusted complementary measurements give $p\le3/4$ on separable states. On products the sum of the two correlations is the dot product of two Bloch-vector projections of lengths at most one. Take mixtures to conclude.

On $0\le t\le2$, strict concavity of $T$ implies that $L_N$ increases to $T'(0)$. Further,

```math
 N\Delta_N=\int_0^1\!\!\int_0^1 -T''((u+v)/N)\,du\,dv,\qquad
 -T''(t)=\frac{\lambda}{4}\int_1^2\frac{d^2}{(q_0+t d)^{3/2}}\,da .      \tag{7}
```

Since $d<0$ inside the interval, $-T''(t)$ increases strictly. Thus $N\Delta_N$ decreases to $\Gamma=-T''(0)$, with
$$
 3.11912<\Gamma<3.11913,\qquad
 0<\Delta_N\le\Delta_1/N<\pi/N .
$$
The [certificate](cells.py) encloses $L_2+448\pi>1.064$ and $T'(0)+448\pi<1.846$. Hence for every $N\ge2$ the angle $L_N+448\pi-\Delta_N/2$ lies between zero and $\pi$. Equation (6) gives **$p_N<1/2$ for every $N\ge2$**, tending to $1/2$ from below.

| Regions sharing the active scale | $L_N+448\pi$ | $N\Delta_N$ | Ideal sign agreement |
|---:|---:|---:|---:|
| 1 | 0.281724 | 3.141587 | 98.03% |
| 2 | 1.064302 | 3.130314 | 40.20% |
| 3 | 1.324746 | 3.126575 | 32.08% |
| 4 | 1.454891 | 3.124708 | 33.35% |
| 10 | 1.689020 | 3.121355 | 42.23% |
| 100 | 1.829418 | 3.119346 | 49.24% |

The ideal free output remains entangled at every finite $N$ despite the low score with these fixed settings. Changing the two equatorial phase settings while keeping the $Z$ axes can raise (6) to $(1+\sin(\Delta_N/2))/2$. Each correlation is a difference of two equatorial cosines divided by two, so this maximum is attained by centring their arguments at a sine extremum. It is below $0.749$ for $N\ge3$.

Even if all complementary local axes can be adjusted, the pure-state optimum is $(3+\sin(\Delta_N/2))/4$, below $0.927$ for $N\ge2$. Indeed the product of the Schmidt coefficients is the magnitude of the determinant of the coefficient matrix, here $\sin(\Delta_N/2)/2$. In Schmidt bases the Pauli correlation matrix is $\mathrm{diag}(s,-s,1)$ with $s=\sin(\Delta_N/2)$. Write it as $s\mathrm{diag}(1,-1,1)+(1-s)e_3 e_3^{\mathsf T}$. The sum over two orthogonal axes per side is at most $2s+(1-s)$ by Cauchy–Schwarz, achieved by using the third and first axes with matched signs. Other product inputs with amplitudes $(a_0,a_1)$ and $(b_0,b_1)$ multiply $s$ by $4|a_0a_1b_0b_1|\le1$. No choice of local phases can restore the original entangling strength.

### Four unchanged control pulses

On the active code add $(g/a)(2h r+r^2)P$ during each pulse, with $h=\sqrt{q_0}$, $P=(I-U)/2$ and $U$ a Hermitian unitary gate. For width $w=1/10$ and start $b$ use
$$
 r(a)=\frac{\pi}{\lambda w}\big[1-\cos(2\pi(a-b)/w)\big]
$$
inside the pulse and zero outside. Start at $3/4,7/8,2,17/8$ respectively. The first two gates are Hadamards on the two blank bits. The last two copy the chosen local sign into a separate blank pointer, using $(I+O)\otimes I/2+(I-O)\otimes X_{\rm pointer}/2$ for $O=X$ or $Z$. All pointers are energy-degenerate outside their couplings.

For a shared block the active relative frequency is $\lambda r_N$ where
$$
 r_N=N\left(\sqrt{h^2+(2h r+r^2)/N}-h\right),\qquad
 r_N-r=\frac{(1-1/N)r^2}{\sqrt{h^2+(2h r+r^2)/N}+h+r/N}.
$$
Since $h>4$, $0\le r<1/2500$ and $`\lambda\int r\,da=\pi`$, the extra angle per pulse is below $\pi/20000$. The operator norm error, after removing a scalar phase, is bounded by this angle. Telescoping the four gates in the unitary product gives a total norm error below $4\pi/20000$. It also bounds a change of event probability by the pure-state trace distance. For one region the pulse error is exactly zero. For any shared block of $N\ge2$ regions the unchanged reduced experiment has **win probability below 0.50063**.

### A uniform second-order check

Use the two prescriptions of R185 Order and Ports on the active block. We include the estimate so the effect of changing $N$ is explicit. The rescaled wave equation has channel form
$$
 u''+(\omega^2+c/a^2)u=0,\qquad |c|\le1/4,\qquad \omega=N\lambda f .
$$
There are five successive intervals of lengths $1/8,1/8,1,1/8,1/8$. At their joins the frequency is common to all channels, so the same unitary change of basis acts on both wave directions. On a free interval $f=\sqrt{q_0+l d/N}$. In a control channel $f=h$ or $f=\sqrt{h^2+(2h r+r^2)/N}$. All choices have $f\ge4$.

The radicands without pulses have absolute first and second derivatives below 60 and 200 respectively on their intervals. This follows by differentiating the rational powers and using $a\ge1$ on the free interval and the smaller $a^{-2}$ coefficient of $q_0$ for $a\ge3/4$ on the controls. Also $|r'|<0.02,\ |r''|<1$ away from pulse ends, with continuous first derivative. Thus $h,h+r$ and the free frequencies divided by $N\lambda$ have first and second derivatives bounded by 8 and 41. For a pulsed channel express $f$ as the length of

```math
 z=(\sqrt{1-1/N}\,h,\ (h+r)/\sqrt N).
```

Consequently $|f'|\le8$ and $`|f''|\le\|z''\|+\|z'\|^2/f\le57`$. All bounds hold piecewise and the pulse cutoff introduces no derivative jump within an interval.

Define instantaneous amplitudes $`A_\pm=(\sqrt\omega\,u\pm i u'/\sqrt\omega)/2`$. Let $`b_*=1/(4N\lambda)`$ and $D_i=11\ell_i/(4N\lambda)$ for interval length $\ell_i$. Then $`|\omega'/(2\omega^2)|\le b_*`$ and
$$
 \left|c/a^2-\frac{f''}{2f}+\frac34(f'/f)^2\right|<11 .
$$
For completeness, change variables to $`x=\int\omega\,da`$, $`\chi=\sqrt\omega\,u`$. The equation becomes $\chi_{xx}+(1+e)\chi=0$ with $e$ the last signed expression divided by $\omega^2$, so $`\int |e|\,dx\le D_i`$. For unit forward data at the left, $\chi(0)=1$ and $\chi_x(0)=-i+\omega'/(2\omega^2)$ there. The integral equation with kernel $-\sin(x-y)e(y)$ bounds $`|\chi|\le(1+b_*)e^{D_i}\le(1+b_*)/(1-D_i)`$. At exit $A_\pm=[\chi\pm i(\chi_x-\omega'\chi/(2\omega^2))]/2$. The sine and cosine errors combine with modulus-one kernel, giving entrywise transfer error at most

```math
 \epsilon_i=\tfrac12\left[b_*+(D_i+b_*)\frac{1+b_*}{1-D_i}\right]
```

relative to the two opposite reduced phases. Conjugation gives the other column in each scalar channel. The operator norm error is at most $2\epsilon_i$. Taking channel direct sums and multiplying with the unitary basis changes gives
$$
 \delta_N=\prod_i(1+2\epsilon_i)-1
$$
as the total transfer norm bound. It decreases with $N$.

Write the forward and backward blocks of the transfer as $A,B,C,D$ in row order. Its ideal comparison is block diagonal with unitary blocks and forward block $U$. For incidence from the left with no incoming wave from the right, conservation of $|A_+|^2-|A_-|^2$ gives $D^\dagger D=I+B^\dagger B$. Hence the transmitted contraction $A-BD^{-1}C$ differs from $U$ by at most $\delta_N+\delta_N^2$. Counting reflections as losses, the event error is at most twice this. For positive-current initial data with zero backward component at launch, read the polar part of the exit evaluation $A+C$ after ignoring the common frequency factor. The matrix differs from $U$ by at most $2\delta_N$, so its singular values differ from one by at most that amount. Its unitary polar factor differs from $U$ by at most $4\delta_N$, which bounds the event error.

The [rational bounds](cells.txt) give $\delta_2<0.000021$ and
$$
 p_1-4\delta_1>0.98,\qquad
 \tfrac12+4\pi/20000+4\delta_2<0.50071 .
$$
These include all four pulses. For the independent description read only the active block. Requiring every disconnected spectator to transmit as well would define a different event.

## 6. What would it cost to retain the effect?

For a shared scale over $N$ regions at fixed baseline density, let one logical bit change a total of $m_N$ equal gaps and the other $n_N$. Think of two groups of sites whose occupations are tied together within each group, with the groups disjoint. This is a collective encoding. It requires access to coherent alternatives on those groups. For $`0<m_N,n_N\le N`$ the same calculation gives

```math
 \Delta_N(m_N,n_N)=\frac{m_N n_N}{N}\int_0^1\!\!\int_0^1
       -T''((u m_N+v n_N)/N)\,du\,dv .
```

The integral lies between $\Gamma$ and $-T''(2)$, both finite and positive. Therefore the unwrapped phase tends to zero **exactly when $m_N n_N/N$ tends to zero**. When both groups are subextensive, the integral tends to $\Gamma$. Equal groups of size $o(\sqrt N)$ cannot keep the phase. Equal groups with

```math
 m_N=n_N=\left\lfloor\sqrt{\pi/\Gamma}\,\sqrt N\right\rfloor,\qquad
 1.0035<\sqrt{\pi/\Gamma}<1.0037 ,
```

give $\Delta_N\to\pi$. Thus dilution can be overcome in the shared-scale model at square-root growth of each coherent support. The relative local phases still need calibration. An increasing unwrapped phase alone does not guarantee a nonzero phase modulo $2\pi$. Independent constraints on regions separating the two groups give zero mixed phase even for these large codes.

There are two distinct limits. At fixed finite shared volume the conditional response per unit energy in (3) is independent of distance. With increasing volume at fixed positive density, a fixed pair of gaps has a vanishing mixed phase. This latter result is a volume effect. It does not select a distance law. Adding nearly empty volume so the density tends to zero falls outside the bounds leading to (7).

The decisive extra question for a physical theory is which regions actually share a dynamical scale, and how a local experiment constructs that reading. The mathematical alternatives here do not determine this from the one-cell calculation. A theory with propagating geometry, boundary interactions or a different clock need not realize any fixed partition.

## Reproduction

Run the standard-library [cells.py](cells.py) with Python 3. It uses rational endpoints and outward decimal rounding. For independent phase checks write $q=q_0+t d$ and $y=q/25-1$. On the free interval $|y|<1/3$ for $0\le t\le2$. The integrands of $T,T',-T''$ divided by $\lambda$ are
$$
 5(1+y)^{1/2},\qquad (d/10)(1+y)^{-1/2},\qquad
 (d^2/500)(1+y)^{-3/2}.
$$
Expand each to 46 terms. The absolute binomial coefficient at index $j$ is at most $j+1$ by recurrence, and $|d|\le1$, so the common tail before prefactors is bounded by $\sum_{j\ge46}(j+1)3^{-j}$. Each polynomial in $1/a$ integrates to a rational value plus a rational multiple of $\log 2$. The positive series for $2\mathrm{atanh}(1/3)$ with its geometric tail encloses $\log 2$. The alternating series in $16\arctan(1/5)-4\arctan(1/239)$ enclose $\pi$. Alternating cosine sums enclose (6). The script checks the numerical margins and an unequal-volume example of (4). The general statements follow from the arguments above.
