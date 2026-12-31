# What does ordinary energy conservation charge for a witness?

**Bounded Observer R537 · Paper proof and finite replay**  
[Python](energy.py) · [Transcript](energy.txt)

Energies $0$ and $3$ acquire the same phase at all three ages of R536. A closed device conserving ordinary energy must account for the three-unit difference. That difference is enough to change the maximum probability of two perfect records from $9/10$ to zero for the negative source, even given unlimited work in energy eigenstates.

The missing resource can carry **zero information about which of the three ages occurred**. A coherent superposition on energies $0,3,6$ suffices for a positive chance of three perfect records. At this minimum energy range, the best rates for the two source signs are $1233/2258$ and $63423/66970$. A finite resource also imposes a sharp joint limit on repeated use.

## Physical question and assumptions

Work in finite dimension with $\hbar=1$. Source and record each have energies $0,1,2$ in units of one gap. For $n=0,1,2$, put $\omega=\exp(-2\pi i/3)$ and

```math
 x_n=\sum_{i=0}^2\sqrt{\mu_i}\,\omega^{ni}|i\rangle,\qquad
 y_n=\sum_{i=0}^2\sqrt{\nu_i}\,\omega^{ni}|i\rangle,\qquad Y_n=y_n^{\otimes k}.
```

Use $\mu^-=(2,5,5)/12$, $\mu^+=(6,3,3)/12$ and $\nu=(7,1,1)/9$. Let $B_j$ be the probability of ordinary energy $j$ in $Y_n$. Its generating polynomial is $B(z)=((7+z+z^2)/9)^k$. In particular every energy $0$ through $2k$ occurs. A different assignment of energies to the three phases defines a different problem.

* The device receives one $x_n$ and no age label. Its other inputs are fixed independently of $n$. We maximize mean success $p$ under a uniform age. On each successful age the retained output must be exactly $Y_n$. Arbitrary rejection by age is permitted, even success at just one age.
* The transformation preserves each eigenspace of the additive free Hamiltonian $H_0$. The success flag commutes with $H_0$. One may keep all failure records and other systems coherently. Arbitrary finite degeneracy, invariant blank registers and work in energy eigenstates are allowed. A stationary work mixture is covered by conditioning on its pure energy components. Positivity forces exactness for each component of nonzero successful weight.
* A separate pure auxiliary, called the battery, may superpose energies within a span $W$. Count **all** supplied coherence apart from the specified sources here. The state may be consumed. For a mixed auxiliary supported in the same interval, a pure decomposition gives the same upper bounds, and a pure state attains the optimum. Energy offsets paid for by stationary work have no effect on $W$. No thermal or mean-work optimum is claimed.

Only a phase convention is needed to state the pure-state task. Simultaneously translating every input translates the output. An ideal laboratory score against $Y_n$ presumes a matching phase standard for the grader. A closed relative comparison with a finite grader is a separate test.

