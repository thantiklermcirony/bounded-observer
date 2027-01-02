# Three visits can identify a thermal state and its interactions

**Bounded Observer R586 · Finite-dimensional reconstruction and an error bound**  
[Earlier equilibrium argument](../Draft-R585/Balance.md) · [Real-time tests](../Draft-R585/Measure.md) · [Python](thermal.py) · [Transcript](thermal.txt)

Can one observed switch check that the whole preparation is thermal? **Yes, if its time record exhibits as many different transitions as the system could possibly have.** One and two visits suffice for that check. A third visit shows which transitions share an energy level. This recovers the state and the generator even if the thermal check fails.

The price is an independently justified upper bound on the total dimension, a bandwidth limit and a demanding condition on a measured matrix. No order bound on $-\log\rho$ or $H$ is used. The main identification works without passivity, stationarity, full rank of the state, a prior assignment of switches to subsystems or positions in space. One can test whether further switches actually form qubit factors.

## 1. What a visit measures

A fresh copy starts in the same unknown state $\rho$ on a complex Hilbert space of dimension **at most** $d\ge2$. It evolves under the same time-independent Hamiltonian $H$, with $\hbar=1$. Its energy width is at most $\Omega$. A positive calibrated tick $h$ obeys $h\Omega<\pi$. Each labelled switch $B$ is a fixed Hermitian matrix satisfying $B^2=I$. Write $B_j=e^{ijhH}Be^{-ijhH}$. The main switch is $A$.

Let $M=d(d-1)$ and choose an integer $K\ge M+1$. Use the following complex expectations, with $B=A$ allowed.

```math
\begin{aligned}
 m_j &= \mathrm{tr}(\rho A_j), & 0\le j\le K,\\
 y^B_j &= \mathrm{tr}(\rho B A_j), & 1\le j\le 2K,\\
 T^B_{jk} &= \mathrm{tr}(\rho B A_j A_k),
    &1\le j\le K,\quad K+1\le k\le2K .
\end{aligned}
```

Write $y=y^A$ and set $y_0=1$. These are specified finite tables of **expectations**. Exact values generally require arbitrarily many repetitions. The bound below accepts intervals instead.

At a visit before the last, choose one of two procedures.

* Read the sign of $B$ by its two Lüders projectors. Weighting by that sign sends the state matrix $R$ to $J_B(R)=(BR+RB)/2$ on average.
* Draw a fair sign $s$, apply $e^{-is\pi B/4}$ and weight by $s$. The signed average is $P_B(R)=-i[B,R]/2$.

Expanding the projectors or the pulse gives both identities. The linear combination $J_B-iP_B$ sends $R$ to $RB$. Use it at each earlier visit by combining separate experiments, and read the final sign of $A$. In the interaction picture this gives exactly the displayed order of multiplication. For a triple use four experiments with coefficients $1,-i,-i,-1$. No coherent memory, reversal of the drift or joint gate between different switches is needed. A coarse sign read must preserve coherence within each eigenspace. See also [Dressel and colleagues on sequential measurement](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.98.012132).

## 2. A rank test and a thermal decision with two visits

Write $\Delta y_j=y_{j+1}-y_j$ and form two $K$ by $K$ matrices

```math
 D_\ell=(\Delta y_{r+s+\ell})_{0\le r,s<K},\qquad \ell=0,1 .
```

**The condition is $`\mathrm{rank}\,D_0=M`$.** Under the model the rank cannot exceed $M$. At equality the dimension is exactly $d$, every nonzero energy difference occurs once, and the observed record yields each signed difference $\omega$ and its complex coefficient $c_\omega$ in $y_j$. Smaller rank is inconclusive.

**Thermal criterion.** Under the rank condition, for any proposed $\beta\ge0$,

$$
 \boxed{\rho=e^{-\beta H}/\mathrm{tr}(e^{-\beta H})
 \quad\Longleftrightarrow\quad
 m_0=\cdots=m_K,\qquad
 c_{-\omega}=e^{-\beta\omega}c_\omega\ \text{for all }\omega>0 .}
