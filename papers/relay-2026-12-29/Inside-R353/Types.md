# How many private choices can one measured system supply?

**R353 · Exact extraction from a reversible binary experiment**

[The incidence wave](Book.md) · [The 23-bit test](Reach.md) · [The 2,400-setting test](../Source-R352/Late.md) · [Arithmetic](types_check.py) · [Output](types_check.txt)

A system is asked the same yes-or-no question repeatedly. Record whether each answer agrees with the last one. How many fair choices can be taken from that history, even if someone else holds a system entangled with the one being read?

**Eight transitions can give three fair bits on exactly the histories where four ordinary pairs would give at least one.** In the distorted example in [Book](Book.md), the direct eight labels leak information to someone who knows which book was used. The coarse binary history gives a private eight-way label with probability $3471/4096$. It can also report failure.

For a specified interval of possible return probabilities and a failure budget of one in a thousand, the exact minimum is **61 transitions for 23 bits** and **9,141 for 7,200 bits**. The latter gives 2,400 independent eight-way settings in one block. These minima apply to deterministic conversion of the recorded history, with a fixed length budget and unknown law inside the stated family. They count transitions after an initial reading. They exclude the cost of producing, isolating and processing the records.

## 1. Which records enter the calculation?

Let $P_0=P$ be an orthogonal projection, $P_1=I-P$. Use the same unitary $U$ at each tick. Measure the two sides by the sharp instrument with branch operators $P_0,P_1$, retaining the alternatives in orthogonal records. This specifies the disturbance inside each side. No extra resolution, feedback, record-dependent rotation or coupling to outside copies is assumed during the block. A reference entangled with the initial system is unrestricted and untouched.

Require

$$
[P,U^2]=0.
$$

The initial side $s$ is recorded and may be public. Write $s_0=s$ and $z_i=1$ for $s_i=s_{i-1}$, zero otherwise. Once $s$ is known, the $N$ agreement bits specify the whole history. The branch operator including the first reading is

$$
K_z=P_{s_N}U P_{s_{N-1}}\cdots U P_s .
$$

We suppress the dependence on $s$. Define $Q=U^\ast P U$ and

$$
C=(P+Q-I)^2=I-P-Q+PQ+QP .
$$

Then $I-C=(P-Q)^2$, hence $0\le C\le I$. Direct multiplication gives $PC=CP=PQP$ and $QC=CQ=QPQ$. Conjugation by $U$ in the form $A\mapsto U^\ast A U$ exchanges $P,Q$ by the square condition. Consequently $C$ commutes with $U$ as well.

**Two identities.** For any word with $j$ agreements,

$$
K_z^\ast K_z=P_s C^j(I-C)^{N-j}.
$$

For any two words with the same $j$, their branch operators coincide up to a sign. In particular their entire output maps $\rho\mapsto K_z\rho K_z^\ast$ are identical, also after tensoring with the identity on an arbitrary reference.

**Proof.** Compress $U^\ast P_i U$ to the incoming side $i$. For $i=0$ the result is $P_0 C$. Replacing $P,Q$ by their complements preserves $C$ and gives $P_1 C$ for $i=1$. The opposite outcome contributes $P_i(I-C)$. Strip off the last reading and commute these central factors through the prefix. Induction proves the first identity.

For adjacent agreement pairs $10$ and $01$ the side changes exactly once. Starting on side $i$, the sum of their two local operators is

$$
P_{1-i}U P_i U P_i + P_{1-i}U P_{1-i}U P_i
=P_{1-i}U^2P_i=0 .
$$

Both alternatives end on the same side. Surrounding steps preserve the minus sign. Adjacent swaps connect every word of a given count to the sorted word. This proves the stronger statement about the residual system. Conversely, the signed swap for both starting sides forces both off-diagonal blocks of $U^2$ to vanish, giving the square condition. This converse uses the relative sign. Equal outcome probabilities alone would be weaker.

The [two-step Lean file](Echo.lean) covers local cancellation. The [arbitrary-length formalization](Order.lean) checks the sign characterization and residual equality. Its side named true corresponds to side zero here. The file also proves the displayed effect formula. The spectral mixture interpretation and extraction optimization below are paper arguments.

For a normalized state conditional on $s$, let $\mu_s$ be its spectral probability measure for $C$. The probability of any one word with $j$ agreements is

```math
\int x^j(1-x)^{N-j}\,d\mu_s(x).
```

Thus the agreement statistics are a mixture of independent Bernoulli trials. The physical bits need not be independent. The stronger sign identity matters because equal scalar probabilities by themselves would allow an outside system to distinguish the histories.

## 2. The optimal rule

Fix $m=2^k$ labels. The rule is a deterministic function of the initial side and recorded word alone. It must give each label the same probability conditional on success for every allowed device and input. Require also that on success its classical label be independent of the final measured system and the reference **jointly**. No outside random tie-breaker is available.

For each $j$, sort its $\binom Nj$ words in a fixed order. Make as many complete groups of $m$ words as possible. Within each group assign each label once. Declare the remainder a failure. Use

