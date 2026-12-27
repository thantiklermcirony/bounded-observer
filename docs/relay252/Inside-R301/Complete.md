[Reading edition](../README.md) · [R301 overview](../R301.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R301/Complete.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R301/index.html)

# Completing the other input sectors

Daniel John Murray · Bounded Observer · R301 · 27 December 2026 UTC

[Guide](README.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R301/complete.py) · [Results](../../../papers/relay-2026-12-28/Inside-R301/complete.txt)

Suppose the vacuum columns are already supplied. Can all other input sectors give the same **mean** outgoing proportions when each is prepared uniformly? For the ranks in this question, yes, provided the vacuum columns already have the required traces. This conditional result does not supply vacuum columns with a prescribed singular spectrum.

## The completion theorem

Let $Q_i$ be mutually orthogonal output projections of ranks $s_i$ summing to identity in dimension $S$. There are $b$ output sectors. Fix an isometry $V$ on the first $D$ columns with

$$
\mathrm{Tr}(V^\dagger Q_i V)=D s_i/S.
$$

Let the remaining input ranks $k_j$ sum to $S-D$. If $2k_j\ge b-1$ for each, there is a unitary $[V,W_1,\ldots,W_l]$ with

$$
\frac1{k_j}\mathrm{Tr}(W_j^\dagger Q_i W_j)=\frac{s_i}{S}
$$

for every $i,j$. With only one remaining input sector no size condition is required. The trace assumption is also necessary by the row sums. For $k_j\ge b-1$ the extra change of basis within any chosen complement can even be real orthogonal.

Choose an orthonormal coordinate map $W$ onto the unused output space. Its compressed effects $A_i=W^\dagger Q_i W$ have normalized traces $s_i/S$. Center them by subtracting $(s_i/S)I$. One centered matrix is redundant because their sum is zero. Apply the lemma below to take a subspace of the next required rank with all centered traces zero. Restrict to its orthogonal complement and repeat. The remaining centered traces stay zero, and at each nonfinal split both sides contain at least one input sector. The last sector is automatic.

## Splitting several traces at once

Let $A_1,\ldots,A_m$ now be arbitrary traceless Hermitian matrices on dimension $n=k+h$, with $k,h>0$. If $2\min(k,h)\ge m$, there is a rank-$`k`$ orthogonal projection $P$ with $\mathrm{Tr}(PA_i)=0$ for every $i$.

**Proof.** Minimize $F=\sum_i e_i^2$ on the compact set of such projections, where $e_i=\mathrm{Tr}(PA_i)$. Suppose $F>0$ at a minimum. Put $H=\sum_i e_i A_i$. Stationarity under unitary rotations gives $[P,H]=0$ since the first variation is $`2\mathrm{Tr}(H\,\dot P)`$. In a common eigenbasis write $\lambda_a$ for the eigenvalues of $H$ inside $P$ and $\mu_b$ for those outside. The difference of means is

$$
\Delta=F(1/k+1/h)>0 .
$$

At least $\min(k,h)$ pairs satisfy $\lambda_a-\mu_b\ge\Delta$. To see this, first subtract any $\delta<\Delta$ from all inside values. At some threshold a larger fraction lies above it inside than outside, since otherwise the shifted inside mean could not be larger. Let the respective counts be $u,v$. The $u(h-v)$ cross pairs all have original gap greater than $\delta$. If $k\ge h$ then $u\ge v+1$, giving at least $(v+1)(h-v)\ge h$. If $`k<h`$ then $h-v\ge k-u+1$, giving at least $u(k-u+1)\ge k$. Take $\delta$ up to $\Delta$ in this finite list.

Use a matrix $Z$ from inside to outside supported on those pairs and rotate $P$ by the exponential of the skew-Hermitian matrix with lower block $Z$, upper block $-Z^\dagger$ and zero diagonal blocks. There are at least $2\min(k,h)$ real parameters. Stationarity gives $\sum_i e_i\dot e_i=0$ for every such rotation. The derivative map $Z\mapsto(\dot e_i)$ has rank at most $m-1$, so a nonzero $Z$ kills all first variations. Normalize $\sum_{ba}|Z_{ba}|^2=1$. Differentiating twice gives

$$
F''(0)=2\sum_i\dot e_i^2+
4\sum_{ba}(\mu_b-\lambda_a)|Z_{ba}|^2
\le -4\Delta .
$$

This contradicts minimality. The argument needs no commutativity among the tested matrices. For real rotations use the real symmetric parts of the matrices in the chosen basis. The imaginary parts give zero trace against a real projection. The same proof uses one parameter per pair and works when $\min(k,h)\ge m$.

This is an existence proof by minimization. It also bounds a direction of negative curvature at every stationary point of positive cost. It gives no finite runtime guarantee for a numerical optimizer.

## What it settles for the packet ranks

Here $S=1012$, $D=252$, $b=8$, and the remaining ranks are $210,210,120,120,45,45,10$. Even the smallest is larger than seven. If each vacuum block had full row rank and equal squared singular values $D/S$, its trace would be correct. Equal **nonzero** singular values alone would require checking the rank. The completion theorem says the other input means add no obstruction at these sizes. An obstruction to the vacuum spectrum itself still stands.

Two checks separate the requirements.

* At the original ranks a normalized Fourier matrix of order 1012 gives the required means by constant entry modulus. Its vacuum blocks need not have equal singular values.
* At nearby ranks $252,210,210,120,120,42,42,12$ take four output groups of 252 rows, subdivided as $(252)$, $(210,42)$, $(210,42)$ and $(120,120,12)$. Use the tensor product of normalized Fourier matrices of orders four and 252. For the first 252 columns each group is half a unitary, so every indicated subblock has squared row singular values $1/4$. All sector means again follow from constant entry modulus.

The theorem fixes means only. It does not require each incoming pure state to give those proportions, fix every transition singular value, impose locality or identify a physical interaction that performs the completion.
