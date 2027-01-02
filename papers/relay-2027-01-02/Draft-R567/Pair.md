# What an observer with only paired routes can recover

**R567 · Written proof, finite protocol and matching obstruction**  
[R566 measurement](../Draft-R566/Fluctuations.md) · [Pulse protocol](Pulse.md) · [Independent checks](pair.py) · [Transcript](pair.txt)

A reader can recover the limiting transverse variance from one mixed paired carrier, coherent comparison of routes and repeated launches. There is a precise loss of information at finite angles. For the class of small determinant-one loops below, the best uniform approximation of the unscaled quadratic reading from ideal paired data has **sixth-order error**. Two explicit five-door systems have exactly the same paired records for every experiment in the stated class, yet their answers differ at sixth order.

## 1. Hardware and observable

Take five unitary doors as in R566. Use relative doors $V_i=U_iU_5^\dagger$, with $V_5=I$. The only available carrier transports are $`Q_i=\mathrm{Ad}_{V_i}`$ and reversals on a space of dimension $q^2$. The reader may prepare the maximally mixed carrier, route coherently by a clean control bit, mix and measure local ports, and select subsequent routes from classical data. All nontransport operations act trivially on the carrier. No unpaired door, calibrated carrier basis, entangled reference or entry of a door matrix is needed. The tuple must stay fixed during the experiment. This specifies preparation, timing and control assumptions.

Write $\tau=\mathrm{tr}/q$ on the fundamental space and $\tau_2=\mathrm{Tr}/q^2$ on the pair. For every ordered word $W$ the corresponding physical paired word is exactly $`\mathrm{Ad}_W`$, since conjugations compose in the same order. This also applies to the product of all integer powers in [Pulse](Pulse.md). A balanced control compares that path with an idle route. Both paths can use the same number of trips by padding with $Q_5$. The mean of the final Pauli $X$ outcome is

```math
 \chi(W)=\mathrm{Re}\,\tau_2(\mathrm{Ad}_W)=|\tau W|^2.
```

The first equality follows from the off-diagonal control block with mixed input. The second follows from $`\mathrm{Ad}_W=W\otimes\bar W`$. Products and superpositions of such words remain subject to the indistinguishability result in §5.

Fix a real measurement in the sense $f(-p)=\overline{f(p)}$ of R566. Write its force matrix as

```math
 M_f=\sqrt\beta\,F,\qquad
 F=\sum_j c_j\,\mathrm{Im}\, W_j,\qquad
 \mathrm{Im}\, W=(W-W^\dagger)/(2i),\qquad A=\sum_j|c_j|.
```

To see this expansion, differentiate each term $`q-\mathrm{Re}\,\mathrm{tr}\,U_iU_j^\dagger U_kU_i^\dagger U_jU_k^\dagger`$ in the five left tangent directions. A positive occurrence inserts $iY$ before the letter, a negative one inserts $-iY$ after it. Rotate to place the insertion first. In each term the R566 direction $Y$ is a real linear combination of conjugates $P T P^\dagger$ of the probe. Moving the conjugation through the trace gives a loop $W_j$ conjugate to a cyclic rotation of the six-letter ring. Each cut begins at the left site, so replacing all doors by their relative versions leaves the paths unchanged. All $W_j$ have determinant one. The sum $F$ is traceless by invariance under individual door phases.

The coefficient list uses only specified filters. One can retain separate terms without cancelling duplicates. With $m,a,t,J_A,O$ as in R566, each $P$ has at most $4m+2(t-1)$ relative letters. The order of factors in $P$ matters. The absolute coefficient mass is

```math
 A=\frac{\sqrt{J_A}}{2a}\frac{4t}{25}
 \sum_{\text{ring occurrences }h,\ \mu,\ n}
 |O_{\mu,i(h)}\,\widehat f_{\mu,a}(n)|=O_f(t/a),
```

