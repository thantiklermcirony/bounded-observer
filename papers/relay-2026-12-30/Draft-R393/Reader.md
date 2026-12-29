# What does it cost to read many clocks from inside the experiment?

**Daniel John Murray · R393 · Written theorem and synthetic checks**

[Earlier autonomous mechanism](../Draft-R390/Inside.md) · [Earlier bandwidth bound](../Draft-R390/Price.md) · [Cost of the source alone](../Draft-R392/Network.md) · [Calculation](reader.py) · [Results](reader.txt)

A clock may look cheap if somebody else supplies the timing, the questions and the blank tape. Price the source and the reader together. How expensive is it to measure a specified motion while the source keeps moving?

For one family there is a sharp distinction between **reading ordinary inputs** and **being reliable on every quantum input**. The leading high-precision cost scales with the square root of the number of clocks in the first task and with the number itself in the second. The lower bound survives arbitrary couplings, energy ranges, degeneracies and initial mixtures in the reader.

This is a conditional measurement theorem. It assumes a class of replaceable sources, an input interface and a common time unit. It supplies a benchmark for a proposed law of motion. It does not select that law.

## 1. A finite task and its price

Use $\hbar=1$. The source consists of $n\ge1$ qubits with possible bare drifts
$$
H_\sigma=\frac B2\sum_{i=1}^n \sigma_i Z_i,\qquad \sigma_i=\pm1,\qquad B>0 .
$$
All $2^n$ choices are allowed. The joint Hamiltonian per installation is
$$
G_\sigma=K+H_\sigma\otimes I .
$$
The fixed Hermitian $K$ may act on the full finite system, including the reader, clock, controls, records and source. The only change between installations is the specified bare term. In particular the reader state $\eta_p$ for program $p$ is independent of the source input and $\sigma$. No outside switching is allowed after launch. A final observer can inspect the records. No charge is assigned to that observer.

The benchmark is two instantaneous, sharp simultaneous readings of all sites.

1. Read $X$ at $s=\pi/B$. Every orientation flips $X$ then, so the first string with all signs reversed reports the launch $X$ string.
2. At $s+t$ read all $X$ or all $Y$, with any requested $0\le t\le T$. A finite menu of programs may approximate the whole interval.
3. The $2n$ signs should remain readable through $[F,L]$ where $F=2s+T$ and $L=F+W$, $W>0$. For any nonempty finite list of inspection times in that window, the joint record law must be within total variation $\epsilon$ of displaying the same ideal strings each time. Each inspection is a fixed projective read of the records. The lower bound uses only one inspection at a time.

The **product task** requires this on every product of $X$ eigenstates at launch. The **universal task** requires it on every source state. Both quantify over all installations and requested times. There is no demand to return the source to its input. A second experiment would require fresh preparation.

Fix $\beta>0$. For each program price the input ensemble with uniform source, including the initialized reader,

```math
\rho=2^{-n} I\otimes\eta_p,\qquad
C_\sigma=D(\rho\Vert\tau_{G_\sigma}),\qquad
\tau_A=e^{-\beta A}/\mathrm{Tr}\,e^{-\beta A}.
```

Use natural logarithms. This is dimensionless initial excess free energy under the **joint** generator, including its coupling. The maximization is over installations and programs. The same ensemble prices both tasks. No maximization of price over pure test vectors is intended. The fully mixed source is a mixture of the ordinary inputs and also of the coherent basis used below. The preparation and external retention of a particular input identity are additional resources. For a chosen pure source the explicit upper bound below increases by at most $n\log 2+n\beta B/2$.

Let $`C_*`$ be the infimum of this worst price over readers meeting the task. For fixed positive $\beta B, BT, BW$, uniformly in $n$ and sufficiently small $\epsilon>0$,

```math
\boxed{
 C_*^{\rm product}=\Theta\!\left(n+\sqrt{n/\epsilon}\right),\qquad
 C_*^{\rm universal}=\Theta\!\left(n/\sqrt{\epsilon}\right).}
\tag{1}
```

