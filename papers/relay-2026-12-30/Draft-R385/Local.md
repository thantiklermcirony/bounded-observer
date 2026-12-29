# How soon can one place know?

**Daniel John Murray · Bounded Observer · R385 · 29 December 2026 · Mathematical research draft**

[Field access](../Draft-R384/Scale.md) · [One-site record](../Draft-R383/Reader.md) · [Finite checks](local.py) · [Output](local.txt) · [Selected formal steps](Local.lean)

A detector scattered across a region is a different object from an observer who has an answer in hand. We count the time to coordinate initially separate sensors, let them interact with a field, and bring one bit to a particular site. The upper construction uses one finite, time-independent Hamiltonian per alternative, including the clocks. The preparations, clocks and graph still have to be supplied.

## 1. Statement

Use the two media, ground preparations and common observation channels of [R384](../Draft-R384/Scale.md). The even cubic torus has side $L\ge4$, $N=L^3$ sites and graph distance given by edge count. Set

$$
 S=512,\quad 0\le h\le S/(64 L^2),\quad
 \rho=\max(1,(hN^2/S)^{1/4}),\quad D=(\rho N)^{1/4}.
$$

The fast medium is a spin antiferromagnet with the staggered observation $C_i=\eta_i X_i$. The slow one is an exchange model with the normalized sign observation in [Volume](../Draft-R383/Volume.md). We charge every contact with the medium. There are at most $m$ simultaneous sites with nonzero apparatus operator $B_i$, each acting at its own site, with interaction $\sum_i C_i\otimes B_i$ and $`\|B_i\|\le\kappa/N`$. The exact budgets are those of R384, with $50<\kappa<94$ and elapsed time at most $\tau L$ where $0.0004<\tau<0.000405$. Only the stated contacts can couple the apparatus to the medium. Every signal used by the observer travels within the model, including any feedback.

Bundle the apparatus and medium at a vertex into one site. Assume on-site and nearest-neighbour dynamics, with aggregate bond norm at most a constant $J$ per edge, independent of size. The construction fits $J=10^6$ in the same units as the exchange coupling. On-site energies have no uniform cap. The apparatus starts independent of the field, with the same state and operations in both alternatives. An outcome is an effect on the apparatus at one designated site. The contrast to reach in one trial is $|\sqrt{P_F}-\sqrt{P_S}|\ge0.009$. Reading this effect is ideal. Time to prepare the initial field, install and set the clocks and align the channels is outside the bound.

**For every integer $\rho L^2\le m\le N$, the shortest time to that contrast is of order**

```math
 R=\max\left\{(\rho L^3)^{1/4},\ \rho L^3/m\right\}.
```

Constants are uniform in $L,h,m$ for the fixed bond allowance. The lower bound even permits initial entanglement within the apparatus and time-dependent local control. The upper bound starts with a product apparatus, uses no switches after launch and puts the result at a corner of the active cluster. The clock phases start aligned. The design uses the known size and the field strength of the fast alternative, as in R384.

The integrated number of contacts needed is of order $\rho N$ in the same range. Even the sum of their integrated strengths has to be of order at least $\rho$. This prevents many very weak contacts from circumventing the cost. The theorem does not identify the lowest successful integer $m$ below the stated range.

At $h=0$, the fewest sensors in this construction number $L^2$ and need time of order $L$. With order $L^{9/4}$ sensors the fastest scaling is $L^{3/4}$. Beyond that, more sensors cannot improve the exponent. This does not transmit a message across the full side in sublinear time. The active region can be smaller than the field and the alternatives differ in their initial correlations throughout the field.

## 2. How much can possibly reach one site?

