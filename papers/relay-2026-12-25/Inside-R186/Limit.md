# What a small sample cannot see

[Guide](README.md) · [Apparatus](Main.md) · [64-pointer proof](Errors.md) · [Simulation](counts.txt)

**Theorem.** With one shared scale and the fixed five density windows, the distribution of the recorded count converges in total variation to
$$
 \Pr(K=2j)=\frac{\binom{2j}j}{4^j\sqrt{1+\nu}}
 \left(\frac{\nu}{1+\nu}\right)^j,\qquad
 \Pr(K=2j+1)=0 ,
$$
where
$$
 \chi=\lambda\beta^2B_2/8,\qquad \nu=(2-4\chi+32\chi^2)^2 .
$$
The probability of a nonempty record tends to $1-1/\sqrt{1+\nu}\simeq0.55278594$. Nevertheless the reduced state of **any preselected $o(N)$ constituents**, including their pointers, tends in trace distance to the blank product obtained under the common rate. Every fixed fraction of the sample smaller than the whole loses some of the parity information.

This is a statement about one uniformly populated symmetric mode and sampling without knowing the answers. No separation into independent regions is assumed. There is no bound here on the information available to someone allowed to query a collective observable.

## 1. Which terms survive?

Use the symmetric data basis $|j\rangle$ of $j$ ones, padded by zeros into the space of square summable sequences. Let $a$ lower $j$ with coefficient $\sqrt j$, and $a^\dagger$ raise with coefficient $\sqrt{j+1}$. Write $Q=a+a^\dagger$, $P=i(a^\dagger-a)$, so $[Q,P]=2i$. In this embedding
$$
 X_N/\sqrt N\longrightarrow Q,\qquad Y_N/\sqrt N\longrightarrow P
