# When a memory of the route makes a sign observable

**R571 · Finite identifiability theorem with computer-assisted witnesses**  
[Model and exact sign proof](Local.md) · [Replay](handed.py) · [Transcript](handed.txt) · [Selected algebra in Lean](Mark.lean)

Two models give exactly the same distribution of the site count when the doors are exchangeable. A record of a journey through the very same doors changes what one can infer. We give a finite test with a strict sign for every full-support distribution, a lower bound on the number of door labels the test must retain under exchangeability, and a failure of the shortest natural test.

## 1. Observation model

Use [Local §§1–4](Local.md) at fixed $q\ge2$, $N=q^2$, $n=4N$, $b>0$, $h=5+b$ and the explicit oriented simplex there. Let $\sigma=+1$ for those spin rows and $-1$ for their quaternion adjoints. Prepare the open midpoint of **two** identical layers of the chosen orientation. On a fixed tuple $U$ measure

$$
Y=(N_A-2N)/(2N),\qquad |Y|\le1,\qquad
\mathbb E_\sigma[Y\mid U]=\sigma m(U),\qquad m=\Delta_A/(4N).
$$

A single randomized sign bit with conditional probability $(1+Y)/2$ of returning $+1$ suffices. The whole experiment stays at half filling. The interpretation of the count, the door labels and the distinction between A and B must stay fixed across preparations. The particle-hole unitary in Local exchanges the descriptions if the apparatus transforms with them. More generally, conjugating an initial state and every outcome map by the same unitary conjugates the unnormalized conditional state along each history by induction. Its trace is unchanged, even for adaptive choices. Labels that move with the unknown convention cannot break that equivalence.

Assume separate, conditionally independent **return** trials on the same frozen tuple. A word of even length alternates traversals between sites. It yields a bit with success probability

$$
\chi_w(U)=q^{-2}|\mathrm{Tr}(U_{i_1}U_{i_2}^\dagger\cdots U_{i_{2k}}^\dagger)|^2 .
$$

For example, apply the fundamental route to one leg of a normalized maximally entangled pair and project onto the pair again. This is an explicit resource. Its availability and a nondestructive way of retaining the tuple are additional physical requirements. The rule also describes an oracle simulation without access to the entries of the matrices. Signed postprocessing is classical.

**What fails without the record.** An odd permutation of the five doors exchanges the two models up to spin frames. For an exchangeable tuple law, the unconditioned distribution of $Y$ is exactly the same. Redrawing independent tuples for all the returns does not help. Even with matched returns, if a transcript of the route experiment refers to at most three different labels, interchanging two unused labels makes its joint probability with any site count the same under either orientation. This works path by path for adaptive classical choices with orientation-independent randomization. It assumes the other available data are invariant under that interchange. Thus at least four labels must occur together somewhere for any such protocol to work.

## 2. A universal finite return experiment

**Claim.** Some explicit random combination of return bits gives $|X|\le1$ with

```math
 \mathbb E_\sigma[XY]=\frac{\sigma}{C_*}\,\mathbb E[r(U)m(U)^2],
 \qquad r(U)>0,\quad C_*>0 .
```

It uses at most $8(q^2-1)-2$ total door traversals in a trial, plus the separate site mark. This bound is on total path length, including repeated traversals. It leaves classical compilation, storage and the number of trials unbounded as $q$ grows. By the all-rank witness and continuity the right hand side has strict sign $\sigma$ for any full-support law. The same holds whenever $\Pr(m\ne0)>0$. Independent trials with mean magnitude $\mu>0$ give wrong-sign probability at most $\exp(-k\mu^2/2)$ after $k$ trials, counting ties against the decision. No useful lower bound on $\mu$ is promised.

**Graph calculation.** Use a site projection $P$ on one hand and hand inclusions $E_1,E_2$ (upper, lower). Define

