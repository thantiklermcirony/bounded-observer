# What the actual detector forces

[Guide](README.md) · [Reference theorem](OneWalk.md) · [A stationary simulator](Return.md) · [Verification](Checks.md)

## Why this distribution appears

R282 compares three degenerate input rails $(x,y,z)$ in a model of fermions. One low-energy particle is accompanied by a high-energy one. The energy is four. The detector has modes $A_0,A_1$ at one and $B_0,B_1$ at three. Each path can leave a unit marker state $m_i$ outside the detector. Let $G_{ij}=\langle m_j|m_i\rangle$ and let $T$ have columns $|00\rangle/2,(|01\rangle+|10\rangle)/2,|11\rangle/2$ in **AB port notation**. The observations on an input density matrix $X$ include the following.

- Empty has effect $\mathrm{diag}(1,1,0)/4$. Two A particles never appear.
- One A and one B have unnormalized state $T(G\circ X)T^\dagger$ where the product inside is entrywise.
- An energy ceiling above four removes BB and full. A separate odd outcome in the original source is outside these selected data.

A competing pre-filter operation has input-independent linear branches. Assume pure even fermionic Gaussian states on each refined branch for every input. Let $w,u,M,v,f$ be the amplitudes for empty, AA, the two-by-two matrix of AB ports, BB and full. The condition is $wf=uv-\det M$. Readings have their original weights per start. R282 gives an adaptive implementation with pairing and feed-forward when the three overlap magnitudes $r,s,t$ in order 12,13,23 satisfy $r^2+s^2+t^2+2rst\le1$. The earlier local edition is identified by its archive digest in [Checks](Checks.md).

**The decisive input is the middle one.** AA is zero branch by branch by positivity. The AB block is a pure Bell ray at weight one half, so its two nonzero entries are equal on each refined branch. Write either entry as $b$. Then $wf=b^2$. Each branch has squared norm at least $4|b|^2$ by the arithmetic-geometric mean inequality. These lower bounds already sum to one. Every nonzero branch has $|w|=|b|=|f|$ and no BB, odd or failure component. Its normalized ray is

$$
 \frac{|\mathrm{empty}\rangle+z'(|01\rangle+|10\rangle)+(z')^2|\mathrm{full}\rangle}{2},
 \qquad |z'|=1.
$$

These are exactly the pair bits of [the main theorem](OneWalk.md), for pair creators $A_0^\dagger B_1^\dagger$ and $A_1^\dagger B_0^\dagger$. Its energy probabilities at 0, 4, 8 are $1/4,1/2,1/4$. This conclusion concerns the refined Gaussian model before the filter. A mathematical decomposition into pure states does not prove that an observer can access its labels.

## All three inputs under one budget

For all coherent inputs, the AB amplitudes must have form $(ax,by,by,dz)/2$ per branch, with columns $(a,b,d)$ factoring $G$. This follows from the pure directions of the three basis outputs and linearity. The Gaussian identity requires $wf=(b^2y^2-adxz)/4$, a product of two linear forms. The right side would have rank three if $abd\ne0$. For $b\ne0$ the empty and full forms are therefore multiples of $y$.

Suppose the readout is exhaustive over the even sectors plus separately flagged vacuum failures. The full effect dominates $F_0=\mathrm{diag}(0,1,s^2)/4$. To see the last entry, on branches carrying both $a$ and $d$ the empty form must use $x$ alone and full must use $z$ alone. The sum of the absolute products of their coefficients is at least $s/4$ by the marker Gram identity. The empty budget is $1/4$, so Cauchy–Schwarz gives the stated bound. The other branches add positive effects.

The [proof and constructions](channel.py) give the entire feasible region. With BB effect $B$ and full effect $F_0+C$ it is

$$
 B,C\succeq0,\qquad B+C\preceq\mathrm{diag}(1/2,0,(3-s^2)/4).
$$

Hence the least possible pre-filter detector mean is $\mathrm{diag}(1,4,1+2s^2)$ simultaneously on every superposition. The surplus is $6B+8C$. This is energy in the detector, with no price assigned to preparing controls or flags. At the minimum, the probability-weighted variances conditional on the pure flags obey $V_y=8$ and $V_x+V_z/s^2=4$ for $s>0$. For $s=0$ the active edge is absent and both outer variances can vanish.