where $\widehat f_{\mu,a}(n)$ is the truncated angular test coefficient. Its absolute sum is bounded by the estimate on page 5 of the [paper](../Draft-R566/paper/SharedPole.pdf). Each repeated return has total absolute mass one. A signed term can be sampled by choosing the weighted occurrence, component and index, then a uniform number of returns in $0,\ldots,t-1$ and two independent uniform doors per return. Reversing a chosen path requires retaining its labels or reproducing them from the same classical record. The $A=0$ case is identically zero.

The desired single-tuple statistic is

$$
 v_f=\frac{\mathrm{tr}(M_f^2)}{q(q+1)}
     =\frac{\beta}{q+1}\tau(F^2).
$$

Cross covariances follow by polarization using the same tuple. We distinguish recovery of this statistic from reading a designated unpaired probe value.

## 2. A paired generator

Let every $W_j=e^{iH_j}$ have principal angular radius $`\|H_j\|\le r\le1`$. Norms here are operator norms. Define $`P_j=\mathrm{Im}\,\mathrm{Ad}_{W_j}`$ and $D=\sum_j c_jP_j$. For a single loop, putting $`B=\mathrm{Im}\,W`$ and $`C=\mathrm{Re}\, W`$ gives

```math
 (\mathrm{Im}\,\mathrm{Ad}_W)(T)=BTC-CTB,
 \qquad
 \|\mathrm{Im}\,\mathrm{Ad}_W-\mathrm{ad}_{B}\|\le\|W-I\|^3,
```

where $`\mathrm{ad}_B(T)=BT-TB`$ and the superoperator norm uses the Frobenius metric. Indeed $I-C=(W-I)^\dagger(W-I)/2$ and $`\|B\|\le\|W-I\|`$. Thus $D$ differs from $`\mathrm{ad}_{F}`$ by at most $Ar^3$. The exact identity $`\tau_2(\mathrm{ad}_{F}^2)=2\tau(F^2)-2(\tau F)^2`$ and the tracelessness of $F$ give a first paired approximation $\tau_2(D^2)/2$ with error at most $2A^2 r^4$. Each of $D$ and $`\mathrm{ad}_F`$ has norm at most $2Ar$.

On the [R566 low-action event](../Draft-R566/Window.md), every ring obeys $`\|W_j-I\|\le\sqrt{2S}`$ by the squared-residual identity. Thus $r=O(q\sqrt B/\sqrt\beta)$ for $B=\log_{1/b}\beta$ and $\beta=q^{96}$. Multiplying the error by $\beta/(q+1)$ still gives $o(1)$. The exceptional probability absorbs the polynomial-size global bound. Paired measurements therefore suffice for the quadratic limit even when only this first approximation is used.

## 3. Accumulate before measuring

There is an alternative to subtracting nearly equal fringe means at low action. During one launch select independent signed words $W_j^{\mathrm{sgn}(c_j)}$ with probabilities $|c_j|/A$ for $n$ successive cycles. Use one coherent bit against idle throughout, and measure once at the end. The exact mean over the classical route choices is $`\mathrm{Re}\,\tau_2(L^n)`$, with

```math
 L=\sum_j\frac{|c_j|}{A}\,\mathrm{Ad}_{W_j^{\mathrm{sgn}(c_j)}} .
```

Independence gives the matrix power without requiring commutation. The carrier evolves coherently through all cycles. Measuring and resetting it after each cycle changes the experiment.

Since $`\mathrm{Ad}_{W_j}=e^{i\,\mathrm{ad}_{H_j}}`$ and $`\|\mathrm{ad}_{H_j}\|\le2r`$, the cosine part of $L$ differs from identity by at most $2r^2$. The sine part differs from $`\mathrm{ad}_{F}/A`$ by at most $r^3$ by §2. Expanding the comparison exponential to first order gives

```math
 \|L-\exp(i\,\mathrm{ad}_{F}/A)\|\le 5 r^2.
```

Both factors are contractions. Put $K=M_f/\sqrt q$ and take $n$ the nearest integer to $s A\sqrt{\beta/q}$ for $s>0$. Telescoping and rounding give

