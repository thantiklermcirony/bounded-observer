# Which question selects a record?

[Research map](../README.md) · [All decision problems](Decision.md) · [Lean](Select.lean) · [Checks](check.py) · [Output](results.txt)

Imagine a notebook that can hold one measurement made now. A future reader wants to forecast the next independent meter. Which measurement should the notebook contain? What would allow a single answer even if the reader changes the question?

## Copying and learning

A balanced source has orthogonal branches $r=\pm1$. Each fresh meter is prepared in a blank state and coupled without changing that branch. Its conditional vector at contrast $\eta$ is

$$
|\phi_r\rangle=\left(\sqrt{(1+r\eta)/2},\sqrt{(1-r\eta)/2}\right),\qquad
c=\langle\phi_-|\phi_+\rangle=\sqrt{1-\eta^2}.
$$

Conditional on the branch take fresh meters in a product state. The joint meter state after tracing the unobserved orthogonal source is the equally weighted mixture. Here the tensor structure, preparation, couplings and probability interpretation are inputs. The choice of orthogonal axes describes controllable qubit operations.

Reading along $Z$ produces a fair sign correlated with the branch. Reading along $Y$ also produces a fair sign, independent of the branch. Either result can be copied perfectly and costs one bit of marginal Shannon entropy. The same unread meter interaction reduces the source coherence by the same factor $c$. These facts alone cannot select which record to keep.

Let one meter be read along a unit axis $n$ and another along $m$. Their covariance is $\eta^2 n_z m_z$. Maximizing absolute covariance selects the two Z axes up to sign if $\eta>0$ and both are freely available. At contrast 0.6 the corresponding fresh readings agree 68% of the time. Copying even a useless result gives 100%.

**A necessary control.** Flip the source between interactions. Agreement of the two fresh Z signs falls to 32%. Copies ignore the flip. But if both interactions also include the same hidden fair multiplier $M$, then $Mr$ and $r$ have identical distributions, even with the switch. Both meters can lose all correlation to the original sign while keeping the complete visible joint statistics. Preparing a known sign and comparing it through a separately shielded path tests this alternative. Agreement, even under this intervention, establishes only a relation between the accessible readings.

## Choosing by prediction

In the general case let $R_y$ be the subnormalized conditional state of the retained system for a later bounded outcome $y$ from another subsystem. Let $\rho=\sum R_y$ and $K=\sum y R_y$. Both can be inferred by calibrating accessible joint readings. Work on the support of $\rho$ so it has full rank. In a finite accessible block algebra first project the states trace-preservingly onto that algebra, since this leaves all its effect probabilities unchanged. The question must be fixed independently of the reader's answer, with a common joint state across settings.

For any early measurement with effects $E_i$ and real estimates $f_i$ the expected squared error is exactly

```math
\mathbb E[y^2]-\mathrm{Tr}(\rho L^2)+
\sum_i\|\sqrt{E_i}(L-f_i I)\sqrt\rho\|_F^2,\qquad
\rho L+L\rho=2K.
```

In the eigenbasis of $\rho$ divide $2K_{ij}$ by $\rho_i+\rho_j$ to obtain the unique Hermitian $L$. Expand the squares and use $\sum E_i=I$ to prove the identity. Equality with the first two terms holds precisely when every nonzero effect lies in an eigenspace of $L$, with its eigenvalue as forecast. Therefore one classical record is optimal for every requested squared forecast exactly when their $L$ operators commute. In that case the simultaneous eigenspaces give the unique coarsest such sharp record up to relabeling. Indeed every optimal effect is supported on a common eigenspace, and summing all effects there gives that projector.

This estimation method has established precedents in [Bayesian quantum estimation](https://arxiv.org/abs/1906.04123) and [Personick's approach](https://arxiv.org/abs/2202.09980). It specifies optimality for a loss function. It does not select which physical outcome occurs.

For the balanced source and a second Z reading at the same contrast, $\rho=(I+cX)/2$, $K=\eta^2 Z/2$, $L=\eta^2 Z$. With $E_i=w_i(I+x_iX+y_iY+z_i Z)$, the gain over the constant forecast is $G=\eta^4\sum_i w_i z_i^2/(1+c x_i)$. There is an exact stability identity for $\eta>0$,

$$
\eta^4-G=\eta^4\sum_i w_i
\frac{1-|n_i|^2+\eta^2 x_i^2+y_i^2}{1+c x_i},\qquad n_i=(x_i,y_i,z_i).
$$

It follows by expanding and summing $\sum_i w_i(1-cx_i)=1$. Only refinements of Z attain equality. The loss measures how strongly a near-optimal recording is confined to this axis. At $\eta=0$ the question supplies no orientation. [Lean](Lean-log.txt) checks the one-effect identity and equality criterion.

**Learning without branch labels.** For a general qubit let $a$ be its Bloch vector with $|a|<1$ and $d_j=\mathbb E[\boldsymbol\sigma y_j]-a\mathbb E[y_j]$ the centered correlations with each later observation, estimated from matched settings. For nonnegative weights $\lambda_j$ write $M=\sum_j\lambda_j d_j d_j^\top$ and $N=I-aa^\top$. The maximum weighted gain is the largest generalized eigenvalue $g$ of $(M,N)$. Indeed the contribution of direction $n$ is proportional to $n^\top M n/(1+a\cdot n)\le g(1-a\cdot n)$ on the unit ball. Summing gives $g$. An opposite projective pair along a leading direction attains it. Restricting the available projective axes to a linear subspace restricts the quotient there. Degeneracy means several directions tie. See also [Gigena and Rossignoli](https://arxiv.org/abs/1308.3000). [The replay](results.txt) recovers 250 rotated axes up to sign and tests 300 risk identities.

## Why a linear map can be right in both directions

For a prior bias $u$ and an observed likelihood bias $v$, the two unnormalized weights update by **ordinary multiplication**, $(1+u)(1+v)$ and $(1-u)(1-v)$. Taking their normalized difference gives

$$
u'=\frac{u+v}{1+uv},\qquad
1-(u')^2=\frac{(1-u^2)(1-v^2)}{(1+uv)^2}.
$$

For interior biases the log odds divided by two, $\mathrm{atanh}(u)$, add linearly. Applying the inverse likelihood $-v$ recovers the prior from the posterior. [Lean](Select.lean) checks the rational formulas including the inverse with its nonzero denominators. Two independent updates of 0.6 from a balanced start give $15/17$. A duplicate of the first observation has no additional likelihood once the original is known.

This is a precise sense in which a familiar linear description and bounded coordinates fit together. Inverting a known update does not physically reconstruct a discarded measurement or supply an independent second observation. Nor does this identity determine the curvature of spacetime. [The next question](Decision.md) is how much a notebook would have to preserve if its future reader could change the use of the information.