At equal overlaps one half those variances are $4/3,8,2/3$. Permitting a higher detector mean lowers the best first-rail variance to $2/3$ with a reference of energy width eight. At unlimited width the infimum is $2/7$. Every fixed finite populated reference misses it under the physical refinement below. [53 marker cases and the approaching sequence](channel.txt)

**Where the refinement must exist.** For those width claims the apparatus must admit fixed, physically distinguished orthogonal outcomes refined within definite *final environment energies*, giving the Gaussian maps. The three-level conserving dilation uses incoming weights $(1,2,1)/4$ and fills each sector deficit with separately flagged failures. This proves implementation by a global conserving operation. It leaves open implementation by elementary conserving Gaussian gates. In fact, with just passive Gaussian rotations, Slater ancillas and single-mode occupations, refine unused modes by occupations. Each two-particle branch is a Slater determinant with $\det M=uv$. Zero AA forces AB rank at most one and contradicts the nonzero Bell ray.

## A countermodel from ordinary interacting fermions

Remove the physical refinement requirement. With a definite initial energy one can implement any finite set of maps after dephasing between distinct emitted group counts. The [explicit static Hamiltonian](dilation.py) takes one tag particle and donors at matching energies. A tag transits through a sequence of layers. Each hop either verifies vacancy or transfers one donor into a detector mode. Donors record how many were taken in each energy group, preserving interference between the ports in that group. The couplings are at most two-body. The finite transfer chain uses the engineered spin rotation familiar from [Christandl and colleagues](https://arxiv.org/abs/quant-ph/0411020).

At the equal-overlap boundary this uses five particles at total bare energy nine, 46 tag modes and 54 link terms. All nine input matrix units reproduce the rival's count blocks, including the rejected full sector. The equalities hold at a specified transfer time. The [replay](dilation.txt) also checks a monitored alternative and a resonant failure. This simulation pays for extra particles, modes, interactions and timing. It preserves neither empty–full coherence nor the odd outcomes of the original source. The charge-width results in [Return](Return.md) address a separate sequential device.

## How to ask the detector about relative phase

Collect two middle outputs in calibrated modes. On each energy group mix like-energy ports across copies with conjugate four-port transformations. Compare occupied port subsets. The [optical matrix, support proof and noise analysis](compare.py) give the optimal flags with zero accusations on a common phase.

| Two conditional product hypotheses | Shared phase | Independent uniform phases |
|---|---|---|
| Raw outputs, flag unequal subsets | 0 | 7/16 |
| Two coherent per-copy filters, flag unequal subsets only at one A and one B in total | 0 | 1/8 |

Both denominators include all started pairs. At a calibrated conditional flag error of at most 1% per pair, raw detection with at least two flags in ten pairs has false alarm probability at most 0.00427 and miss probability at most 0.03203. Filtered detection requires three in 53 for both errors below 5%. [Exact binomial plans](compare.txt)

The cutoff version assumes two separate projections retaining coherence between empty and AB inside the transmitted branches. Measuring the count on each copy first destroys that signal. A single joint ceiling changes the calculation. The single-pair discrimination results concern the indicated averages. Coherence across successive pairs can be tested with larger measurements.

**Many outputs.** Choose one uniformly random pair from $N$ raw outputs and one of two settings fairly and independently after preparation. Let $p$ be the weight outside the span of all common-phase products, and $f$ the population flag probability. On arbitrary correlated Fock states,

$$
 \gamma_N p\le f\le p,\qquad
 \gamma_2=1/3,\quad \gamma_3=4/9,\quad
 \gamma_N=1/(N-1)\quad(N\ge4).
$$

The [spin decomposition and exceptional three-site proof](pairs.py) and [projected checks](pairs.txt) give the sharp constants. The stronger support guarantee uses the raw outputs. The filtered comparison restricts it to the one-A one-B sector of two copies. In either case observing zero flags in a finite sample is different from a population probability of zero. Even exact support requires the correct count law to identify the phase average. The [finite stationary source](Return.md) meets both requirements inside its block without a coherent input clock.
