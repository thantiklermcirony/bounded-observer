[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Reuse/Composite.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What happens when two complete return laws run together?

[Two-factor Lean proof](../../collection/Inside-Reuse/PairMotion.lean) · [Two-time criterion](../Inside-Returns/TwoTimes.md) · [Minimal active memory](../Inside-Returns/Selection.md) · [Exact checks](../../collection/Inside-Reuse/composite.py) · [Transcript](../../collection/Inside-Reuse/composite.txt)

Two laboratories can each predict every later return from the first two readings. Connect their clocks so each takes one independent step per tick. **Their paired preparation can fail the same test on the second tick.** This is a constraint on a proposed composition rule. The separate predictions remain correct.

There are two ways to regain the return law in this model. Keep the evolution and give the reader access to more joint states. Or keep the original port and introduce an interaction. These choices can be distinguished by measuring a probability in just one laboratory.

## 1. Failure on the second tick

In each finite apparatus $J$ embeds the accessible preparations isometrically and $W$ is the fixed unitary step. Write $F_k=J^\dagger W^kJ$. Assume $A=F_1$ Hermitian. Call a port saturated if $(W+W^\dagger)J=2JA$. This is equivalent to zero [two-time excess](../Inside-Returns/TwoTimes.md), and gives $F_k=T_k(A)$ for the [Chebyshev polynomials](https://dlmf.nist.gov/18.5#E1) $T_k(\cos\theta)=\cos(k\theta)$.

Two saturated devices with first matrices $A,B$ use the tensor product of their steps and the tensor product of their ports. No reset occurs between ticks. Their actual joint first return is $A\otimes B$. Their second return exceeds the saturated prediction in the positive semidefinite order,

$$
\boxed{\quad
T_2(A)\otimes T_2(B)-T_2(A\otimes B)
=2(I-A^2)\otimes(I-B^2).
\quad}
$$

Expand $T_2(x)=2x^2-1$. The right side vanishes exactly if $A^2=I$ or $B^2=I$, which proves the [pair criterion](../../collection/Inside-Reuse/PairMotion.lean). That factor never leaves its port since $(WJ-JA)^\dagger(WJ-JA)=I-A^2$. The unnormalized excess is $4\mathrm{tr}(I-A^2)\mathrm{tr}(I-B^2)$. The ordering concerns signed amplitudes. Squaring them need not preserve it.

**No universal independent composition.** If any allowed device has $A^2\ne I$, even two copies of it fail. Hence a family required to saturate at every original product port and closed under independent duplication can contain only devices with $A^2=I$. A finite capacity assumption by itself gives no reason to require saturation at every scale.

**Dropping separate saturation often cannot help.** Suppose the local first matrices have eigenvalues $0<|a|,|b|<1$. Even allowing arbitrary later local returns, no product unitary saturates the product port with those first matrices. On a product of the two eigenvectors, the spectral weights of the local steps each have support on at least two unit phases, because their mean has modulus below one. The joint spectral support consists of all pairwise products. Joint saturation requires every such product to have real part $ab$, leaving only two possible phases. Each local support must therefore have size exactly two. Multiplying the first support by the two distinct phases in the second gives the same two-element set. The ratio of those phases must interchange the two elements, hence equals $-1$. The product support is antipodal, incompatible with common nonzero real part $ab$. This argument uses the independence of the step and the product preparation.

## 2. A probability test that permits arbitrary correlations

Take normalized eigenvectors of $A,B$ with eigenvalues $a,b$, where $0<|a|<1$ and $|b|<1$. Prepare their product at the clean ports. At tick $k$ ask whether the first apparatus returned to its exact starting vector. Separately ask whether **both** returned. Use the same initial state and joint evolution, with the local projectors acting on separate factors. The two events are nested.

Suppose the first marginal still follows the isolated law and the joint port saturates with first matrix $A\otimes B$. Then the respective probabilities must be

$$
q_k=T_k(a)^2,\qquad Q_k=T_k(ab)^2,\qquad Q_k\le q_k.
$$

This is impossible for all $k$, even if no independence is assumed for later outcomes. In fact

$$
\boxed{\ \sup_{k\ge1}(Q_k-q_k)\ \ge\ 1/4.\ }
$$

*Proof.* Set $\theta=\arccos|a|$, $\phi=\arccos|ab|$, so $0<\theta<\phi\le\pi/2$. Then $h_k=Q_k-q_k=(\cos(2k\phi)-\cos(2k\theta))/2$. A geometric sum shows the average of $\cos(kx)$ tends to zero unless $x$ is a multiple of $2\pi$. Thus $h_k$ has limiting average zero. Its square has limiting average $1/4$ when $\phi<\pi/2$, and $3/8$ at $\phi=\pi/2$. The cross term averages to zero since both $\phi-\theta$ and $\phi+\theta$ lie strictly between zero and $\pi$. Write $M=\sup h_k$. From $(1+h_k)(M-h_k)\ge0$ and the two averages we get $M\ge\lim_{L\to\infty}L^{-1}\sum_{k=1}^L h_k^2$. This proves the claim.

A measurement at a chosen $k$ with $h_k>0$ forces combined absolute probability errors of at least $h_k$ in these two predictions. For example, let $a=b=3/5$. At step two the isolated local forecast is $0.0784$ and the saturated joint forecast is $0.54878464$. The latter cannot be the probability of a subset of the former event. The actual independent joint probability is $0.0784^2$.

The lower bound is on a supremum, with no uniform deadline. Any proposed margin below $1/4$ is attained or exceeded at some finite tick. To find one for rational inputs, iterate the scalar recurrence $T_{k+1}=2xT_k-T_{k-1}$ on $a$ and $ab$ until that margin is passed. At any fixed tick the discrepancy can be arbitrarily small as both eigenvalues approach one.

## 3. Keep the dynamics and enlarge the port

For the fixed product step write $X=W+W^\dagger$. The unique smallest saturated enlargement of an initial port, in the general [two-time sense](../Inside-Returns/TwoTimes.md), is

```math
\mathcal R=\mathrm{span}\{X^k Ju : k\ge0,\ u\text{ any input}\}.
```

Indeed saturation is invariance under $X$. Every such enlargement contains this span, which is itself invariant. Here the enlarged first matrix is also Hermitian. To see the structure, choose a separate eigenbasis for each local first matrix. The [active rotation form](../Inside-Returns/Selection.md) splits each device into orthogonal sectors. A mode with eigenvalue $a_j=\cos\theta_j$, $0<\theta_j<\pi$, uses the plane

```math
W_j=\begin{pmatrix}a_j&-s_j\\s_j&a_j\end{pmatrix},
\qquad s_j=\sqrt{1-a_j^2},\qquad J_j1=|0\rangle.
```

Call such a mode active in this count. A frozen mode $a_j=\pm1$ needs one direction. On a specified mode tuple with $r$ active factors and product $\zeta=\pm1$ of the frozen signs, the input has equal squared weights on all $2^r$ phase choices. Put

$$
x_\epsilon=\zeta\cos\left(\sum_{j=1}^r\epsilon_j\theta_j\right),
\qquad \epsilon_j=\pm1 .
$$

The eigenvalues of $X$ are $2x_\epsilon$. Lagrange interpolation in $X$ isolates the projection of the initial vector onto each distinct eigenvalue. Each projection supplies one nonzero orthogonal direction. Opposite phase choices have equal weights, so the compressed step on those directions is diagonal with the real entries $x_\epsilon$, once per distinct value. Therefore

```math
\boxed{\quad\dim\mathcal R\text{ on this tuple}=\#\{x_\epsilon\}.\quad}
```

Sum this count over orthogonal input tuples, including multiplicities. This is the dimension of a port containing the original preparations. It differs from the dimension of the full orbit under $W$, which can distinguish opposite phase signs. It also differs from a classical memory cost in bits. Enlarging the port changes which state comparisons the reader can perform. Merely retaining the original scalar amplitude does not make its forecast exact.

**All exceptions.** For $r=0,1$ there is only one cosine. For $r\ge2$, all cosines coincide exactly when $r$ is odd and every active $a_j=0$. Indeed flipping one sign forces the sine of every signed sum of the other angles to vanish, since $\sin\theta_j\ne0$. Vary any other sign to conclude that twice that other angle is an integer multiple of $\pi$. All active angles must be $\pi/2$, and the parity condition follows. For whole product ports with two or more devices admitting active modes, take an active mode from each such device. Their number must be odd. None can also offer a frozen choice, since that would allow an even active count of at least two. Thus the only extra whole-port exception has an odd number of zero first matrices and all remaining factors frozen. Pairwise closure still fails.

### How the count grows

Use the [comparison parameter](../Inside-Branches/Supply.md) $v=2nm/(n^2+m^2)$ with distinct positive integers. In the examples below the local rotation has cosine $v$. This is an explicit model choice. A general heat-bath eigenvalue need not equal the parameter setting its coupling.

* **Identical active modes.** Put $\theta=\arccos v$. Then $\theta/\pi$ is irrational. To check this, reduce $n,m$ to coprime integers. The reduced numerator of $v$ is $nm$ if both are odd and $2nm$ otherwise, since the denominator is coprime to $nm$ and contributes at most one factor of two. This numerator exceeds one. If $\theta/\pi$ were rational, $2v$ would be an integer. Indeed $2\cos(k\theta)$ is monic of degree $k\ge1$ in $2v$ by its recurrence, with integer coefficients, and equals two for some $k$. A rational root of a monic integer polynomial is integral. In $`0<v<1`$ this leaves only $v=1/2$, already excluded. Thus the distinct cosines are exactly $\cos((r-2j)\theta)$ for $0\le j\le\lfloor r/2\rfloor$. The required dimension is **$1+\lfloor r/2\rfloor$**.

* **Varied active modes.** One can require **$2^{r-1}$** directions, the maximum for $r\ge1$ because opposite signs pair. Start with $`\theta_*=\arccos(4/5)`$ and choose $\theta_j$ by folding $`2^{j-1}\theta_*`$ into the first quadrant, taking both sine and cosine positive. The coordinates stay rational by angle doubling. Each cosine is a comparator value because $n/m=\cos\theta_j/(1+\sin\theta_j)$ is rational and gives that cosine. Equality of two signed cosines forces a signed sum or difference of the unfolded angles to be an integer multiple of $\pi$. Irrationality of $`\theta_*/\pi`$ forces the integer coefficient to vanish. After dividing by two, no nonzero combination of distinct powers of two with coefficients $0,\pm1$ vanishes, by considering the largest power. Only identical or opposite sign patterns agree. This family can require very large integer sizes and very fine frequency resolution.

In the rotation basis these directions have a concrete interpretation. The operator flipping the sign of every odd-excitation basis vector conjugates $W$ to $W^\dagger$, so $X$ preserves even parity. The varied family fills that entire even space. For identical copies, $X$ also preserves permutation symmetry. The span is exactly the symmetric even sector by the dimension just proved. A basis consists of the normalized uniform superpositions of words with $0,2,4,\ldots$ excursions from their clean directions.

Add one frozen $+1$ choice per device, giving two clean modes locally. Sum the preceding counts over the $\binom Nr$ choices of active subset. For $N\ge1$ devices the two total dimensions are

$$
d_{\rm same}=2^N(N+3)/4,\qquad d_{\rm varied}=(3^N+1)/2.
$$

For the first identity use $`\lfloor r/2\rfloor=r/2-\mathbf1_{\{r\ \mathrm{odd}\}}/2`$. For the second count the all-frozen tuple once. At eight devices the original port has 256 directions. Exact saturated enlargements require 704 and 3,281 directions, respectively. These are exact counts, with no tolerance for nearly equal frequencies.

## 4. Can a shared initial record alone do the job?

For two active rotations a common phase orientation gives $\cos(\theta_1+\theta_2)=a_1a_2-s_1s_2$ and opposite orientations give $a_1a_2+s_1s_2$. Take each orientation with its simultaneous reverse to keep each local sign unbiased. Either choice gives a single cosine and thus saturation. But the first amplitude has changed. Keeping the product first reading requires equal total weight on the two choices, bringing back the excess. Coherence between distinct phase eigenvectors cannot change these spectral weights in a scalar return.

**Stronger exclusion for repeated comparator modes.** For $N\ge2$ copies at the same $v$ as above, there is no unit vector, entangled or otherwise, in their product of active rotation planes whose first amplitude is $v^N$ and whose scalar port saturates. The conclusion even allows adding the frozen $\pm1$ choices. The step operators stay fixed. Arbitrary extra spectrum is excluded.

Indeed saturation requires the vector to lie in an eigenspace of $(W+W^\dagger)/2$ at $v^N$. Every candidate eigenvalue is of the form $\pm T_l(v)$ for $0\le l\le N$. To exclude equality, choose a prime $p$ dividing the reduced numerator of $v$, and let $\nu_p$ count powers of $p$ in a rational number, subtracting the denominator count. Write $e=\nu_p(v)\ge1$.

For even $l$ the constant term of $T_l$ is $\pm1$, so $\nu_p(T_l(v))=0$. For odd $l$,

$$
\nu_p(T_l(v))=e+\nu_p(l).
$$

To prove this, factor $l$ into odd primes $q$ and use $T_{jk}=T_j\circ T_k$. For an odd prime $q$, $T_q(x)=\pm qx+x^3P(x)$ with $P$ an integer polynomial, by the Chebyshev recurrence and derivative at zero. If $\nu_p(x)=h\ge1$, the linear term has count $h$ or $h+1$, while the remainder has count at least $3h$. Thus each factor $q=p$ adds exactly one and the others add zero, proving the formula including $l=1$. For odd $l\le N$ we have $`\nu_p(l)<N-1`$, because $3^{N-1}>N$ for $N\ge2$. Every candidate therefore has count strictly below $Ne=\nu_p(v^N)$. This proves the exclusion.

A scalar ancillary record on which the step acts as identity may change multiplicities but cannot add the missing eigenvalue. A system with different dynamics or extra frequencies is a different hypothesis.

## 5. Change the interaction instead

On each active rotation plane let $R_i=2|0\rangle\langle0|-I$ and $U_i=R_i W_i$. Each $U_i$ is a Hermitian involution. Assemble either the independent or the joint step,

$$
W_{\rm ind}=(R_1\otimes R_2)(U_1\otimes U_2),\qquad
W_{\rm joint}=(2\Pi_1\otimes\Pi_2-I)(U_1\otimes U_2),
$$

where $\Pi_i$ projects onto the local clean port. If a frozen clean choice is included, extend $R_i$ by $+1$ there. Both first compressed matrices equal $A\otimes B$. The [reflection identity](../Inside-Returns/Device.md) gives saturation of the joint step. For two rotations the joint step differs from the independent one by a minus sign on the outgoing double excursion $|11\rangle$. This phase leaves every one-step basis population unchanged. It changes what can return.

A test can use the second laboratory's choice between a frozen clean mode and an active one, in a direct sum under the same gate. The first laboratory always uses its active mode. In the joint implementation the frozen choice leaves the first lab's probability $q_k$ intact. With both active, put $c=ab$. On input $|00\rangle$ the joint orbit is a rotation with first amplitude $c$. Its orthogonal direction is

$$
\frac{W_{\rm joint}|00\rangle-c|00\rangle}{\sqrt{1-c^2}}.
$$

Only the $|01\rangle$ term of that direction gives a first-site return. Its amplitude has magnitude $|a|\sqrt{1-b^2}/\sqrt{1-c^2}$. Thus the probability read **at the first laboratory alone** is

$$
p_k^{(1)}=Q_k+(1-Q_k)\frac{a^2(1-b^2)}{1-a^2b^2}.
$$

At equal $a=b$ the correction factor is $a^2/(1+a^2)$. Under independent steps the first lab instead sees $q_k$ whichever input the second chooses.

| Equal rotation cosines | Tick | Frozen second input, or independent steps | Joint return, both active | First lab alone, joint step, both active |
|---|---:|---:|---:|---:|
| $3/5$ | 2 | 0.078400 | 0.548785 | 0.668224 |
| $4/5$ | 3 | 0.123904 | 0.759380 | 0.853280 |
| $24/25$ | 6 | 0.017315 | 0.535457 | 0.758252 |

This experiment assumes coherent steps, selectable inputs and local return projectors. Each entry is a prediction. A first-lab dependence on the second input requires a physical route for influence. Shared prior randomness or entanglement with local trace-preserving operations alone cannot change a distant marginal, as follows by tracing out the second system. See [Beckman, Gottesman, Nielsen and Preskill on causal operations](https://arxiv.org/abs/quant-ph/0102043). The joint reflection makes the two labs parts of one interacting apparatus. Calling their tick simultaneous does not supply that interaction. A spacetime interpretation would need a mechanism, connectivity and an elapsed-time budget for the shared test. No propagation speed, geometry or fundamental causal law is derived here.

## 6. The price of keeping the laboratories independent

The [pulse optimization](Principle.md) charges integrated energy spread $L$ on a uniform mixture of clean inputs and their first images, weighted equally. The same pulse path is used twice. Assume finite apparatuses with sufficient auxiliary dimensions, positive semidefinite local first matrices $A_j$, and no locality restriction *within* each lab. Write their eigenvalues as $a_{j,k}=\cos\theta_{j,k}$ with $0\le\theta_{j,k}\le\pi/2$. Let the indices $k_j$ be independent uniform choices of eigenvectors including multiplicities.

For a product evolution at every instant with each local first matrix prescribed, and for unrestricted joint evolution with just the joint first matrix prescribed, the two sharp costs are

```math
\boxed{\quad
L_{\rm separate}^2=\sum_j E\,\theta_{j,k_j}^2,\qquad
L_{\rm joint}^2= E\left[\arccos^2\left(\prod_j a_{j,k_j}\right)\right].
\quad}
```

*Proof.* Resolve the charged ensemble into pure members labelled by the eigenvector tuple and the use, first or second. At each time the total variance is the average member variance plus the variance of the member means. For a product evolution its generator is a sum of local generators, and on each product member its variance is the sum of the local variances. Thus the spread is at least the Euclidean norm of the list of local standard deviations weighted by square roots of member probabilities. The integral of this norm is at least the norm of the integrated list.

Each integrated local standard deviation is at least the projective angle between its endpoint states, by the [energy-uncertainty length bound](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.65.1697). For either use this angle is $\theta_{j,k_j}$ since applying the same unitary preserves endpoint overlap. This gives the first lower bound. For joint evolution use the same argument on the full pure members with endpoint angle $\arccos(\prod_j a_{j,k_j})$. Both bounds are attained by rotating in mutually orthogonal planes at constant rates for a common duration, separately or on the tuple as a whole. On both uses each generator has mean zero and the required constant spread on each member.

The joint cost is strictly smaller if at least two factors each offer a mode with $`0<a<1`$ and every remaining factor has some positive mode. For a tuple of angles, average over independent fair signs. The mean of $\cos(\sum_j\epsilon_j\theta_j)$ is $\prod_j a_{j,k_j}$. Strict convexity of $x\mapsto\arccos^2 x$ gives

$$
\arccos^2\left(\prod_j a_{j,k_j}\right)
\le E_\epsilon\arccos^2\left(\cos\left(\sum_j\epsilon_j\theta_j\right)\right)
\le E_\epsilon\left(\sum_j\epsilon_j\theta_j\right)^2
=\sum_j\theta_j^2 .
$$

Indeed the second derivative at $x=\cos u$ is $2(\sin u-u\cos u)/\sin^3u>0$ for $`0<u<\pi`$. The first inequality is strict whenever the signed cosines vary, which occurs on a tuple of positive weight under the stated condition by section 3.

For $N$ equal scalar modes at $a=4/5$, the separate cost is $\sqrt N\arccos(4/5)$ while the joint cost is $\arccos((4/5)^N)$. At 64 copies these are about $5.1480$ and $1.5708$. The second budget permits a many-body interaction whose implementation cost is uncharged. A faster unrestricted pulse under that accounting is no speed limit for spatially separated laboratories. In particular, selecting the fastest repetition independently and selecting it on the combined port impose different physical designs.

## 7. Checks and scope

Run `python3 -B composite.py` with the standard library. The [calculation](../../collection/Inside-Reuse/composite.py) checks 3,905 scalar tuples, counts distinct phase cosines exactly and tests both enlargement formulas through eight devices. Independently, in sectors of dimension at most eight it computes the rank-producing pivots from moments

$$
m_k=2^{-k}\sum_{j=0}^k\binom{k}{j}\prod_i T_{|k-2j|}(a_i).
$$

These follow by expanding the $`k`$th power of the cosine of a signed sum. The matrix $(m_{i+j})$ is the Gram matrix of successive powers of $X/2$ on the initial vector. The first vanishing pivot after positive pivots confirms the span dimension. The script also tests 40,894 candidate eigenvalue equalities and propagates both four-dimensional steps directly. The [transcript](../../collection/Inside-Reuse/composite.txt) uses rational arithmetic before display.

[PairMotion.lean](../../collection/Inside-Reuse/PairMotion.lean) treats the two-factor obstruction. The frequency counts, correlation exclusion and marginal test above are analytical arguments supported by finite checks. They constrain this return law under composition. They do not assert that all observers must use it.