$$
on finite sequences. Indeed the upward entry of the first is $\sqrt{(j+1)(1-j/N)}$ and the downward entry is its transpose. The second has upward multiplier $i$ and downward multiplier $-i$. The limit is a fluctuation mode. For background see [Michoel and Nachtergaele on large-spin limits](https://arxiv.org/abs/math-ph/0310027).

Here is justification for passing functions of those operators to the limit. Extend finite matrices by zero off the truncated space. Every fixed moment on a finite vector converges because each application changes $j$ by at most one. On such a vector supported through $r$ the norm after $k$ applications is bounded by $2^k\sqrt{(r+k)!/r!}$ times its norm, uniformly. Finite vectors are analytic for the limiting quadratures, giving their self-adjoint closures and determinate scalar moment laws. Equivalently one may realize them as position and momentum on the Hermite basis. The second moments give tightness, the higher moments give uniform integrability at every fixed degree, and determinacy fixes every subsequential limit. Polarization gives convergence of matrix elements for bounded continuous functions. The same holds for uniformly bounded multipliers converging uniformly on compact sets to a continuous limit by truncating tails first. Apply the argument also to their absolute squares. Convergence of norms and weak convergence give strong convergence on finite vectors, then on every vector by uniform boundedness.

Pull the ideal conjugate $Y$ rotations out of the first four windows. The residuals in those rotations commute with $Y_N$. The middle phase is even, and the ideal rotation sends $Z_N$ to $\pm X_N$ under conjugation. The exact data operation becomes

```math
 R_{-,N}(Y_N/\sqrt N)\,
 \exp(iF_N(X_N))\,R_{+,N}(Y_N/\sqrt N).
```

Here $R_{\pm,N}(y)$ are the exponentials of the remaining phases after subtracting the constant and linear terms from $`-N\lambda\int\sqrt{1\pm\beta b y/\sqrt N}\,dt`$. On every bounded $y$ interval these tend uniformly to $e^{i\chi y^2}$. Likewise $F_N(\sqrt N y)\to y^2$ locally uniformly by [Errors §2](Errors.md). Extend unitary multipliers arbitrarily with modulus one outside the range needed for each $N$. The strong convergence above and a three-term telescoping difference give the limiting state
$$
 |\Psi\rangle=U|0\rangle,\qquad
 U=e^{i\chi P^2}e^{iQ^2}e^{i\chi P^2}.
$$
In particular the errors in the two weak controls do not vanish completely. Keeping their quadratic terms changes the limiting answer slightly.

## 2. Exact count distribution

The three factors give linear shears under conjugation. With $U^\dagger(Q,P)^T U=S(Q,P)^T$ the matrix is

```math
 S=\begin{pmatrix}1&-4\chi\\0&1\end{pmatrix}
   \begin{pmatrix}1&0\\4&1\end{pmatrix}
   \begin{pmatrix}1&-4\chi\\0&1\end{pmatrix}
 =\begin{pmatrix}1-16\chi&-8\chi+64\chi^2\\4&1-16\chi\end{pmatrix}.
```

These identities follow directly by differentiation in position or momentum space on Schwartz vectors. Thus $U^\dagger aU=u a+v a^\dagger$ with $|u|^2-|v|^2=1$ and $|v|^2=\nu$. Inverting gives $(\bar u a-v a^\dagger)|\Psi\rangle=0$. Its coefficient recursion kills the odd entries. Successive even probabilities have ratio $(2j+1)\nu/[(2j+2)(1+\nu)]$. Normalizing by the binomial series gives the stated law. In spin language the finite operation approaches the number statistics of a squeezed vacuum.

Norm convergence gives total variation convergence of the data count and therefore tightness. To include the actual pointer coupling, restrict to $j$ data ones. There $D_N$ has norm at most $j$, and the nonlinear phase remainder for the copy is bounded by $4\chi(1-2\beta)^{-3/2}j^2/N$. At each fixed $j$ this tends to zero. The orthogonal data sectors with $j$ above any fixed cutoff have small total probability uniformly for all sufficiently large $N$. Taking the cutoff large proves that the physical copy and the ideal copy on the actual incoming state differ by a vector going to zero. No convergence of unbounded moments of the finite count was needed. This completes the first claim.

## 3. How much of the record is needed?

In the ideal copy, conditioned on $j$ ones, the probability of seeing any one among $k$ preselected particles is at most $kj/N$ by symmetry. With a cutoff $R$ this gives an unconditional upper bound of $kR/N+\Pr(J>R)$. The trace distance of the joint sample from its pure blank product is bounded by the square root of this probability. Use tightness, $k/N\to0$ and the copy estimate. This proves the second claim even for collective measurements on that sample.

More quantitatively, retain a fraction $f$ of the particles, independently of outcomes. At any fixed $j$ the hypergeometric sampling law tends to binomial thinning with retention $f$. Tightness permits averaging over $j$. The probability generating function of the retained count tends to
$$
 G_f(t)=\big[1+\nu(1-(1-f+ft)^2)\big]^{-1/2},\qquad -1\le t\le1.
$$
The nonempty probability tends to $1-G_f(0)$ and the odd probability to $(1-G_f(-1))/2$. For $`0<f<1`$ the latter is strictly positive. The limiting parity score of [Errors](Errors.md), with the all-changed endpoint negligible for a growing sample, is $G_f(-1)-G_f(0)$. It is positive **exactly when $f>2/3$**. Indeed one needs $(1-2f)^2>(1-f)^2$, or $f(3f-2)>0$. The same threshold holds at any finite $N$ for independent detector thinning of a nontrivial purely even count if the score subtracts only the empty probability and the parity contribution of an all-changed endpoint is retained. For that auxiliary statement compare $(1-2f)^j$ to $(1-f)^j$ term by term for even $j$. The finite 64-particle null test instead subtracts both endpoints.

The fraction $2/3$ is specific to this score. A single nonempty observation could reject an ideal always-blank rule at any positive retention. It could also arise from ordinary noise. The parity score addresses a larger class of product mixtures. Independent missing records, selecting the most active records and ignoring the geometry are different physical operations.
