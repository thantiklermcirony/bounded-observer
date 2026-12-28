# How quickly can a fact become shareable?

**Daniel John Murray · Bounded Observer · R341 · Finite static dynamics**

[Guide](README.md) · [Calculation](speed.py) · [Results](speed.txt)

An apparatus has one input bit and many initially uninformative registers. At what time could every reader learn the input? The answer depends on whether the blank has a definite reading and whether *any* chance of error is acceptable. Under one set of assumptions the fastest possible writer is required to have a specific spectrum of accessible energies. This supplies a check on the whole time course of a return.

| Writing task | Result for the dimensionless time $\Delta T$ |
|---|---|
| $m$ readers, balanced error at most $\delta<1/2$, each step of the generator changes the score by at most $b$ | At least $m(1-2\delta)/(2b)$. The coefficient is asymptotically sharp even with one fixed generator, $b=1$ and errors tending to zero. |
| Perfect, common definite starting score $s$ | At least $\frac{\pi}{2}\max(\lceil s/b\rceil,\lceil(m-s)/b\rceil)$. Attained for integer scores and positive integer $b$. |
| Perfect, two sharp commuting bits, $b=1$, arbitrary common blank | Minimum $\arccos(3-2\sqrt2)\simeq1.39837$. A pair of independent coherent blanks attains it. The best definite score costs $\pi/2\simeq1.57080$. |

The last two rows are about exact perfection **at a chosen instant**. All rates refer to the spectral width of the entire finite generator in the model. No timing claim for an actual laboratory device is made here.

## 1. A speed limit that uses only changes in the score

Let $H$ be a finite Hermitian matrix, $U(t)=\exp(-itH)$ and $\Delta=(\max E-\min E)/2$ its spectral half-width, in units with $\hbar=1$. Include any clock, control or auxiliary whose dynamics is used in the experiment. Let $M_j$ be the fixed effect for a report of one by reader $j$, after any local decoding, with $0\le M_j\le I$. Define

```math
C=\sum_{j=1}^m M_j,\qquad
b=\max\{|r-s|:P_r H P_s\ne0\},
```

where $P_r$ projects onto score $r$ of $C$. Take $b=0$ when there is no such pair. The score need not have integer eigenvalues. The report effects may even fail to commute if they are tested on separate runs. Then their sum is a mathematical score for the separate tests. Interpreting them as separately accessible records in one run costs additional physical assumptions. Our constructions use disjoint ordinary bits.

