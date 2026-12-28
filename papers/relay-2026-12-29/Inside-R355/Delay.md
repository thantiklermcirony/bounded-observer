# How a clock can make energy visible in a distance

**R355 · A conditional measurement theorem, an optimal delay distribution and its cost**

[The passive failure](Local.md) · [Two possible surfaces](Traces.md) · [Threshold theorem in Lean](Threshold.lean) · [Calculations](delays.py) · [Output](delays.txt)

Can the energy missing from all passive angular histories be recovered by giving an observer a choice of how long the wave evolves? A single yes or no will do for the mean. On a finite grid there is an exact answer for which delays must occur. The model makes a further prediction about the surviving wave that a measurement of the distance alone cannot check.

## 1. A finite question with two physical answers

Let the moving system carry an internal finite Hamiltonian $H$. Supply a reference $\mu$ and a positive bandwidth $B$ such that $A=(H-\mu I)/B$ has spectrum in $[-1,1]$. The two routes in [the surface construction](Traces.md) take the same source through the same labelled positions. The bit that tells it whether to exchange two bands is free. Let $Y=+1$ mean exchange, leaving a shorter trail, and $Y=-1$ mean keep. At halfway on a chain of even length $m$ its pole-to-pole graph distance is exactly

$$
D_G=8+5m-mY .
$$

On the family without a lobe, the limiting fractions of area inside half the **intrinsic** pole distance are $2/3$ for short and $1/2$ for long. This reading needs no absolute unit of distance. Both outcomes agree at every vertex in their angle record.

Seek a bit with mean $\mathrm{tr}(\rho A)$. This is the unique calibrated law on a grid if the following are imposed. First, preparations of the same mean energy have the same mean response. Second, a mixture is read by ordinary averaging. Third, the two extremes give the two definite opposite answers. Indeed a mixture of the extreme states can realize every mean, fixing the response everywhere. These are **calibration assumptions**. Without the third one can change the gain or reverse the sign. Without the first a nonlinear response to sharp energies can distinguish different preparations of the same mean.

## 2. One relative time per branch

Use a two-state pointer in a fixed starting state. A branch with dimensionless delay $t\ge0$ uses the controlled relative evolution of the material once. Allow fixed preparation, readout and an adjustable reference phase on the pointer. For an energy eigenstate of scaled value $x$ the contrast has form

$$
f(x)=c+a\cos(tx+\phi),\qquad a\ge0,\quad |c|+a\le1 .
$$

Indeed the off-diagonal of the pointer acquires one phase and the diagonal stays fixed. A binary result bounded by one for every phase gives the amplitude bound. The overall response is a positive normalized mixture over such branches independent of the input. Orthogonal clock labels that are ignored give the same mixture. No branch is rejected. A coherent superposition that recombines different delays before the bit is read is a larger class.

If $F(1)=1$ and $F(-1)=-1$, every positive-weight branch must saturate both extremes. Consequently $c=0$, $a=1$, and, writing $u=1-x$,

$$
f(1-u)=\cos(tu),\qquad t=n\pi/2,\quad n=1,3,5,\ldots .
$$

In physical units a delay is $t/B$ when $\hbar=1$. A centered implementation rotates a real pointer from $(1,0)$ to $(\cos(tu/2),\sin(tu/2))$. Diagonalizing this rotation exhibits two phases of opposite sign and relative phase $tu$. A common material evolution can shift both arm durations to nonnegative times. For the disturbance calculation any common evolution must be the same across clock labels or be compensated. Different uncontrolled mean durations can dephase the wave.

