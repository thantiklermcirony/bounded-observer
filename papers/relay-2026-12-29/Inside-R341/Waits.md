# When two answers change in one tick

**Daniel John Murray · Bounded Observer · R341 · Finite observations and their precision**

[Guide](README.md) · [Return graph](Reach.md) · [Numerical test](waits.py) · [Results](waits.txt)

Two bits are different after a wait. Did one interaction change both, or did two ordinary changes happen during the same wait? There is a way to set error bars on that distinction. It needs a scale for the fastest allowed dynamics.

## 1. An observable event

Use one static Hermitian generator $H$, $U(t)=e^{-itH}$, and the same projective reading at both ends of a wait, starting in $I/D$. Let $E$ be any symmetric list of pairs of different labels. For instance, ask if more than $k$ answers changed. Count the selected pairs without conditioning on the first reading. The probability and the quantity of interest are

$$
p(t)=\sum_{(i,j)\in E}\tau(P_jU(t)^\dagger P_i U(t)),\qquad
a=\sum_{(i,j)\in E}g_{ij}(H)=p''(0)/2.
$$

Each block starts from zero and has derivative $-iP_iHP_j$ at zero. Squaring gives the assertion. Symmetry gives $p(-t)=p(t)$ by exchanging the two readings. An individual directed pair can be recovered by halving the result for its symmetric pair, since $H$ is Hermitian. Thus all occupied edges and all answer-count tails in [Reach](Reach.md) are in principle accessible.

## 2. Finite precision without fitting frequencies

Take readings at $h,2h,\ldots,Nh$. Let $\Omega$ be a known upper bound on the spectral width of the entire generator. Set

$$
w_j=\frac{2(-1)^{j+1}(N!)^2}{j^2(N-j)!(N+j)!},\qquad
\widehat a=\frac1{h^2}\sum_{j=1}^N w_j \widehat p(jh).
$$

If the reported probabilities differ from the actual ones by at most $\epsilon_j$ simultaneously, then

$$
\boxed{|\widehat a-a|\le
\frac{(N!)^2h^{2N}\Omega^{2N+2}}{2(2N+2)!}
+\frac{\sum_j|w_j|\epsilon_j}{h^2}.}
$$

The first term controls finite waits. The second controls measurement errors. A timing error of magnitude $\eta_j$ can be included by adding $\Omega\eta_j/2$ to $\epsilon_j$, since $|p'|\le\Omega/2$. If probabilities come from counts one must first establish joint error bounds. Very short waits can magnify noise badly.

**Proof.** For each first label $j$, the allowed last labels form a projection $Q_j$. Differentiate the conjugation of $Q_j$ by the wait. Subtract the spectral midpoint of $H$ and $I/2$ from $Q_j$ before commutation. Each commutator increases the operator norm by at most $\Omega$ and $`\|Q_j-I/2\|\le1/2`$. Summing expectation bounds with weights $\tau(P_j)$ gives $|p^{(r)}|\le\Omega^r/2$ for $r\ge1$.

Interpolate the even function at $0,\pm h,\ldots,\pm Nh$ with an even polynomial of degree at most $2N$. This amounts to ordinary interpolation at the squared nodes. The coefficient of $t^2$ is the stated sum with the true probabilities, by expanding the Lagrange basis and using $p(0)=0$. Subtract the interpolant and a multiple of $t^2\prod_{j=1}^N(t^2-j^2h^2)$ chosen to annihilate the quadratic coefficient of the difference. At zero the difference now has a zero of multiplicity at least four, and the other $2N$ nodes remain zeros. Repeated Rolle gives the bound on that multiple using the derivative of order $2N+2$. Multiplying by $(N!)^2 h^{2N}$ gives the first error term. The data term follows from the triangle inequality.

The measurement term is at most $\pi^2\max_j\epsilon_j/(3h^2)$. The first term decays geometrically up to polynomial factors for $\Omega h<2$. A positive lower limit certifies activity. An interval containing zero gives an upper bound on missed weight. It cannot prove the absence of a link.

## 3. How much does an undetected edge matter?

If a forbidden symmetric block collection has $a\le\alpha$, delete it to obtain a Hermitian $H_0$. Then $`\|H-H_0\|_{\rm op}\le\sqrt{D\alpha}`$ by the ordinary Frobenius norm. Integrating the difference of the two unitary evolutions gives

```math
\|U(t)-U_0(t)\|_{\rm op}\le |t|\sqrt{D\alpha}.
```

Any event probability on a fixed preparation changes by at most this bound, capped at one, by pure-state trace distance and purification. A small average under the whole trace can be a poor guarantee for a special state in a large system. With spectral midpoint removed, a similar telescoping bound on $`r`$th powers is $r\sqrt{D\alpha}(\Omega/2+\sqrt{D\alpha})^{r-1}$. This provides a quantitative version of the missing-path tests.

## 4. Exact identification in the ideal finite model

If $D$ is an upper bound on dimension and $\Omega h\le\pi$, then **$D(D-1)$ positive waits suffice** to determine $a$ from exact probabilities. The symmetric event has a cosine expansion on at most $D(D-1)/2$ positive energy gaps plus a constant by diagonalizing $H$. Coefficients may be signed. If two such models agree through that many waits, including known $p(0)=0$, their difference uses at most $D(D-1)+1$ distinct nodes $u=\cos(\omega h)$. Their values are moments against the Chebyshev polynomials $T_j(u)$ from degree zero through $D(D-1)$. These polynomials span all polynomials up to that degree, so Lagrange interpolation at the distinct nodes forces every weight to vanish. Each node represents a unique gap on the promised interval. Thus the functions agree everywhere, including their second derivatives. This is an identifiability bound and can be ill-conditioned.

No frequency restriction can be inferred from agreement at integer ticks alone. The generators zero and $(2\pi/h)P$ for any projection $P$ give identical tick operators at every integer multiple of $h$. Taking $P$ onto a superposition of two distant records changes generator reach arbitrarily while preserving that entire sampled record. Conversely a sum of independent single flips and a simultaneous full-string flip have the same tick at a suitable time up to a global phase. Their short-time behavior differs. The [calculation](waits.txt) includes both controls.