The constants need not be small. These are orders of stored free energy. Nothing here identifies heat per observation or a reset cost. If the interaction can depend on the installed signs, if the apparatus knows the initial input, or if only fixed tracial two-time averages must be imitated, the argument does not apply.

## 2. A quantitative lower bound

Suppress the program. Define $C_K=D(\rho\Vert\tau_K)$ and use the following parameters with uniform mathematical signs $\sigma_i$.

| Task | $\lambda$ | $\mu^2$ |
|---|---:|---:|
| Product | $`B\,\mathbb E_\sigma\left\lvert\sum_i\sigma_i\right\rvert`$ | $nB^2$ |
| Universal | $nB$ | $n^2B^2$ |

For the product case $\sqrt{n/3}\le \lambda/B\le\sqrt n$. The sum has second and fourth moments $n,3n^2-2n$. Apply Hölder in the form $\mathbb E S^2\le(\mathbb E |S|)^{2/3}(\mathbb E S^4)^{1/3}$.

For $8\sqrt\epsilon/\lambda\le W$ we claim

```math
\boxed{
\max_\sigma C_\sigma\ \ge
\max\left\{n\log\cosh(\beta B/2),\,
\frac{\beta\lambda}{32\sqrt\epsilon}
-\frac{\beta\mu^2}{8\lambda}-\frac{2}{e}\right\}.}
\tag{2}
```

The first term concerns the family being priced. The second follows from storing a genuine record for a window. A vanishingly rare high-energy population cannot supply that record at bounded cost as $\epsilon\to0$.

**Two convexity bounds.** The average of $C_\sigma$ is at least $C_K$ by convexity of $`\log\mathrm{Tr}\,\exp`$ and $\mathbb E H_\sigma=0$. Convexity follows from the Gibbs variational formula, obtained by nonnegativity of relative entropy. This average is also convex in $K$ and invariant under conjugation of $K$ by every source Pauli string, since these conjugations permute the drifts and leave $\rho$ fixed. Averaging the conjugates replaces $K$ by $I\otimes K_R$, with $`K_R=2^{-n}\mathrm{Tr}_{\rm source} K`$. The value there is $n\log\cosh(\beta B/2)+D(\eta_p\Vert\tau_{K_R})$. This proves the first term.

**A record forces small time-shifted overlaps.** Let $z$ run uniformly through the $Z$ strings with first sign positive. Pair each with $-z$. Let $\eta_p$ have positive eigenvalues $w_j$ and orthonormal eigenvectors $|j\rangle$ on its support. Independently choose $j$ with probabilities $w_j$. Put
$$
 u=\frac{|z\rangle+|-z\rangle}{\sqrt2}\otimes|j\rangle,\qquad
 v=\frac{|z\rangle-|-z\rangle}{\sqrt2}\otimes|j\rangle .
$$
These have opposite parities under $\prod_i X_i$. Write $U_\sigma(t)=e^{-itG_\sigma}$ and $U_0(t)=e^{-itK}$, where subscript $0$ denotes the reference without bare drift. For $0<\delta\le W$,
$$
\langle u,U_\sigma(\delta)v\rangle
=\langle U_\sigma(F)u,U_\sigma(F+\delta)v\rangle .
$$
Project onto the two parity outcomes of the relabelled first record. The absolute overlap is bounded by the sum of square roots of the two parity error probabilities, one at each inspection time.

For the product task average over independent uniform $\sigma$. For each fixed $\sigma$, averaging $u$ over $z$ gives exactly the source mixture of all positive-parity product $X$ inputs, and likewise $v$ gives the negative-parity mixture. This is equality of normalized projections onto the two parity spaces. Thus in either case the mean error including $j$ is at most $\epsilon$. For the universal task choose $\sigma=z$ for each pair. The same error bound holds by the arbitrary-input guarantee. Replacing $\sigma$ by $-\sigma$ is valid for both tasks. Set $a_{z\sigma}=\mathrm{sign}(\sigma\cdot z)$ with $\mathrm{sign}(0)=0$ in the product case and $a_{z\sigma}=1$ in the universal case. By concavity for any real numbers $c_j$,
$$
\left|\mathbb E_{z,j,\sigma}
  i a_{z\sigma} e^{ic_j\delta}
  \langle u,(U_\sigma(\delta)-U_{-\sigma}(\delta))v\rangle
