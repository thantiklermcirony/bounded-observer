[All studies](../../ORDER.md) · [Original source](../../collection/Correction/Experiment.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# An earlier mistake can reduce a later one

[Guide](README.md) · [Propagation](Kernel.md) · [Gravity](Levels.md) · [Quantum access](Quantum.md) · [Bounds](../../collection/Correction/bounds.txt)

**Test.** Fix the action before choosing the signals. Give an initially blank channel an observation that disagrees with its zero estimate. After the main wave has passed, use the remaining gradient to predict a later contribution that is still causally inaccessible. Hold the later input fixed and change only the direction carrying the earlier signal. Include the stress of both. Ask whether the discrepancy changes a clock rate.

This tests a minimal form of error correction, an update with measurable consequences. The channel has a fixed response. It does not choose the prediction task or learn when to trust the record.

## 1. The three histories

Use the [matrix field](Geometry.md) at initial area time $t=1$ with clock coefficient $c=1/2$. In the diagonal basis use
$$
 H_1=(1,1,-1,-1),\quad H_2=(1,-1,1,-1),\quad H_3=(1,-1,-1,1).
$$
The last generator sets the clock. The first two are traceless separately in each of its eigenspaces. Use the calibrated internal axes $e_1,e_2$ of the two signal channels.

Take **any** two smooth even nonnegative shapes $f,g$ supported in $1\le |x|\le2$ and $4\le|x|\le5$, respectively. On the positive half-line let each have integral $Q=\pi/2$. The later shape can be chosen independently of the earlier shape. Give the two real lifted phases zero initial velocities, values zero at the centre, and spatial gradients
$$
 h(x)=u f(x)-s e_1 g(x),\qquad s=\pm1 .
$$
The target has unknown sign $s$. The training direction is $u$.

| History | $u$ | Information about the later sign |
|---|---|---|
| Aligned | $s e_1$ | The estimate anticipates a compensating future contribution. |
| Uninformative | $r e_2$ with $r=\pm1$ independently balanced | The same energy is present. The first channel has no training signal. |
| Reversed | $-s e_1$ | Following the same rule makes the error larger. |

For equal priors on $s$, access to both early channels in the uninformative ensemble gives no sign information. A fixed choice of $r$ independent of $s$ also works. The comparisons use different preparations. No operation erases a trace for free.

**What is fixed?** Disjoint supports give $|h|^2=f^2+g^2$ in every case. Initial material stress, spatial metric and extrinsic curvature coincide point by point. The metric at the detector is identical before the later signal arrives, by finite propagation and invariance under a rotation of the early channels. An internal reference is needed to read the early sign. The final comparison of clock rates uses only scalar readings. All runs include the gravitational disturbance of the record.

**What is assumed about the future?** If the lifted phase returns to its starting value with just these two disjoint contributions, the second integral must be the negative of the first. This explains the correlation in the aligned case given that boundary condition. Compact closure alone allows nonzero lifted increments. All three histories have identical matrices at the two ends **within each history** since $\exp(i\pi(u_1H_1+u_2H_2-sH_1))=I$. The common end value can differ between histories. The aligned history has both endpoint blocks positive, the uninformative one has one negative block and the reversed one has two. Selecting the first sector in advance is additional information. Boundedness alone does not imply a future compensating signal.

## 2. Predict before the challenge

At the centre read the vector $`z(t)=t\,\partial_x(\phi_1,\phi_2)(t,0)`$. This is the spatial matrix current in the two calibrated directions divided by the area rate. Initially $z=0$. Each end of the causal interval advances by one spatial unit per unit of area time. The first fronts pass the detector between times 2 and 3. The later signal cannot arrive before time 5. At time 4 there is only the earlier interior tail. From the [positive kernel](Kernel.md),

```math
 z(4)=u\,m(4),\quad m(t)=2t\int_1^2 k(t,x) f(x)\,dx\quad(t>3),\qquad
 d(t)=2t\int_4^5 k(t,x) g(x)\,dx\quad(t>6).
```

For $t>6$ the full state is $z(t)=u m(t)-s e_1 d(t)$. The target at time 4 is the compensating contribution $s d(t)$ to the first channel at any future $7\le t\le8$. This target is defined by the later initial data alone. The decomposition is exact in these coordinates even after including gravity. It can be checked using the known initial profiles or matched controls. The observer gets no independent free measurement of $d$ during the joint run.

Predict this contribution by $z_1(4)$, with unit gain. An observer comparing time 4 with a later reading must retain its estimate. The **physical cancellation** uses the evolving remnant $u m(t)$ and requires no frozen copy, timer or subtraction circuit. The field equation is linear in these channels. The two meanings of memory are kept separate.

For every allowed pair of shapes the bounds include

| Quantity | Lower | Upper |
|---|---:|---:|
| Earlier reading $m(4)$ | 0.981930 | 1.068910 |
| Evolving remnant $m(t)$ for $7\le t\le8$ | 0.98943 | 1.01951 |
| Later contribution $d(t)$ on the same interval | 1.11948 | 1.32389 |

For the aligned sign the squared error relative to a blank prediction is $(1-m(4)/d(t))^2<0.067$. The continuing remnant gives $(1-m(t)/d(t))^2<0.064$. Thus the early reading cuts squared error by over 93% across this family. This is a comparison of errors on a signed scalar in a model. It is neither a success probability nor a measurement on astronomical data. An additive readout error of at most 0.05 still keeps the first ratio below 0.10.

**When using the record hurts.** For equal priors the best constant prediction is zero. For a record of magnitude $m$ whose sign is right with probability $p$ at fixed target magnitude $d$, the mean squared error is
$$
 p(d-m)^2+(1-p)(d+m)^2=d^2+m^2-2md(2p-1).
$$
For $m,d>0$ it improves on blank exactly when $p>1/2+m/(4d)$. With the continuing magnitudes the threshold lies between 0.6868 and 0.7277. An independent random sign costs an extra $m^2$. The best signed amplitude given $p$ is $d(2p-1)$. This apparatus has no estimator for $p$. [Lean checks](../../collection/Correction/Feedback.lean)

## 3. The error gravitates

The [constraint](Geometry.md) and reflection symmetry give a physical score throughout the later window,

```math
 t\sigma_t(t,0)=|z(t)|^2=
 \begin{cases}
 (d-m)^2 &\text{aligned},\\
 d^2+m^2 &\text{uninformative},\\
 (d+m)^2 &\text{reversed}.
 \end{cases}
```

The uninformative case includes the energy of the signal carried on the unused axis. Its first-channel prediction loss alone is $d^2$. The difference between the outer two scores is $4md$. With both controls the cross term can be recovered from geometry. A smaller value here describes a particular expansion response. No general reward or fitness function has been inferred.

Let $\zeta$ be the rate of transverse area growth per unit area and proper time. The clock phase has proper rate $c\zeta$. Integration over $[7,8]$ yields

| History | $H_\parallel/\zeta$ throughout | Proper clock rate at 8 divided by its rate at 7 | Limiting $H_\parallel/\zeta$ |
|---|---:|---:|---:|
| Aligned | 0.0099–0.1119 | 0.8620–0.8739 | 0 |
| Uninformative | 2.2322–2.7921 | 0.6026–0.6495 | 2 |
| Reversed | 4.4475–5.4915 | 0.4202–0.4832 | 4 |

These are outward bounds from $`\zeta(8)/\zeta(7)=\exp[-\int_7^8 (1+|z(t)|^2)\,dt/t]`$. The limits follow from $z(\infty)=\int h/\pi=u-s e_1$. Each realizes the minimum compatible with its reflected endpoints. The [noncommuting theorem](Levels.md) therefore keeps the limiting numbers unchanged under sufficiently small smooth perturbations respecting the stated conditions. It supplies no finite-size guarantee for a particular simulation.

The calculation exhibits a passive predictive record. An earlier signal changes a physical state. That state can predict a later contribution better than the blank control, and interference changes a gravitational observable. A fixed response to correlated data explains this behaviour. Nothing demonstrates a system comparing its own performance across trials, changing its rule or modelling itself.

## 4. A finite observer cannot certify even the final level

This counterexample keeps the same endpoint matrices, initial stress everywhere and initial gravitational data. Start with the reversed signal $h=-e_1(f+g)$, with full integral $-2\pi e_1$. For any finite deadline $T>1$, choose $L>T+12$ and form the two initial records

```math
 h_\pm(x)=h(x)\ \pm\ \tfrac12\,[h(x-L)+h(x+L)].
```

The three copies have disjoint support. Thus the two choices have identical squared norms everywhere. Both cost exactly $3/2$ of the original spatial gradient energy per transverse cell. Both have $V(1,0)=I$ and $V_-=V_+=I$, since on the positive half-line the net angle is either zero or $-2\pi$ along $H_1$. Inside the entire past cone of the central observer up to $T$ the full initial fields agree. Integrating the constraints there gives identical metrics. This also covers proper-time measurements made there. One can move the copies still farther to include a specified finite laboratory width.

Yet $\int h_-=0$ and $\int h_+=-4\pi e_1$, so the limiting ratios are **0 and 16**. In fact these two alternatives can be produced for every finite deadline. There is no uniform deadline for identifying the limit without a prior support bound or another restriction on preparations. A single such pair does not remain indistinguishable forever. The delayed distinction is classical, even with perfect resolution.

With two equally weighted alternatives any rule using only the common data has success at most one half. If it predicts a number instead, a guess $a$ has worst absolute error at least 8, attained by the midpoint. It is possible to know the future law of an observable yet lack the initial information that selects its outcome.

## 5. How the results were checked

For $x>0$ inside the cone the density increases with $x$ by the formula in [Kernel](Kernel.md). Thus the two ends of each support interval bound every possible shape at fixed mass. In the notation of that proof put $z=d/(1+d)$, using $d$ there for the kernel argument. The [bound calculation](../../collection/Correction/bounds.py) uses
$$
 2Qt k(t,x)=\frac{Q\sqrt t}{2(1+d)^{3/2}}
 \sum_{j\ge0} b_j z^j(1-A/(2j+2)),\quad
 b_0=1,\quad b_j=b_{j-1}\frac{(2j+1)(2j-1)}{4j^2}.
$$
Expand in $z\cos^2 a$ under the angular average. The mean of $\sin^2 a\cos^{2j}a$ is $1/(2j+2)$ times the mean of $\cos^{2j}a$. All coefficients lie between zero and one. The tail starting at 96 is bounded by $z^{96}/(1-z)$. Split $[7,8]$ into 256 intervals. On $[u,v]$ bound $t k(t,x)$ between $u k(v,x)$ and $v k(u,x)$ because $k$ decreases with time at fixed separation. The resulting [intervals](../../collection/Correction/bounds.txt) use ball arithmetic and cover the entire window.

**Numerical stress test.** Independently integrate the matrix currents in each $SU(2)$ block. In a Pauli basis, time and spatial vectors $a,b$ satisfy
$$
 a_t=b_x-a/t,\qquad b_t=a_x+2a\times b .
$$
A copy of $\exp(1-1/(1-x^2))$ on $|x|<1$, zero outside, supplies each initial shape after translation, rescaling and mass normalization. The two block choices are aligned and reversed. The uninformative configuration has one block of each kind. We also insert a smooth rotation of peak angle 0.12 about a perpendicular internal axis between the pulses on the right, then reflect by group inversion. The angle returns to zero before the outer pulse. On this plateau conjugation by the earlier quarter-turn flips the new current on the left. The perturbation adds the same stress in all three runs. It respects endpoint values while allowing noncommuting interactions.

The [solver](../../collection/Correction/waves.py) uses fourth-order centred differences on $[-20,20)$ with periodic continuation and fourth-order Runge–Kutta at time step one fourth of the grid spacing. The continuum centre before $t=12$ is insensitive to the periodic copies. This does not eliminate numerical dispersion. The grid density doubles from 32 to 256 points per coordinate unit. The greatest change among the twelve displayed ratios on the last refinement is below 0.0016 for each experiment. The first two coarser grids differ by over 0.28 in the commuting trial. The coarse disagreement is retained in [the log](../../collection/Correction/waves.txt). The largest off-axis rescaled spatial component sampled in the disturbed case exceeds 0.12. Numerical agreement is a check on the calculation, without a certified discretization error.

| Area time | Aligned | Uninformative | Reversed |
|---:|---:|---:|---:|
| 7, commuting | 0.053875 | 2.527846 | 5.001818 |
| 7, disturbed | 0.053883 | 2.527887 | 5.001890 |
| 12, commuting | 0.004410 | 2.134361 | 4.264311 |
| 12, disturbed | 0.004411 | 2.134370 | 4.264329 |

The late levels are a separate analytic result. The finite runs cannot prove an infinite-time limit, and the perturbation test alone does not establish stability beyond the specified sector.
