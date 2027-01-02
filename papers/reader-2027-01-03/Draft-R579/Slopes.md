# What a reference moving with the record can conceal

**R579 · Momentum-selective exchange and the size of a moving standard**  
[Finite calculations](slopes.py) · [Results](slopes.txt) · [Jointly conserved directions](Moving.md)

A reference that moves with a message can supply a matching energy difference at every momentum. There are still restrictions on which speeds can be exchanged. We first allow a different device operation for every setting. We then count exactly how many reference levels are needed for a conversion on one ray that preserves its total kinetic generator. The [simultaneous-direction theorem](Moving.md) explains why one spatially local operation can impose much stronger constraints.

## 1. The additive slope constraint

Let the record and reference have dimensions $n$ and $d$. Fix one ray of momenta, with real coordinate $s$. The total endpoint generator is
$$
 A_s=(M+sB)\otimes I_d+I_n\otimes(N+sD),\qquad L=nd.
$$
All four matrices are fixed Hermitian. Suppose for more than $L(L-1)/2$ distinct real settings there are joint operations preserving the total energy distribution with the following marginals.

* The input and output record states are fixed matrices $\rho,\sigma$, the same at every setting.
* At each setting the initial and final reference have the same marginal, allowed to vary between settings.
* Correlations at either end and momentum-dependent operations are allowed. A unitary commuting with $A_s$ is sufficient for energy-distribution preservation.

Call $b$ and $c$ the distinct eigenvalues of $B,D$, respectively, with projections $P_b,Q_c$. For arbitrary real labels $x_b,y_c$ satisfying
$$
 b+c=b'+c'\quad\Longrightarrow\quad x_b+y_c=x_{b'}+y_{c'},
$$
we obtain
$$
 \boxed{\sum_b x_b\mathrm{tr}((\rho-\sigma)P_b)=0.}
$$

In particular, join two record speeds by an edge whenever $b+c=b'+c'$ for some reference slopes. The total record probability in each connected component is unchanged. If each component has only one squared speed, the squared-speed expectation is unchanged. A more general sufficient test is solvability of the displayed linear equations with $x_b=b^2$, allowing nonzero $y_c$. These are sufficient obstructions to conversion, not a complete criterion for physical realizability.

### Proof by a rank argument

On the joint matrix space let $\mathcal L$ project onto the orthogonal complement of the subspace of additive operators $X\otimes I+I\otimes Y$, using the trace inner product. Equivalently

```math
 \mathcal L(T)=T-\mathrm{tr}_2(T)\otimes I_d/d
        -I_n/n\otimes\mathrm{tr}_1(T)
        +\mathrm{tr}(T)I_L/L.
```

In any fixed coordinates form $G(s)$ with columns $\mathcal L(A_s^j)$ for $`0\le j<L`$. Add a row
$$
 h_j(s)=\mathrm{tr}([(\rho-\sigma)\otimes I_d/d] A_s^j).
$$
For every tested $s$, the row $h(s)$ annihilates the kernel of $G(s)$. Indeed any polynomial in $A_s$ associated with a kernel vector is additive. Its expectation is conserved by the energy-distribution assumption, and the reference contribution cancels. Hence augmenting $G$ by $h$ leaves its rank unchanged at each tested setting.

Let $r$ be the maximal rank of $G$ over the real line. Each $(r+1)$-minor of the augmented matrix vanishes at every tested point. Its degree is at most the sum of its distinct column indices, bounded by $L(L-1)/2$. All these minors vanish identically. A nonzero $r$-minor of $G$ has only finitely many zeros, with the rank-zero case immediate. The same kernel inclusion therefore holds for all but finitely many $s$. This step extends an algebraic constraint, without asserting that any exchange outside the tested interval is physically available.

Take $s\to+\infty$ avoiding those exceptional values. The spectral projections of $B+M/s$ onto small disjoint intervals about its limiting slopes converge to $P_b$. This follows, for example, by integrating the convergent resolvent on a circle about each eigenvalue. Similarly the corresponding reference projections converge to $Q_c$. Form the sums of the two sets of cluster projections weighted by $x_b$ and $y_c$, and combine them additively. For large $s$ the result is a polynomial in $A_s$ of degree less than $L$. Indeed the eigenvalues of $A_s/s$ are sums of the two subsystem eigenvalues. Different limiting sums are separated for large $s$, and at identical limiting sums the assigned weights agree. Polynomial interpolation on the distinct joint eigenvalues gives the claim, including degeneracies.

Apply the kernel inclusion to that polynomial. The reference contribution vanishes from its $h$ evaluation. The limit gives the boxed equality. The argument neither identifies individual branches across crossings nor assumes the operations depend smoothly on momentum. The interpolation bound is a sufficient count for this method. Finite precision and conditioning are separate issues.

### A rationality constraint

Let $\phi$ be any rational-linear map from the rational span of the finite set of slopes to the real numbers. The choices $x_b=\phi(b)$ and $y_c=\phi(c)$ satisfy every required sum identity. If the input lies in the single speed eigenvalue $a>0$ and the output in $`\{b,-b\}`$, $b>0$, then $a/b$ must be rational. Otherwise $a,b$ are rationally independent and $\phi(a)=1,\phi(b)=0$ can be extended to a basis, contradicting the equality. Taking $\phi$ to be the identity also gives $a\le b$ and fixes the probability of $+b$ to $(1+a/b)/2$. These statements require the oriented input. Symmetric mixtures alone can hide the first moment.