```math
 \left|\mathrm{Re}\,\tau_2(L^n)-|\tau(e^{isK})|^2\right|
 \le 5n r^2 + r .
```

At fixed $s$ the right side vanishes in the R566 regime. Each launch costs at most $n(8m+4(t-1)+6)$ relative letters, one coherent bit besides the carrier and port routing, and a classical route buffer of $O(t+\log m)$ bits plus counters and the prescribed sampler. Storage of the test table and arithmetic for generating probabilities are extra. Per-cycle total variation error $\varepsilon$ in the sampler can add at most $2n\varepsilon$ to the mean. This is a finite resource estimate with demanding time and calibration requirements.

For the variance, the squared fringe is the average cosine of $s$ times all ordered eigenvalue differences of $K$. Since $\tau K=0$,

```math
 0\le \tau K^2-\frac{1-|\tau(e^{isK})|^2}{s^2}
 \le \frac{s^2}{24}\{2\tau K^4+6(\tau K^2)^2\}
 \le \frac{s^2}{3}\tau K^4 .
```

Multiply by $q/(q+1)$ to obtain the variance normalization. With bounded fourth spectral moment, a small fixed $s$ suffices for a fixed bias tolerance. Without that input one may take $`s=1/((1+A)\sqrt q\,B)`$ in the R566 limit. Then $`s^2\|K\|^2=O(1/B)`$, $\tau K^2$ is bounded in probability by the R566 theorem, and $(5nr^2+r)/s^2=o(1)$. The remaining bias vanishes in probability. An observed bit $X=\pm1$ has $`\mathrm{Var}\,X\le2(1-\mathbb E X)`$. When the second moment stays bounded, $O(1/(s^2\eta^2))$ independent launches suffice for root-mean-square sampling error $\eta$ in the scaled variance estimate, with the same fixed hardware. This bound is conditional on those typical tuples. It gives no practical claim about obtaining a typical equilibrium draw.

## 4. A sharp sixth-order estimate from short routes

For a uniform finite-angle estimate assume additionally that $qr<2\pi$. Each $H_j$ is then traceless because $\det W_j=1$. Define paired-only data

$$
 G_{jk}=\tau_2(P_j P_k)
 =\frac{\chi(W_j W_k^\dagger)-\chi(W_j W_k)}{2},
 \qquad \nu_j=G_{jj}=\frac{1-\chi(W_j^2)}{2}.
$$

The following corrected estimate uses only mixed-carrier one-bit experiments on words up to twice the previous single-cycle length.

$$
 \left|\tau F^2-\frac12\sum_{j,k} c_jc_k
     (1+\nu_j/4)(1+\nu_k/4)G_{jk}\right|\le 32 A^2 r^6 .
$$

**Proof.** For two principal logs $H,J$, write $`d_H=\mathrm{ad}_H`$. Tracelessness and expansion on the two tensor factors give

$$
 \tau_2(d_H d_J)=2\tau(HJ),\qquad
 \tau_2(d_H^3 d_J)=2\tau(H^3 J)+6\tau(H^2)\tau(HJ).
$$

For example $d_H=H\otimes I-I\otimes H^T$. Terms with a single traceless factor vanish. Since $P=\sin d_H$, Taylor expansion for the two logs at indices $j,k$ gives

```math
 \frac12G_{jk}=\tau(\sin H\sin J)
 -\frac12\{\tau(H^2)+\tau(J^2)\}\tau(HJ)+E,\qquad |E|\le 2r^6.
```

Indeed for two Hermitian arguments of norm at most $x$, replacing their sine product by its quadratic and quartic terms costs at most $(1/60+1/36)x^6$. Use the fifth-order remainder bound $x^5/120$ on each linear cross term and $(x^3/6)^2$ on the product of sine deviations from linearity. Here the two radii are $2r$ and $r$.

