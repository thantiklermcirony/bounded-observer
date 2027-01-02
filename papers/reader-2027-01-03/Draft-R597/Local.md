# How much local leakage can a one-bit report survive?

**R597 · A conditional extension of the R596 dynamics**

[Integer and rational checks](localenv.py) · [Transcript](localenv.txt) · [Original four-bit proof](../Draft-R596/Message.md) · [Nonlinear comparison](../Draft-R596/Nonlinear.md)

## 1. Results and scope

**One bit suffices.** Keep the nominal R595 register and the R596 isotropic packet. After the write, let an inaccessible local environment acquire a Gaussian record of the retained cell's centered internal level $x$. Its overlap factor on the $(x,x')$ density matrix element is
$$
 \exp[-D_j(x-x')^2],\qquad D_j\ge0 .
$$
The subscript $j$ is the gas preparation. Take $x$ in units of $\alpha-1/16$, exactly as in R596. Assume the channel factors from the previous dynamics, with no additional unknown phase. Even if the strengths differ across the six inputs, for
$$
 10^6\le N\le10^{20},\qquad N\max_j D_j\le100000 ,
$$
the **worst of the six conditional error probabilities** obeys

| Receiver | No additional leakage | $N\max_j D_j\le100000$ |
|---|---:|---:|
| Every unassisted measurement confined to one cell | Above $841/N$ | Above $841/N$ |
| Explicit measurement on that cell with one bit from the others | Below $744/N$ | Below $800/N$ |
| R596 four-bit scheme | Below $131/N$ | Below $301/N$ |
| R596 exact-sum scheme | Below $26/N$ | Below $233/N$ |

At a million cells this allows $D_j$ up to 0.1. Four bits and the exact sum give smaller error guarantees. The advances here are the communication cost and a lower bound against **every** isolated-cell measurement. The one bit tells whether the summed level of the other cells is positive or negative. Break a tie with an independent fair coin. Its distribution is exactly fair for every gas. It carries no label information on its own. Acquiring the sum still uses all the reporting cells.

**A fixed local leak sets a floor.** Even the complete string of all other levels fails to restore arbitrarily accurate reading as $N$ grows if the inaccessible dephasing stays positive. For the exactly orthogonal code, error of order $1/N$ survives **if and only if** $\max_j D_j=O(1/N)$ in this model. Conversely, a weak fixed common leak can impose a nonzero floor and still leave a strict gain from one bit at the next order.

These are conditional results for a specified channel. They do not identify all local gravitational perturbations with that channel. They allow arbitrarily chosen measurements on the retained cell conditioned on **level data** from the others. They exclude arbitrary quantum access to other records and the environment.

## 2. What counts as leakage?

A unitary controlled by $x$ can displace a centered Gaussian quadrature with generator $G$. If $\mathrm{Var}(G)=2D_j$, tracing the pointer after $\exp(i xG)$ multiplies each coherence by the stated factor. For a centered Gaussian mode of covariance $\Sigma$ and $G=l^T\xi$ this gives $D_j=l^T\Sigma l/2$. Independent factors add their $D_j$. Equivalently average the phase $\exp(i x\sqrt{2D_j}Z)$ over a standard normal $Z$. A known deterministic diagonal phase can be undone. A response with uncalibrated chirp, recoil on the gas or noncommuting local evolution needs its own calculation.

The relevant quantity is the **unseen residual**. If a classical phase $\Theta$ is jointly Gaussian with an accessible monitor $M$ of nonzero variance, subtract $\mathrm{Cov}(\Theta,M)M/\mathrm{Var}(M)$ for centered variables. The residual is independent of $M$ with variance $\mathrm{Var}(\Theta)(1-\rho^2)$ where $\rho$ is correlation. With known common calibration this replaces $D$ by $D(1-\rho^2)$. Perfect monitoring removes this phase even when its marginal variance is large. Such a monitor is additional side information. The one-bit result below uses no such monitor.

## 3. Tightening the finite nonlinear comparison

The following improvement uses the [R596 Duhamel estimate](../Draft-R596/Nonlinear.md#4-a-cubic-remainder-and-an-unbounded-tail) with all its original hypotheses. The additional channel can be dilated by an isometry, so a state-vector norm bound survives it.

On a proper-time slab, use R596's notation $g,B,d=0.025,\Omega=320000000$, with $S$ the symplectic rescaling. Set
$$
 T=\mathrm{tr}(SS^T)=2(3.5^2+3.5^{-2})+12(1.5^2+1.5^{-2}),
 \quad W^2=T(g^2+1)/(2\Omega),\quad M^2=(gBd)^2 .
$$
In scaled coordinates $`\sqrt N\,y`$, the centered conditional Husimi Gaussian has covariance $\Sigma$ of trace at most $W^2$ and norm at most $r W^2$ where $r=3.5^2/T$. The conditional mean is a **fixed vector times the level sum**, since the quadratic force is linear in the average level. R596's moment bounds through degree six therefore dominate its contribution by a centered Gaussian in that direction with variance at most $M^2$. To see the comparison, expand the squared-norm cubed conditional on the scalar mean. The surviving even-power coefficients are nonnegative by symmetry of the centered Gaussian and the multinomial expansion.

For this dominating sum of independent Gaussians, write $\Xi$ for the covariance and $z=M^2/W^2$. Trace expansion of a rank-one update bounds
$$
 \frac{\mathrm{tr}(\Xi^2)}{(W^2+M^2)^2}\le
   \frac{r+2rz+z^2}{(1+z)^2},\qquad
 \frac{\mathrm{tr}(\Xi^3)}{(W^2+M^2)^3}\le
   \frac{r^2+3r^2z+3rz^2+z^3}{(1+z)^3}.
$$
Both ratios on the right are increasing for $z\ge0$. Substitute $z\le2\Omega(0.0064)^2d^2/T$. Denote the resulting bounds by $r_2,r_3$. The Gaussian sixth moment is $\mathrm{tr}(\Xi)^3+6\mathrm{tr}(\Xi)\mathrm{tr}(\Xi^2)+8\mathrm{tr}(\Xi^3)$ by diagonalization. Thus the pure spatial cubic norm allowance can be multiplied by
$$
 f=\sqrt{(1+6r_2+8r_3)/15}<0.458 .
$$
Leave all other allowances unchanged. Their sum is below 0.922 after multiplying the norm by $\sqrt N$. Indeed in the R596 integral take $g\le3.26$, $B\le0.0064$, $\int C\le0.0143$ and $\int |H_{aa}|\le0.000373$. The integrated bounds for $|H_{aaa}|$ and $`\|H_{yaa}\|`$ follow by multiplying the last bound by $6(2.69)(25/64)/4.46^2$ and $3(2.24)/4.46$, respectively. Include the original tail allowance 0.001. The total is now bounded by $8f+(1-f)0.922<4.2$. In particular

```math
 \|\Psi-\Psi_2\|<4.2/\sqrt N .
```

## 4. A measurement that reads the first error mode

Use $X=\mathrm{diag}(x)$, $\nu=\mathbb E x^2$, $m_k=\mathbb E x^k$. Let $r_j$ be the unit waveform with entries $\sqrt{p_x}\exp(-i\Omega S_j x)$, and $w_j=Xr_j/\sqrt\nu$. Let the matrix of waveform columns have polar isometry $Q$, with columns $q_j$. The R595 overlap bounds imply $`\|q_j-r_j\|\le2\cdot10^{-12}`$ and $`\|QQ^\dagger-\sum_j r_jr_j^\dagger\|\le2\cdot10^{-12}`$. Use
$$
 u_j=(I-QQ^\dagger)w_j,\quad U_0=[u_j],\quad G=U_0^\dagger U_0 .
$$
These are the parts of the first-order phase disturbance orthogonal to the ordinary records. They still help distinguish the gas.

The [script](localenv.py) supplies two rational matrices, so no numerical optimization is needed for the following inequalities. Cases are ordered $-1,-1/2,-1/3,0,1/2,1$. Compute $A_{ij}=-i\langle r_i,w_j\rangle$ by the R595 sine enclosure, and $W_{ij}=\langle w_i,w_j\rangle$ by cosine. The symmetric offset law makes both matrices real. Enclose $G$ by $W-A^T A$ with an entrywise allowance $5\cdot10^{-12}$.

**Construction.** The six-by-six matrix $H$ printed in the code approximates $G^{-1/2}$. Put $`b_j=(U_0 H)_j`$ and $s_0=1.0000001$. Use the six effects
$$
 E_j=|q_j\rangle\langle q_j|+|b_j\rangle\langle b_j|/s_0 .
$$
The row norm check $`\|H^T G H\|_\infty<s_0`$ ensures that their sum is at most identity. Count unused probability as failure. For $B_j=\sqrt{I-E_j}$, interval evaluation gives

```math
 \|B_j w_j\|^2\le 1-|(GH)_{jj}|^2/s_0<0.373 .
```

The exact polar columns here use the actual calibrated actions. Replacing them everywhere by the R595 interval midpoints is also allowed. With the actual columns the original $2\cdot10^{-12}$ polar allowance suffices. With midpoint columns each changes relative to the actual waveform by at most $3\cdot10^{-12}$, and the Gram padding above must cover the projection change as well. In either case the $5\cdot10^{-12}$ allowance holds since the midpoint waveform perturbation has operator norm below $\sqrt6\cdot 1.5\cdot10^{-13}$ from the R595 interval widths, and the projection of the midpoint matrix differs from its column outer-product sum by at most $2\cdot10^{-12}$.

**Obstruction.** Now let $E_j$ be any positive effects summing to at most identity. For the triple $J=(-1/2,-1/3,1)$ use the three-by-three positive matrix $L$ called B in the script and $k=(\sum_{j\in J}1/L_{jj})^{-1}$. Use prior weights $\pi_j=k/L_{jj}$ on this triple. Cauchy–Schwarz gives $kL^{-1}\ge\pi_j e_je_j^T$. Thus $k U_J L^{-1} U_J^\dagger$ dominates every $\pi_j u_j u_j^\dagger$ with $U_J$ restricted to these three columns. Taking traces against the effects gives

```math
 \sum_{j\in J}\pi_j\|\sqrt{E_j}u_j\|^2
 \le k\,\mathrm{tr}(L^{-1} G_{JJ})<0.652.
```

Further, $\sum_{j\in J}\pi_j\sum_i|\langle q_i,w_j\rangle|<0.57$ by interval evaluation. If $`\|B_i r_i\|\le\epsilon`$ for all $i$, then $`\|\sqrt{E_j}q_i\|\le\epsilon+2\cdot10^{-12}`$ for $i\ne j$. The same-label coefficient $|\langle q_j,w_j\rangle|$ is at most $2\cdot10^{-12}$ by centering. Using $a^2-b^2\le2|a-b|$ for norms bounded by one gives

```math
 \sum_{j\in J}\pi_j\|B_j w_j\|^2
 \ge 1-0.652-2\cdot0.57(\epsilon+2\cdot10^{-12})-4\cdot10^{-12}.
```

## 5. Why any isolated cell loses more often

Suppose all nonlinear errors are at most $841/N$. The error amplitudes for the quadratic comparison are then at most $33.2/\sqrt N$ by section 3. For label $j$ the isolated quadratic state is the mixture of

```math
 \psi(T)=e^{i\Lambda_j X^2/N+i TX}r_j,\quad
 T=\sqrt{2(C_j/N+D_j)}\,G_0+2\Lambda_j Y_0/N ,
```

where $G_0$ is a standard normal and $Y_0$ is the independent sum of the other $N-1$ centered levels. Use $C_j<504$ and $51027<\Lambda_j<51041$ from [R596](../Draft-R596/bounds.txt). Write $s^2=\mathbb E T^2$. Then $s\sqrt{\nu N}>61.5$, $\mathbb E T^4\le3s^4$, and $Ns^2\le2(504+100000)+4(51041)^2\nu$.

Project the mixture amplitudes onto $1,T/s$ as in [R596](../Draft-R596/Readout.md#2-two-components-a-local-measurement-must-distinguish). The constant projection differs from $r_j$ by at most $(s^2/2+\Lambda_j/N)\sqrt{m_4}<3100/N$. The second projection divided by $is\sqrt\nu$ differs from $w_j$ by at most $(s^2/2+\Lambda_j/N)\sqrt{m_6/\nu}<7400/N$. Thus

```math
 \|B_jr_j\|\le33.2/1000+0.0031,\qquad
 \|B_jw_j\|\le33.2/61.5+0.0074 .
```

Section 4 forces weighted squared failure above 0.3066 and the second bound forces it below 0.2995. This is impossible. No data-processing argument with a common dephaser was required, so label-dependent local strengths in the stated range are covered.

## 6. The one-bit protocol

Write $Z=Y_0/\sqrt{(N-1)\nu}$, $S=\mathrm{sign}(Z)$ with a fair tie. Send $S$ and apply

```math
 \exp\!\left[-i\,51034\left(X^2+2X\sqrt{(N-1)\nu}\cdot0.8 S\right)/N\right].
```

Then use the explicit effects of section 4. The conditional level probabilities are independent of the gas label, and performing a controlled phase before discarding the other levels gives the same state as this classical protocol.

We need $\mathbb E|Z|>0.796$ at finite size. Put $n=N-1$. At $0\le t\le650$ each single-level argument $t x/\sqrt{n\nu}$ has magnitude below 1.5. From the fourth-degree cosine upper polynomial and the third-degree lower polynomial for $e^{-u}$ with $u=t^2/(2n)$,
$$
 0\le \mathbb E\cos(t x/\sqrt{n\nu})\le e^{-t^2/(2n)} .
$$
The needed coefficient inequality is $m_4/(24\nu^2)<1/8-650^2/(48n)$. Independence and symmetry give the same comparison for $Z$ against the standard normal on this interval. Use

```math
 \mathbb E|Z|=\frac2\pi\int_0^\infty (1-\mathbb E\cos tZ)\,\frac{dt}{t^2}
 \ge \sqrt{2/\pi}-\frac{2}{650\pi} .
```

For the identity, substitute $t|Z|$ in the nonnegative integral and integrate by parts. The remaining sine integral follows by inserting $e^{-\epsilon t}$, integrating in the frequency to obtain $\arctan(1/\epsilon)$, then using the uniform Dirichlet tail bound.

The corrected linear phase has the form $T'/\sqrt N$ where

```math
 T'=a_j(Z-b_j S)+\sqrt{2(C_j+ND_j)}\,G_0,\quad
 a_j=2\Lambda_j\sqrt{\nu(1-1/N)},\quad b_j=0.8\cdot51034/\Lambda_j .
```

Use $0.799\le b_j\le0.801$ and $e_k=\mathbb E|Z-b_jS|^k$. The second moment is at most $1+0.801^2-2\cdot0.801\cdot0.796$. For $k=4,6$ use
$$
 e_k\le0.801^k+\frac{4k^k}{(k+2)^{k+2}}\frac{(k+1)!!}{0.799^2}.
$$
For $z\ge b$ maximize $(z-b)^k/z^{k+2}$ at $(k+2)b/2$. The moment bound $\mathbb E Z^{k+2}\le(k+1)!!$ follows from $m_4<3\nu^2$, $x^2<5\nu$ and expansion of independent symmetric sums. The script uses these bounds and Gaussian addition to bound $M_k=\mathbb E (T')^k$.

Temporarily drop the residual phase $(\Lambda_j-51034)X^2/N$, which costs at most $7\sqrt{m_4}/N$ in norm. By symmetry the sine and cosine contributions to the error are orthogonal in expectation. In units of $1/\sqrt N$ their norm bounds are

```math
 o=\sqrt{0.373\,\nu M_2}+\frac{\sqrt{M_6 m_6}}{6N},\qquad
 e=0.03+\frac{\sqrt{M_4 m_4}}{2\sqrt N}.
```

Indeed $|\sin u-u|\le|u|^3/6$ and $|1-\cos u|\le u^2/2$. The linear term uses the derivative effect from section 4. The constant term includes $3\cdot10^{-12}\sqrt N\le0.03$. Restore the residual phase and the nonlinear comparison. The squared scaled error obeys
$$
 N P_{\mathrm{one}}\le
 \left(\sqrt{o^2+e^2}+7\sqrt{m_4/N}+4.2\right)^2<800 ,
$$
and is below 744 at zero added leakage. The unused outcome may be assigned to any label.

For the last two rows of the table, repeat the [R596 binning bound](../Draft-R596/Message.md#1-one-formula-for-any-binning) with $C_j$ replaced by $C_j+ND_j$, since the two independent Gaussian factors multiply. For $d=N\max_jD_j$ the upper bound on $N$ times each failure is
$$
 \left(\sqrt{2(504+d)\nu+4\nu^2(7+51034\sqrt\epsilon)^2+49m_4/10^6}
 +4.2+0.03\right)^2 .
$$
Take $\epsilon=0.01342$ for four bits and zero for the exact sum. This uses the original polar decoder.

## 7. A sharp scaling threshold for an inaccessible leak

Now allow the receiver to know **every spectator level**, and to choose a different measurement for every string. Let $R_N$ be its optimal worst error. Let $R_\Phi$ be the optimal worst error for the six ideal vectors $r_j$ each passed through the dephasing channel $\Phi_{D_j}$. The latter experiment has no auxiliary message. In the ideal comparison supplying a spectator string independent of the state just randomizes the POVM, so the optimum is unchanged.

Apply the exact-sum correction first, without restricting the allowed measurements. The conditional retained state before extra leakage has average infidelity to the ideal vector bounded by the corrected R596 waveform error. For any effect, the difference in square roots of its two probabilities is at most the square root of that infidelity. To verify this, purify the two states with inner product equal to the square root of their fidelity. Decompose one vector along the other and apply the contractive square root of the effect, then interchange them. Pull dephasing into the effect. Take the root mean square over strings by the triangle inequality, then the maximum over labels and minimum over measurements. This gives
$$
 |\sqrt{R_N}-\sqrt{R_\Phi}|\le9.6/\sqrt N
$$
for the nominal apparatus at $N\ge10^4$. The R596 figure 9.6 is for the ideal target before adding polar error. For the exact orthogonal apparatus the right side is $O(N^{-1/2})$ by the [nonlinear projection estimate](../Draft-R596/Limit.md#4-projection-onto-one-record). The same conclusion about the limiting floor follows for coarser level messages, by ignoring the message for an upper bound and using the uncorrected waveform estimate.

Here are quantitative ideal-channel lower bounds. For common $D$ let $d=\min(D,1)$. Monotonicity under additional common dephasing reduces the lower bound to $d$. For $d>0$,
$$
 R_\Phi>0.00038d\quad\text{(nominal)},\qquad
 R_\Phi>0.00016d\quad\text{(exact)} .
$$
Use the positive expansion
$$
 \Phi_d(|r_j\rangle\langle r_j|)
  =\sum_{k\ge0}\frac{(2d)^k}{k!}
  |X^k e^{-dX^2}r_j\rangle\langle X^k e^{-dX^2}r_j| .
$$
If all errors are at most $cd$, the first two terms force

```math
 \|B_j r_j\|\le\sqrt c+\sqrt{m_4},\qquad
 \|B_j w_j\|\le\sqrt{c/(2\nu)}+\sqrt{m_6/\nu}.
```

The triple obstruction in section 4 contradicts these inequalities for $c=0.00038$. For the exact code, the R595 combined weights change by at most 0.002145 each. Use the two overlaps $|\langle r_i,w_j\rangle|$ at $j=-1/3$, $i=-1/2,+1$. Each is at most $`\|\sqrt{E_i}w_j\|+\|B_i r_i\|`$ by Cauchy–Schwarz applied to the two effects $E_i,I-E_i$. Summing the forced squared contributions to $`\|B_j w_j\|^2`$ contradicts the upper bound at $c=0.00016$. The [transcript](localenv.txt) gives the numerical contradictions.

For unequal strengths $`0<d=\max_jD_j\le1`$, both codes obey $R_\Phi>2\cdot10^{-8}d$. Apply the second inequality to a maximizing label and the first to all labels. Every $w_j$ has some different $r_i$ with overlap above 0.0083 even under all the allowed weight shifts. This single overlap already contradicts the inequalities for $c=2\cdot10^{-8}$.

If the largest $D_j$ stays bounded away from zero on a subsequence, the ideal-channel risk also stays positive. The dephased density for that label has full support. Indeed the integral of squared trigonometric-polynomial amplitudes against a strictly positive Gaussian density can vanish only for the zero polynomial, since the occupied levels are distinct and every weight is positive. As $D_j\to\infty$ the state tends to the positive population diagonal. Compactness therefore supplies a uniform positive minimum eigenvalue for this label. Near-unit success would force its effect to approach identity, contradicting the other labels.

For exact orthogonal weights an upper bound $R_\Phi\le2\nu \max_jD_j$ follows by projecting onto each original vector and using $1-e^{-u}\le u$. Consequently
$$
 R_N\to0\quad\Longleftrightarrow\quad\max_j D_j\to0,\qquad
 R_N=O(1/N)\quad\Longleftrightarrow\quad\max_jD_j=O(1/N).
$$
These scaling equivalences also hold when the receiver gets a coarsening or even no spectator message. This uses the uncorrected $O(1/N)$ baseline for the upper bound. Communication changes the coefficient. Nominal waveforms can have a very small fixed overlap of their own, so these exact asymptotic equivalences use the orthogonal apparatus.

## 8. A fixed floor and a strict gain can coexist

Consider common leakage $D$ fixed as $N$ grows. Denote the best unassisted worst error by $P_0(N,D)$ and the best error assisted by the sign bit by $P_1(N,D)$. The following stronger comparison uses a different decoder from section 6.

```math
 \liminf N[P_0(N,D)-P_1(N,D)]>
 \begin{cases}
 0.5 &\text{nominal},\quad 0\le D\le10^{-4},\\
 0.08 &\text{exact},\quad 0\le D\le10^{-7}.
 \end{cases}
```

Use an optimal isolated POVM, preceded by the sign correction of section 6 **omitting** the quadratic term $X^2$. For each label the resulting change of the one-cell density before the common dephaser is
$$
 \rho_{1,j}-\rho_{0,j}
  =\frac{k_j}{2N}[X,[X,|r_j\rangle\langle r_j|]]+o(1/N),
$$
$$
 k_j=4\nu\left[2\Lambda_j t b\sqrt{2/\pi}-t^2 b^2\right],\qquad
 t=51034,\quad b=0.8 .
$$
To see the sign, the conditional linear phase was $2\Lambda_jY_0/N$ and the correction subtracts $2tbS\sqrt{(N-1)\nu}/N$. Symmetry removes the linear average. The decrease of the phase variance is $k_j/N+o(1/N)$ by the central limit theorem with bounded second moments, so $\mathbb E|Z|\to\sqrt{2/\pi}$. Expanding the tangent channel through second order gives the displayed expression. Gaussian damping and the unchanged quadratic phase differ from unity by $O(1/N)$ and multiply the same difference.

For the nonlinear transfer, the density difference on a fixed pair $x,x'$ includes the sign-correction factor minus one, uniformly $O(N^{-1/2})$. In the conditional packet inner product, replacing the exact packets by the quadratic packets costs $O(1/N)$ in mean absolute error. By [the R596 expansion](../Draft-R596/Limit.md#3-why-the-leading-error-survives-the-full-square-root), subtract unity first, writing the overlap minus one as the inner product of one packet with the **difference** of the two packets. The single packet factor changes by $O(N^{-1/2})$ in root mean square, while the difference of the quadratic packets is $O(N^{-1/2})$ there. The difference of the cubic corrections including their prefactor is $O(1/N)$ by the polynomial derivative estimate and the two arguments separated by $O(N^{-1/2})$. The remaining terms are $O(1/N)$ in root mean square. Thus the nonlinear error on the density **difference** is $O(N^{-3/2})$. Finite dimension makes the little-oh uniform over POVMs.

Set $F_j=\Phi_D(I-E_j)$ for the optimal isolated measurement. Before correction the error converges to $\langle r_j,F_j r_j\rangle$ up to a vanishing difference, uniformly over measurements. Projecting onto the polar waveforms already gives

```math
 \|\sqrt{F_j}r_j\|\le\epsilon+o(1),\qquad
 \epsilon=\sqrt{2\nu D}+3\cdot10^{-12}.
```

The common channel preserves positivity and identity. Therefore, with $s$ a uniform lower bound on the largest different-label overlap of each $w_j$, the argument of section 7 gives $`\|\sqrt{F_j}w_j\|\ge s-\epsilon-o(1)`$. The decrease of error for every label is at least

```math
 \frac{k_j}{N}\left[\nu(s-\epsilon)^2-\sqrt{m_4}\,\epsilon\right]+o(1/N)
```

by expanding the double commutator and using Cauchy–Schwarz. With $s=0.03$ nominal or $s=0.0083$ exact, the stated bounds follow. These are asymptotic gains in absolute error. A fixed positive floor rules out a limiting improvement by a fixed factor.

## 9. What a local mode calculation must supply

For a linear Gaussian bath with dimensionless commutator matrix $J$, suppose the sector unitary after a common motion is $e^{i\chi(x,\mathbf b)}e^{-i(V_{\mathbf b}+xL)^T\xi}$ for spectator levels $\mathbf b$. Tracing it at fixed $\mathbf b$ gives $D=L^T\Sigma L/2$ and the phase difference
$$
 \chi(x,\mathbf b)-\chi(x',\mathbf b)
  +\tfrac12(x-x') V_{\mathbf b}^T J L .
$$
The last term follows from the Weyl product law. A known phase may require access to many spectator levels to correct. The sign-only theorem requires the factorized extra channel in section 1. One cannot insert a local variance into the theorem while silently discarding a new conditional phase. Independent local tags can incur a nonzero floor even when the joint stress average is arbitrarily sharp. Determining the actual residual after allowed measurements, and whether such a bath follows from gravity and material dynamics, requires additional physics.