$$

If the means are constant the coefficients on these lines are positive real. One pair then supplies a candidate $\beta=\log(c_\omega/c_{-\omega})/\omega$ for the remaining checks.

**Proof.** In any energy eigenbasis set $z_{ab}=\exp(ih(E_a-E_b))$. Then

```math
 y_j=\sum_{a,b}(\rho A)_{ba}A_{ab} z_{ab}^{\,j}.
```

Differencing deletes the constant line. Each remaining distinct line contributes at most one rank to $D_0$. Even counting every ordered pair separately gives at most $M$. Thus at equality all $d$ levels occur, all off-diagonal pairs have distinct nodes different from one, and every $`c_{ab}=(\rho A)_{ba} A_{ab}`$ for $a\ne b$ is nonzero. Here $ab$ abbreviates the signed line $(E_a-E_b)$, with the indices as yet unknown to the observer. In particular all off-diagonal entries of $A$ and of $\rho A$ are nonzero.

Let $V_{r,ab}=z_{ab}^r$, $`0\le r<K`$, with only off-diagonal pairs as columns. Its first $M$ rows form an invertible Vandermonde matrix. We have

```math
 D_\ell=V\,\mathrm{diag}\big((z_{ab}-1)c_{ab}z_{ab}^{\ell}\big)V^{\mathsf T}.
```

