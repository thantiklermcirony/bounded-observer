# How distance can be read from a disturbance

**Bounded Observer R586 · Written result for finite interacting registers**  
[Checking the register](System.md) · [Calculation](distance.py) · [Results](distance.txt) · [Supporting Lean](Steps.lean) · [Log](Steps-log.txt)

Can an observer recover a distance without a ruler, a drawing of the apparatus, a list of couplings or a presumed spatial dimension? In a finite quantum model there is a specific yes. **Count how many powers of short elapsed time disappear from a return experiment.** With local controls and a mirrored sequence, half the first surviving power equals the fewest interaction steps between the two switches. A second version recovers which groups of switches occur in the same interaction.

The inferred distance is a graph metric on the controllable factors. A long-range physical interaction counts as one step. No spatial length, isotropy, Lorentz symmetry or gravitational law is assumed or derived.

## 1. What the observer can do

Use a closed finite register of $n$ labelled qubits as in [System](System.md). Prepare the completely mixed register by forgetting local readouts on complementary axes. Let $H=\sum_P h_P P$ be an arbitrary Hermitian Hamiltonian expanded in standard Hermitian Pauli words, with real $h_P$. Remove its constant. There is no bound on interaction order. Define its interaction graph by joining any two distinct labels contained in the same support with nonzero coefficient. Write $d=d(x,y)$ for the unknown graph distance between different sites $x,y$. Disconnected sites have infinite distance.

We assume ideal instantaneous local axis changes and one-qubit Lüders readings. In each of $m$ successive intervals of equal duration $t$ the observer can conjugate $H$ by independent products of local Clifford rotations, using a pulse before and its inverse after the wait. This is a choice of axes during the wait. It supplies no joint gate. Write the resulting Hamiltonians as $H_1,\ldots,H_m$. The apparatus stays closed during each wait. No reversal of its drift is allowed.

1. Measure a fixed Pauli $A$ at $x$.
2. Run the intervals in the indicated order.
3. On one sample do nothing. On another, measure a fixed Pauli $B$ at $y$ and forget the result.
4. Run the **same** intervals in reverse order, each for positive duration $t$. Read $A$ again.

Let $E(t)$ be the difference in the two means of the product of the first and last outcomes, uninterrupted minus interrupted. Keep the frame sequence identical in the two arms. Write $\langle M,N\rangle=\mathrm{tr}(MN)/2^n$ for Hermitian matrices. Define

$$
 L_j Q=-i[H_j,Q],\quad
 F(t)=e^{tL_m}\cdots e^{tL_1}A,\qquad
 D_B Q=(Q-BQB)/2 .
$$

The signed initial density is $A/2^n$. Interruption subtracts the part anticommuting with $B$, so the difference map is the orthogonal projection $D_B$. Moving the final evolution onto the readout by the adjoint gives

$$
 \boxed{E(t)=\langle D_B F(-t),D_B F(t)\rangle .}
$$

Negative time appears only in the algebra. A vital detail is the mirrored order. It pairs the two leading amplitudes with the same coefficients, making their contributions have one common sign.

## 2. Distance theorem

For finite $d$, take $m\ge d$, for instance $n-1$. Average $E$ over independent uniform local axis permutations with uniform Pauli signs, chosen afresh in each interval, and mirrored in the return. Then

$$
 \boxed{\mathbb E E(t)=(-1)^d c_d(m)t^{2d}+O(t^{2d+2}),\qquad c_d(m)>0 .}
$$

Disconnected sites give zero for every time and every such control. The result concerns exact means. Individual frames can have zero signal. The first power is the same if one uses total drift duration $2mt$, with a different coefficient.

**No earlier power.** A nested commutator of length $r$ acting on $A$ can only reach vertices at distance at most $r$. A contributing term must meet the current support and can extend it by at most one graph step. Axis changes preserve the supports. Thus in $D_BF(t)$ all coefficients before order $d$ are zero. If $G_d$ is the coefficient of $t^d$, the first possible echo coefficient is $`(-1)^d\|G_d\|_2^2`$. Odd powers cancel by symmetry. Here the norm uses normalized trace.

**Why it is attainable.** Pick a shortest path $x=x_0,\ldots,x_d=y$. For each step select a nonzero Pauli term $P_j$ containing its endpoints. Nonconsecutive supports cannot intersect. An intersection of supports $j$ and $k\ge j+2$ would connect $x_{j-1}$ to $x_k$ in at most two steps. Similarly the initial and final sites occur only in the first and last terms respectively.

Assign these terms to $d$ distinct intervals in increasing order. Choose local axes first. In each interval follow the rotation by a random product of Pauli conjugations. Each nonidentity rotated word receives its own nontrivial sign character. Distinct words have orthogonal characters since a local Pauli anticommutes with their nonidentity product at some site. Project the coefficient $G_d$ onto the product of the selected characters, constant in all unused intervals. Every selected interval must contain at least one commutator. At order $d$ this forces exactly one in each and none elsewhere. Orthogonality selects just the intended ordered path, with its exact coefficients and no factorial loss.

The first term must anticommute with $A$, the last with $B$. Each costs probability $2/3$ under the random axes. At each overlap of $`s_j=|\mathrm{supp}\,P_j\cap\mathrm{supp}\,P_{j+1}|`$ sites, the number of different axes must be odd. Its probability is $(1-(-1/3)^{s_j})/2$. These tests involve disjoint site and interval choices and hence are independent. Where they hold the nested commutator has magnitude $2^d|\prod_j h_{P_j}|$. Averaging its square gives a strictly positive lower bound on $c_d(m)$. Nothing about a weak coupling being negligible is assumed.

