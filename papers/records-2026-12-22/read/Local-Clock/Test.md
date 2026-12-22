[All studies](../../ORDER.md) · [Original source](../../collection/Local-Clock/Test.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# From a gravitational pulse to one local record

[Guide](README.md) · [Area clock and field equations](Geometry.md) · [Arithmetic](../../collection/Local-Clock/bounds.txt) · [Independent matrix calculation and improvement](Audit.md) · [Interactive comparison](../../collection/Local-Clock/index.html)

We use a symmetry reduction with one spatial propagation direction. Every readout uses a local field or a local internal matrix. The sender and receiver start with independent internal states. A second wave carries the classical outcome after the test. The protocol assumes working clocks and initialized instruments. It does not explain their formation.

## 1. Fields and two records

Measure time by $\tau=R-1000$ on $0\le\tau\le12$. The two independent fields $Z=X,Y$ of [Geometry](Geometry.md) obey $Z_{tt}-Z_{xx}+\mu^2Z=0$ between interactions, with $\mu^2=1/(4t^2)$, $t=1000+\tau$. $X$ is the rescaled polarization and $Y$ the rescaled matter scalar. Expand with $e^{inx}/\sqrt{2\pi}$ for every signed integer $n$. Each annihilator has mode $u_n$ solving the time equation with initial value and derivative taken from
$$
 u_0^0=(1-i\tau)/\sqrt2,\qquad u_n^0=e^{-i|n|\tau}/\sqrt{2|n|}\quad(n\ne0).
$$
Use the corresponding Gaussian vacuum of both fields. The superscript 0 denotes a massless comparison, including a normalizable zero-mode packet. This choice is physical input.

Write $`Z(h;T,d)=\int_0^{\pi/2}h(s)Z(1000+T+s,d)\,ds`$. For a linear observable $A$ with annihilation coefficients $a_n$ write $`\|A\|=(\sum|a_n|^2)^{1/2}`$, its vacuum standard deviation. Define

```math
 W(A)=e^{iA},\quad \omega(A,B)=-i[A,B]=2\mathrm{Im}\,\sum a_n\bar b_n,\quad
 \chi(A)=\langle W(A)\rangle=e^{-\|A\|^2/2}.
```

Thus $W(A)W(B)=e^{-i\omega(A,B)/2}W(A+B)$. The letter $\chi$ in this formula denotes a characteristic function.

On the pulse interval put $b_0(s)=\sin^{10}(2s)$, $f=c b_0''$, $g=f'/10$; extend them by zero. Take $c>0$ such that $\int f^2=10$. Both pulses have vanishing zeroth and first moments. Expanding the five harmonics gives $`\|f'\|_2^2/\|f\|_2^2=6416/65<100`$. Both $L^1$ norms are below four by Cauchy–Schwarz.

Take positions with $d_B-d_A=\pi+\delta$ modulo $2\pi$. For receiver timing offset $\beta$ use
$$
 A=X(f;0,d_A),\quad A'=X(f;\pi+\beta,d_B),\quad B=X(g;\pi+\beta,d_B),\quad C=2A'.
$$
Prepare the sender uniformly in its two signs, the receiver uniformly in levels $0,1,2$, both coherently with zero relative phase. Apply $W(sA)$ conditional on sign $s$, then $W(D_i)$ conditional on level $i$, $`D_i=(0,B,C)_i`$. These are the area-dependent local couplings and self-phase corrections in Geometry §4. No term joins the two internal registers.

## 2. What the registers certify

The six amplitudes before tracing out the field are $W(D_i)W(sA)|0\rangle/\sqrt6$. Let $\rho$ be their reduced register state and $\Gamma$ partial transpose on the sender. In order $(+,2),(-,0),(-,1)$ the principal block of $6\rho^\Gamma$ has unit diagonal and upper entries
$$
 h=\chi(C-2A),\qquad r_1 e^{i\theta}=\chi(C-2A-B)e^{i\omega(B,C)/2},
 \qquad r_2 e^{i\zeta}=\chi(B)e^{i\omega(A,B)} .
$$
For instance the middle entry uses the ordered word $W(-A)W(-B)W(C)W(-A)$. Put $v=(1,-1,i)/\sqrt3$ on this block and zero elsewhere. Then
$$
 O=(vv^\dagger)^\Gamma,\qquad
 q=\mathrm{tr}(\rho O)=(3-2h-2r_1\sin\theta+2r_2\sin\zeta)/18.
$$
Each product state remains positive after transposing its sender matrix. Convexity therefore gives $q\ge0$ for every separable state, the [Peres condition](https://arxiv.org/abs/quant-ph/9604005). Negative $q$ certifies entanglement under trusted measurements. This is stronger than detecting an ordinary correlation. It is not a Bell test.

**Listening too early.** If $|\pi+\beta|+\pi/2<\pi-|\delta|$, the two complete windows are spacelike separated. The field commutator solves the hyperbolic equation with point-supported equal-time data. Its support cannot escape the unit cone. For smooth data integrate $e=(Z_t^2+Z_x^2+\mu^2 Z^2)/2$ on a shrinking interval. Endpoint terms are nonpositive by $|Z_t Z_x|\le e$ and $(\mu^2)'\le0$. Vanishing initial energy implies zero in the cone. The backward version follows by a bounded exponential factor on this compact time interval. Approximation gives the commutator statement, including periodic images. Therefore $A$ commutes spectrally with both receiver Weyl operations. Resolve $A$ into its spectral measure. The two sender amplitudes are the numbers $e^{\pm ia}$ in each fiber, while the receiver acts within that fiber. Tracing the field gives a mixture of product states over $a$. Thus $q\ge0$ even if the field initially has spatial correlations. This proof uses a single sender observable. It does not exclude more general vacuum entanglement harvesting protocols.

## 3. A lower limit with imperfect timing

In the massless comparison both zero modes drop out. At $\beta=\delta=0$ the two factors $e^{-i|n|\pi}$ and $e^{in\pi}$ cancel for every signed mode. Consequently $A'^0=A^0$. The cancellation uses propagation along **both** directions of the compact circle. A generic laboratory without that refocusing need not reproduce the result.

Let $F_n=\int f(s)e^{-ins}ds$. At positive frequency $n$, $G_n=inF_n/10$. Parseval on the circle and Cauchy–Schwarz give

```math
 \|A^0\|^2=\sum_{n>0}\frac{|F_n|^2}{2\pi n}\le5,\qquad
 \|B^0\|^2=\sum_{n>0}\frac{n|F_n|^2}{200\pi}
 \le\frac{\|f\|_2\|f'\|_2}{200}<1/2,\qquad
 \omega(A'^0,B^0)=-1.
```

The last equality uses $\int f^2=10$ at a common receiver event. With $w=|\beta|+|\delta|$, the phase error at each frequency is at most $nw$. Hence $`\|A'^0-A^0\|\le\sqrt{50}\,w`$ from the same derivative estimate.

For $n>0$ the exact mode differs from the comparison by

```math
 -\int_0^\tau\frac{\sin(n(\tau-u))}{n}\mu^2(1000+u)u_n(u)\,du .
```

Use $\tau-u$ instead of the sine kernel at zero and absolute frequency for negative labels. With $T=12$, $M=1/4000000$, $k=MT^2/2$, the sup errors are bounded by $MT/[(1-MT)n\sqrt{2n}]$ and $9k/(1-k)$ respectively, by bounding the unknown sup on both sides. Since $\sum n^{-3}<2$ and the smearing costs at most four, the vacuum norm error per pulse $A,A',B$ is less than $e=1/1000$. This estimate holds equally for the later relay pulses.

Set
$$
 a=9/4,\quad b=0.71,\quad x=7.1w,\quad m=2(x+2e),\quad
 l=2e(a+b+e),\quad d=l+2xb .
$$
Then $`\|C-2A\|\le m`$, $|\theta-1|\le l$, $|\zeta+1|\le d$ by $`|\omega(U,V)|\le2\|U\|\|V\|`$. Use
$$
 h\ge1-m^2/2,\qquad r_1\ge1-(m+b+e)^2/2,\qquad r_2\ge1-(b+e)^2/2.
$$
For $w\le0.02$, the two positive sines of $\theta,-\zeta$ are bounded below by $z-z^3/6$ at $z=1-l,1-d$ respectively, using monotonicity up to 1.5. [Rational arithmetic](../../collection/Local-Clock/bounds.py) gives **$q\le-0.044967$**. The estimate includes the time-dependent potential and all frequencies. It is uniform on the stated support, provided each schedule uses its own prescribed phase correction. Unknown switching distortions and uncalibrated rotations are additional errors.

## 4. Putting the decision into one memory

First use a transparent eight-setting implementation. Expand $O$ into Hermitian product contractions. Each diagonal term has weight $1/3$. The pair sharing a sender label gives one sender projector times an off-diagonal clock quadrature with weight $1/3$. For each of the two other pairs use rank-one off-diagonal matrices $M,N$ after the transpose, with the unit phase absorbed into one of them. Write $X_M=M+M^\dagger,\ Y_M=-i(M-M^\dagger)$. Then
$$
 M\otimes N+M^\dagger\otimes N^\dagger
 =(X_M\otimes X_N-Y_M\otimes Y_N)/2 .
$$
This gives four terms of absolute weight $1/6$. The total absolute weight is 2. Preload the same random setting on both sides with probabilities equal to absolute weight divided by 2, independently of the tested state, positions and relay. Keep the setting inert until the local measurement and absorb any minus into one observable. Each local contraction $M$ has binary effects $(I\pm M)/2$. The mean product of the two signs is $q/2$.

For an effect $F$ the block matrix with rows $(\sqrt{I-F},\sqrt F)$ and $(\sqrt F,-\sqrt{I-F})$ is a Hermitian involution $U$. On a ready bit it writes one with effect $F$. A Hamiltonian $\pi(I-U)/2$ times the unit-integral envelope $1-\cos(2\pi s)$ for $0\le s\le1$ implements it exactly. Choose labels so each bit carries the required sign. Use the sender window $[5,6]$ and receiver window $[6.5,7.5]$ in $\tau$. The delayed receiver window even permits the scan up to $\beta=1.5$. The sign records are retained, so later operations diagonal in these signs cannot use interference between their labels.

To relay the sender sign $s$ use a fresh field $Y$ with $A_Y=Y(f;6,d_A)$, $B_Y=Y(g;6+\pi+\beta_Y,d_B)$. The sender applies $W(s\pi A_Y)$. A ready equatorial receiver qubit with equal positive amplitudes controls $I,W(B_Y/2)$. Its upper right entry is

```math
 \tfrac12\exp(-\|B_Y\|^2/8)\exp(-is\pi\omega(A_Y,B_Y)/2).
```

The readout of **minus Pauli Y** has mean $s\eta$, where

```math
 \eta=\exp(-\|B_Y\|^2/8)\sin(-\pi\omega(A_Y,B_Y)/2)
 \ \ge\ [1-(b+e)^2/8][1-(11d/7)^2]\ \ge\ 0.886978
```

when $|\beta_Y|+|\delta|\le0.02$. The same bound on $d$ was used, with $\pi<22/7$. At $[11,12]$ a final receiver pulse writes one if the relayed and stored signs differ. This uses the two-valued spectral projection of the product of the local sign and minus Pauli Y. Afterward the memory is uncoupled.

Conditional on positions and schedules, the probability of one is
$$
 p_8=\tfrac12-\eta q/4 .
$$
The relay field starts independently and does not interact until after both wave controls. Only the sender's stored sign affects it. The receiver measures the relay qubit against its recorded sign with no direct access to the sender register. Separability **at every supported position and schedule**, positive setting-independent relay contrast, unbiased decoding and trusted local settings imply $p_8\le1/2$. The signal gives $p_8\ge0.509971$ by [the joint rational bounds](../../collection/Local-Clock/bounds.txt). Both statements survive averaging. Averaged separability by itself need not suffice if contrast is correlated with hidden positions. Position averaging here describes expectations on the diagonal algebra. It need not give a separately admissible dephased physical state.

For independent repetitions a frequency cutoff of 0.5045 and 135,000 preparations give one-sided error below $1/200$ in either case by $\exp(-2N\cdot0.0045^2)$. [Audit](Audit.md) improves this to 48,000 with four settings and explains the need to check asymmetry. These are sufficient counts for the specified tests. No hardware performance is assumed to have been demonstrated.

## 5. Reading the graph

[The timing scan](../../collection/Local-Clock/index.html) uses only the **massless comparison**, aligned positions and fixed relay delay $\beta_Y=0$. The signed timing offset of the first receiver is varied independently. The aligned eight-setting value 0.521659885 and four-setting value 0.538064200 are numerical reference predictions. The analytic guarantee in §3 and §4 is deliberately weaker and covers the expanding case. The sampled maximum near a small negative offset is a feature of this witness and pulse shape. It respects the early-window exclusion in §2. The graph includes the finite Fourier comparison of [arrival.py](../../collection/Local-Clock/arrival.py) and [the four-setting measurement](Audit.md). No gravitational measurements were used.