```math
 L_0=\begin{pmatrix} B&C\\-C^\dagger&B\end{pmatrix},\qquad
 K=E_1^\dagger L_0^{-1}E_2=-B^{-1}C(B+C^\dagger B^{-1}C)^{-1}.
```

The Hermitian part of $L_0$ is at least $bI$. The occupied subspace $T E_2$ is the graph with columns $(K,I)^\top$ in block notation. Set $W=(I+K^\dagger K)^{-1}$. Direct projection gives

```math
 2Nm=\mathrm{Tr}\,P(KWK^\dagger+W-I)
 =\mathrm{Tr}\,W(K^\dagger PK-PK^\dagger K).
```

The last equality uses cyclicity and commutation of $W$ with $K^\dagger K$. The fixed paired-color line $\omega=I/\sqrt q$ has $C=0$ and contributes zero to this difference. In the next construction remove that line, retaining the **original** $2N$ in this equation. The reduced hand dimension is $d=4(N-1)$.

**Clearing the inverse.** For real $s$ put

```math
 D(s)=\begin{pmatrix}
 L_0&E_2 e^{-sP}E_2^\dagger\\
 -E_1 e^{sP}E_1^\dagger&L_0^\dagger
 \end{pmatrix}.
```

Schur elimination and $\det(I+AB)=\det(I+BA)$ give

$$
 \det D(s)=|\det L_0|^2\det(I+K^\dagger e^{sP}K e^{-sP}).
$$

The rightmost factor is positive by similarity to identity plus a positive semidefinite matrix. Its logarithmic derivative at zero is $2Nm$. Before removing $\omega$, $\det D(0)$ is exactly the two-layer open weight, since $\det L_0=\det B\det(B+C^\dagger B^{-1}C)$ and the graph has Gram matrix $I+K^\dagger K$ in these coordinates.

**Why half the degree suffices.** Let $X_0$ exchange the two large blocks. Then $X_0D(s)$ is Hermitian. Use a Hermitian-matrix basis for the paired colors, so their actions are real orthogonal. The real skew unitary $J=iY_{\rm Pauli}$ on spin, extended identically elsewhere, satisfies $J\overline{D(s)}=D(s)J$ and commutes with $X_0$. Therefore $X_0(I+zD(s))J$ is skew-symmetric for real $z$, and hence as a polynomial in $z$. By the Pfaffian determinant identity,

$$
 \det(I+zD(s))=R(z,s)^2,\qquad R(0,s)=1,\qquad \deg_z R=2d .
$$

Take the ratio of the Pfaffian to its value at zero. For $z>0$ the Schur argument still applies with diagonal block $I+zL_0$ and both couplings scaled by $z$. Thus the normalized root stays positive on the positive real ray. Its leading coefficient $r_s$ is positive, $r_s^2=\det D(s)$, and $`r'_0=Nm\,r_0`$. Set $r=r_0$.

**From matrices to bits.** Obtain $r_s$ by taking coefficient $2d$ in the formal series

```math
 \exp\left(\tfrac12\sum_{j=1}^{2d}(-1)^{j+1}
         \mathrm{Tr}(D(s)^j)\,z^j/j\right).
```

Differentiate at zero in $s$ and divide by $N$. This polynomial equals $r m$. Each differentiated term uses at least one door-free factor. Expand every trace over its site, hand, spin and block indices. Only off-site hops carry paired colors, so each closed path uses an even number of traversals, alternating $V_i$ and $V_j^\dagger$ with $V_i=U_i\otimes\overline U_i$. A cyclic shift starts at A. The reduced color trace equals $N\chi_w-1$, also for the empty path. Thus the total length in each product is at most $2d-2$. Take the real parts of the known coefficients. This is a finite algorithm depending only on $q,b$ and the reference convention.

Write the result as $\sum_\alpha c_\alpha\prod_j\chi_{w_{\alpha j}}$. Draw a term with probability $`|c_\alpha|/C_*`$, $`C_*=\sum_\alpha |c_\alpha|`$. Return its sign times the product of independent bits for its paths. The empty product is one. Conditional expectation gives $`rm/C_*`$. Conditional independence of the site count now proves the claim. This construction can waste most trials through coefficient cancellation.

