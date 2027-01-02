# A growing history on four fixed pulse types

**R569 · Conditional analytical proof for independent review**  
[Operational statement](Stream.md) · [Comparison input](../Draft-R567/Matrix.md) · [Exact combinatorial checks](reduction.py) · [Output](reduction.txt)

This note proves the four-letter estimate in [Stream §3](Stream.md). The easier random-table construction in that note is independent of this argument. The essential issue here is uniform control at logarithmic word length. A claim of freeness at every fixed degree alone would not justify exchanging limits.

## 1. Code and metric

Take $n=\lceil4\log_2 q\rceil$, $d=\lfloor0.02n\rfloor$ and $M$ the largest power of two no greater than $q^2/(\log q)^{12}$ for large $q$. Select binary strings greedily in lexicographic order, after each choice removing every string with a common subsequence of length $n-d$ with it. One step removes at most

$$
 \binom nd^2 2^d\le 2^{(2H_2(0.02)+0.02)n}
$$

by choosing the retained positions in both strings and the extra bits. Here $H_2$ is binary entropy. Since $1-2H_2(0.02)-0.02>1/2$, at least $M$ choices are possible. Use the first $M$. Reversing both strings does not change the common-subsequence test.

More generally any fixed tick count $\lceil c\log_2 q\rceil$ with $c>2$ works by choosing a sufficiently small positive deletion fraction $\alpha$ in place of $0.02$ with $1-2H_2(\alpha)-\alpha>2/c$ and using $\eta=\alpha/10$ below. Thus one can approach one bit per tick in this restricted coding sense. This does not assert reliability of every raw string at the endpoint.

Put unit columns $\psi_x$ into a matrix $V$ in any common Hilbert space, with $G=V^\dagger V$. For another such list $V'$,

```math
 \frac1M\|G-G'\|_1\le
 2\left(\frac1M\sum_x\|\psi_x-\psi'_x\|^2\right)^{1/2}.
```

Expand the difference and use the trace-norm product inequality with the two Hilbert–Schmidt norms. For words representing paired vectors the column distance is normalized Frobenius distance. Telescoping unitary products and the integral derivative of an exponential therefore make $`\|G-I\|_1/M`$ Lipschitz with constant $O(n/\sqrt q)$ in the unnormalized Frobenius metric of the four Hermitian generators, independently of the size of the code. This quantity lies between zero and two.

## 2. Gaussian reduction

Use the [baseline](../Draft-R566/Fluctuations.md) $b=3/4$, $\beta=q^{96}$, $L=\lfloor(3/16)\log_{1/b}\beta\rfloor$ with the same $m,a,t$. **One change** is to truncate the Fourier series of the test and of the rectangle correction in [Pulse §4](../Draft-R567/Pulse.md) at $h_q=\lceil\log q\rceil$ instead of $m$. Keep the empirical frequency window and its estimates at $m$. The reason is that a small error per letter now has to survive $O(\log q)$ repetitions.

All fixed coefficient, word-length and first-derivative bounds for the direction maps in [Matrix §§2–3](../Draft-R567/Matrix.md) are still $q^{o(1)}$. Indeed only polynomial factors in $h_q,m$ occur. The same smoothing and interpolation proof gives the $q^{-19}$ Lipschitz error for replacement by the conditional Gaussian proxy at a commuting tuple. The compilation estimate $O(q^{-1+o(1)})$ per pulse also survives by Pulse §5. The Fourier bound $C_j a^4(1+a|v|)^{-j}$ for each integer mode $v$ makes the tails after $h_q$ smaller than every fixed inverse power of $\log q$, even with the fixed polynomial losses in $m,h_q$. In Pulse keep the finite polynomial residual exactly, as there. Its absolute sum times maximum word length is negligible. Thus each actual pulse still costs $O(D/a)$. By §1 compilation changes the target by $o(1)$ on the good event.

In the commuting proxy only, replace the truncated angular multipliers by the exact smooth functions, using the same Gaussian noise. The root mean square in normalized Frobenius metric is smaller than any inverse power of $\log q$ since each entry difference has variance at most the squared uniform tail times $\mathrm{poly}(m)/q$ by the covariance formula of Matrix §3. Section 1 absorbs these errors. Disjoint angular supports now give four independent centered Gaussian Hermitian matrices $G_i$ with

```math
 \mathbb E(G_i)_{xy}(G_j)_{uv}
 =\delta_{ij}\delta_{xv}\delta_{yu}\sigma_i(x,y),\qquad
 0\le \sigma_i(x,y)\le b_q=\mathrm{poly}(m)/q,\qquad
 \sum_y\sigma_i(x,y)=1+o(1).
```

The last estimate is uniform in $x,i$ and the good tuples, by the untruncated row estimate in Matrix §3. No rate for that final $o(1)$ is needed. The diagonal vanishes. From now on condition on any such good tuple. In this note $G_i$ are generators and $G$ without subscript denotes the Gram matrix.