\right|\le4\sqrt\epsilon .
\tag{3}
$$
The coherent vectors are a basis change in the ordinary test. The stronger test uses the ability to choose the installation in relation to that basis. No reader is told either choice.

**Limited thermal cost constrains motion of the occupied directions.** Put $p_j=2^{-n}w_j$, $`Z_K=\mathrm{Tr}\,e^{-\beta K}`$ and $c_j=-(\log p_j+\log Z_K)/\beta$. Draw $u$ or $v$ fairly after $z,j$ and sample an energy $E$ of $K$ in that vector. The resulting variable $x=\beta(E-c_j)$ satisfies
$$
\mathbb E x=C_K,\quad \mathbb E e^{-x}\le 1,\quad
\mathbb E |x|\le C_K+2/e .
$$
Indeed the vectors diagonalize $\rho$ with probabilities $p_j$, including multiplicities. In the exponential average these probabilities cancel and the sum is the thermal mass on the support of $\rho$. Use $`(-x)_+\le e^{-x}/e`$. Define $m_u=\langle u,|K-c_j|u\rangle$ and $m_v$ likewise. Then

```math
\mathbb E_{z,j}(m_u+m_v)\le 2(C_K+2/e)/\beta,\qquad
\|(U_0(t)-e^{-ic_j t})u\|^2\le 2|t|m_u.
\tag{4}
```

The latter follows from $1-\cos y\le |y|$. This controls a weighted change of direction even if the reader is mixed, the equilibrium and launch bases differ, or the range of $K$ is unbounded across proposed readers.

**The drift creates an opposite requirement.** For fixed $z$, average over $\sigma$ with the rule above. Define

```math
 J_z=\frac{2}{\lambda}\mathbb E_{\sigma|z}\, a_{z\sigma} H_\sigma .
```

In either task $J_z=\sum_i z_i Z_i/n$. For the ordinary average this follows by symmetry of $\sigma_i z_i$ and summation over $i$. Thus $`\|J_z\|=1`$, $J_z v=u$, and $J_z u=v$. Also $\mathbb E_{\sigma|z}H_\sigma^2\le \mu^2 I/4$ by independence in the product task and the norm bound in the other.

Expand each propagator about $U_0$ to first order. Its exact remainder has two outer $U_0$ legs and a true middle propagator,

```math
-\int_{0<r<t<\delta}
 U_0(\delta-t)H_\sigma U_\sigma(t-r)H_\sigma U_0(r)\,dr\,dt .
```

This follows by applying Duhamel's identity from opposite ends. In its $u,v$ matrix element use unitarity in the middle and Cauchy–Schwarz on the two outside legs averaged over $\sigma$. The expected absolute value is at most $\mu^2\delta^2/8$ for either orientation. This averaging step is essential for the square-root scale.

After the signed drift difference and conditional averaging, the first-order integrand in (3) is $\lambda$ times
$$
e^{ic_j\delta}\langle u,U_0(\delta-t)J_z U_0(t)v\rangle .
$$
This displayed quantity has real part at least $1-\delta(m_u+m_v)$. To see this, let $b=e^{ic_j t}U_0(t)v$ and $d=e^{-ic_j(\delta-t)}U_0(\delta-t)^\dagger u$. Then

```math
1-\mathrm{Re}\,\langle d,J_z b\rangle
\le \tfrac12(\|d-u\|+\|b-v\|)^2
\le\delta(m_u+m_v).
```

The first step expands about $u,v$ using the two exact interchanges and contraction. The second uses (4) and Cauchy–Schwarz. Integrating and accounting for both remainders gives
$$
4\sqrt\epsilon\ge
\lambda\delta\left(1-\frac{2\delta(C_K+2/e)}{\beta}\right)
-\frac{\mu^2\delta^2}4 .
\tag{5}
$$
Choose $\delta=8\sqrt\epsilon/\lambda$ to get the second term in (2). At zero error (5) fails for all sufficiently small positive $\delta$ for any finite reader. The argument never assigned a finite width to $K$.