This is a use of [single-probe interferometry](https://arxiv.org/abs/1301.7021) and [randomized phase sampling](https://arxiv.org/abs/2110.12071). The question here is which positive delay mixtures implement a prescribed bounded response with unit gain, including their effect on the unmeasured system. We make no claim of priority for the component techniques.

## 3. Exact calibration fixes the cost

Demand $F(1-j/N)=1-j/N$ for integers $0\le j\le 2N$, $N\ge1$. For the allowed frequencies, fold each odd integer modulo $4N$ and reflect it into $1,\ldots,2N-1$. All members of a folded class give the same contrast at every grid point.

**Theorem.** The total probability in each folded class must be

$$
w_n=\frac{1}{2N^2\sin^2(n\pi/(4N))},\qquad n=1,3,\ldots,2N-1.
$$

Conversely these probabilities work. All $N$ classes are required. The least possible mean delay and least possible longest delay are attained together by taking the shortest representative $t_n=n\pi/2$ in each class. The latter cost is $(2N-1)\pi/2$ and the former is

$$
\sum_n w_n t_n=\frac{2}{\pi}\log N+O(1).
$$

**Proof.** Continue $y_j=1-j/N$ from $0\le j\le 2N$ to an even periodic sequence of period $4N$ by reflection. Its cyclic second difference $2y_j-y_{j+1}-y_{j-1}$ is $2/N$ at zero, $-2/N$ at $2N$, zero elsewhere. The normalized discrete Fourier coefficient of this difference is $(1-(-1)^n)/(2N^2)$. The difference multiplies a Fourier mode by $4\sin^2(n\pi/(4N))$. The constant coefficient of $y$ is zero by opposite signs half a period apart. Pairing the positive and negative frequencies now gives the displayed cosine coefficients. Uniqueness follows from orthogonality of the finite Fourier basis, by summing a geometric series. At zero their sum is one.

Folding loses no calibration data, so the positive coefficients give the per-class lower bounds and the shortest choices attain them. For the mean cost, $\csc^2 z-1/z^2$ extends continuously at zero and is bounded on $[0,\pi/2]$. Thus $w_n=8/(\pi^2 n^2)+O(N^{-2})$ uniformly. Sum the costs over odd $n<2N$. The bounded remainder contributes $O(1)$ in total and the odd harmonic sum gives the asserted coefficient. This is an expected **relative duration** under a randomized choice. A clock operating all branches in parallel may have to wait for the longest branch.

| $N$ | Required classes | Least mean delay | Least maximum delay |
|---:|---:|---:|---:|
| 1 | 1 | 1.571 | 1.571 |
| 4 | 4 | 2.479 | 10.996 |
| 16 | 16 | 3.364 | 48.695 |
| 64 | 64 | 4.246 | 199.491 |
| 256 | 256 | 5.129 | 802.677 |

## 4. What if the true energy falls between calibration points?

Let $F_N$ use the shortest delays. For any $x\in[-1,1]$,

$$
|F_N(x)-x|\le 1/N.
$$

Here is a finite-to-infinite argument. For odd $n$, $w_n\le2/n^2$ by the chord bound on sine. For fixed $n$ the weights converge to $a_n=8/(\pi^2 n^2)$. The summable bound gives uniform convergence to the corresponding infinite cosine series. Since every fixed rational grid repeats on its multiples, continuity implies the series equals $x$ throughout the interval. Folding this series onto the $N$ grid gives $w_n$ by uniqueness. Thus the only possible difference off grid comes from moving the tail. The absolute error is at most twice its mass. For $n>2N$ odd, $1/n^2\le\frac12(1/(n-1)-1/(n+1))$. The resulting bound is $4/(\pi^2 N)<1/N$.

No finite mixture of these clocks can be exactly linear on a continuous band. Each saturated branch has derivative zero at the top end. Even an infinite such mixture with finite mean delay has that derivative, by dominated convergence. With the whole interval required, the infinite weights above are forced by Fourier orthogonality. Their mean delay diverges.

**A cost even with imperfect endpoints.** Suppose an arbitrary mixture in Section 2 is uniformly accurate within $0<\epsilon<1$. For each branch,
$1-f(1-u)\le 2(1-f(1))+2(1-\cos(tu))$. To see it, write $1-f=1-c-a+a|1-e^{i(tx+\phi)}|^2/2$ and use the triangle inequality through the endpoint. Average, divide by $u^2$ and integrate from $\epsilon$ to 1. Since $`\int_0^\infty (1-\cos v)v^{-2}\,dv\le 2`$ by splitting at two and using $\min(v^2/2,2)$, this gives

```math
4\,\mathbb E\,t\ \ge\ \log(1/\epsilon)-3(1-\epsilon).
```

The logarithmic order cannot be avoided in this model even when calibration is approximate. This does not charge the creation of a clock or the time to move through the surface.

## 5. The whole detector equals a random threshold

Suppose the material has energies $x_i=1-2i/N$ for some or all $i=0,\ldots,N$. This is the **alternating subgrid** of the calibration grid. The in-between calibration points matter for coherences. If the material occupies the finer grid, double the calibration density. Use the centered, real pointer of Section 2. The delay label is traced out. A common material evolution is removed from the comparison.

Two laboratories make the following measurements.

* The first uses the calibrated delay mixture. For branch $a$, amplitudes for short and long on level $i$ are $\cos(t_a i/N)$ and $\sin(t_a i/N)$.
* The second chooses an independent threshold $r$ uniformly in $`\{0,\ldots,N-1\}`$. It asks only whether $i\le r$ by ideal projection, preserving coherence within each answer. Yes means short. It forgets $r$.

**Theorem.** The two procedures give the same pair of unnormalized conditional output matrices. Equality holds for every input, including any entanglement with a reference. It concerns the bit and material. A reader with the discarded label can distinguish the procedures.

**Proof.** In energy coordinates each procedure multiplies the $ij$ entry of the input, including every spectator index, by a real factor for the chosen outcome. For the clock this is the weighted inner product of the corresponding two amplitude lists. The difference of the two factors, by the cosine addition formula, equals $1-(i+j)/N$. Their sum, by the subtraction formula, equals $1-|i-j|/N$. Calibration is used at both arguments. Hence

$$
K_+(i,j)=1-\max(i,j)/N,\qquad K_-(i,j)=\min(i,j)/N .
$$

These are exactly the fractions of thresholds for which both indices are respectively accepted or rejected. That proves the claim. [Threshold355.identical](Threshold.lean) checks this entire calculation from the stated scalar calibration identity, including threshold counts and arbitrary indexed input entries. The Fourier construction in Section 3 is a written proof.

**A measurable distinction.** With the outcome ignored, the remaining coherence multiplier is $1-|x_i-x_j|/2$. A different detector with one diagonal positive square-root operator per outcome has the same probabilities. At $x=\pm1/2$ its multiplier is $\sqrt3/2$ instead of $1/2$. Prepare an equal coherent sum of these two levels. After an unread measurement and common phase correction, test the same sum again. The two predictions are $3/4$ and $(2+\sqrt3)/4$, respectively. Both mechanisms can give exactly the same distance statistics. Changing the reference phases or reading the hidden label changes the comparison.

**A minimum memory.** With all $N+1$ levels present the matrix $K_-$ has rank $N$. On indices $1,\ldots,N$ it is $1/N$ times a lower triangular matrix of ones times its transpose. On an equal pure superposition the conditional output therefore has rank $N$. Any implementation from a pure auxiliary state with a two-valued pointer and otherwise unobserved auxiliary degrees of freedom needs at least $N$ hidden dimensions within that outcome. The clock achieves this with $N$ labels. Mixed inputs to the auxiliary device can hide the resource in their preparation.

**Stability without a dimension factor.** Compare with a continuous uniform threshold on $[-1,1]$, answering short when the energy is at least the threshold. Round every material level to the nearest alternating grid point, breaking ties consistently. This changes each scaled energy by at most $1/N$. For the threshold apparatus the squared distance of the two normalized pointer-and-label states is at most $1/N$ because the changed threshold interval has probability at most $1/(2N)$. For the clock it is

$$
2(1-F_N(1-|\Delta x|/2))\le 3/N.
$$

Keep the original material basis labels, changing only the controlled tests. Orthogonality of those labels gives the same squared-distance bounds on arbitrary pure inputs with references. Trace distance between two pure states is at most vector distance. Discarding labels and reading the pointer cannot increase that distance. Purify a mixed input if needed. The rounded instruments agree exactly, so the two actual instruments differ in trace distance by at most $(1+\sqrt3)/\sqrt N$, capped at one. The bound concerns the joint classical bit and remaining material before conditioning on a rare result.

## 6. Can the clock run inside the experiment?

Here is an implementation for the shortest calibration. Use a prepared label with amplitudes $\sqrt{w_n}$ and a blank bit. Introduce $2N-1$ clock steps. At step $j$ perform a rotation by the operator angle $\pi(I-A)/4$ if $j\le n$ and do nothing otherwise. In each energy component the full sequence therefore realizes the centered amplitudes in Section 5. It uses repeated copies of one elementary relative delay. No knowledge of the individual energies is needed for this control. Relative timing and an energy reference must be supplied.

Append the controlled permutations from [the two surface histories](Traces.md), with the same bit kept throughout. At the halfway stop the $m/2$ cells traversed have all been exchanged or all kept. A distance measurement now reads that bit. Coherences between macroscopically different triangulations are allowed before the measurement. Measuring the branch of the surface and discarding it, the delay label and the bit gives exactly the instrument of Section 5 on the material when the outcome is retained classically.

For a single time-independent realization concatenate the delay steps and $2m$ surface steps. Call the $J=2N-1+2m$ step unitaries $G_j$ and their prefix products $W_j$, starting with identity. On a clock of $J$ two-state tags conjugate $g\sum_b X_b\otimes I$ by the unitary with block $W_{|S|}$ at occupied set $S$, as in [the R354 reader](../Inside-R354/Reader.md). Adding a tag executes the next step. At $\pi/(2g)$ every tag is occupied and the full product has acted. The generator has norm $Jg$. Initialization and reading time are resources. There is no measurement, reset or external consultation between launch and arrival.

All these gates commute with internal $H$. A common free $H$ can be added to the autonomous generator, producing only a common evolution in the comparison. The phases respond to the specified **internal energy of a carried system**. The construction assumes controlled access to its time evolution. A single clock edge containing the exponential of a large distributed Hamiltonian can be nonlocal and expensive. The clock norm bound alone gives no cost model for synthesizing that interaction. Coupling to a transported system's internal generator does not prove coupling to the full energy of the apparatus and its motion.

## 7. A separation one can try to disprove

Take a previously prepared 64-step pulse as the internal system. On its uniform shells the eigenvalues of the normalized hopping Hamiltonian are $1-2i/64$. Choose $N=64$. Section 5 then applies to every shell input. The [two packets](Local.md) with scaled energy means $\pm31/32$ give identical passive angular histories under the original motion. Use the new coupling to probe those same preparations on separate repetitions. For the surface with $m=32$ cells the predictions are

| Input mean | Chance of short | Mean graph distance | Mean limiting area fraction on growing chains |
|---:|---:|---:|---:|
| $+31/32$ | $63/64$ | 137 | $85/128$ |
| $-31/32$ | $1/64$ | 199 | $193/384$ |

In a single run the graph distances are **136 or 200**. At 32 cells even the certified area intervals are disjoint. In the unmodified family a short branch at halfway has more than 60 percent of the surface inside the measurement radius, while every long branch has less than 52 percent. This supplies a unit-free way to classify the outcome. The limiting expectations use the two limits of Section 1.

The source follows the same prescribed sequence in both branches. Occupation and angular histories do not reveal which distance was written. With an additional internal energy coupling, distance and a later test of coherence can both provide evidence. Swapping the bit convention reverses the sign. A surface, an offset energy and an extra controller are all assumptions. The mechanism demonstrates possibility and a time cost, with a falsifiable conditional comparison. It gives no law selecting this recorder as the geometry of the physical world.

[The replay](delays.txt) compares 25,056 entries with exact rational threshold counts for 32 grid sizes, checks the calibrated response and folded frequencies, and compares the coherent outputs. Off-grid maxima in the table are sampled lower bounds on the true maximum error. They do not establish the uniform analytical bound.

## 8. What was checked

[Clock.lean](Clock.lean) proves endpoint rigidity, lower bounds with imperfect calibration, the finite class weights, a simultaneous optimum and its explicit construction. [Bridge.lean](Bridge.lean) joins that construction and the threshold calculation in one theorem. It covers the centered real implementations and arbitrary indexed input matrices on the alternating subgrid. The infinite-series analysis, physical implementation and memory arguments remain on paper.

[The second calculation](ride.py) evolves a fixed generator in the equal-tag subspace, with a different matrix block for each delay and explicit surface histories generated by the [triangle code](traces.py). For 4, 8 and 16 steps of internal motion it checks both output matrices against an independent threshold computation. It also tests the coherent return of 0.75. The largest of these has 52,224 degrees of freedom counted over the blocks. The 64-step case uses sequential circuit multiplication and a direct survey of the terminal surfaces. [Results](ride.txt).