## 3. Comparing traces of growing unitary words

Write $G_i=\sum_l A_{il}g_l$ in independent real standard Gaussian drivers. Use separate sets of indices by color $i$. Replace $g_l$ by a free standard semicircular family $s_l$ with tracial state $\phi$, giving $\mathcal S_i=\sum_l A_{il}\otimes s_l$. For any product $P$ of $r$ exponentials in the four letters, allowing inverse signs and bounded real exposures, we claim

```math
 \mathrm{Var}\,\tau_q P(G_i)\le C r^2 b_q/q,\qquad
 \left|\mathbb E\,\tau_q P(G_i)-(\tau_q\otimes\phi)P(\mathcal S_i)\right|
 \le C r^4 b_q .
```

Constants depend only on the exposure bound and a row-sum bound. Compare the Gaussian/free interpolation method of [Bandeira, Boedihardjo and van Handel](https://arxiv.org/abs/2108.06312). We give the argument for these products because an exponentially growing polynomial expansion bound would not suffice.

For the variance use ordinary Gaussian Poincaré, obtained by expanding in normalized Hermite polynomials where the summed gradient square weights terms by total degree. A derivative is a sum of $r$ integrals of insertions, with the exposure as coefficient. Cycle one insertion around the trace to get $\tau_q(A_{il}Q)$ with $Q$ unitary. The reversed-edge covariance gives

```math
 \sum_l|\tau_q(A_{il}Q)|^2
 \le b_q\|Q\|_F^2/q^2=b_q/q .
```

Sum by the triangle inequality in the square norm over drivers. This proves the first bound for complex variance as well.

For the mean interpolate using $`H_i=\sqrt t\,G_i\otimes1+\sqrt{1-t}\,\mathcal S_i`$ at fixed real noise. The free derivative $\partial_l$ splits a word at each occurrence of $s_l$, omitting that occurrence and putting its two sides in a tensor. The identities used are

```math
 \phi(s_l X)=(\phi\otimes\phi)(\partial_l X),\qquad
 \|X-\phi X\|_2^2\le\sum_l\|\partial_l X\|_{2\otimes2}^2.
```

For completeness realize $s_l$ by left creation plus its adjoint on the Hilbert space with orthonormal basis all finite index words, including the empty word. Take vacuum expectation. Pairing the annihilations with creations gives the noncrossing pairing formula and hence traciality. The Wick polynomial for an index word $iv$ is $W_{iv}=s_iW_v-\mathbf1_{v_1=i}W_{\mathrm{tail}(v)}$ with the subtraction omitted for empty $v$ and $W_\emptyset=1$. Acting on vacuum gives the basis word. The recursion gives $\partial_l W_w=\sum_{w=u l v}W_u\otimes W_v$ by induction. Taking vacuum values proves the first identity on the basis. Each nonempty word contributes its length times its squared coefficient to the derivative norm by orthogonality, proving the second. Exponential products and derivatives follow from convergent power series at fixed size. Differentiation under ordinary expectation can use the bounded unitary insertion integrals and finite first Gaussian moments.

For any arc $Q$ of the interpolated word between two insertion points, including fractional end factors, each diagonal entry has free variance at most $C r^2 b_q$ uniformly in the ordinary noise. Indeed a single insertion in $\partial_l Q_{jj}$ has, up to bounded factors, integrand

```math
 \sum_{uv}(A_{il})_{uv}L_{ju}\otimes R_{vj}
```

with $L,R$ unitary. Its tensor norm squared summed over $l$ is at most

```math
 b_q\sum_u\phi(L_{ju}^* L_{ju})\sum_v\phi(R_{vj}^*R_{vj})=b_q .
```

This uses the conjugated covariance, traciality and the row and column identities. Sum the integrals before applying free Poincaré.

Now differentiate $\mathbb E(\tau_q\otimes\phi)P(H_i)$ in $`0<t<1`$. The first insertion gives either $g_l/(2\sqrt t)$ or $-s_l/(2\sqrt{1-t})$ times the same deterministic coefficient matrix. Cycle this insertion to the front. Ordinary or free integration by parts supplies a second insertion, with the square root canceling the denominator. The remaining two arcs $L,R$ can include portions of the same exponential, since differentiating either fractional portion uses its actual length. Thus each ordered pair has the same integration region and scalar weight for the two derivatives. Contracting the coefficient matrices gives, apart from the common bounded factor and ordinary expectation,

$$
 \frac1q\sum_{xy}\sigma_i(x,y)
 \big[\phi(L_{yy} R_{xx})-\phi(L_{yy})\phi(R_{xx})\big].
$$

In indices the trace before contraction contains $`(A_{il})_{xy}L_{yu}(A_{il})_{uv}R_{vx}`$, and free splitting separates the two arc entries. Different colors do not contract. Each bracket is bounded by $Cr^2 b_q$ by the preceding variance estimate and Cauchy–Schwarz. Row sums are bounded. At most $O(r^2)$ insertion pairs occur, counting the two pieces of a split exponential. Integrate in $t$ and use endpoint continuity to obtain the claim.

Apply this to each overlap with $r\le6n$. The root mean square per entry of the Gram difference from its free counterpart is $`O(n^4\,\mathrm{poly}(m)/q)`$. The expected normalized trace norm of that difference is at most $\sqrt M$ times this estimate by Cauchy–Schwarz on singular values. It tends to zero because $m=O(\log\log q)$ and $\sqrt M\le q/(\log q)^6$. No independence between Gram entries is needed.

## 4. Small centering errors over the diagonal

Write $\mathcal D$ for scalar diagonal matrices and $E=\mathrm{id}\otimes\phi$. On the algebra generated by $\mathcal D$ and each individual color $\mathcal S_i$, $E$ takes values in $\mathcal D$. Indeed contraction of $\mathcal S_i T\mathcal S_i$ over this color gives $`\mathrm{diag}_x\sum_y\sigma_i(x,y)T_{yy}`$. Recursive evaluation of noncrossing pairings gives the claim for polynomials with diagonal coefficients. Algebras of different colors are free over this diagonal in the following precise sense. When factors are centered by $E$ and successive colors differ, every entry is a sum of alternating products of centered scalar-algebra elements from different free families, hence has expectation zero. The same holds with diagonal insertions by absorption. Repeatedly centering and multiplying neighbors shows that $E$ on the joint algebra also takes diagonal values.

For a single color, each noncrossing pairing contribution at fixed degree $2h$ lies entrywise between $(1-o(1))^h$ and $(1+o(1))^h$ on the diagonal, by the row bounds and positivity. Odd moments vanish. The norm of $\mathcal S_i$ is at most twice the square root of the maximum row sum. Indeed its creation part $\sum_l A_{il}\otimes\ell_l$ has squared norm $`\|\sum_l A_{il}^2\|`$ by orthogonality of creation ranges, and the other part is its adjoint. Thus the diagonal expectations of all four letters tend uniformly to $b(z)I=0$ by exponential approximation. Write $\delta$ for the maximum of their norms.

## 5. A deletion bound and orthogonality

Represent a word by its vector in the trace inner product of $\tau_q\otimes\phi$. Subspaces of products of centered elements with different successive colors are orthogonal whenever the two color lists differ. To check this, take the inner product and look at the meeting ends. Distinct colors give a centered alternating word. Equal colors multiply to a centered part and a diagonal part. The centered part again gives an alternating word, while the diagonal part removes the two ends and is absorbed into the next factor. Continue until a mismatch occurs or exactly one list is empty.

Split each letter into its diagonal mean and centered part. The total vector norm of terms with more than $\eta n$ diagonal replacements, $\eta=0.002$, is at most

$$
 2^{3n}(1+\delta)^{3n}\delta^{\eta n}=o(1)
$$

since $\delta\to0$. This bound is uniform in the string. The tail can be large at modest sizes.

For a term with $k\le\eta n$ diagonal replacements, absorb the diagonal factors. After reducing any adjacent equal colors by the preceding product rule, each remaining list is a subsequence of the original color list missing at most $6k$ symbols. Here are details of the count.

* In product order the phases of the colors are $K,J,\text{signal}$, cyclically $0,1,2$. Removing $k$ factors leaves at most $k+1$ nonempty runs with successive phases increasing by one modulo three.
* Process each run left to right with a stack of reduced colors. Push on a different top, including the empty case. On an equal top either pop it and discard the incoming symbol, or merge both to one with the same color. Any resulting diagonal factors can be absorbed, keeping centering of neighbors. Within a run all pops are initial. After a push or a merge the next phase differs, and subsequent symbols push. Thus at most $k$ runs can pop and at most $k$ merges occur.
* Each further pop in a run after its first consumes a preexisting edge whose phases, read from bottom to top, move **backwards** by one modulo three. The stack after the first run has no such edge. Each later run creates at most one, where its first push attaches. Merges preserve the top phase. Consequently at most $2k$ pops occur in total. The third phase matters because backward and forward steps would coincide with two phases.
* Counting $k$ initial deletions, two per pop and one per merge bounds total loss by $6k$. A merger retains the label of the earlier occurrence. Empty residual lists cannot occur here for positive $n$.

Each surviving list contains a signal subsequence of length at least $n-6\eta n$. For large $n$ this exceeds $n-d$. Distinct coded messages therefore have disjoint reduced lists. Their retained vectors are orthogonal. The bound on the discarded norm allows each retained vector to be normalized at a further $o(1)$ cost. By §1 the free Gram matrix differs from identity by $o(M)$ in trace norm. Sections 2–3 then imply the claimed convergence in probability for actual compiled routes.

The [finite checks](reduction.txt) enumerate deletion and reduction choices for small words and also check the packing rule separately. They test the combinatorics. The analytical comparison, including integration by parts, is a written proof for independent review. The construction does not require physical generation of random matrices or of free variables.
