# Counting levels by comparing records

**R510 · Written application with additional hypotheses**

[Main theorem](Faces.md) · [Competing models](Rivals.md) · [Calculation](reference.py) · [Transcript](reference.txt) · [Formal scope](Kernels.md)

Imagine losing the labels on an instrument. You can see only its two outcomes, keep records and compare them again. Under what conditions can you tell how many levels the system has?

## 1. A scale-free count

Take the model of the [main theorem](Faces.md). Assume the resulting nonzero algebra is **simple**, meaning it has no nonzero proper ideal. Assume the cone represents the closure of available records. For normalized records let
$$
b=\min_x G(x,x),\qquad u=\max_x G(x,x).
$$
Here and below the measured quantity is a sign mean $2\Pr(+)-1$. Taking the ratio of the raw frequencies would give the wrong answer.

**Claim.** The Jordan rank is exactly $m=u/b$. This remains true for a restricted, generating cone meeting the hypotheses.

We use standard [classification and spectral theory of Euclidean Jordan algebras](https://arxiv.org/pdf/1606.09331#page=12). In particular the spectral trace $\mathrm{Tr}$ assigns weight one to primitive idempotents. Its pairing is positive and invariant. The measured form is a positive multiple of that trace form. To see this, write one pairing relative to the other by a positive self-adjoint operator. It commutes with every $L_x$ by invariance, so each eigenspace is an ideal. Simplicity makes the operator scalar. Thus $t=c\mathrm{Tr}$ for some $c>0$.

The neutral record gives $b=1/(cm)$. The descent of the main theorem writes each positive record as a nonnegative combination of idempotents, so it lies in the Jordan cone of squares. If its spectral values are $\lambda_i\ge0$ then $c\sum\lambda_i=1$. Consequently $G(x,x)=c\sum\lambda_i^2\le1/c$.

**Why the upper bound is attained even on a restricted cone.** Choose an interior record with $m$ distinct strictly positive spectral values. There is one because the generating cone has nonempty interior and repeated or zero eigenvalues are avoided by arbitrarily small perturbations in a spectral frame. Apply the descent from Section 3 of the main theorem to this record until it reaches zero. Denote the nonzero face units on successive steps by $f_1,\dots,f_k$ and put $f_{k+1}=0$. The initial unit is $f_1=e$. We have $f_i f_j=f_j$ whenever $`i<j`$ by nesting. Each step has a strictly positive coefficient $s_i$, and $f_i$ is absent from the next subspace by maximality of the subtraction.

The differences $d_i=f_i-f_{i+1}$ are therefore nonzero mutually orthogonal idempotents adding to $e$. The original record equals
$$
\sum_i s_i f_i=\sum_{j=1}^k (s_1+\cdots+s_j)d_j.
$$
The coefficients on the right are distinct. Since the original record has $m$ distinct spectral values, $k=m$ and each $d_j$ is primitive. The **last nonzero record** is $s_k f_k=s_k d_k$ and belongs to $C$. Normalizing it attains $u=1/c$, as required. This proof is about existence in a cone. Subtraction of arbitrary physical samples is not an allowed laboratory operation.

**Operational caution.** To estimate the ratio an observer needs evidence that the range of self-comparisons has been explored sufficiently. A finite search over a few preparations returns a lower bound on the ratio in the ideal noiseless case. For multiple independent sectors the formula need not hold. In a classical two-letter example with coordinatewise products weighted by $1$ and $1/2$, the minimum is $1/3$ and the maximum is $1$. The ratio is three although the algebra has rank two.

## 2. Two independent copies

Apply the main theorem to both a single system and two copies together. Here are the additional assumptions.

* The local and joint algebras are simple and the local rank is at least two.
* Independent normalized products $x\boxtimes y$ are available, or approachable with continuous product preparation. They span the joint record space.
* Overlap factorizes on these products,
$$
G_2(x\boxtimes y,z\boxtimes v)=G(x,z)G(y,v).
$$
* The greatest joint self-mean is achieved in the product range, so $u_2=u^2$. This last assumption is automatic for ideal binary signs if $u=1$. In other cases it is an additional constraint.

Then **both algebras are the self-adjoint parts of complex matrix algebras**, up to the usual equivalent description of a rank-two ball. The answer does not require stipulating a local number of real coordinates equal to a square.

**Proof.** For a normalized basis of $n$ independent local records the $n^2$ paired preparations have an invertible Kronecker Gram matrix. Every other product is in their span. Indeed expand its factors in the local basis and subtract the resulting candidate expansion. Factorization makes the residual orthogonal to every product, and the products span. Thus $n_2=n^2$.

The joint record $w\boxtimes w$ has mean $b^2$ against every normalized product. By linearity with the weight and the spanning assumption it has that same mean against every normalized joint record. By uniqueness it is the joint neutral record. Thus $b_2=b^2$. Consequently
$$
m_2=u_2/b_2=(u/b)^2=m^2 .
$$

The remaining dimension argument has a close precedent in [Gerd Niestegge, Section 7](https://arxiv.org/pdf/2001.11421#page=15). The route to multiplicative rank here uses extrema of sign comparisons and the neutral record. Niestegge starts from a composite of quantum logics. His treatment of rank-two spin factors has different hypotheses.

| Local algebra | Dimension $n$ | Consequence of $m_2=m^2$ and $n_2=n^2$ |
|---|---:|---|
| Real symmetric, rank at least 3 | $m(m+1)/2$ | Square falls below the smallest joint dimension |
| Complex Hermitian | $m^2$ | Square equals the complex joint dimension |
| Quaternionic Hermitian, rank at least 3 | $m(2m-1)$ | Square exceeds the largest joint dimension |
| Exceptional, rank 3 | $27$ | $729$ exceeds $153$ |
| Rank 2 | Integer $n\ge3$ | Only $16$ among $10,16,28$ is a square, giving $n=4$ |

At rank two, a simple algebra of dimension four is the complex two-level system. The arithmetic is [checked in Lean](Inside.lean) as **squareSelection**, with the classification possibilities and the joint size bounds supplied. Classification, the physical meaning of the assumptions, the extrema argument and the composite inference are written mathematics. The result identifies the algebras. It leaves open which states can be prepared, the exact embedding of independent systems and the time evolution.

## 3. How this changes R509

For perfect sharpness $u=1$, the scale above is $c=1$. If we additionally have the R509 average return on all pairs, the resulting matrices and weight now meet its reconstruction assumptions. The written two-plane argument in R509 gives the full closed density-state space for $m\ge3$. Its two-level exception remains relevant. This link does not follow from the weaker face condition alone.

A compact way to challenge the combined premises is to estimate the local and joint neutral self-means separately. If the single-system value is $1/3$, the joint prediction is $1/9$, or a plus frequency of $5/9$. This equality needs agreement and spanning on product preparations. It does not need the maximum assumption. A violation can signal a joint direction hidden from local preparations, a failure of product preparation, drift, or failure of the model. A successful test is shared by standard quantum mechanics and other models.

## 4. A concrete way of approaching the reference

In a matrix example, soften the ideal sign by keeping a fraction $\eta$ of its mean, $0<\eta\le1$. Keep the original average return. For a fresh pair of identical states the minus branch replaces each eigenvalue by
$$
\lambda_i'=\frac{\lambda_i(1-\eta\lambda_i)}{1-\eta\sum_j\lambda_j^2}.
$$
Starting with a full-rank density in dimension at least two, order is preserved because $\lambda_i+\lambda_j\le1$ for distinct indices. The smallest eigenvalue $a$ cannot decrease. For the largest eigenvalue $A$, the spread contracts by
$$
\frac{1-\eta(A+a)}{1-\eta\sum_j\lambda_j^2}\le 1-\eta a
$$
when $A>a$, since $\sum_j\lambda_j^2\le A$. Hence the result tends to the uniform density. This procedure uses the stronger matrix model. The main theorem alone gives no cost guarantee or implementation of this iteration.

For eigenvalues $(1,2,3)/6$ with perfect signs, the [exact recurrence](reference.txt) takes the self-mean from $0.388889$ to $0.3333355$ in eight accepted rounds. Restarting failed comparisons independently costs about **1.91 million initial copies** for one output at that depth. The resource cost alone rules out treating this as an easy experimental calibration. At $\eta=3/4$ the extrema change to $1/4$ and $3/4$ while their ratio stays three. These are calculations, with no observations of a physical device.