If these tests are possible along every direction in a connected open set, with positive continuous speeds $a(u),b(u)$, their ratio is constant because a connected subset of the rational numbers is a point. Here the input and output may depend on direction but are fixed along each tested ray. For squared speeds given by quadratic forms, equality of the ratio on an open set implies proportionality of the forms everywhere by the polynomial identity. The proportionality factor is a rational square. Without connectedness, continuity or the specified oriented probes this conclusion does not follow.

## 2. A sharp count for a fixed converter on one ray

Assume now that the operation preserves the distribution of the **total slope** $B\otimes I+I\otimes D$. This holds for the same unitary commuting with the affine generator at two distinct momenta on that ray. Keep the input record at the eigenvalue $+a$, the target supported on $\pm b$, with $`0<a<b`$, and the reference marginal unchanged. Write $p=(1+a/b)/2$.

**Necessity.** A finite apparatus must have at least the reduced denominator of $p$ distinct slopes. To see this, label the reference levels by their slopes $c$. Let the edges carry the output joint probabilities of sign $y=\pm b$ and reference slope $c'$. The total slope of that event equals $c'+y$. It came in the total distribution from a unique initial reference value $c=c'+y-a$. Draw the edge from $c$ to $c'$. Total-slope conservation equates the outgoing mass at $c$ to the initial reference weight. Marginal return equates the incoming mass to the same weight. This is a balanced finite flow even if the actual operation is coherent. Its positive edges contain a simple directed cycle of length $\ell$ at most the number of reference slopes. Around that cycle
$$
 0=\sum(c'-c)=\ell a-\sum y.
$$
Thus the fraction of positive $y$ edges is $p$. Its denominator divides $\ell$.

**Sufficiency in an explicit family.** Let $p=m/r$ in lowest terms. Take $r$ reference levels $k=0,\ldots,r-1$, initially uniform, with slopes $d_k=(2b/r)(k-(r-1)/2)$. Use two slow labels with speeds $x=\pm a$. The four fast labels have speeds $y=\pm b$ and a second index holding the value of $x$. Put $m_{+a}=m$ and $m_{-a}=r-m$. On each input pair set

```math
 k'=(k+m_x)\bmod r,\qquad
 y=\begin{cases}b&k+m_x\ge r,\\-b&k+m_x<r.\end{cases}
```

Map $(x,k)$ to $((y,x),k')$. The original pair is recoverable from $x,k'$, so this injective map between disjoint sets extends by swapping each pair with its image and fixing the other labels. Direct substitution gives $x+d_k=y+d_{k'}$. Consequently the same on-site involution conserves the additive generator at every momentum for $H_s=\mu I+(c_0+s) B$ and $K_s=\nu I+(c_0+s) D$. Constants can place both spectra above zero on any prescribed bounded interval.

For each input sign the reference update is a permutation, so the uniform reference returns. The sign label is readable without error in the destination. The new speed index and the reference are correlated. A coherent superposition of signs need not be returned intact. This is a classical-record transfer between definite but different squared-speed sectors, with product inputs and arbitrary real momentum on the ray. It uses only one spatial direction. There is no second anticommuting axis to form the comparison in [the main theorem](Moving.md).

## 3. A time series which exposes the cost

For $a=1,b=2$ the sharp dimension is four. Use independent fair signs $X_t=\pm1$ at successive times and the same initially uniform reference register. Then $K_t=(K_{t-1}-X_t)\bmod4$ is its index after the $`t`$th conversion, and the emitted speed is $Y_t=X_t+K_{t-1}-K_t$. Each individual output has mean zero and squared speed four. Every record still contains the input sign. At a setting with $c_0+s=1$ these speeds also give the centred energies.

Conditional on $K_{t-1}=k$, the expected output is $`g(k)=(-2,0,0,2)_k`$. Conditional on $K_t=k$, it is $-g(k)$. Let $P$ denote the transition averaging the two neighbouring indices on the four-cycle. Independence of future inputs gives

```math
 \mathrm{Cov}(Y_t,Y_{t+\ell})
   =-\langle g,P^{\ell-1}g\rangle_{\rm unif}
   =\begin{cases}-2&\ell=1,\\(-1)^\ell&\ell\ge2.\end{cases}
```

Indeed $g$ has squared norm two, its alternating component has squared norm one, and $P$ kills the remaining component. Therefore for $N\ge1$

```math
 2\sum_{t<u\le N}\mathrm{Cov}(Y_t,Y_u)
 =-3N+2+\mathbf 1_{N\ {\rm odd}} .
```

The limiting ratio to $N$ is $1-4=-3$, in exact agreement with the [R578 repeated-exchange law](../R578-Exchange/Exchange.md). The individual clock readings do not reveal the alteration of the speed scale. The dependence between successive records does.

[The arithmetic tests](slopes.py) cover noncommuting pencils and the rank inclusion, reduced denominators in explicit permutation examples and enumeration of all inputs through 12 conversions. The proofs of the rank, rationality and cycle bounds are written arguments.