## 3. A single programmed reader attaining the orders

**Finite choice of delay.** Divide $[0,T]$ into $N=\lceil B\sqrt n T/(2\epsilon)\rceil$ equal subintervals and use the nearest endpoint. This suffices even for universal inputs. After the ideal first measurement and conditional on its full string, the state is a product of $X$ eigenstates. The drift standard deviation there is $B\sqrt n/2$. A displacement $\Delta t$ changes that pure state by trace distance at most $|\Delta t|B\sqrt n/2$, by integrating its vector velocity after subtracting the mean energy. Consequently the joint law changes by at most $\epsilon/2$ after rounding. There are $P=2(N+1)$ programs including the second axis. This prices a prepared finite setting. Deriving a time request from nature or generating an independent random setting is a separate problem.

**Finite mechanism.** Use the [R390 clock, equations (1)–(5)](../Draft-R390/Inside.md). Its period is $4L$, dimension $d$ a multiple of four and packet scale $h=16L/d$. Require $h\le s/2$. In each program, round the two gate times to nearby clock grid boundaries with common monotone rounding of the correct means. At most three extra orthogonal labels implement the rounding probabilities by a prepared superposition. The two actions are parallel sign-copy gates, one for each string, requiring $2n$ blank bits. There is no separate gate for each site in the clock schedule. This permits simultaneous operations and long-range matrix elements. With $C$ the clock's Fourier generator and $D$ the unitary applying the product of the gates already passed at each program and clock position, use
$$
 K=D(C\otimes I)D^\dagger .
$$
This generator is fixed over the full program space, with $0\le K<8\pi I/h$. The complete reader including choices and clock fits in dimension $`3P d\,2^{2n}`$. The unknown bare drift runs throughout.

**Why ordinary inputs need less timing precision.** In the $X$ basis of all memory bits, a sign-copy gate applies either the identity or the sign to its source qubit. A product of gates therefore only permutes computational source strings up to phases in each memory sector. In the frame conjugated by $D^\dagger$ the three successive versions of $H_\sigma$ are diagonal in the same source $Z$ and memory $X$ basis. Let $\Gamma$ in one such sector be the sum of the absolute values of the two successive energy jumps. Each jump is a sum of selected $\pm Bz_i$ with fixed coefficients given memory labels and installation.

For product inputs the initial probabilities in the source $Z$ basis are uniform, independently of the initial memory. For each memory label a jump has second moment at most $nB^2$ and fourth moment at most $3n^2 B^4$. By the triangle inequality in the respective moment norms,

```math
 \|\Gamma\|_2\le A,\quad \|\Gamma^2\|_2\le c A^2,\qquad
 A=2\mu,\qquad c=\begin{cases}\sqrt3 &\text{product},\\1 &\text{universal}.\end{cases}
```

The universal case uses $\Gamma\le 2nB$ pointwise. Here moment norms always refer to the launch probabilities of those sectors.

For clarity, the modified reader bound is

```math
\begin{aligned}
 q&=(6+20\pi L/h)(2h/s)^{7/2},\\
 a&=3h A+q,\qquad b=h^2(2A/s+9cA^2/2)+q,\\
 d_{\rm TV}(\text{actual},\text{ideal on rounded menu})&\le 2b+a^2 .
\end{aligned}
\tag{6}
```

Here the rounded menu refers to the $P$ settings before the extra internal clock rounding. The R390 packet estimates apply with margin at least $s$. In its interaction picture the two energy jumps are constant scalars on each sector, so the projected first-order term is bounded by $2h^2\Gamma/s$ by R390 equation (3). There is no commutator term. The full vector error there is at most $3h\Gamma$ by the integrated one-sided estimate. The projected remainder is bounded by $(3h\Gamma)^2/2$ by the same integration over a triangle as in R390.

