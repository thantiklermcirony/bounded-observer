# When is the observer ready to measure again?

[R101](../README.md) · [R100 exact return](../../R100/Reuse/README.md) · [Code](check.py) · [Output](results.txt)

**Question.** If a reader gets its phase standard back almost unchanged, how much can it learn beyond measuring charge? Can we detect the change using only a second reading?

**Answer.** At fixed finite dimension the extra likelihood advantage tends uniformly to zero with conditional trace error, including for singular mixed standards. A direct test can detect some of that error from pairs of readings without reconstructing a quantum state. But an observer can get exactly the same marginal standard back on every trial, separately for each true input, and still surpass the exact conditional ceiling forever. The missing information is in its relation to the last answer.

These are finite quantum model results. The examples below are calculated, with no new laboratory observations. The long proofs are analytic. The strongest general bound is very conservative.

## 1. What is actually checked?

Use the [R100 assumptions](../../R100/Reuse/README.md). A signal qubit has charges 0 and 1. A finite reference of dimension $d$ starts in $\rho$ independent of the signal. Each recorded event is neutral, and the instrument returning the reference is covariant under continuous joint charge rotations with real additive charges. No external phase source is available. We require neither a pure reference nor a nondegenerate spectrum. Fix any available classical clue and any event $y$, possibly a grouping of outcomes.

For two pure signal preparations $u,v$, let $F_u,F_v$ be the maps taking the reference to its unnormalized returned state on that event, and $`p=\mathrm{tr}\,F_u(\rho)`$, $`q=\mathrm{tr}\,F_v(\rho)`$. Define

```math
\Delta_w=F_w(\rho)-p_w\rho,\qquad
\epsilon_w=\tfrac12\|\Delta_w\|_1,\qquad
\epsilon=\max(\epsilon_u,\epsilon_v)
```

where $p_u=p$, $p_v=q$. This is an error weighted by event probability. It vanishes for a zero-probability event. Since $\Delta_w$ has trace zero, $\epsilon_w$ is the largest absolute change seen by a binary effect on the returned standard, multiplied by the original event probability. The full conditional return error sums these contributions over all outcomes for a fixed input.

In the [three-meter example](../../R100/Delay/README.md), given a plus clue, $u=(2,1)/\sqrt5$ is the signal when the clue agrees with the source and $v=(1,2)/\sqrt5$ otherwise. Take $y$ to be contradicting the clue. The prediction success is

$$
P=0.68+0.12(q-4p).
$$

Reverse the charge labels and mirror the analyzer for the opposite clue. For exact conditional return, [R100](../../R100/Reuse/README.md) gives $q\le4p$. Its earlier error estimate used a lower eigenvalue of $\rho$.

## 2. Two uses give an operational test

Prepare a new signal in known state $t$ on the next trial. Keep the same reference. Let $M$ be the effect on the reference for any chosen next result in this fixed second experiment. Assume the reference is the only physical route between trials, no conditioning of the second experiment on the first answer, and matching calibrations. Then

$$
\left|P(y,z\mid w,t)-p_w(y)P_{\rm fresh}(z\mid t)\right|
=|\mathrm{tr}(M\Delta_w)|\le\epsilon_w .
$$

Here the fresh comparison starts with $\rho$. A nonzero difference detects a failure of conditional return or of the isolation premises. A zero difference for a single second experiment cannot establish complete return.

**Example.** Take a uniform pure reference on charges 0, 1, 2. In each interior total-charge sector, in the order signal zero then signal one, rotate by the real matrix with rows $(3,1)/\sqrt{10}$ and $(-1,3)/\sqrt{10}$. Leave the endpoints untouched. Read the outgoing signal charge and retain the standard. Signal charge one means contradict the plus clue. This implements the [71.36% strategy](../../R100/Cost/README.md). Direct matrix multiplication gives

| Fixed input twice | First contradiction | Two, fresh reference each time | Two, same reference | Lower bound from pair | True event error |
|---|---:|---:|---:|---:|---:|
| $u$ | 0.08 | 0.006400 | 0.014940 | 0.00854 | 0.040772 |
| $v$ | 0.60 | 0.360000 | 0.371404 | 0.01140 | 0.068400 |