The operator bound below is already known in the quantum battery setting. See [Gyhm, Šafránek and Rosa, Theorem 1 and Eq. 9](https://arxiv.org/pdf/2108.02491), with their energy observable playing the role of our score and their drive playing the role of $H$. We give a short Fourier proof, related to [operator Bernstein inequalities](https://arxiv.org/abs/1003.3982).

```math
\|[C,H]\|\le b\Delta .
```

Subtract the spectral midpoint from $H$ to obtain $A$ of operator norm $\Delta$. If $b=0$ the conclusion is immediate. For $b>0$ the scalar identity

$$
x=\frac8{\pi^2}\sum_{j=0}^{\infty}
 \frac{(-1)^j}{(2j+1)^2}\sin\left(\frac{(2j+1)\pi x}{2}\right),\qquad |x|\le1
$$

is the Fourier sine series of the odd period-four triangle equal to $x$ on $[0,1]$ and $2-x$ on $[1,2]$. Integration on those intervals gives the coefficients, and absolute convergence gives the continuous sum. At $x=1$ the absolute coefficients sum to one. Substitute each score difference divided by $b$ in the nonzero blocks of $A$. For $u=(2j+1)\pi/(2b)$ the sine multiplier on $A$ is

$$
\frac{e^{iuC}Ae^{-iuC}-e^{-iuC}Ae^{iuC}}{2i}.
$$

Its norm is at most $\Delta$. Summing gives the bound. A two-level flip between scores zero and $b$ attains the commutator bound.

Suppose the two launches have the same initial mean score. At time $T$ let $\delta_j$ be the error for reader $j$ with the two source labels equally likely. The mean score on launch one minus that on launch zero is exactly $\sum_j(1-2\delta_j)$. Its derivative has magnitude at most $2b\Delta$ since each individual mean has derivative $i\langle[H,C]\rangle$. Hence for average error at most $\delta$,

$$
\boxed{2b\Delta T\ge m(1-2\delta).}
$$

For a known initial bias subtract the initial difference on the right. Neither independence of errors nor a choice of spatial metric enters. Reusing one physical report under several names can scale up $b$ along with the score. This bound alone does not certify independent storage. With a time-dependent generator one gets the corresponding integral of $2b(t)\Delta(t)$. The exact spectral arguments below need a single static generator.

## 2. A faster test for a claim of perfect writing

Suppose the launch vector $\psi$ has definite score $s$ and arrives with certainty in score $r\ne s$. Put $n=\lceil |r-s|/b\rceil$. Products of fewer than $n$ factors of $H$ cannot span that score difference. Consequently

```math
\langle\psi|H^j U(T)|\psi\rangle
  =\sum_E p_E E^j e^{-iTE}=0,\quad 0\le j<n,
\qquad p_E=\|P^H_E\psi\|^2 .
```

A mixed launch can be purified with an idle register. Suppose $`2\Delta T<n\pi`$. Choose a phase so the real part of the phased exponential has fewer than $n$ zeros in the energy interval and no zero at an occupied energy. Such a phase exists because the zeros have spacing $\pi/T$ and the spectrum is finite. Multiply by a real polynomial with one simple root at each of those zeros and choose its overall sign. The product is strictly positive at every occupied energy. This contradicts the moment equations. Thus

$$
\boxed{\Delta T\ge n\pi/2.}
$$

Perfect decisions force the two outputs into scores zero and $m$, since a sum of effects has those extremal means only with certainty there. Apply the one-way result to each branch of a common definite blank. For positive integer $b$ and integer $s$ between zero and $m$, the result is sharp. Prepare $s$ ones and $m-s$ zeros. On input zero partition the ones into groups of size at most $b$ and apply the sum of their group flips as generator. On input one do this for the zeros. The two generators form a single block diagonal matrix controlled by the source. Within each branch the flips commute and square to identity. Time $\pi/2$ flips every required group. The larger group count is exactly $\Delta$ if both partitions use as few groups as possible. Source, blank and all controls are finite. This simple device allows the source direct access to all groups.

### Equality selects the spectrum seen by the source

At equality $2\Delta T=n\pi$, set $z=(E-E_{\min})T/\pi$ in $[0,n]$. The polynomial

$$
p(z)=\prod_{j=1}^{n-1}(j-z)/n^{n-1}
$$

has degree $n-1$, with empty product one, and $p(z)\sin(\pi z)$ is nonnegative and zero exactly at the integers in this interval. The moment equations force its expectation to be zero. Thus only the $n+1$ equally spaced energies $E_{\min}+j\pi/T$ can occur. Their weights solve $\sum_j(-1)^j p_j j^\ell=0$ for $`0\le\ell<n`$. The matrix has rank $n$ by Vandermonde interpolation. The $`n`$th finite difference annihilates every polynomial of lower degree, so the unique normalized answer is

$$
p_j=2^{-n}\binom nj,\qquad
|\langle\psi|U(t)|\psi\rangle|^2=
\cos^{2n}\left(\frac{\pi t}{2T}\right).
$$

This prediction concerns the branch attaining the bound. The subspace reached from that launch by polynomials of $H$ is equivalent, after the energy shift, to the symmetric ladder of $n$ two-level flips starting at one pole, with flip coefficient $\pi/(2T)$ and the appropriate scalar midpoint. Both cyclic systems have the same weighted spectrum. Identifying their normalized spectral components constructs a unitary equivalence. Degeneracies or other dynamics outside that subspace remain free. Related engineered transfer constructions include [Christandl and colleagues](https://arxiv.org/abs/quant-ph/0411020). The deduction here depends on saturation, not merely on seeing some copies.

For a finite-error diagnostic at this same time and spectral width, let $\epsilon$ be the probability of missing the stated target score. The norm of $p(z)$ as a function of the normalized generator is at most one on this interval. Its matrix elements from the initial to the target score vanish by degree. Cauchy–Schwarz on the missed component therefore gives

```math
0\le\sum_E p_E\,p(z_E)\sin(\pi z_E)\le\sqrt\epsilon .
```

This weighs off-grid energy against missed transfer. It is an inequality, and can be weak. It requires known starting score and known full spectral bounds.

## 3. A coherent blank can beat every definite score

Take $m=2$ sharp commuting bits, so the possible scores are $0,1,2$. Let $b=1$. Only equality of initial means is required. For exact writing the optimum over such launches is

$$
\Delta T=\arccos(3-2\sqrt2).
$$

**Lower bound.** Work backwards from either perfect output. Subtract the energy midpoint and divide by $\Delta>0$ to obtain $A$ with spectrum $\xi\in[-1,1]$. Write $t=\Delta T$. We need only consider $`0<t\le\pi/2`$. With expectations taken in that output's spectral distribution put $u=\cos t$ and $z=\mathbb E\cos(t\xi)\in[u,1]$. In the reversed launch let $p_{\rm same}$ and $p_{\rm opp}$ be the probabilities of the starting and opposite endpoint scores of this reverse trip. The overlap with the perfect output gives $p_{\rm same}\ge z^2$. The opposite score cannot be reached by $I$ or $A$, so

$$
p_{\rm opp}\le\mathbb E |e^{it\xi}-z-i\xi\sin t|^2
\le (1-z)(z-u).
$$

For the second inequality let $s=t|\xi|$. Decreasing $\sin s/s$ and increasing $\tan(s/2)/s$ on this interval give

```math
0\le \sin s-(s/t)\sin t
 \le \sin s\,\frac{\cos s-\cos t}{1+\cos s}.
```

The upper bound follows by moving the term in $\sin t$ to the other side and using $\sin s/(1+\cos s)=\tan(s/2)$. Squaring gives at most $(1-\cos s)(\cos s-u)$. Add the mean square of $\cos s-z$ to obtain the result.

If both branches had $p_{\rm same}>p_{\rm opp}$, their initial means would lie strictly on opposite sides of one. Thus at least one requires $z^2\le(1-z)(z-u)$. The quadratic $2z^2-(1+u)z+u$ must have nonnegative discriminant, giving $u\le3-2\sqrt2$.

**Attainment.** Set $u=3-2\sqrt2$, $T=\arccos u$ and $p=(1-\sqrt{1-2u})/2$. The blank is a product of two pure qubits with positive real amplitudes and respective probabilities $p,1-p$ of reading one. It is identical for the two source labels. In the ordered basis $|00\rangle$, the normalized projection of this blank onto score one, and $|11\rangle$, take the source-zero generator

```math
H_0=i\begin{pmatrix}
0&a&0\\
-a&0&d\\
0&-d&0
\end{pmatrix},
\qquad a=\cos(\pi/8),\quad d=\sin(\pi/8).
```

Set it to zero on the unused direction. Its spectrum on this path is $-1,0,1$. Backwards evolution of $|00\rangle$ gives components $1-a^2(1-u),a\sin T,ad(1-u)$. Both end components equal $\sqrt{p(1-p)}$, giving exactly the blank. For input one exchange the two endpoint vectors in the generator. The same blank now reaches $|11\rangle$. The block diagonal source-controlled generator has $\Delta=b=1$. The test [uses both full matrices](speed.py). Parallel pairs extend this upper bound on time per reader to even sizes. We have not proved optimality of that extension.

This difference comes from coherence across score sectors. A classical mixture of definite scores cannot achieve perfect writing faster than the best such component, since every component of positive weight must also succeed.

## 4. Why allowing a small error changes the answer

Here is a finite writer reaching the coefficient in the first speed bound in the limit. It gives every new reader the same source label with high probability, including when one asks that **all** be correct together.

Take $m=2M$ new registers, initially $M$ ones followed by $M$ zeros. Use a clock with integer positions $-w-1$ through $T+w+1$, with $w$ a positive integer and $T=M+2w$. A forward clock hop from $j$ to $j+1$ has coefficient $i/2$ and carries a unitary $F_j$. Include its adjoint backwards. For $`w\le j<w+M`$, $F_j$ flips register $j-w+1$ if the input was zero and register $M+j-w+1$ if the input was one. Other hops have $F_j=I$. Thus $b=1$ and the Hamiltonian is static. The source is retained.

In a basis storing the ordered product of all preceding $F_j$ at each clock site, this Hamiltonian becomes the bare clock tensored with identity. A further phase change by successive powers of $i$ gives the real chain with hop $1/2$. For $N$ sites its half-width is $\Delta=\cos(\pi/(N+1))$ by the sine eigenvectors. Start the clock with amplitudes proportional to

$$
f_j(0)=F(j/w),\qquad F(x)=\max(0,1-x^2)^4 .
$$

The same packet is used on both launches. It is wholly before the first flip. At any final clock position at least $w+M$, the records are all correct. To estimate the probability outside that region, compare to the rigid translation $f_j(t)=F((j-t)/w)$. At time $T$ this comparison packet is supported wholly in the finished region.

The bare clock obeys $\dot\psi_j=(\psi_{j-1}-\psi_{j+1})/2$. Put $h(x)=F(x/w)$ and $B^2=\sum_j |f_j(0)|^2$. The residual of the moving comparison profile in this equation is

```math
R_j(t)=\tfrac14\int_{-1}^1 (1-|v|)^2 h'''(j-t+v)\,dv .
```

This follows by Taylor expansion with integral remainder. The profile vanishes at and beyond the two end sites over the time of interest. Cauchy–Schwarz, $\int_{-1}^1(1-|v|)^2dv=2/3$ and $\sum_{j\in\mathbb Z}\max(0,1-|x-j|)^2\le1$ give

$$
\sum_j |R_j(t)|^2\le\frac{\int |F'''(x)|^2dx}{24w^5}.
$$

Integrate the forcing against unitary evolution and divide by $B$. The probability of any wrong record is at most

$$
\frac{T^2\int |F'''(x)|^2dx}{24B^2 w^5}.
$$

As $B^2\ge w(3/4)^8$ by counting sites with $|j|\le w/2$, taking $w=\lceil\sqrt M\rceil$ drives this bound to zero while $2\Delta T/m\to1$. The [numerical calculation](speed.txt) checks both source launches in a full four-register example. Larger cases use the exact clock reduction. At 131,072 registers, the calculated probability of any wrong answer is about $4.69\times10^{-6}$ and the time ratio is $1.0078125$. This is a model calculation with growing clock space and engineered conditional gates.

For a fixed allowed balanced error $0<\delta<1/2$, one can also attain the asymptotic coefficient $1-2\delta$ itself for the **individual** readers. Choose a source-independent uniform cyclic offset in each half and write only $r=\lceil(1-2\delta+M^{-1/2})M\rceil$ registers per half for large $M$, using the construction with $r$ in place of $M$. The offset determines which positions are included. It can be held in an idle control, with identical spectral width in all sectors. An omitted position gives error $1/2$ on equal input priors. Each position is included with probability $r/M$, with error $O(1/r)$ there. The resulting error is at most $\delta$ for sufficiently large $M$ and $2\Delta T/m\to 1-2\delta$. This version makes no joint correctness guarantee.

## 5. Boundary of the inference

With a definite half-filled blank and $b=1$, exact writing costs $\Delta T\ge\pi m/4$ for even $m$. Vanishingly small error allows a sequence with $\Delta T/m\to1/2$. Taking the large-system limit and demanding exactness do not commute in this model. The unrestricted optimum for perfect writing with arbitrary coherent blanks at larger sizes remains open here. These results specify resources a world would need to furnish. They do not explain why a world has those resources, which interactions it permits, or how the completed record is retained and reset.