To check passage to moments, let $X,Y$ denote actual and ideal isometries through the inspections on the full data space and let $\psi$ include the prepared memory bits. A purification is allowed. Before endpoint and inspection errors the vector difference is orthogonal across transformed data sectors. The projection of the difference back through the ideal isometry acts diagonally on those sectors. Taking the norms on $\psi$ thus uses precisely the second and fourth moments above. Replacing the dressing at launch and finish adds at most $4(2h/s)^{7/2}$ to each bound. The inspection estimate in R390 section 5 adds at most $(2+20\pi L/h)(2h/s)^{7/2}$ in operator norm for any finite list. Hence

```math
\|(X-Y)\psi\|\le a,\qquad \|(Y^\dagger X-I)\psi\|\le b .
```

Every inspection event projector $M$ satisfies $MY=YR$ for a data projection $R$, since the ideal list just repeats a single projective answer. This uses the full data space before blank bits are imposed. The cross term of the probability difference is therefore bounded by $2|\langle R\psi,(Y^\dagger X-I)\psi\rangle|\le 2b$, proving (6). No bound on the number of inspection times is needed. Outside copies of the label at those inspections are separate from the autonomous reader.

Choose $d$ large enough that $2b+a^2\le\epsilon/2$. For the fixed dimensionless durations in (1), $d=O(\mu L/\sqrt\epsilon)$ suffices. Indeed $q=O((hB)^{5/2})$, and $A\ge2B$. By the partition sum bound using the minimum eigenvalue of $G_\sigma$ and by $`\mathrm{Tr}\,\rho H_\sigma=0`$,
$$
 C_\sigma\le
 \beta(8\pi/h+nB/2)+2n\log2+\log(3P d).
\tag{7}
$$
For a pure source use the possible extra energy and entropy terms in section 1. Equations (2) and (7) prove (1). The logarithmic program and clock terms are included. All constants refer to a single trial.

## 4. A small failure and a finite comparison

The [script](reader.py) tests the signed first-order estimate on a noncommuting 24-dimensional synthetic example including an unoccupied reader direction. It calculates the full reader bounds for $B=\beta=W=1$, $T=\pi$. At $n=64$ and $\epsilon=10^{-4}$ the product lower bound is about $17.88$ and the universal lower bound $191.26$ in dimensionless units. The constructive estimates are much larger, about $316146$ and $2528127$. These loose finite constants would not establish a practical price separation at that size. The orders in (1) give an asymptotic distinction.

A separate small calculation simulates the dressed Hamiltonian using exact block decomposition and numerical diagonalization. Set $n=2$, $B=\pi$, $\sigma=(+1,-1)$ and both source inputs to positive $X$. Ask $X$ at 1 and $Y$ at 1.5. The ideal strings are $(-,-)$ and $(-,+)$. With period 20 and one inspection at 4.5 the 80-level clock **fails** a 10% record-error target, missing the string about 19.62% of the time. At 160 levels the error is about 5.86%. These small devices illustrate the mechanism at one setting, outside the useful range of the conservative guarantee. They do not certify a complete inspection window. The much larger costs in the preceding paragraph use analytic bounds only.

## 5. What the difference means

A cheap source calibration does not by itself imply cheap evidence. Ordinary product tests sample a spread of clock orientations. Testing coherent superpositions of opposite strings against the corresponding drift asks the reader to resolve the full sum. The tests can therefore demand different costs even though the initial ensemble used to price the source is identical.

Independent replacements, known axes, simultaneous access, stable inspection and the requested delays are strong premises. An unrestricted tracial history without trusted replacements might be printed by a different mechanism. A test of the source alone cannot establish that a physical observer can run these controls, restore the records or operate them locally. The comparison leaves open which clocks and questions the same physical dynamics could actually supply.

For context see [Woods, Silva and Oppenheim on finite autonomous clocks](https://arxiv.org/abs/1607.04591), [the two-bath clock model of Erker and collaborators](https://arxiv.org/abs/1609.06704) and [thermodynamic measurement protocols including reset](https://arxiv.org/abs/2402.16037). The resource here is joint initial free energy under a family of drifts. No priority claim, laboratory result or machine proof of this theorem is asserted.