To recover the nodes, restrict $D_0,D_1$ to their first $M$ rows and columns and multiply the second square matrix by the inverse of the first on the right. Its eigenvalues are the $z_{ab}$. One may also compress to the column and row spaces of $D_0$ before doing this, since the two outer factors become square invertible matrices. Each principal argument divided by $h$ is the actual frequency by the bandwidth limit. Invert the original exponential table including node one to read the coefficients. Compare [Zhang and Sarovar on Hamiltonian identification from time traces](https://arxiv.org/abs/1401.5780).

Constancy of $m_j$ now forces $\rho_{ba}A_{ab}=0$ off the diagonal by the same Vandermonde argument. Thus $\rho$ is diagonal, with populations $p_a$. The measured coefficients are $c_{ab}=p_b|A_{ab}|^2$. Their nonvanishing implies $p_b>0$ for every $b$. Pairing opposite signs compares $p_a/p_b$ for **every** pair. The displayed criterion follows by normalization. This also explains why the one-visit test precedes the population inference.

## 3. How the third visit labels the energy differences

The differences alone arrive without their endpoints. Instead of guessing a spectrum from a list of pair separations, use the product of two lines. Expand $T^A_{jk}$ on the recovered nodes, including the constant node, separately in $j$ and $k$. Both tables have full column rank because each uses at least $M+1$ consecutive values and all nodes are nonzero. Call the resulting coefficients $t_{\mu,\nu}$, with $0$ denoting the constant line.

**Incidence.** The matrix on line $ab$ is $A_{ab}|a\rangle\langle b|$. Consequently

```math
 t_{ab,cd}=\mathbf1_{b=c}\,(\rho A)_{da}\,A_{ab}A_{cd}
 \qquad(a\ne b,\ c\ne d).
```

For any line $\mu\ne0$ form the set $S_\mu$ of nonzero lines $\nu$ for which $t_{\mu,\nu}\ne0$, and include $-\mu$ unconditionally. For $\mu=ab$ this set consists of **all** lines $bd$ with $d\ne b$. If $d\ne a$, the entry $`(\rho A)_{da}`$ cannot vanish by section 2. The case $d=a$ is the reverse line, which explains the unconditional inclusion. The distinct sets are therefore the $d$ vertices. The ordered endpoints of $\mu$ are $S_{-\mu},S_\mu$. This also works at $d=2$. Taking any one vertex as reference now gives all the energies up to addition of a common constant.

**Amplitudes.** Recover $A_{aa}=t_{0,ab}/c_{ab}$ using any $b\ne a$. For three distinct indices put

$$
 R_{abr}=\frac{t_{ab,br}}{c_{ar}}=\frac{A_{ab}A_{br}}{A_{ar}},
 \qquad R_{abr}R_{bar}=|A_{ab}|^2 .
$$

At dimension two use $|A_{ab}|^2=1-A_{aa}^2$ instead. Fix the phases of the basis vectors so that $A_{ao}>0$ for every $a$ other than a reference level $o$. For $a,b\ne o$ distinct, $A_{ab}=R_{abo}A_{ao}/A_{bo}$. Hermiticity gives the rest.

**State and further switches.** Write $c^B,t^B$ for coefficients computed with $B$ at the first visit. The same multiplication gives

```math
 (\rho B)_{ba}=c^B_{ab}/A_{ab},\qquad
 (\rho B)_{aa}=t^B_{ab,ba}/|A_{ab}|^2\qquad (a\ne b).
```

At $B=A$ this recovers $\rho=(\rho A)A$ even for singular preparations. If the recovered state is faithful, as it must be whenever the thermal test passes, multiplication by $\rho^{-1}$ recovers **every** other switch. This proves identification up to a simultaneous unitary change of basis and the additive energy constant. Neither freedom affects any stated record. No division by a guessed thermal population was needed.

**Testing a subsystem interpretation.** For example, suppose $d=2^n$ and $3n$ labelled switches are proposed as Pauli axes. Check the matrices for a partition into $n$ triples with Pauli multiplication within each triple and commutation between triples. Equivalently group by the noncommuting pairs into disjoint triangles and check the products in suitable order. The joint eigenspaces of the chosen $Z$ axes are permuted transitively by the $X$ axes. Since there are $2^n$ sign lists and dimension $2^n$, all these spaces have dimension one. Apply products of the mutually commuting $X$ axes to one all-positive vector to get the tensor basis. For any nonidentity Pauli word $P$, the coefficient $\mathrm{tr}(PH)/d$ now specifies its interaction in that basis. The nonzero supports give a graph or a family of many-site terms. The identification is relative to the tested switches. It does not select a unique list of physical subsystems without such observations, nor determine distances in space. For broader identification questions compare [Burgarth and Yuasa](https://arxiv.org/abs/1104.0583).

## 4. A finite-error thermal check without estimating individual lines

Here only $m,y$ are used. Take the stronger timing condition $`0<h\Omega<\pi/2`$, a fixed candidate $\beta\ge0$ and an integer $L\ge0$. Allow two-visit records through index $\max(2K,K+2L)$. Suppose all input entries have absolute errors at most $\eta$, in complex modulus for $y$. Hats denote the supplied numbers. Set

$$
 s=\sigma_M(\widehat D_0)-2K\eta .
$$

The singular values are in decreasing order. If $s\le0$, give no certificate. Otherwise the exact matrix has rank $M$ and its last nonzero singular value is at least $s$. Indeed the perturbation has Frobenius norm at most $2K\eta$. On the span of the first $M$ measured right singular vectors the exact operator is bounded below by $s$, which proves the claim.

Use $a=\beta/h$, $C=e^{\pi a/2}$ and $\xi=C\sin(h\Omega)^{L+1}$. Construct the finite Laurent polynomial

```math
 P(z)=\sum_{\ell=-L}^{L} b_\ell z^\ell
 =\sum_{m=0}^L c_m^*\left(-\frac{z-z^{-1}}{2i}\right)^m ,
 \quad c_0^*=1,\quad c_1^*=a,\quad
 c_{m+2}^*=\frac{m^2+a^2}{(m+1)(m+2)}c_m^* .
```

The starred numbers here are real Taylor coefficients, unrelated to the line coefficients. They are nonnegative and sum over all orders to $C$. Indeed $f(x)=e^{a\arcsin x}$ solves $(1-x^2)f''-xf'=a^2 f$, giving the recursion by expansion for $|x|<1$. Take $x\uparrow1$ for the sum. Each power of $(z-z^{-1})/(2i)$ has coefficient absolute sum one. Thus $\sum |b_\ell|\le C$ and $|P(e^{ih\omega})-e^{-\beta\omega}|\le\xi$ on the allowed band since $\arcsin(\sin(h\omega))=h\omega$.

For $`0\le j<K`$ compute

```math
\begin{aligned}
 \widehat q_j &= \Delta\widehat m_j,\\
 \widehat r_j &= \overline{\Delta\widehat y_{j+L}}
      -\sum_{\ell=-L}^L b_\ell\,\Delta\widehat y_{j+L+\ell},\\
 Q&=\|\widehat q\|_2+2\sqrt K\eta,\qquad
 R=\|\widehat r\|_2+2\sqrt K(1+C)\eta .
\end{aligned}
```

The shift by $L$ keeps every wait forward. The padded norms bound the exact ones by the triangle inequality. Put

```math
 U=\frac{\sqrt K}{s}Q,\quad
 b_*=\max\left\{\frac{s}{2K},\frac{\sqrt{U^2+2s/K}-U}{2}\right\},\quad
 F=\frac{\sqrt K}{s b_*}\big(R+(1+C)Q\big)+\sqrt d\,\xi .
```

**Certificate.** For the actual drift and preparation,

```math
 \boxed{\frac12\left\|\rho-\frac{e^{-\beta H}}{\mathrm{tr}(e^{-\beta H})}\right\|_1
 \le \min\left(1,\frac{\sqrt d}{2}\sqrt{U^2+F^2}\right).}
```

**Proof.** Write $`W=V\,\mathrm{diag}((z_{ab}-1)A_{ab})`$. Then $`D_0=W\,\mathrm{diag}((\rho A)_{ba})V^{\mathsf T}`$. The factor after $W$ has Frobenius norm at most $\sqrt K$ because $`\|\rho A\|_F^2=\mathrm{tr}(\rho^2)\le1`$. On the range of $W$, equal to the range of $D_0$, we have $`\|D_0^\dagger x\|\ge s\|x\|`$. Therefore $\sigma_M(W)\ge s/\sqrt K$. Each column has norm at most $2\sqrt K |A_{ab}|$, so every off-diagonal $|A_{ab}|\ge s/(2K)$.

Let $D=\mathrm{diag}(p_a)$ be the diagonal of $\rho$ in the actual energy basis and $E=\rho-D$. The exact $q$ equals $W$ times the vector $`(\rho_{ba})_{a\ne b}`$. Thus $`\|E\|_F\le U`$, with stationarity inferred to this accuracy.

Conjugating the record exchanges $\rho A$ for $A\rho$ in its coefficients by cyclicity. Hence the exact $r$ equals $`W\,\mathrm{diag}(z_{ab}^L)`$ times the vector

```math
 (A\rho)_{ba}-P(z_{ab})(\rho A)_{ba},\qquad a\ne b .
```

Its vector norm before applying the matrix is at most $\sqrt K R/s$. Replacing $\rho$ by $D$ changes that norm by at most $`(1+C)\|E\|_F`$ because $A$ is unitary. This gives

```math
 \left\|\big((p_a-P(z_{ab})p_b)A_{ba}\big)_{a\ne b}\right\|_2
 \le \frac{\sqrt K}{s}\big(R+(1+C)Q\big).
```

To improve the lower bound on $x=|A_{ab}|$, delete line $ab$ from $D_0$. This loses at least one rank. Some unit vector in the original $M$-dimensional range of $D_0^\dagger$ is killed by the remaining matrix. The deleted term therefore has operator norm at least $s$. That norm is

```math
 K|z_{ab}-1||A_{ab}||(\rho A)_{ba}|
 \le 2K x(x+U)
```

since $`(DA)_{ba}=p_b A_{ba}`$ and $`\|EA\|_F\le U`$. Solving the quadratic and using the earlier column bound gives $`x\ge b_*`$. Divide the last vector inequality by this lower bound.

Let $g_b$ be the normalized thermal populations. Multiply the entry in column $b$ of each resulting row by $g_b$ and sum over $b$, taking the diagonal discrepancy to be zero. With the exact exponential the result is $p_a-g_a$ since $e^{-\beta(E_a-E_b)}g_b=g_a$. Using $P$ changes each component by at most $\xi\sum_b g_b p_b\le\xi$. Cauchy-Schwarz and $`\|g\|_2\le1`$ now give $`\|p-g\|_2\le F`$. The diagonal and off-diagonal errors are orthogonal in Frobenius norm. The trace norm is at most $\sqrt d$ times that norm.

**From sign trials to the input error.** If there are $N$ real means and each uses $r$ independent signs in $[-1,1]$, then absolute errors at most $\eta/\sqrt2$ for all these means suffice. The probability of exceeding that allocation is at most $2N e^{-r\eta^2/4}$. For a centered sign the log moment generating function and its slope vanish at zero, while its second derivative is the variance under reweighting by the exponential, at most one. Integrate twice, apply the exponential Markov bound to the sample mean in both directions and add the $N$ failure probabilities. For $y$ the real and imaginary parts each use one sign experiment. Include timing, preparation and instrument errors separately. This estimates distance to thermal equilibrium for the actual $H$. It gives no error bar for the reconstructed interaction graph.

## 5. Controls and failure cases

**Why the phases matter.** Keep a real diagonal $H$ and its thermal probabilities. Replacing $A$ by its entrywise complex conjugate preserves $m$ and $y$. In a triangle of distinct levels the three-visit coefficient includes $p_r A_{ra} A_{ab} A_{br}$, which need not be real. Its phase survives every rephasing of the basis. Thus even with maximal rank the two displayed one- and two-visit records can miss information recovered by the third. This compares those particular records only.

**An incorrect ceiling can give an incorrect thermal answer.** Start with a two-qubit $H_{12}$, Gibbs state $\tau$ at $\beta>0$ and switch $X_1$. Adjoin a third qubit with drift $Z_3/2$ and state $I/2$. Conjugate the whole Hamiltonian and state by a controlled NOT $U$ from qubit 2 to qubit 3.

$$
 H'=U(H_{12}\otimes I+I\otimes Z/2)U^\dagger,\qquad
 \rho'=U(\tau\otimes I/2)U^\dagger .
$$

Every history of the first switch is unchanged since $U$ commutes with it and the extra factor originally evolved independently. Yet the trace distance to the actual Gibbs state at $\beta$ is $\tfrac12\tanh(\beta/2)$. A term $X_1 Z_2$ is preserved and the spectator field becomes $Z_2 Z_3/2$. This makes the physical support graph connected in these specified qubit coordinates, even though a hidden unitary separates a spectator. The numerical example passes rank 12 for a supposed four-dimensional world. This counterexample concerns observations on the first switch. It does not assert indistinguishability under independent access to the other qubits.

**Timing matters separately.** For a two-level system, increasing its gap by $2\pi/h$ preserves every sampled operator and all the tables. A state thermal for the original gap at positive $\beta$ fails the same thermal claim for the enlarged gap. If the rank test itself fails, the proof gives no answer. For examples with hidden correlations even under longer histories see [the omission theorem](../Draft-R583/Omission.md). The present condition deliberately excludes many symmetries and repeated gaps.

**Reproduction.** Run `py -3.11 thermal.py` with NumPy. The [deterministic checks](thermal.txt) synthesize records for a three-qubit Hamiltonian with two-body terms on a path and a moving initial state. Recovery uses the dimension ceiling, tick and tables. It checks all nine switch matrices, the state, all 63 nonconstant Pauli coefficients and selected physical pulse and sign branches. Other controls include conjugate switches, a singular state, a false ceiling, aliasing and the finite-error bound on three two-level inputs and one four-level input with deliberately perturbed data. At two levels, entry errors bounded by $10^{-5}$ give a distance certificate below $0.0009$ on the thermal example. At four levels the moving example gives an upper bound below $0.049$ for entry errors bounded by $10^{-7}$. The simulation supplies these input tolerances directly. The calculations use floating point and a numerical zero threshold. They illustrate the analytic tests and do not certify physical measurements or exact numerical rank. The number of time points and the required precision can be prohibitive as more levels appear.