$$
r_j=\binom Nj\bmod m,\qquad
F_{N,m}(x)=\sum_{j=0}^N r_j x^j(1-x)^{N-j}.
$$

**Theorem.** The minimum universal failure probability for each input is $`\int F_{N,m}(x)\,d\mu_s(x)`$. Equivalently, before conditioning on the initial side the branch failure effect is $P_s F_{N,m}(C)$.

**Attainment.** Within each complete group the sign identity makes all unnormalized residual states equal. The grouped channel for each label is exactly $1/m$ times the success channel. This remains true if the initial side, count, group number and final side are disclosed. It also survives any subsequent common processing or postselection on those data and the residual alone. The equality refers to events with nonzero conditioning probability.

**Necessity.** Include the two-dimensional examples with $P$ onto the first coordinate and

```math
U(x)=\begin{pmatrix}
\sqrt{x}&\sqrt{1-x}\\
\sqrt{1-x}&-\sqrt{x}
\end{pmatrix}.
```

Here $U(x)^2=I$ and $C=xI$. Fix either initial side with certainty. If two labels have different word counts $a_j,b_j$ in some class, universal fairness would still require

$$
\sum_j (a_j-b_j)x^j(1-x)^{N-j}=0
$$

throughout an interval. Divide by $(1-x)^N$ and use polynomial independence in $x/(1-x)$. Therefore $a_j=b_j$ for every $j$. At least $r_j$ words must fail in each class. Every extra failure adds a positive effect, proving simultaneous optimality for the entire family. The proof still works when universality is demanded only on a nondegenerate subinterval of $(0,1)$. A known fixed bias, extra random input or arbitrary coherent state preparation defines a different task.