The use of energy support and mixtures of energy shifts builds on [Gour and Spekkens on quantum reference frames](https://arxiv.org/abs/0711.0043) and the pure-state symmetry framework of [Marvian and Spekkens](https://arxiv.org/abs/1104.0018). For related limits on reusing coherence see [Lostaglio and Müller](https://arxiv.org/abs/1812.08214). The arguments here resolve both the three discrete input labels and the actual additive energy. No priority claim is made.

## 1. Exact finite battery test

Set $N=1+\lfloor W/3\rfloor$. The optimum is attained on a pure ladder $\sum_{\ell=0}^{N-1}\sqrt{w_\ell}|3\ell\rangle$. Its density matrix is unchanged by an age step. It is a phase reference for finer time translations. Write $`*`$ for ordinary convolution with zero extension.

```math
\boxed{
 P_N=\max\sum_{e=0}^{3N-1-2k} r_e,\qquad
 (B*r)_{3\ell+i}\le\mu_i w_\ell,\qquad
 w_\ell,r_e\ge0,\quad \sum_\ell w_\ell=1 .
}
```

Here $`0\le\ell<N`$ and $i=0,1,2$. An empty list of residual energies gives zero. Fixing the ladder probabilities $w$ in the test also yields the optimum for that particular pure ladder. For a general pure battery, each occupied class of energies differing by multiples of three has its own test with its actual weights. The optima add when these weights are left unnormalized.

**Proof of necessity.** Write the successful vector as $Y_n\otimes f_n$ by purity, taking $f_n=0$ on a rejected age. Its squared residual norm is the age-specific success probability. Write $f_n=\sum_{h=0}^2\omega^{nh}f_h^{\rm F}$ using the Fourier transform with forward factor $1/3$. Then $`\sum_h\|f_h^{\rm F}\|^2=p`$. Let $\Pi_e$ select residual energy $e$ and let $b_d$ be the input auxiliary probability at energy $d$, after absorbing any constant work offset.

Resolve the vectors at **both** total energy $E$ and input Fourier index $i$. On the input this singles out source energy $i$ and auxiliary energy $E-i$. On success target components of different energies $j$ are orthogonal, including when they have the same residue modulo three. Each fixed $j$ selects a unique residual Fourier index. The successful map is a contraction in each energy space, hence

```math
 \sum_{j=0}^{2k} B_j\|\Pi_{E-j} f^{\rm F}_{(i-j)\bmod 3}\|^2
 \ \le\ \mu_i b_{E-i}.
```

This argument allows coherent combinations within every degenerate eigenspace, with no premise that the residual is stationary or the probabilities are equal. In particular a device that selects one age still has to obey every inequality.

Group the battery energies into classes $a+3\mathbb Z$. In one class take $a$ to be the lowest occupied energy. Put $E=a+3\ell+i$, $w_\ell=b_{a+3\ell}$ and $`r_e=\|\Pi_{a+e}f^{\rm F}_{e\bmod 3}\|^2`$. The last inequality is precisely the convolution bound. Every residual component at energy $u$ and Fourier index $h$ belongs to the unique class of $u-h$ modulo three. Unoccupied classes contribute zero. The two nonzero ends of $B$ force the displayed support for $r$. Each class fits in $N$ positions, allowing zero weights in gaps. Homogeneity bounds the sum of all class optima by $P_N$. This splitting works also for nonintegral battery energies.

**Attainment.** For one class choose the residual $`\sum_e \sqrt{r_e}\,\omega^{ne}|a+e\rangle`$. The desired successful vector at $E=a+3\ell+i$ is a fixed vector times $\omega^{ni}$, with squared length $`(B*r)_{3\ell+i}`$. Add a failure vector in that energy space with the same age phase and the missing squared norm. Map each occupied input direction to this completed vector divided by $\sqrt{\mu_i w_\ell}$. The directions have distinct energies. For multiple classes tag the outputs by orthogonal invariant class labels, which also handle coincident total energies. The map is isometric and preserves energy, so can be completed within energy spaces. The target factors out of the successful vector across all classes. Every age has the same success probability. One class alone therefore attains the width optimum.

A pure ladder and its energy-dephased mixture have identical energy histograms. Dephasing leaves only stationary work and gives zero exact success for $k\ge2$. Neither extra degeneracy nor paying more energy in a definite amount restores the missing coherence.

## 2. A closed interaction and its return

Use orthogonal ready and output spaces, each with the specified bare energies. Let $V$ be the completed isometry just constructed from the occupied ready directions into the output, extended by zero elsewhere. A single time-independent Hamiltonian suffices on these spaces,

$$
 H=H_0+K,\qquad K=(V+V^\dagger)/4,\qquad [H_0,K]=0.
$$

For a prepared input vector $x$, evolution gives $e^{-itH_0}(\cos(t/4)x-i\sin(t/4)Vx)$. At time $2\pi$ the ladder construction with integer energies gives the desired output up to phase. Even at intermediate times the success probability is $p\sin^2(t/4)$ and the successful target has simply undergone its own free evolution. The input phases across energy spaces survive. At $4\pi$ the ready state returns up to sign, erasing the records.

This interaction generates a conversion and a return under one law. It presupposes the initial resources, the engineered couplings and the choice of which event to read. It gives neither a latch for permanent storage nor a supply of fresh inputs.

## 3. Capacity for independent uses

Suppose $m$ fresh source ages can vary **independently** and success requires retaining $k$ perfect records for each age simultaneously. A joint operation is allowed. The flags can remain coherent until a final invariant success projection. Set $d=\lfloor 2k/3\rfloor$. Then

$$
 \boxed{\quad p_{\rm joint}>0\ \text{is possible at width }W
             \quad\Longleftrightarrow\quad W\ge 3md .\quad}
$$

The lower bound even holds for a device permitted to succeed only on one age tuple. For $k=2$ it costs three gap units per retained group. For $k=3$ it costs six. Counting only the change of energy range from $2$ to $2k$ would give a weaker answer.

**Necessity.** Repeat the Fourier argument on the $m$ independent indices. If any tuple succeeds, some residual Fourier component with index vector $`h\in\{0,1,2\}^m`$ at energy $u$ is nonzero. For every vector of target energies $`j_s\in\{0,\ldots,2k\}`$, each target component has positive weight. The term it contributes cannot cancel since different target energy tuples are orthogonal. In the corresponding input mode $i_s=(j_s+h_s)\bmod 3$ the battery must therefore contain energy

$$
 u+\sum_s(j_s-i_s)
  =u-\sum_s h_s+3\sum_s \left\lfloor\frac{j_s+h_s}{3}\right\rfloor .
$$

These required energies contain at least $md+1$ consecutive positions at spacing three. They come from a single nonzero residual component, so averaging over stationary work does not fill the gaps. The proof uses only the final successful contraction, also covering coherent intermediate branches. If all the groups share one age, the independent Fourier indices are unavailable and this repeated-use argument need not apply.

**Attainment in sequence.** Start with the uniform pure ladder on $md+1$ positions. With $n>d$ positions remaining, use the finite test with $w_\ell=1/n$ and residual weights $r_{3\ell}=c/n$ for $`0\le\ell<n-d`$, zero otherwise, where

$$
 c=\min_{i=0,1,2}\frac{\mu_i}{\sum_{j\equiv i\pmod3} B_j}>0 .
$$

The energy support fits since $2k\le3d+2$. The convolution demands at most the indicated residue sums times $c/n$. Success leaves the uniform pure ladder on $n-d$ positions, independent of the age, and the $k$ records. The product of the success rates is $c^m/(md+1)$. This proves positivity at the minimum width. It need not be the best rate. Composing the operations with invariant coherent flags gives one energy-preserving isometry, which can itself be put into the interaction of Section 2.

Even for one age and one successful group, returning the entire finite pure battery unchanged is impossible for $k\ge2$. Its purity would factor it from all other outputs. A successful vector would require an energy span at least $W_{\rm used}+2k$, where $W_{\rm used}$ is the actual occupied input battery span. The input spans only $W_{\rm used}+2$. The claim concerns retained pure products. Allowing old records to disappear at the return changes the question.

## 4. How much of the cyclic rate survives?

Let $t=(2/3)^k$, $b=(1-t)/3$. The phase probabilities of $B$ folded modulo three are $(b+t,b,b)$. If $\rho_i=\sum_{e\equiv i}r_e$, summing each set of inequalities in Section 1 gives $bp+t\rho_i\le\mu_i$. This recovers the R536 optimum $`p_*=\min(1,\min_i\mu_i/b)`$ when only the folded constraints matter. The remaining capacity after reserving $bp$ in every mode can accommodate $t\rho$ exactly when these bounds hold and $p\le1$.

**For each sign, $k\ge2$ and finite $N$, one has $`P_N<p_*`$, while $`P_N\to p_*`$ as $N\to\infty$.**

* For the negative source, equality forces $\rho_0=0$ and every energy with residue zero to saturate its battery bound. In the first occupied battery block the energy with residue zero has no demand, since earlier residual entries vanish and its own entry is zero. This contradicts saturation.
* For the positive source, equality saturates both residues one and two. This follows from $`p_*=1`$ or from the two equal smallest source weights. In the last occupied block, let $E$ be its highest energy. Then $`(B*r)_{E-1}=(B*r)_E>0`$. Yet at the upper edge of the convolution the penultimate coefficient is at least $k$ times the last, since $B_{2k-1}=kB_{2k}$.
* For convergence, choose folded residual masses $\rho$ attaining $`p_*`$. Take the uniform pure ladder with $N$ positions and place $r_{3\ell+i}=\rho_i/N$ on the first $\max(0,N-\lceil 2k/3\rceil)$ complete residual blocks. Every convolution term fits under the folded demand divided by $N$. This achieves at least $`p_*\max(0,1-\lceil 2k/3\rceil/N)`$.

For $k=N=3$, the exact witnesses below are probabilities within the pure ladder and unnormalized residual masses. The final column gives prices $y_E$ on energies $0,\ldots,8$.

| Source | Success | $w$ | $r$ | $y$ |
|---|---:|---|---|---|
| Negative | $1233/2258$ | $(33614,54488,3347)/91449$ | $(294,609,330)/2258$ | $(74331,15552,27216,181251,0,0,181251,0,0)/55321$ |
| Positive | $63423/66970$ | $(29022,4366,97)/33485$ | $(59778,3645,0)/66970$ | $(0,0,126846,1458,123930,0,63423,0,0)/33485$ |

The prices prove optimality by multiplying the constraints in Section 1. They are nonnegative, $\sum_j B_j y_{j+e}\ge1$ for every allowed residual energy, and $\sum_i\mu_i y_{3\ell+i}\le p$ in each battery block. Thus no choice of ladder probabilities can beat the stated $p$.

## 5. Full acceptance with stationary work

How close can the device come if it has no coherent auxiliary and keeps every trial? Use the ideal joint projection on the calibrated $Y_n$ as a mathematical score. Approximate outputs may be correlated. The optimal squared fidelity is

```math
 \boxed{
 F=\max_{q}\left(\sum_{i=0}^2\sqrt{\mu_i(B*q)_i}\right)^2
 }
```

over probability vectors $q$ on residual energy shifts $-2k,\ldots,2$. Negative shifts are paid by work in an energy eigenstate. The following values are attained or bracketed using nonnegative shifts alone for the lower bound.

| Records | Negative source | Positive source |
|---:|---:|---:|
| 2 | $9457/11664\approx0.810785322$ | $0.946743667$ |
| 3 | $0.779202219$ | $0.901706353$ |

The R536 ideal unconstrained negative-source scores at the same two sizes were about $0.999408$ and $0.992783$. A restriction on the implementing device can therefore have a sizable effect even when exact products are replaced by a continuous score.

**Proof.** Condition on a pure energy component of the work, subtract its energy as a constant and take age zero. The output is a pure vector including the environment, of squared weights $\mu_i$ in total energies $i$. The square root of its joint fidelity is its maximum absolute overlap with $Y_0\otimes f$ over unit residual vectors. If $f$ has energy probabilities $q$, the comparison vector has squared total weights $`v_i=(B*q)_i`$. Cauchy–Schwarz within each energy gives the displayed upper bound. Shifts outside the stated interval only waste probability. A maximizing $q$ has $v_i>0$ for all three $i$, since adding a small amount of shift zero would improve any missing term at square-root order. Align each output component with the corresponding comparison component and scale it to norm $\sqrt{\mu_i}$. The resulting isometry realizes that overlap. Ordinary time covariance gives the same fidelity at every age. Mixing stationary work cannot improve the bound.

For certification, arbitrary positive weights $a_i$ give the upper bound

$$
 F\le \left(\sum_i \frac{\mu_i}{a_i}\right)
       \max_e\sum_i a_i B_{i-e}
$$

by weighted Cauchy–Schwarz. For the negative pair use $q=(12005,10682,473)/23160$ at shifts $0,1,2$ and $a=(1944/2401,405/343,81/49)$. The two bounds meet exactly. The transcript encloses each of the four optima between rational endpoints separated by $10^{-12}$.

## 6. An exact cost curve for the negative pair

For a concrete size estimate, the least widths to obtain exact negative pairs with success at least $0.80$, $0.89$, $0.899$ and $0.8999$ are respectively $15$, $51$, $96$ and $144$. The ceiling $0.90$ stays out of reach for every finite width. Here is a recurrence that gives the whole curve without a solver.

Take $N\ge2$, $L=N-2$. Set $\alpha_L=1/49$, $\beta_L=0$ and both sequences to zero beyond $L$. Working backwards for $j=L-1,\ldots,0$, define

```math
\begin{aligned}
 49\beta_j&=1+20\alpha_{j+1}+33\beta_{j+1}
                         +\tfrac52(\alpha_{j+2}+\beta_{j+2}),\\
 49\alpha_j&=1+\tfrac{71}{2}\alpha_{j+1}+\tfrac{73}{2}\beta_{j+1}-14\beta_j,\\
 C_j&=1+\tfrac{217}{2}\alpha_j+\tfrac{215}{2}\beta_j
                   +4\alpha_{j+1}+5\beta_{j+1}.
\end{aligned}
```

Use the $C_j$ formula at $j=L$ as well. Then

$$
 \boxed{P_N=\frac{27C_0}{30C_0+72}.}
$$

For example $P_2=135/262$. To see why the recurrence works, set $`G=(49,14,15,2,1)*r`$, so $`G=81(B*r)`$. Write $(u_j,v_j,z_j)=(r_{3j},r_{3j+1},r_{3j+2})$, with all out-of-range entries zero. In particular $z_L=0$. Define $X_j=(27/2)w_j$ and $\delta_j=X_j-G_{3j}\ge0$. Summing the zero-residue coefficients gives

$$
 27/2=15p+36\sum_j u_j+\sum_j\delta_j .
$$

The other capacities $G_{3j+1},G_{3j+2}\le(5/2)X_j$ become

```math
\begin{aligned}
49v_j &\le A_j =
 \tfrac{217}{2}u_j+4u_{j-1}+\tfrac{71}{2}v_{j-1}
        +20z_{j-1}+\tfrac52(z_{j-2}+\delta_j),\\
14v_j+49z_j &\le D_j =
 \tfrac{215}{2}u_j+5u_{j-1}+\tfrac{73}{2}v_{j-1}
        +33z_{j-1}+\tfrac52(z_{j-2}+\delta_j).
\end{aligned}
```

The multipliers $\alpha_j,\beta_j$ are nonnegative and increase as one goes backwards. Here are details to check the signs. Write $S_j=\alpha_j+\beta_j$. Substitution yields

```math
\begin{aligned}
49\alpha_j &=5/7+(417/14)\alpha_{j+1}+(379/14)\beta_{j+1}-(5/7)S_{j+2},\\
49S_j &=12/7+(697/14)\alpha_{j+1}+(841/14)\beta_{j+1}+(25/14)S_{j+2}.
\end{aligned}
```

The first backward step increases both components and gives $S_{L-1}-S_L\ge S_L-S_{L+1}$. For subsequent steps take backward differences in these two lines and the equation for $\beta$. If the two preceding component increments are nonnegative and the more recent sum increment is the larger, the negative term in the first line is covered by the two positive terms. The second line increases the sum increment by a factor at least $697/686>1$. This proves the induction, including growth sufficient for exponential convergence of $P_N$.

Multiply the two capacities by $\alpha_j,\beta_j$ for $0\le j\le L$ and sum. By construction each allowed $v_j$ and $z_j$ has net coefficient one on the left. Adding $\sum_j u_j$ yields

$$
 p\le\sum_{j=0}^{L} C_j u_j+\tfrac52\sum_{j=0}^{L}S_j\delta_j
 \le C_0\left(\sum_j u_j+\frac1{36}\sum_j\delta_j\right)
$$

because $C_0\ge C_j\ge90 S_j$. Combining with the zero-residue identity proves the upper bound.

To attain it, work initially without normalization. Set $u_0=1$, all other $u_j=0$ and all $\delta_j=0$. Solve forward with $v_j=A_j/49$ through $j=L$ and $z_j=(D_j-14v_j)/49$ for $`j<L`$. These are nonnegative since $D_j\ge(2/7)A_j$ term by term. The omitted second inequality at $j=L$ holds for the same reason, and both inequalities in the last battery block $j=L+1$ have zero left sides in the rearranged form. Set $X_j=G_{3j}$, then scale all masses to $\sum_j X_j=27/2$. Both upper estimates are now equalities.

## Replay and limits

Run `python -B energy.py` beside this note with Python 3.11, NumPy and SciPy. The script checks both three-record certificates using fractions, evolves two 99-dimensional Hamiltonians including the return, tests the negative-pair recurrence with exact arithmetic through $N=80$, compares selected optima with independent linear programs, and verifies the shrinking ladder and full-acceptance bounds. The displayed general results are paper proofs. The numerical checks supply no experimental evidence. The preparation, retained blank space, allowed interactions and independent inputs remain assumptions. The model does not generate a clock standard, grade its own success against an external product projection or explain physical renewal.