The propagation estimate is a nearest-neighbour [Lieb–Robinson argument](https://arxiv.org/abs/math-ph/0603064). We give the constants. Work on the full tensor product, including for the slow system, where the state lies in an invariant sector. Arbitrary on-site evolution can be removed by a product interaction picture. This preserves supports and all bond norms.

Let a norm-one operator propagate for duration $u$ starting at the root, and let $B$ be on a site at distance $d$. Its commutator with $B$ has norm at most

```math
 2\|B\| \sum_{n\ge d}\frac{(24Ju)^n}{n!}
 \le 2\|B\|e^{vu-d},\qquad v=24eJ .
```

For completeness fix $B$ and let $F_X(s)$ be the supremum of $`\|[\alpha_s(A),B]\|`$ over norm-one operators supported on $X$, with $`\alpha_s(A)=U(s,0)^* A U(s,0)`$. Differentiation at fixed $A$ involves only the bonds meeting $X$. Jacobi separates a norm-preserving commutator evolution from remainders bounded by $2J\sum_{e\cap X\ne\varnothing} F_e(s)$. Integrate and iterate from $`F_X(0)\le2\|B\|`$ for overlapping supports and zero otherwise. There are at most six choices for the first edge and twelve after each edge. A contributing sequence must reach the site of $B$. The time simplex gives $u^n/n!$ and the remainder vanishes by $`F_e\le2\|B\|`$. The argument also works on subintervals.

Now delete only the sensing terms farther from the root than

$$
 r(u)=(v+1)u+30,\qquad u=T-t
$$

at time $t$. Keep the field, its prepared state and the entire apparatus dynamics. Duhamel comparison of the two Heisenberg evolutions of the **positive square root of the root effect** costs at most

```math
 2S\kappa\int_0^T e^{-30-u}\,du \le 2S\kappa e^{-30}
```

in operator norm per alternative. We used $`\|C_i\|\le S`$ and at most $N$ deleted terms of strength $\kappa/N$. Apply each evolved operator to the same initial purification within that alternative. The reverse triangle inequality bounds the change in its root probability. Thus the contrast changes by less than $2\cdot10^{-8}$. Initial correlations within the medium have not been truncated.

## 3. A bound on signal accumulated within reach

On the retained sites put $`w_i(t)=N\|B_i(t)\|/\kappa\in[0,1]`$ and set $w_i=0$ elsewhere. Write

```math
 Q=\int_0^T\sum_i w_i(t)\,dt,\quad q=Q/(\rho N).
```

The free-state comparison of [R384, section 2](../Draft-R384/Scale.md) bounds the two nonconstant contributions together by $`16\sqrt L\int_0^T(\sum_i\|B_i(t)\|^2)^{1/2}dt`$. This uses $\sqrt{231L}+1/\sqrt2\le16\sqrt L$. The spatially constant component contributes at most $`(S/\rho)\int\sum_i\|B_i\|dt`$. As $w_i^2\le w_i$, Cauchy–Schwarz gives

$$
 \Delta \le 2\cdot10^{-8}
 +\kappa\left(16\sqrt{LTQ}/N+S Q/(\rho N)\right)
 \le 2\cdot10^{-8}+18\sqrt q+48128q .
$$

Here $\Delta$ is the original contrast, $T\le\tau L$ and $\rho/L\le64^{-1/4}$. Consequently $Q>5\cdot10^{-8}\rho N$ is necessary. The same bound applies to the number of active sites integrated over time, since each weight is at most one.

Comparing directly to no contacts first gives $\Delta\le2S\kappa T$, hence $T>9\cdot10^{-8}$ on success. A ball of radius $r$ contains at most $(2r+1)^3$ sites, even with periodic identifications. Write $A=2v+2+7\cdot10^8$. Thus

```math
 Q\le\min(mT,A^3 T^4),\quad
 T>\max\left\{(5\cdot10^{-8}/A^3)^{1/4}D,\quad 5\cdot10^{-8}D^4/m\right\}.
```

This explains the fourth root. At time scale $T$, an answer at one site can draw significantly on at most order $T^3$ locations, each for at most time $T$. The small constants give a scaling bound, not an accurate prediction of the first successful second.

## 4. Matching the time and location with an initially separate apparatus

First specify a schedule. In section 5 we make it an internal evolution. Put

$$
 M=\min(m,\lceil D^3\rceil),\qquad k=\lceil M^{1/3}\rceil,\qquad B=D^4/M .
$$

Then $\rho L^2\le M\le N$, $B\le R\le L$, $`k-1<D`$ and $MR\le 2D^4$. Indeed $D^3\ge\rho L^2$ follows from $\rho\le L$. The last bound follows by multiplying $M$ into the two alternatives in $R$, using $M\le2D^3$ and $M\le m$.

Use the first $M$ positions of a cube of side $k$ in the order $x+ky+k^2z$, starting at the origin. Give the origin a $|+\rangle$ control and the others $|0\rangle$. Broadcast its computational basis value along the first coordinate, then in parallel along the second, then the third. In each direction step out one layer at a time using controlled NOT gates only where targets exist. Every required predecessor is present. Each layer has disjoint edges. After at most $3(k-1)$ layers the word is a coherent superposition of all zeros and all ones. No unknown quantum state has been copied.

Couple each of these controls by $-b Z_i^{\rm ctl} C_i$ for time $t_0$, with

$$
 b=50/N,\quad t_0=B/50000,\qquad b M t_0=0.001\rho .
$$

Reverse the gate sequence. If the field vectors on the two branches were $\psi_+,\psi_-$, every other control returns to zero and a measurement of $X$ at the origin has negative root probability $`\|\psi_+-\psi_-\|/2`$. Before contact the medium is stationary. Afterwards its free dynamics preserve the branch distance, including during decoding.

Use [R384, sections 3–5](../Draft-R384/Scale.md) at this integrated angle. The ideal turn has half-distance at least $0.0218$. The bound on the error of each branch, hence on the half-distance error, is

```math
 \begin{aligned}
 b t_0\sqrt{231LM}
 &+\sqrt{13a/3}\, b M^{3/4} N^{-1/4}t_0^{3/2}\\
 &\le 0.001\sqrt{231\,\rho/L}
 +0.001\sqrt{13a/150000}\,(\rho/L)^{3/4}
 <0.00904+0.00219 ,
 \end{aligned}
```

where $a=S(S+1)$. For the second term insert $t_0=\rho N/(50000 M)$ and $M\ge\rho L^2$. The slow root probability is at most $0.001\rho/\sqrt{2M}\le0.001/\sqrt{2L}<0.000354$.

Use layers of duration $\delta=1/20000$. The schedule ends before $0.00032R$. A common interval for checking the bit is $[0.00034R,0.0004R]$, within the original time cap. It requires only a single reading at any chosen time in that interval.

## 5. Replacing the switches by finite quantum clocks

This step uses a finite Fourier clock. For related autonomous control see [Woods, Silva and Oppenheim](https://arxiv.org/abs/1607.04591). We give an elementary estimate with generous resources so that each clock can be housed at its own site. It is an existence bound and would be expensive to implement.

For a controlled NOT $U$, take $G=\pi(I-U)/2$ so $e^{-iG}=U$. Multiply $G$ by a triangular pulse of integral one over its layer. The peak is $2/\delta$ and the Lipschitz constant $4/\delta^2$. Each edge is used twice at separate times. Its aggregate apparatus bond norm is bounded even by $4\pi/\delta$. Together with the medium it fits the stated $J$.

Replace the rectangular sensing pulse of height one by a trapezoid that rises and falls linearly inside the interval over width $w=10^{-10}$ at each end. Since $M\le N$ the vector error is at most $SbMw\le2.56\cdot10^{-6}$ by integration. The plateau has positive duration because $B\ge\rho\ge1$. Extend all the new pulses periodically with period $P=R/1000$. They are continuous at the join.

Give each chosen site a clock of dimension $n=\lceil 10^{15} M R^2\rceil$. On the circle of circumference $P$ with normalized measure, take the span of $e^{2\pi i j x/P}$, $1\le j\le n$. Use diagonal energies $2\pi j/P$ and aligned initial amplitudes

$$
 a_j=\sqrt{2/(n+1)}\sin(\pi j/(n+1)).
$$

The free wave packet $\chi_t$ translates by $t$. Since $\sum_{j=1}^{n-1} a_j a_{j+1}=\cos(\pi/(n+1))$ by the sine addition formula, the root mean square chord $|e^{2\pi i (x-t)/P}-1|$ is at most $\pi/(n+1)$. The circular distance is at most $P/4$ times the chord.

Replace each scalar pulse $f(t)$ by the fixed compression $F$ of multiplication by $f(x)$ to these $n$ modes on the clock at its gate's parent or at its sensing site. Its norm is at most $\sup |f|$. Orthogonal projection is contractive, so

```math
 \|(F-f(t))\chi_t\|\le {\rm Lip}(f)\frac{\pi P}{4(n+1)} .
```

The autonomous Hamiltonian consists of the free field, clock energies and fixed products of these compressed multipliers with the corresponding apparatus or sensing terms. It has no time argument. Parent clocks keep gate terms on their edges. The sensing operators still have norm at most $b$. The full observation budget charges **all $M$ contacts for the entire interval**, since the compressed operators remain present.

Compare with the scheduled evolution tensored with freely moving clocks. Duhamel requires only this reference trajectory. The sum of pulse Lipschitz constants times the corresponding operator norms is at most

$$
 M\big(8\pi/\delta^2+S(50/64)/w\big)<10^{13} M .
$$

At any time through $R/2500$ the additional vector error is at most $10^{13}M(R/2500)(R/1000)/n\le4\cdot10^{-9}$. This includes clock back-reaction. The combined root probability error in either alternative is less than $3\cdot10^{-6}$. In the reading interval we therefore have

$$
 \sqrt{P_F}>0.01,\qquad \sqrt{P_S}<0.00036,\qquad
 \sqrt{P_F}-\sqrt{P_S}>0.010 .
$$

The last inequality uses the joint arithmetic of the bounds above. Thus the required contrast is achieved, with $MT\le2D^4/2500$. With 50,000 independent preparations, calling the field fast after any negative bit has each ideal decision error below 0.007. These trials require resetting or replacing the apparatus as well as the field.

## 6. What the construction spends

For $L=256$ and zero selection, $D=64$. Using 65,536 sensors gives $R=256$. Using 262,144 gives $R=64$ and puts all the sensors in a cube of side 64. These are timescale parameters in the given units. Only the powers are optimal. The finite clock budget of the latter example is about $1.07\cdot10^{24}$ levels per sensor. Nothing in the lower bound shows that such large clocks are necessary.

The construction removes initial entanglement among the sensors, simultaneous external switching and a free global readout. It still spends the synchronized phase and large bandwidth of the local clocks, the coupling signs, graph, observation channels and prepared medium. The bit is a finite-time statistical record of which preparation and dynamics were given. It does not measure a signal from the far side of the cube, establish gravitational dynamics, or explain how the observer first acquires its standards.

The full argument is written mathematics conditional on the preceding field estimates. [Five Lean checks](Local.lean) cover scalar implications. The [calculation](local.py) tests parameter budgets, incomplete cubes, small encoding circuits and a single autonomous clock driving a spin. These are separate checks. The whole apparatus on the large spin field has not been simulated or tested in a laboratory.