The classical counting method follows [von Neumann's paired fair bit](https://mcnp.lanl.gov/pdf_files/InBook_Computing_1961_Neumann_JohnVonNeumannCollectedWorks_VariousTechniquesUsedinConnectionwithRandomDigits.pdf#page=2), [Elias's grouping principle](https://doi.org/10.1214/aoms/1177692552) and the [universal type-class literature](https://arxiv.org/abs/1412.2192). Here the operator identities explain why the same sorting works against a retained quantum system. No priority claim is made.

## 3. Eight ticks for an eight-way setting

For $N=m=8$, the class sizes and unused counts are

| Agreements $j$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Size | 1 | 8 | 28 | 56 | 70 | 56 | 28 | 8 | 1 |
| Unused | 1 | 0 | 4 | 0 | 6 | 0 | 4 | 0 | 1 |

Choose the unused words to be exactly those where all four disjoint pairs are equal within each pair. They have the indicated counts because choosing $l$ pairs of ones gives $\binom4l$ words of weight $2l$. Hence

$$
F_{8,8}(x)=\big(x^2+(1-x)^2\big)^4 .
$$

A single unlike pair is enough to admit the whole block for three bits. Revealing **which** pairs differed can destroy this guarantee. For comparison, keeping one fair bit from each unlike pair would require at least three unlike pairs to produce three bits. At a fixed $x$ that probability is $4u^3-3u^4$ with $u=2x(1-x)$.

| $x$ or $1-x$ | Optimal failure | Optimal success | Three or more unlike pairs |
|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 |
| 1/10 | 0.452122 | 0.547878 | 0.020179 |
| 1/4 | 0.152588 | 0.847412 | 0.151611 |
| 1/3 | 0.095260 | 0.904740 | 0.234111 |
| 1/2 | 0.062500 | 0.937500 | 0.312500 |

**A concrete leak repaired.** In the distorted [book graph](Book.md), take $P$ onto all spines, use the common peak wait and start on the spines. The total conductance to shared neighbours is $G=6$ and the spine weight is $w=1$. Here $U^2$ fixes the spine space and hence commutes with $P$. The return amplitude is $(G-2w)/(G+2w)=1/2$, giving $PC=P U^\ast P U P=P/4$. Thus the coarse history succeeds with probability $1-(5/8)^4=3471/4096$. The successful label is independent of all retained book information. This uses no individual spoke readout and tolerates an initial superposition over books entangled with the reference.

**A reversible address map.** Arrange the 240 successful strings as 30 groups of eight, followed by 16 failures. This permutes 256 addresses. The upper five bits give a tag below 30 on success. The lower three give the setting. The [script](types_check.py) checks that every successful tag contains one type and all eight labels. The permutation needs no extra final address space beyond an eight-bit agreement register. It still costs initialized record space, the initial side and an implementation.

There is also a coherent version when **no other copies of the paths exist**. Record the alternatives by isometries in blank registers and keep the full superposition. Multiply each word by $(-1)^{\mathrm{inv}(z)}$, where the inversion count counts earlier ones paired with later zeros. The sign identity makes the corrected operators identical within each group. After the permutation and projection onto the successful tags the lower register factors as $m^{-1/2}\sum_{\ell=0}^{m-1}|\ell\rangle$ for $m=8$. This statement uses phase control. An inaccessible which-path copy may destroy the coherent factor while the classical label remains uniform after the copy is traced out. Coherently erasing the intermediate distinction before completing the waits could restore destructive interference.

## 4. How long a history is enough?

Assume the input spectral measure for $C$ is supported in $[1/4,3/4]$. This extra assumption gives a uniform rate. It is true in the distorted launch above. A fixed but unknown device anywhere in this interval must be handled by the same rule. Require failure at most $10^{-3}$. Use one block with $m=2^k$ outputs. A uniform $k$-bit word gives mutually independent uniform bits. Grouping 7,200 of them in threes supplies the long test.

| Required bits $k$ | Minimum transitions $N$ | Failure at $x=1/4$ with $N-1$ transitions | Uniform upper bound at $N$, rounded |
|---:|---:|---:|---:|
| 23 | 61 | 0.00132401596439 | 0.000957039502567 |
| 7,200 | 9,141 | 0.00101224814508 | 0.00098874134461 |

These thresholds use integer inequalities. In each row the reflection at $x=1/4$ rules out the preceding length by the theorem. A shorter universal procedure could ignore the remaining samples, so it too is excluded. This covers early stopping with that fixed maximum length if the final label still depends only on the history. It says nothing about the best expected time with no deadline.

**Uniform upper certificate.** Symmetry reduces the check to $1/4\le x\le1/2$. At $1/4$ the numerator over $4^N$ is $\sum_j r_j3^{N-j}$. For the 61-tick case substitute $x=(1+t)/4$ with $0\le t\le1$. Write

$$
4^N F_{N,m}(x)=
\sum_j r_j\big((1-t)+2t\big)^j\big(3(1-t)+2t\big)^{N-j}
=\sum_i c_i t^i(1-t)^{N-i}.
$$

The replay checks all 62 integer inequalities $c_i\le\binom Ni c_0$. The binomial theorem then bounds the entire interval by the endpoint value.

For 9,141 ticks let $a=\lfloor N/4\rfloor$. Each term with $j\le a$ decreases weakly for $x\ge1/4$, since the derivative has the sign of $j-Nx$ when the coefficient is nonzero. For $j>a$ use $x/(1-x)\le1$ to dominate each unweighted term by $x^a(1-x)^{N-a}$, also decreasing there. Thus

$$
F_{N,m}(x)\le F_{N,m}(1/4)
+\frac{(N-a)(m-1)3^{N-a}}{4^N}.
$$

The second term is less than $10^{-50}$ here. The code verifies the budget by cross multiplication. The test does not rely on scanning a grid of possible biases.

**A simpler batching option.** Partition the same run into eight-tick blocks, reusing each terminal side as the next initial side. Keep the first 2,400 successful labels without acting on them until collection ends. Given the spectral parameter $x$ in the probability mixture, the block success indicators have the binomial model with success probability $1-F_{8,8}(x)$. This follows from the full-word effect in Section 1. No physical reset or new independent initial state was assumed. Within any prescribed list of successful groups and failed words, changing a successful label leaves the entire residual map unchanged. Thus even given that list the accepted labels are jointly uniform.

The worst single-block success rate on the interval is $3471/4096$, attained at the endpoints. The exact binomial shortfall first falls below $10^{-3}$ at 2,904 blocks, or 23,232 transitions. The cost of the large single block is a much larger sorting operation. For a constructive alternative to storing a permutation table, rank the word within its count by scanning left to right. When a one is encountered with $b$ ones still required before that position and $l$ positions remaining after it, add $\binom lb$ for words taking zero there, then decrement $b$. Take the quotient and remainder of the zero-based rank by $m$. A quotient below $\lfloor\binom Nj/m\rfloor$ gives a complete group and the remainder gives the label. This specifies the operation. A hardware design must still count its workspace and timing.

## 5. What breaks the guarantee?

* The raw word determines the label. A system with access to the word, a recoverable copy or a side channel revealing the selected address can predict it. Independence covers the residual measured system and untouched reference, plus the public data explicitly allowed above. A record that is merely unread can still leak later.
* Success can change the distribution of the residual system. A predeclared failure flag is different from discarding runs after learning which settings produced hits. Routing, isolation and calibration remain necessary when the labels are used. The failure probabilities here concern having enough choices. They are separate from the error probability of a later scientific test.
* At $x=0$ or $1$ the history is deterministic and every universal rule with $m>1$ fails with certainty. The square condition alone gives no positive guaranteed rate. Dropping it can also spoil fairness. A unitary cycling three sites, with $P$ projecting onto site zero and the input at that site, produces the two agreement bits $01$ with certainty. The ordinary pair rule then returns a constant.
* A noisy square condition, uncontrolled intra-side disturbance or feedback during acquisition requires its own analysis. The checks here use ideal finite operators. They give neither device-independent randomness nor an observed experimental rate.

The [replay](types_check.py) verifies both operator identities on all 512 eight-step histories including both initial sides of an exact six-dimensional example. Its tick has square $\mathrm{diag}(1,1,-1,-1,-1,-1)$ and two distinct values of $C$. The remaining checks use exact integers and fractions, with rounding only for printed decimals.
