# A finite check over two continuous signal bands

**Daniel John Murray · Bounded Observer R423 · 30 December 2026 · Computer-assisted argument for review**

[Guide](README.md) · [Device](Flow.md) · [Verifier and witness search](certificate.py) · [Output](certificate.txt)

The asymptotic [current bound](Current.md) uses extremely large devices. Here is a separate finite example. It uses **105 lattice positions**, one marked particle, one local signal and one output bit. Counting the split position at zero and the separate flag gives 107 physical sites. Under the stated Hamiltonian its probability of a wrong answer is below **1%** at every allowed signal and arrival time. This is a mathematical model check. It does not include any uncertainty in fabrication, state preparation, detector performance or interactions beyond those specified.

## 1. Exact task

Use [Flow](Flow.md), changing the size and threshold as follows. Set $M=52$, $D=2$, $q=5$, $h=1/8$. Fill positions $-52,\ldots,0$ and mark the fifth particle from the right at $-4$. Apply the detuning $d$ at zero. The initially blank binary flag toggles on the marked particle's crossing of the link $1\leftrightarrow2$ in either direction. Report the complement of that flag. At dimensionless time $\tau=Jt/2\in[180,240]$ require zero on $[-1/8,1/8]$ and one on $[7/8,9/8]$.

The [order argument](Flow.md) gives the exact flag distribution from the number $K_2$ of excitations in positions 2 through 52. Let $F$ denote the $51\times53$ submatrix of the one-particle propagator from initially occupied positions to those positions. The count has the distribution of a sum of 51 Bernoulli variables with parameters the eigenvalues of $FF^\dagger$. This uses the nonzero spectra of $FF^\dagger$ and $F^\dagger F$, padding by zero as needed. The wrong tail is $K_2<5$ on the low band and $K_2\ge5$ on the high band.

The following bounds turn finite integer checks into a uniform statement. They are deliberately rounded upwards. Floating-point eigensolvers **propose** vectors and eigenvalues. Their accuracy is checked by residuals after quantization. The verifier never needs to trust a claimed error from those solvers.

## 2. Mesh and one-particle dynamics

Use all integer times 180 through 240 and signal values $d=k/256$ for $k=-32,\ldots,32$ and $224,\ldots,288$. There are $130\cdot61=7930$ nodes. Write $A=2^{42}$, $B=2^{30}$ and $C=2^{25}$ for the three integer scales in the script. In this section $H$ is the one-particle Hamiltonian.

At each $d$ the verifier checks a real matrix $Q$ and diagonal $W$ with denominator $A$. The entries of $Q^\mathsf TQ-I$ and $HQ-QW$ are at most $2^{-37}$ in absolute value. These tests use arbitrary precision integer products at scale $A^2$. Both operator norms are bounded by $\eta=105\cdot2^{-37}<8\cdot10^{-10}$. The same Gram bound holds for $QQ^\mathsf T-I$, and $`\|Q\|\le\sqrt{1+\eta}`$. By integrating the equation for the difference,

```math
 \|e^{-i\tau H}-Q e^{-i\tau W}Q^\mathsf T\|
 \le\eta+\tau\eta\|Q\|<2\cdot10^{-7}.
```

For each proposed eigenvalue $|w|\le2$, the complex degree-27 Taylor sum for $e^{-iw}$ is computed with exact integer numerators and rounded once at scale $B$. The remainder is at most $2^{28}/28!<10^{-15}$. Including rounding, the complex error is less than $10^{-9}$. Each additional multiplication by this rounded unit step costs at most $10^{-9}$ in complex rounding error. Induction gives a total phase error at time $t\le240$ bounded by $2[(1+10^{-9})^t-1]<5\cdot10^{-7}$. In this induction $t$ is the integer mesh time. The combined propagator error is below $7.1\cdot10^{-7}$ in operator norm. Restricting to the crossing block costs at most $\sqrt{51}$ times that in Frobenius norm.

## 3. From a crossing matrix to count probabilities

Here are details of the remaining error budget. A nearest rounding to denominator $C$ changes each real component by at most $1/(2C)$. Write $`\|\cdot\|_F`$ for the Frobenius norm.

* Rounding the $51\times105$ and $105\times53$ blocks of $Q$ costs at most $1.12\cdot10^{-6}$ each in Frobenius norm. The rounded factors and the phase diagonal have operator norm below $1.00001$.
* Multiplying the first block by the phase diagonal and rounding each real and imaginary component adds less than $1.55\cdot10^{-6}$. The rounded product still has operator norm below $1.00001$. Rounding the resulting $51\times53$ complex product adds less than $1.10\cdot10^{-6}$.
* Telescoping the products, the resulting complex matrix $G$ satisfies $`\|G-F\|_F<1.1\cdot10^{-5}`$. The rounded matrix $K$ for $GG^\dagger$ has another rounding cost below $1.08\cdot10^{-6}$. Since $`\|F\|\le1`$ we have $`\|K-FF^\dagger\|_F<2.4\cdot10^{-5}`$. This bound even allows a rounding tie to spoil perfect Hermitian symmetry.