Randomize blocks between fresh and retained standards. Reinitialize at the start of every pair, use the same known signal twice, and compare the frequency of double contradictions on independent pairs. For the $v$ example a prechosen one-sided [Hoeffding](https://doi.org/10.1080/01621459.1963.10500830) margin on the difference of two independent proportions with equal samples $N$ is $\sqrt{\log(100)/N}$ at 99% confidence. At 150,000 pairs per arm the margin is about 0.00554. Actual power and calibration errors need separate treatment. A detected difference could also come from electronic memory, heating or feedback. The [replay](results.txt) includes longer sequences where the independent model underestimates a run of ten contradictions on $v$ by over a factor of nine.

## 3. What happens if the verifier discards the answers?

There is an exact counterexample on **one reference qubit**. It preserves the marginal for each input and either clue. The reader can repeat it indefinitely on fresh inputs without accessing any other phase source. Its score is **68.0571%**, strictly above 68%. This small advantage separates two definitions of reuse.

Let $J=I/2$, $X$ exchange the charge rays and $\rho=J+0.1 X$. Independently select either of two operations with equal probability.

* **Refresh.** Guess the clue. Discard the old reference and make the signal the new reference after the covariant channel with Kraus matrices $I/\sqrt2$, $|0\rangle\langle1|/\sqrt2$, $|1\rangle\langle0|/\sqrt2$. They have definite shifts and their squared effects sum to the identity. Both $u$ and $v$ give $J+0.2X$.
* **Read.** Use the two-level version of the rotation above with rows $(12,1)/\sqrt{145}$ and $(-1,12)/\sqrt{145}$. Use the outgoing signal charge to guess as above, discard both systems and return $J$ from an invariant ancilla. Mirror the block by reversing both charge labels for a minus clue. The new unitary still acts within each charge sector.

Averaging over outcomes gives $\rho$ exactly. Fresh coherent signals replenish the resource. Conditional on contradicting the clue, the standard is $J$, so the record reveals information about the returned state. For a plus clue the probabilities including the probability of choosing the read operation give $q-4p=69/14500$. This is a direct substitution using the initial coherence $0.1$. The contradiction event error is $p_w/10$. For independent fresh signals, or for a fixed sequence of inputs, ignoring all earlier answers returns the marginal to $\rho$ after each use. The record sequence need not be independent. The replay sums all 64 label histories at six uses for each constant input. Single-round frequencies stay fixed even though the joint two-round probabilities differ from their products.

An invariant readiness flag improves the example to **68.2238%**. Begin with probability one half each on blank $J$ and ready $J+0.2X$, with orthogonal neutral flags. On blank refresh and set ready. On ready read with rows $(6,1)/\sqrt{37}$ and $(-1,6)/\sqrt{37}$ and return blank. The mixture is stationary, and $q-4p=69/3700$. The larger reference includes the flag. Neither construction preserves the standard conditional on the record. Neither reproduces the unrestricted early score of 71.2%.

## 4. A short test for an event impossible on one input

Suppose the initial reference has occupied charges in an interval of width two. Consider three consecutive uses of the same event map with no extra path between uses. Write $P(w_1w_2w_3)$ for the probability of three contradictions on that input sequence. If $p=0$ and $q>0$, then

$$
\boxed{\epsilon_v\ge
\frac{q^3}{1+q+(6+2\sqrt{1+q})^2}.}
$$

**Proof.** A covariant instrument has Kraus columns $A_i,B_i$ on the reference shifting its charge by $d_i,d_i+1$. This follows by diagonalizing the event's Choi matrix in blocks of fixed output minus input charge. For a fixed Kraus word, final charge and purification component, consider the accepted amplitude for the unnormalized signal $u+zv/2$ at each use. Expand over signal charge strings. Each term with $j$ zeros includes $(1+z/4)^j(1+z)^{3-j}$. The possible $j$ vary by at most two since the total shift fixes the initial charge once $j$ and the final charge are known. Thus the polynomial has either a common factor $1+z$ or $1+z/4$, possibly both.

Write the coefficients as $g_0,\ldots,g_3$. Evaluating at the corresponding root gives $|g_3|\le |g_0|+|g_1|+|g_2|$. Stack all the components, keeping the Kraus words orthogonal. The triangle inequality gives

```math
\sqrt{P(vvv)}
\le 8\sqrt{P(uuu)}+4\sum_{\#v=1}\sqrt{P(w_1w_2w_3)}
+2\sum_{\#v=2}\sqrt{P(w_1w_2w_3)}.
```

Since the first $u$ cannot trigger the event, terms starting with $u$ vanish. For any subsequent test the accepted output on $v$ differs from $q\rho$ in probability by at most $\epsilon_v$. Hence $P(vuu),P(vuv)\le\epsilon_v$, $P(vvu)\le(1+q)\epsilon_v$, and $P(vvv)\ge q^3-(1+q)\epsilon_v$. Substitution proves the bound.

For a uniform three-level reference use interior rows $(2,1)/\sqrt5$, $(-1,2)/\sqrt5$. Count only contradictions at interior total charges. This invariant test has $p=0$, $q=6/25$. The return error must be at least **0.00019947**. The premise $p=0$ must be justified by the model. No finite null count proves an exact zero.

**General ladder comparison.** For occupied width at most integer $k$ and $n>k$, every amplitude above has a common factor of degree at least $n-k$ made of linear factors $1+cz$, $c=1$ or $1/4$. Choose exactly $n-k$ of them. Divide out the product to obtain degree at most $k$. Its leading coefficient times the product of the chosen $c$'s gives the original degree-$`n`$ coefficient. The reciprocal product's coefficient at order $k-h$ is bounded in modulus by $\binom{n-h-1}{k-h}$ by counting weak compositions. For any pattern with $h$ copies of $v$, peeling the first use repeatedly bounds the deviation of its accepted probability from $p^{n-h}q^h$ by $n\epsilon$. Consequently

```math
\sqrt{(q^n-n\epsilon)_+}
\le\sum_{h=0}^k 2^{n-h}\binom nh\binom{n-h-1}{k-h}
\sqrt{p^{n-h}q^h+n\epsilon}.
```

At zero error, letting $n$ grow recovers $q\le4p$. At $p=0.08,q=0.60,k=2$, the replay uses rational upper bounds on square roots and $n=23$ to certify $\epsilon>10^{-28}$. This positive universal obstruction is extremely weak compared with the two-use test for the specified circuit. The advantage of the ladder calculation is that it needs only a span bound and the first-use probabilities.

## 5. A pure-standard check that never needs a minimum eigenvalue

For a pure standard $|r\rangle$ with $L$ distinct charge values available on its entire Hilbert space, let $D$ be the probability of failing a projector test onto $r$ after the readout, averaged equally over the two known test inputs. This checks only the restored marginal. Let $g=q-4p$, $`m=(5g/12-5D/2)_+`$. Then

$$
10 D\ge\left(\frac{m^L}{\sum_{j=0}^{L-1}m^j}\right)^2 .
$$

The test uses the actual pure reference projector. An independent phase resource may be needed for that later check. For a three-charge standard and score at least 71.2%, at least one clue must have $D>1.49\times10^{-7}$. This is a lower bound, with no claim of tightness.

**Proof.** Include all events in the Kraus list. Write $A_i r=a_i r+e_i$, $B_i r=b_i r+f_i$ with errors orthogonal to $r$, and $`L_0=\sum\|e_i\|^2`$, $`L_1=\sum\|f_i\|^2`$. The equal mixture of the two test signals has least eigenvalue $1/10$. Thus $L_0+L_1\le10D$.

Let $x^2=\sum_{d_i<0}|a_i|^2$ and $y^2=\sum_{d_i\ge0}|b_i|^2$. When $x>0$ take $M=\sum_{d_i<0}\bar a_i A_i/x$. This is a contraction by Cauchy–Schwarz and completeness. It strictly lowers charge, so $M^L=0$. Since $`\|(M-xI)r\|\le\sqrt{L_0}`$, factoring $M^L-x^L I$ gives $`x^L\le\sqrt{L_0}\sum_{j<L}x^j`$. The analogous raising contraction uses the $B_i$ for $d_i\ge0$ and gives the corresponding $y$ bound. Zero coefficients are immediate.

For the selected event let $z$ be the sum of $\langle A_i r,B_i r\rangle$ over that event. The complement has sum $-z$ by completeness. Hence $2|z|\le x+y+\sqrt{L_0L_1}$ by Cauchy–Schwarz over the two groups of shifts and over errors. Direct expansion gives $`g=-3\sum_{i\in y}\|A_i r\|^2-(12/5)\mathrm{Re}\,z`$, where the subscript here denotes the event. Thus $\max(x,y)\ge m$. The ratio $`m^L/\sum_{j<L}m^j`$ is increasing, proving the claim.

## 6. A uniform continuity theorem for arbitrary mixed standards

The following argument is independent of the charge span. It gives a power law at fixed dimension, with a poor exponent. Its purpose is to establish uniformity even as eigenvalues of the standard tend to zero.

**Statement.** Fix distinct pure qubit rays $u,v$ with $|v_l|^2\le R|u_l|^2$ in the charge basis. For any one grouped event with the return errors of §1,

$$
q\le R p + O_{d,u,v,R}(\epsilon^{1/(2d^4)}) .
$$

The constant is independent of the reference state, charge values and instrument. For proportional inputs the conclusion holds exactly. If one amplitude of $u$ vanishes, finite $R$ forces proportionality. The proof supplies explicit constants. For the R100 example apply $R=4$ separately to the two clue values, exchanging the input names as needed. This estimate does not assert a practical noise threshold.

### A. Find an approximately closed subspace

Let $`0<d\epsilon<1`$, $t=(d\epsilon)^{1/d}$ and let the eigenvalues of $\rho$ decrease from $\lambda_1$ to $\lambda_d$, with $\lambda_{d+1}=0$. Take the first $m$ with $\lambda_{m+1}\le t\lambda_m$ and let $P$ project onto those first $m$ eigenvectors. Set $Q=I-P$, $H=P\rho P$ on that subspace. Then

$$
\lambda_m\ge t^{m-1}/d,\quad \epsilon/\lambda_m\le t,\quad
\mathrm{tr}(Q\rho)\le dt\lambda_m .
$$

Write $\widetilde K_i(w)=P K_i(w)P$ on this subspace for $K_i(w)=w_0 A_i+w_1 B_i$, and use tildes for the resulting maps. Take at most $2d^2$ Kraus operators for the event by the Choi decomposition. For $w=u,v$,

```math
(p_w-(d+1)t)H\le\widetilde F_w(H)\le(p_w+t)H,\qquad
\sum_i\|QK_i(w)P\|_F^2\le(d+1)t.
```

Indeed the discarded input part costs at most its trace since the map is trace nonincreasing, and $`\|\Delta_w\|_{\rm op}\le\epsilon`$. The leakage follows by testing the discarded output projector and using $H\ge\lambda_m P$. Inverting the two-by-two matrix with rows $u,v$ gives $`\|QA_iP\|,\|QB_iP\|\le b=C\sqrt{(d+1)t}`$ where $C$ is the maximum absolute row sum of the inverse. From the first inequality, $r(\widetilde F_v)\ge q-(d+1)t$ by positive iteration on $H$. Here $r$ denotes spectral radius.

### B. Compare closed paths after compression

Consider a word of length $k$ in individual columns $A_i,B_i$. Its uncompressed product $M$ shifts charge by the sum of the shifts. Each column is a contraction. The product $N$ of compressed columns, viewed as an operator on $P$, differs from $M$ acting on the same input subspace by at most $kb$, by inserting the projections successively. If the total shift is nonzero, $M^d=0$. Repeating the comparison $d$ times gives $`\|N^d\|\le dkb`$ and

```math
|\mathrm{tr}\,N|\le m(dkb)^{1/d}.
```

This estimate does not require the eigenvectors retained in $P$ to have definite charges.

Use four independent complex variables $z_0,z_1,w_0,w_1$ on the unit discs. Define the $h=m^2$ dimensional polynomial matrix

$$
S(z,w)=\sum_i
(\bar u_0 w_0\overline{\widetilde A_i}+\bar u_1 w_1\overline{\widetilde B_i})
\otimes (u_0 z_0\widetilde A_i+u_1 z_1\widetilde B_i).
$$

On the boundary with all variables unimodular write $z_l w_l=e^{i\theta_l}$. Compare $S$ there with

$$
G=\sum_i e^{i[(1+d_i)\theta_0-d_i\theta_1]}
\overline{\widetilde K_i(u)}\otimes\widetilde K_i(u).
$$

For a Kraus word $i_1,\ldots,i_k$ of zero shift on both tensor legs, each leg uses exactly $-\sum_j d_{i_j}$ columns $B$. The phases therefore agree exactly, regardless of the chosen arguments. All other terms have one small trace by the word estimate and one trace at most $m$. As $(|u_0|+|u_1|)^2\le2$, for $1\le k\le h$ this gives

$$
|\mathrm{tr}(S^k)-\mathrm{tr}(G^k)|
\le 2h(4d^2)^k(dkb)^{1/d}\le
B=2h(4d^2)^h(dhb)^{1/d}.
$$

### C. From traces to a likelihood ratio

On the boundary both matrices have spectral radius at most one. Indeed $S$ acts as $X\mapsto\sum_i L_i X R_i^\dagger$ with $\sum_i L_i^\dagger L_i,\sum_i R_i^\dagger R_i\le I$ for the two normalized phase choices. This contracts trace norm by duality and Cauchy–Schwarz. The same holds for $G$ by inserting phases on one side. Moreover $r(G)\le p+t$. Conjugate the underlying map by $X\mapsto H^{1/2} X H^{1/2}$ as in R100. The transformed unphased map sends $I$ below $(p+t)I$. Inserting the phases preserves the operator-norm bound $p+t$ by a row-operator Cauchy–Schwarz estimate.

For any eigenvalue $\lambda$ of $S$, $|\lambda|\le1$. The coefficients of $\det(\lambda I-S)$ and $\det(\lambda I-G)$ at order $k$ differ by at most $k h^{k-1} B$. To see this, the elementary symmetric polynomial of order $k$ is the signed average over permutations of $k$ letters of the products of power traces, one trace per cycle. This follows by expanding $\det(I-xS)=\exp(-\sum_{j\ge1}\mathrm{tr}(S^j)x^j/j)$ as a formal power series and grouping equal cycle lengths. Each trace is at most $h$ in modulus and a telescoping comparison of products gives the asserted error. Consequently

```math
(|\lambda|-p-t)_+^h\le|\det(\lambda I-G)|
\le B\sum_{k=1}^h k h^{k-1}.
```

Set $`D_*=(B\sum_{k=1}^h k h^{k-1})^{1/h}`$. For every positive integer $j$, $\mathrm{tr}(S^j)$ is a polynomial bounded by $`h(p+t+D_*)^j`$ on the distinguished boundary. Applying the ordinary maximum modulus principle one variable at a time extends that bound throughout the polydisc. At $`z_l=v_l/(\sqrt R\,u_l)`$ and $w_l=\bar z_l$, $S$ represents $\widetilde F_v/R$. Taking the limsup of the $`j`$th roots of the absolute traces gives the spectral radius, as in [R100](../../R100/Reuse/README.md). Thus

```math
q\le R(p+t+D_*)+(d+1)t .
```

Here $`D_*`$ scales as $t^{1/(2dh)}$ and $h\le d^2$. Taking the maximum over $m=1,\ldots,d$ proves the uniform exponent. At zero error take arbitrarily small positive tolerances. For $d\epsilon\ge1$ the trivial bound $q\le1$ suffices. The argument also explains why a very small eigenvalue cannot serve as an unbounded resource at fixed dimension. The proof gives no uniform statement as the dimension itself increases.

## 7. How to check the work

Run `python -B check.py` with Python 3.10 or newer and NumPy. Compare with [results.txt](results.txt). The replay checks repeated uses of explicit instruments, rational lower certificates, both marginal counterexamples, and numerical trace and phase comparisons for 120 synthetic instruments including degenerate and fractional real charges. Simulations can reveal proof errors but do not establish a uniform theorem. No Lean verification is claimed for this chapter.

The broader theory includes [Marvian and Spekkens on asymmetry broadcasting](https://arxiv.org/abs/1812.08766), [Mohammady, Miyadera and Loveridge on measurement disturbance](https://arxiv.org/abs/2110.11705) and [van Luijk, Werner and Wilming on covariant catalysis and correlations](https://arxiv.org/abs/2301.09877). The present calculation asks about two supplied input states that can themselves provide coherence. This distinction is essential in §3. We make no priority claim.

**What remains.** A practical tight bound for arbitrary mixed standards at measured nonzero error is open. The paired experiment requires explicit controls on memory outside the standard. The selection of a physical charge and the origin of a coherent input supply remain hypotheses. Here the law of conservation determines what can be repeated once the system and the required return have been specified.