There is also a **single** route with nonzero correlation for each specified law with $\mathbb E m^2>0$, possibly depending on the law. Indeed $D=D(0)$ is invertible and depends continuously on a compact domain. For $`M>\max_U\|D\|`$, expand $D^{-1}=M^{-2}\sum_{j\ge0}(I-D^\dagger D/M^2)^j D^\dagger$ uniformly. In $\mathrm{Tr}(D^{-1}D'(0))/(2N)$ each term is a single trace, hence a linear combination of route probabilities. If all correlations with $m$ vanished, including the empty path, the limit would give $\mathbb E m^2=0$. This existence argument supplies no uniform length bound.

## 3. The shortest route works generically and can fail exactly

Let $a_0=\det[g_1,g_2,g_3,g_4]=-5\sqrt5/16$. Define

$$
 A(U)=\frac1{120}\sum_{\pi\in S_5}\mathrm{sgn}(\pi)
             \chi_{\pi(1)\pi(2)\pi(3)\pi(4)}(U).
$$

One uniformly chosen ordering and its signed return bit have this conditional mean. For an exchangeable law, $\mathbb E[mA]=\mathbb E[m\chi_{1234}]$ since $m$ alternates. For any fixed full-support law independent of $b$, the correlation is nonzero except at isolated values of $b>0$, hence at most finitely many in the original compact interval.

**Proof.** Write $B=hI-S_0$. As $h\to\infty$ a uniformly converging inverse expansion gives

$$
 K=-C/h^2-(S_0 C+C S_0)/h^3
 -(S_0^2 C+S_0 C S_0+C S_0^2-CC^\dagger C)/h^4+O(h^{-5}).
$$

The site difference uses $f(KK^\dagger)-f(K^\dagger K)$ with $f(x)=x/(1+x)$. Only even total hop counts survive. Terms with two spin matrices vanish in the difference after the spin trace, by taking the odd part under $G\mapsto G^\dagger$ and using the real simplex overlaps. At order $h^{-6}$ the surviving term before division by $2N$ is $`-2\mathrm{Tr}\,P[(CC^\dagger)^2-(C^\dagger C)^2]`$. The four-form in Local §3 and the zero sum of spin rows give

```math
 m=-480\,a_0 A/h^6+O(h^{-8}).
```

At $q=2$ the witness in Local gives $A=-608/10935$. At higher rank, add independent uniform scalar phases on a spectator block of dimension $q-2$, one phase per door. In each four-distinct-label word the cross term has mean zero over these phases, and the constant spectator term cancels in the signed sum. The average of $A$ over the added phases is therefore $4/q^2$ times the rank-two value. Thus $A$ is nonzero somewhere at every rank. Full support gives $\mathbb E A^2>0$. The dependence on $b>0$ is real analytic locally uniformly in the tuple by compactness and invertibility. Integration preserves this analyticity. The leading coefficient of $\mathbb E[mA]$ is nonzero, as claimed. Large $h$ is used to prove a nonidentity, with no extrapolation of the leading sign into the baseline interval. The fixed-law qualification matters for ensembles reweighted as $b$ changes.

**Failure at the baseline.** At $q=2$, $b=3/4$, use first the doors in Local and then the rows below divided by three, in the same quaternion basis.

```math
 \begin{pmatrix}
 1&0&2&-2\\0&-1&2&-2\\0&-2&2&-1\\2&-1&0&2\\3&0&0&0
 \end{pmatrix}.
```

| Tuple | Exact $A$ | $m$ (rounded) | Sign of $m A$ |
| --- | ---: | ---: | ---: |
| First | $-608/10935$ | $-0.000759592812$ | positive |
| Second | $208/98415$ | $-0.000012679119$ | negative |

The sign of $m$ follows by the [integer reconstruction](local.py) of Local §5 in each case. The new rows have the same squared norms, hence the same coefficient bounds. The [second check](handed.py) evaluates the reconstructed site numerator at $4b=3$. It also checks the half-degree recursion modulo a prime and compares graph, Gram and derivative formulas.

Uniformly permute either tuple to make an exchangeable law. The products keep their respective signs. Mix a sufficiently small common component of product Haar measure into each law, so both laws have full support and the signs persist. A convex combination now has $\mathbb E[m A]=0$ exactly. Under that law every single four-step return has zero correlation with $Y$ by permutation and the unused-label argument. With the randomized single-bit version of $Y$, these two binary outputs then have identical joint laws in either orientation. This refutes a universal four-step rule in that observation class. Information in a full histogram, longer paths or multiple matched returns is a different question.

## 4. Why a finite sign need not be large

For relatively commuting doors the sign vanishes exactly. Fix the fifth door as identity by a site frame change. Diagonalize the other four simultaneously. In each paired-color block the two off-site spin entries of $C$ use a complex combination of the five simplex rows and its coefficient conjugate. Their real and imaginary parts span at most two dimensions in $\mathbb R^4$. A reflection fixing this span leaves the block unchanged. Compose it with quaternion dagger and absorb the resulting proper rotation by two spin basis changes as in Local §1. The spin-summed site count is unchanged, forcing $m=0$.

Suppose the four relative doors are $V_j=e^{iH_j}V_j^0$ with commuting $V_j^0$, Hermitian $H_j$, $`\epsilon^2=\sum_j\|H_j\|_F^2`$. Then, at fixed $b>0$,

```math
 |m|\le C_b\,\epsilon^2/q .
```

Indeed the first derivative at a diagonal tuple vanishes on diagonal perturbations by commutation and on all others by averaging simultaneous conjugations by diagonal phases. Along $e^{itH_j}V_j^0$, paired door derivatives have Frobenius norm at most $`2\sqrt q\|H_j\|_F`$ and second derivatives have trace norm at most $`4q\|H_j\|_F^2`$ by tensor expansion and $`\|H_j\|_1\le\sqrt q\|H_j\|_F`$. Finite site and spin blocks change constants only. The same orders hold for $L_0^{-1}$ by differentiating the inverse twice, using $`\|L_0^{-1}\|\le1/b`$ and the trace norm bound on products of two Frobenius factors. They propagate to $K,W$ since $`\|W\|\le1`$, and to the unnormalized graph trace. Divide by $2q^2$ and integrate the second derivative. This argument needs no spectral spacing.

Under the [R566 polynomial comparison](../../relay-2027-01-02/Draft-R566/Polynomial.md) at $\beta=q^{96}$ the relative Frobenius error can be taken $q^{-21+o(1)}$ on its good event, so this **two-layer diagnostic evaluated on those tuples** is $O(q^{-43+o(1)})$. It does not estimate the mark at the growing midpoint length used to select the tuples. For any $|X|\le1$ from matched returns independent of the site result conditional on the tuple, $|\mathbb E[XY]|\le\mathbb E|m|$ by conditioning. Exact detectability can coexist with a very weak signal. This is a bound on this mean-based procedure, with no conclusion about all possible measurements.

## Context and proof boundary

The particle-hole construction uses established exterior-algebra machinery. See [Zirnbauer, Particle-Hole Symmetries in Condensed Matter](https://arxiv.org/abs/2004.07107) for context on conventions and [Knuth, Overlapping Pfaffians](https://arxiv.org/abs/math/9503234) on Pfaffian algebra. Our unitary intertwiner is defined explicitly in Local §2. The model-specific reach of a matched route record is the question studied here. There is no claim of priority for the underlying identities. [Lean](Mark.lean) covers selected trace, averaging and positivity steps. The construction of the experimental resources, asymptotic inputs and physical applicability remain separate.