For each node the script proposes a complex $51\times51$ matrix $V$ and diagonal $\Lambda$ with entries of the latter clipped to $[0,1]$, all at scale $C$. It verifies

```math
 \|V^\dagger V-I\|_F\le2^{-17},\qquad
 \|KV-V\Lambda\|_F\le2^{-17}.
```

Indeed each real and imaginary residual numerator at scale $C^2=2^{50}$ is divided in absolute value by 128 and rounded **up**. The sum of the squares of these integers is at most $2^{52}$. Thus the bound is $2^7 2^{26}/2^{50}$.

Let $U$ be the unitary polar factor of $V$. Applying $|x-1|\le |x^2-1|$ to its singular values gives $`\|V-U\|_F\le2^{-17}`$. Hence

```math
 \|K-U\Lambda U^\dagger\|_F
 \le(\|K\|+2)2^{-17}<2.30\cdot10^{-5}.
```

The Frobenius distance from $FF^\dagger$ to $U\Lambda U^\dagger$ is below $4.7\cdot10^{-5}$. The sorted eigenvalue vectors differ in Euclidean norm by at most this amount. To see it, expand the squared matrix distance in the two eigenbases. The cross term uses a doubly stochastic matrix of squared overlaps and cannot exceed the sorted scalar product by rearrangement. Cauchy–Schwarz then bounds the sum of the absolute parameter errors by $\sqrt{51}\cdot4.7\cdot10^{-5}<0.00034$. Coupling each Bernoulli pair with the same uniform random number bounds the discrepancy on **any** count event by this sum.

The count recursion keeps probabilities at 0 through 4. Later successes can only increase the count, so the upper tail can be discarded permanently and recovered by complement. The update is a contraction in the sum norm. Rounding each of the five probabilities after each of 51 updates at scale $B$ costs at most $255/(2B)<1.2\cdot10^{-7}$. Together with the parameter estimate this is below **0.0004**. The script verifies a candidate error at most **0.0022** at every mesh point. The true mesh error is therefore at most 0.0026.

## 4. Arithmetic checks

The high-precision spectral products and Taylor numerators use Python integers. The other checks use signed 64-bit integers. The input bounds are checked before products. Phase components are bounded by $B+1024$, so even two signed products plus rounding fit below $2^{63}$. The factors used in the smaller-scale matrix products have component magnitudes at most $2C$. Three sums of up to 105 products of this size are bounded by $315\cdot2^{52}<2^{63}-1$. Before residual squaring each numerator is checked against $2^{30}$. Even $2\cdot51^2$ terms of size $(2^{30}/128)^2$ fit. Probabilities are nonnegative convex updates with denominators $C$ and rounded at scale $B$. Integer flooring implements the stated nearest rounding with ties towards positive infinity. The check is a reproducible computer-assisted argument, not a formal verification of the numerical libraries.

## 5. Cover the spaces between nodes

Work now in the full finite many-particle space. The error probability is the squared norm of a **projected vector**, using the same projection throughout each signal band. A vector-valued function on an interval of length $s$ with second derivative norm bounded by $L$ differs from its endpoint linear interpolation by at most $Ls^2/8$. This follows by integrating the second derivative against the piecewise linear Dirichlet Green function, whose absolute integral is at most $s^2/8$. Endpoint interpolation cannot increase the larger endpoint norm.

**Time first.** At fixed mesh $d$, subtract $dI$ from the full Hamiltonian in dimensionless units. This only changes the phase. The launch has just one enabled hop, of amplitude $h$. After this hop the diagonal relative energy is $-d$ and exactly three links are enabled, into orthogonal states. Consequently the norm of the second time derivative before projection is $h\sqrt{d^2+3h^2}<0.15$, conserved by the unitary. For spacing 1 add at most $0.15/8$ to the error amplitude.

**Then signal.** At any fixed time now subtract $dI/2$ instead. This second phase convention leaves all previously obtained norm bounds unchanged. The signal coefficient is the occupation projection minus half identity, of norm $1/2$. Twice differentiating the propagator under the ordered integral bounds the second derivative by $\tau^2/4$. The two insertions have norm product at most $1/4$, the time simplex has area $\tau^2/2$, and there are two orderings. The projected vector obeys the same bound. For spacing $1/256$ add at most $240^2/(32\cdot256^2)$.

The sum of the two amplitude allowances is less than 0.04625. Thus at **every** promised signal and time,

$$
 \Pr(\text{wrong flag})\le
 \left(\sqrt{0.0026}+0.04625\right)^2 < 0.01 .
$$

## 6. Audit history and limits

An early exploratory count routine kept 14 bins and used a cyclic shift. It wrapped overflow into small counts. That calculation was rejected. The present recursion has no wrap and is independent of that exploratory path. [Small exact-sector simulations](flow.py) compare the tagged Hamiltonian with the determinant law including backward crossings. The finite design was selected after exploring several sizes. The stated bound is uniform for this selected mathematical model, with no inference from collected experimental data.

A physical test must independently calibrate the launch, weak coupling strengths, site occupations, the single-site energy range, the link that toggles the flag and the time unit. This design provides no independent check of those inputs. A failure outside the combined error budget would first test that specific dynamical model and its implementation.