Also $|G_{jk}/2-\tau(HJ)|\le 8r^4/3$, $|\nu_j-2\tau(H^2)|\le16r^4/3$ and $0\le\nu_j\le4r^2$. Thus the product of the two correction factors differs from $1+(\tau(H^2)+\tau(J^2))/2$ by at most $(8/3+1)r^4$. Its difference from one is at most $3r^2$. These estimates cancel the quartic term with error below $32r^6$ per pair. Sum absolute weights to finish the proof.

The bound concerns exact mean readings. A sampling implementation draws $j,k$ independently with absolute weights, uses independent launches for the two correction factors and the fringe difference, and restores both signs. For example $1+(1-X)/8$ for an $X$ reading on $W_j^2$ is unbiased for $1+\nu_j/4$. Independent samples avoid product bias. Resolving a sixth-order signal by short-route differencing can be very expensive. The long coherent protocol in §3 serves a different purpose.

## 5. Why the sixth order cannot be removed

Let $q=9$, $C=\mathrm{diag}(e^{i\theta},1,e^{-i\theta})$ and $D$ the real cyclic shift taking basis index $j$ to $j+1$ modulo three. Take the two five-door configurations

$$
 U_1^+=C\otimes C,\quad U_1^-=C\otimes\bar C,\quad
 U_2^\pm=D\otimes D,\qquad U_3^\pm=U_4^\pm=U_5^\pm=I.
$$

Partial transpose of the second factor is a **unitary permutation of matrix units on the paired carrier**. It intertwines $`\mathrm{Ad}_{A\otimes B}`$ with $`\mathrm{Ad}_{A\otimes\bar B}`$. Thus the two entire paired hardware descriptions are simultaneously unitarily equivalent. The mixed carrier is invariant and port operations commute with this permutation. Every sequence of port interventions has identical probabilities, including adaptive experiments by conditioning on each past result. This argument uses a basis change on the carrier Hilbert space, with no assertion that partial transpose is a physical operation on fundamental density matrices.

Choose the finite direction $Y=(T,0,-T,0,0)$ and write $dS[Y]=\mathrm{tr}(T F)$. It is a centered port direction obtainable with a constant word test and one return-sum term after a known rescaling. Every nontrivial triple contains doors 1 and 2. Put $R=U_1 U_2^\dagger U_1^\dagger U_2$. For each such triple the door 1 derivative contributes $\mathrm{Im}(R-U_2 R U_2^\dagger)$. For the triple also containing door 3 the door 3 derivative contributes the opposite before the sign of its tangent. This uses that $U_1$ and $U_2 R U_2^\dagger$ are diagonal. The other triples are stationary. Hence

```math
 F=4\,\mathrm{Im}(R-U_2 R U_2^\dagger).
```

Writing $x=(\theta,\theta,-2\theta)$, the angles of $R$ are $x_i\pm x_j$. Subtract the sine table shifted one position in both indices and sum entry squares. The exact answers are

```math
 \begin{aligned}
 \mathrm{tr}((F^+)^2)/16&=2(\sin 2\theta+\sin 4\theta)^2+
                              4(\sin 2\theta+\sin\theta)^2,\\
 \mathrm{tr}((F^-)^2)/16&=12\sin^2 3\theta.
 \end{aligned}
```

At $\theta=\pi/3$ the answers are 12 and zero. For arbitrarily small positive $\theta$ the first exceeds the second by $126\theta^6-255\theta^8+O(\theta^{10})$. Both families approach commuting doors and all relevant loop radii are at most $4\theta$. Set $\theta=r/4$ with $9r<2\pi$. Every estimator from paired records has the same law on both systems. Its worst expected absolute error for $\tau F^2$ is at least half the separation, of order $r^6$, regardless of the number of queries. Together with §4 this proves the sharp exponent for the stated fixed-size class with bounded coefficient mass.

The two systems need not be typical draws from the R566 equilibrium law. This finite obstruction is compatible with asymptotic recovery of that law's particular normalized variance. It shows precisely where replacing the full doors by paired records can lose information.
