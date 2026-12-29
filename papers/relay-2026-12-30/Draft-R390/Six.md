# Two hidden junctions and one local decision

**Daniel John Murray · Bounded Observer · R390 · 29 December 2026 · Synthetic reconstruction and a proposed finite test**

[Permanent contacts](Permanent.md) · [Graph theorem](Range.md) · [Autonomous reader](Inside.md) · [Inverse test](recover.py) · [Output](recover.txt) · [Finite certificate](finite.py) · [Bounds](finite.txt)

Give four observers access to the ends of a network. They know the class of interactions and can compare two copies. What must they do to discover how the inaccessible middle behaves?

We separate two questions. In the first, exact response coefficients reveal the whole network in a small example. In the second, two fully specified explanations survive and one observer must distinguish them with a finite experiment. The second test does not require estimating any derivatives.

## 1. An inverse problem with the wiring hidden

The source has six qubits with the isotropic interaction $g_{ij}(X_i X_j+Y_i Y_j+Z_i Z_j)$ on each edge, no onsite terms and two identical tracial copies. The four accessible leaves are A, B, C, D. The solver is designed for this family with two degree-three junctions. The following diagram shows what it recovered. Numbers on edges are signed strengths. The layout carries no physical distances.

~~~text
 A ── −1 ──╲                       ╱── −2 ── C
             left ─── +3 or −3 ─── right
 B ── +2 ──╱                       ╲── +1 ── D
~~~

Run the [permanent local pointer](Permanent.md) at one leaf, with the bias off, at that same leaf or at a different leaf. The numerical experiment separates a data generator from a solver. The generator passes only coefficients of mean pointer readings as functions of $x=(u_a t)^2$ in the local unit. This variable can be obtained near zero from the local reference by $x=(\arcsin\sqrt{z_a})^2$. The solver receives no matrices, edges, signs or clock constants. It uses exact rational coefficients through at most degree five in $x$.

* The balanced remote response starts at degree four for AB and CD and five for the other four unordered pairs. Subtracting two gives the link distances. This groups A with B and C with D.
* The local contrasts give the four ratios of bias strength to pointer rate as $2,1/2,2/3,3/2$. Reversing the remote tests gives the pointer rates $1,2,3,2$ relative to A. The code checks all twelve directed ratios.
* The oriented local tests give the signed leaf couplings $-1,2,-2,1$ in the same unit. The path products from all eight directed paths crossing between the two groups give magnitude three for the middle edge.
* The second-power coefficient in pointer amplitude recovers the local exchange moments. If $`b_k=\|L^kF_a\|_2^2`$ for $k=1,2,3$, the single-copy moments in [Range](Range.md) are $\mu_1=2b_1/3$, $\mu_2=2b_2/3-3\mu_1^2$ and $\mu_3=2b_3/3-15\mu_1\mu_2$. These follow by squaring the single-copy local correlation. The script interpolates in squared amplitude after removing the constant zero at amplitude zero. Evenness follows by exchanging the two pointer branches, complex conjugating the overlap.
* An independent single-copy calculation predicts $\mu_3(A)=277760$ for $+3$ and $250112$ for $-3$. The recovered coefficient selects the correct sign in both runs.

The calculation uses integer matrix actions on the doubled 4,096-dimensional source, with range checks before squaring and exact rational postprocessing. It is a reproducible test of the algebra, not a statistically blinded experiment. It assumes the qubit family, calibrated orientation and controls. In particular it would be incorrect to describe six physical sites as forced by arbitrary binary data.

## 2. A finite comparison using only A

Now fix both complete candidates above with a single unknown sign. The inputs are independent tracial copies. Make two local exchange readings at A and retain whether the signs disagree. Choose the delay $t=9/4$ in the units above. This setting was chosen after numerically exploring the candidate curves. A new physical trial would fix the delay and decision rule before collecting data.

For a single copy take $X_A$ to be one local Pauli operator. With $\tau$ normalized trace, put
$$
\lambda(t)=\tau(X_A e^{-itH}X_A e^{itH}),\qquad
p(t)=\frac38(1-\lambda(t)^2).
$$
The exchange formula in [Range](Range.md) gives $p(t)$ as the disagreement probability. The calculation can use $`2g\,\mathrm{SWAP}`$ in place of each interaction since the difference is scalar.

| Signed hidden link | Certified interval for $p(9/4)$ |
|---|---:|
| $+3$ | 0.21562260 to 0.21562261 |
| $-3$ | 0.34825572 to 0.34825573 |

[Finite calculation](finite.py). The single-copy Hamiltonian after a scalar shift has norm at most $2(1+2+2+1+3)=18$. Its commutator on normalized Hilbert–Schmidt space has norm at most 36. The real correlation is even. The code computes the Taylor sum through degree 255 by integer commutators and rational arithmetic. Real-time evolution is an isometry, bounding the absolute remainder by $81^{256}/256!<10^{-16}$. The displayed intervals are rounded outwards. The two tested probabilities concern the source model and ideal exchange observations.

## 3. Include the clock, the record and uncertainty

Use the [autonomous construction](Inside.md) with two gates, appointments at 1 and $1+t$, and a late inspection window $[4,5]$. Both gates act only at A. The first wait leaves the tracial source invariant in the ideal trial. Let the implemented delay be any fixed value within 0.01 of $9/4$, or an independent mixture in that range. Then $r\ge0.74$ for the margin in that paper. Take the conservative doubled source width $B=72$, $\Gamma\le144$ and $d=2^{20}$ clock positions. Substitution in (5) of [Inside](Inside.md) bounds the record error by 0.0026 in total variation. The code checks the inequality with rational upper bounds. This is an existence guarantee with a large clock. The probability of a mismatch can be read in memory throughout the specified window, without touching any other leaf or hidden site.

Only one incident bond of magnitude one contributes to the commutator with $X_A$, so $`\|[H,X_A]\|_2=\sqrt 8`$. Thus $|p'(t)|\le3\sqrt8/4<17/8$. Including both error allowances gives $p_+<0.23948$ and $p_->0.32440$. The timing allowance concerns the delay relative to the source scale. It does not encompass arbitrary preparation, exchange, calibration or readout errors.

**Decision rule.** Use 1,000 independent fresh preparations. Choose $-3$ if the mismatch fraction is at least 0.28, and $+3$ otherwise. The nearest allowed mean is more than 0.04 from the threshold. Hoeffding's one-sided bound gives probability of a wrong decision below $\exp(-2\cdot1000\cdot0.04^2)<0.041$ for either specified candidate. Independence and the two-candidate restriction are essential. This bound does not imply any posterior probability for the framework. An unexpected rate in an actual experiment should prompt model checks before a forced choice.

A calibrated one-site experiment has therefore separated two different interior interactions in this family. Determining the graph class and the two candidates in the first place required much stronger information. Whether real systems provide the requisite copies, initial states, control Hamiltonian and accuracy is an experimental question.