### More information in the leading coefficient

For a fixed $d$, vary $m$. Group the order $d$ terms of $G_d$ by the exact subset of intervals in which at least one commutator occurs. These groups are orthogonal under the random sign characters. To see why this remains true for several commutators in a single interval, consider any contributing word sequence of length $d$. Its supports must form a shortest chain. Indeed select the term first introducing $y$ and trace overlaps back to $x$. Any skipped term would give a shorter path. Each prefix must therefore add a new site with its last term, otherwise the next term could skip it. In particular the last term of any occupied interval contains a site absent from all preceding terms. Its character cannot cancel in that interval. This proves orthogonality between distinct active subsets.

The averaged squared contribution depends only on the number of active intervals since their axes are independent with identical distributions. Thus for nonnegative $m$,

$$
 c_d(m)=\sum_{k=1}^d\binom mk W_{d,k},\qquad W_{d,k}\ge0 .
$$

Here $c_d(m)$ always denotes the signed-corrected coefficient of order $2d$, possibly zero for $`m<d`$. The term with all intervals distinct is exactly

$$
 W_{d,d}=4^d\frac49\sum_{\text{shortest ordered term chains}}
 \left(\prod_{j=1}^d h_{P_j}^2\right)
 \prod_{j=1}^{d-1}\frac{1-(-1/3)^{s_j}}2 .
$$

Count each ordered list of Pauli terms once even when multiple vertex paths realize it. One can extract $W_{d,d}$ by the $`d`$th forward difference in $m$ at zero. The finite sum gives a weighted shortest-path observable. For two-site interactions the overlap factors are all $2/3$.

## 3. Recovering the whole support list

Use one interval before and after the midpoint, without changing frames. Choose a uniformly random axis $A$ at $x$. At the midpoint forget independent uniformly random Pauli readings at every site in a subset $S$ excluding $x$. The difference map is $I-\prod_{j\in S}P_{B_j}$, where $P_B(Q)=(Q+BQB)/2$. This is again an orthogonal projection. Put $`w_T=\sum_{\mathrm{supp}\,P=T}h_P^2`$.

The total squared first derivative of the outgoing sign, averaged over its starting axis, is $(8/3)\sum_{T\ni x} w_T$. It is available from the uninterrupted mean at duration $2t$, which equals one minus twice this squared derivative times $t^2$ up to $O(t^4)$. The terms surviving the midpoint measurements have mean squared derivative

```math
 \tfrac83 q_x(S),\qquad q_x(S)=\sum_{T\ni x}w_T\,3^{-|T\cap S|}.
```

Indeed the initial axis anticommutes with probability $2/3$, the commutator contributes a factor four in the square and a nontrivial axis at each measured site survives with probability $1/3$. Distinct products with the initial word are trace orthogonal. The coefficient of $t^2$ in the difference of means is $-(8/3)(q_x(\varnothing)-q_x(S))$. This determines all $q_x$.

The map from $w_T$ for $T\ni x$ to these data is the tensor product over all other sites of

```math
 \begin{pmatrix}1&1\\1&1/3\end{pmatrix},\qquad
 \text{with inverse factor}\quad
 \begin{pmatrix}-1/2&3/2\\3/2&-3/2\end{pmatrix}.
```

It is invertible. In particular two-body and three-body interactions with the same graph can be distinguished. The method recovers squared strength by support. It is invariant under local rotations. Signs or an orientation of the coefficients require additional tests such as the slopes in [System](System.md). Access to all subsets is exponentially costly.

## 4. A control in which an unmodified signal fails

For $H=aZ_1Z_2+bZ_2Z_3$, a sign at 1 evolves only on 1 and 2 at all times. Simply interrupting at 3 cannot see the connection. Use $A=X_1$, $B=X_3$, and two intervals. First let $H$ act as given. In the second interval rotate only the middle site to replace $Z_2$ by $X_2$. Then mirror. Pauli multiplication gives

$$
 E_{13}(t)=\sin^2(2at)\sin^2(2bt).
$$

The part that first reaches site 2 has amplitude $\sin(2at)$, and its component reaching 3 receives $\sin(2bt)$. The other term in the rotated Hamiltonian commutes with that first propagated word. A single unrotated interval per side with interruption $X_2$ gives $E_{12}(t)=-\sin^2(2at)$. The leading powers distinguish the distances. The [direct branch calculation](distance.txt) also tests overlaps of two sites, all support strengths in a four-site example and exact coefficients on paths up to distance four.

## 5. Scope

For $`\|H\|\le L`$ the power series of the two-sided expression is dominated coefficientwise in magnitude by $\exp(4mL|t|)$, using the commutator norm bound and projection contraction. After order $2d$ a sufficient tail bound is $e^z z^{2d+2}/(2d+2)!$ with $z=4mL|t|$. Joint confidence intervals for two sign means then give one way to test a prespecified coefficient margin. Without a strength floor and a noise budget one cannot reliably distinguish an absent link from a sufficiently small one.

Compare [Chen and Lucas on operator growth and graph paths](https://arxiv.org/abs/1905.03682) and [Pauli pulse schemes for control](https://arxiv.org/abs/1311.6787). We use physical forward waits, mirrored order and deliberate axis variation to obtain a lower as well as an upper statement on the first nonzero power. No general novelty claim is made. The control cost, tracial initialization, closure of the register and identification of its factors are substantive conditions.
