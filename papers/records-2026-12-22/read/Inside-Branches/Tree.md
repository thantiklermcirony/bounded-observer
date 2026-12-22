[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Branches/Tree.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When does the equilibrium profile leave every flag quiet?

[Edge and tree proofs](../../collection/Inside-Branches/RootRecord.lean) · [Spin device](Spin.md) · [Redraw law](Supply.md) · [Exact enumeration](../../collection/Inside-Branches/tree.py) · [Results](../../collection/Inside-Branches/tree.txt)

**Choose one source, hold its sign positive and measure the mean sign at each site. This profile can be dark on every edge of the coherent device exactly when the connected graph is a tree.** Every edge must point away from the source. A loop forces a signal whichever directions are tried. This requires an independently specified common edge response. It needs no assumption that wave motion is governed by inverse covariance.

## 1. A local test for an alternate route

Use a finite connected simple graph, zero external field, homogeneous ferromagnetic coupling $`0<v=\tanh J<1`$ and probability proportional to $`\prod_{\{i,j\}\in E}(1+v\sigma_i\sigma_j)`$ on signs $\sigma_i=\pm1$. This is the equilibrium in [Supply](Supply.md). Put $K_{ij}=E[\sigma_i\sigma_j]$. The means vanish by global reversal. For a specified site $r$ the measured profile is

$$
c_i=K_{ir}=E[\sigma_i\mid\sigma_r=+1].
$$

It can also be estimated by multiplying every sign by the observed root sign. Adding a dimensionless field $h$ at $r$ alone gives mean $\tanh(h)c_i$ by reweighting. Use one [wave row](Spin.md) per oriented edge, $`(Bz)_e=z_j-vz_i`$ for $i\to j$. A dark profile satisfies $Bc=0$. This tests a mean. Individual sign samples cannot satisfy these equalities.

**Edge theorem.** Delete the tested edge. Write $K^-,c^-$ for the resulting zero-field correlations and profile, and $\rho=1-v^2$. Restoring the factor $1+v\sigma_i\sigma_j$ gives

```math
c_j=\frac{c_j^-+v c_i^-}{1+vK^-_{ij}},\qquad
c_i=\frac{c_i^-+v c_j^-}{1+vK^-_{ij}},\qquad
\boxed{\ c_j-vc_i=\frac{\rho\,c_j^-}{1+vK^-_{ij}}\ }.
```

Here $c_j^-$ is strictly positive exactly when $r,j$ remain connected. Expand the product of edge factors and sum over signs. The denominator counts edge subsets weighted by $`v^{\#\text{edges}}`$ with even degree everywhere. For $r\ne j$ the numerator requires odd degree at exactly $r,j$. Such a subset contains a path between them, and a single path suffices. For $r=j$ the ratio is one. This finite [high-temperature expansion](https://arxiv.org/abs/1609.08269) needs no small-coupling limit.

Consequently a row is quiet exactly when deleting its edge separates its head from the source. It is a bridge directed outward. The reverse direction has a positive residual. Every edge admits a quiet direction exactly on a tree, and every direction is then fixed by $r$. [RootRecord.lean](../../collection/Inside-Branches/RootRecord.lean) formalizes support, deletion, the graph equivalence and the following detour bound.

If a path of length $l$ to the head survives deletion, repeatedly applying the nonnegative residual along that path gives $c_j^-\ge v^l$. Since $`K^-_{ij}\le1`$, the residual is at least $(1-v)v^l$. Thus a long detour can be hard to see. The minimum total squared signal is

```math
\mathcal E_r=\min_B\|Bc\|^2
=\sum_{\{i,j\}\in E}[\min(c_i,c_j)-v\max(c_i,c_j)]^2.
```

Indeed the difference of the two squares is $\rho(c_j^2-c_i^2)$. Point from larger to smaller profile, breaking ties arbitrarily. Orthogonal flags justify the sum of squares. The zero test works with any positive definite weighting. Errors of at most $\epsilon$ on all measured means and $\delta$ on the calibrated $v$ change the minimum norm by at most $\sqrt{|E|}[(1+v)\epsilon+\delta]$ for means in $[-1,1]$.

The test needs the measured $c$ and independent $v$. A square oriented from opposite corners admits the null vector $(1,v,1,v)$. Its measured profile has opposite-site value $2v^2/(1+v^4)<1$. Fitting edge ratios independently to that profile could also make the square dark. At $v=0$ distant sites disappear and at $v=1$ connected spins lock. Both endpoints are excluded.

## 2. Whitened innovations select the same orientation

On a tree the map from spins to one root sign and all edge products $\sigma_p\sigma_q$ for parent $p$ and child $q$ is bijective. The root is fair and independent of the edge products, which are independent signs of mean $v$. Cancelling common paths gives $K_{ij}=v^{\mathrm{dist}(i,j)}$.

Order parents before children. Define $\xi_r=\sigma_r$ and $\xi_q=(\sigma_q-v\sigma_p)/\sqrt\rho$. Given previous signs each child innovation has mean zero and variance one. Thus the innovations are standardized and uncorrelated. Independence of these additive residuals is unnecessary and generally false.

Stack the outward $B_r$ and a single extra row $`\sqrt\rho\,e_r^\top`$ into $T_r$. The innovations give $T_rKT_r^\top=\rho I$. Since $T_r$ is square and invertible,

$$
\boxed{G=\rho K^{-1}=B_r^\top B_r+\rho e_r e_r^\top
=\mathrm{diag}(1+(d_i-1)v^2)-vA}.
$$

Here $A$ is adjacency and $d_i$ degree. Each nonroot has one unit incoming contribution and $d_i-1$ outgoing contributions $v^2$. The root has $d_r$ outgoing contributions and $\rho$. Each adjacent pair contributes $-v$. Changing roots leaves the full precision matrix $G$ unchanged. In particular $Gc=\rho e_r$ whereas $B_rc=0$. The tree precision identity belongs to the established [Bethe–Peierls inverse Ising literature](https://arxiv.org/abs/1112.3501). The question here is which local wave factors realize it and what measurement can distinguish them.

**Converse.** Suppose $T^\dagger T=G$ with just one row at the specified root and one row supported on each edge. Then $TKT^\dagger=\rho I$. The root coefficient has magnitude $\sqrt\rho$. Orthogonality of $a e_p^\top+b e_q^\top$ to the root in this covariance gives $aK_{pr}+bK_{qr}=0$. Since $K_{pr}>0$ and $K_{qr}=vK_{pr}$, one has $a=-vb$. The row variance fixes $|b|=1$. Thus the outward factors are unique up to row phases under these support restrictions. Extra rows or unrestricted mixing can remove uniqueness. No root is selected by $G$ alone.

Fixed signs on the tree couplings can be absorbed by flipping each spin by the product of coupling signs along its root path. On frustrated loops the positive edge argument fails. A globally dark profile with $c_r=1$ would propagate nonzero signs along every edge and require sign product $+1$ on every cycle, reducing to the unfrustrated case.

## 3. Root preparation, pulse and pin

In the unpinned [operator equations](Spin.md) start with input means proportional to $c$ and flag means zero. The initial flag slope is proportional to $-Bc$. A zero slope gives a stationary solution. Access to these operator means, some of them strings, is an extra assumption. For anticommuting traceless input operators $\chi_i$ in dimension $D$ the state $(I+\alpha\sum_i c_i\chi_i)/D$ works for $`|\alpha|\le1/\|c\|`$. Loops require the specified sign sector for the intended $B$.

**Reverse experiment.** On a tree excite only the root input. The input evolves as $\cos(t\sqrt{B_r^\top B_r})e_r$. Its long-time mean is the projection onto the one-dimensional kernel, $`c/\|c\|^2`$. Dividing by the mean at the root recovers the whole profile. Averaging to time $T$ gives norm error before division at most $1/(T\sigma_{\min}^+)$ by integrating each cosine, with $\sigma_{\min}^+$ the least nonzero singular value. The classical source and the arbitrary starting point of the operator strings play distinct roles.

Physically adding the precision row at the root destroys darkness since its response is $\sqrt\rho$. On a three-arm star rooted at the centre, the **open** flag matrix is $I+v^2\mathbf1\mathbf1^\top$, giving the transverse square one and radial square $1+3v^2$ used in [Supply](Supply.md). The isolated pulse in [Spin](Spin.md) additionally disconnects the outer terminals.

With the extra row the centre and normalized equal-leaf block is

```math
\begin{pmatrix}1+2v^2&-\sqrt3v\\-\sqrt3v&1\end{pmatrix},
\qquad \lambda_\pm=1+v^2\pm v\sqrt{3+v^2}.
```

Both radial frequencies now occur in each arm flag. On the flag side the equal-arm direction couples to the new terminal with entry $`-\sqrt{3\rho}\,v`$, and each arm overlaps that direction. Normalizing squared frequencies by the unchanged transverse square gives

$$
(\lambda_++\lambda_-)/2+\lambda_+\lambda_-=2,\qquad
R=\frac1{4-3\lambda_+\lambda_-}=\frac1{1+3v^2}.
$$

Use **both** pinned lines to infer the original open ratio. At $v=24/25$ the open radial square is $3.7648$ and the completed squares are $0.0205091$ and $3.822691$. The pin requires a fourth anticommuting sign at the centre, raising its minimum to two qubits. For $v=2xy/(x^2+y^2)$ and gain $g=2(x^2+y^2)$ the pin magnitude $g\sqrt\rho=2|x^2-y^2|$ needs only a signed difference of squared source probes because the row sign is free.

## 4. What selects the conditional local response?

Differentiating the equilibrium weights gives zero-field susceptibility $K_{ij}=\partial E[\sigma_i]/\partial h_j$. A unit-inertia linear device $\ddot z=-Mz+\rho h$ has static susceptibility $\rho M^{-1}$. Matching all static responses forces $M=G$. Force calibration, unit inertia and response matching are physical inputs. Different inertia can change frequencies while leaving equilibrium unchanged.

Precision alone gives the best linear prediction $\widehat\sigma_i=v\sum_{j\sim i}\sigma_j/[1+(d_i-1)v^2]$ by the normal equations. For the conditional response assume independent bond transmission on the tree, equivalently the given pair Gibbs law. Holding neighbours fixed gives central weights proportional to $\prod_{j\sim i}(1\pm v\sigma_j)$, hence mean $\tanh(J\sum_{j\sim i}\sigma_j)$. Replacing those signs by ensemble means is an additional mean-field approximation. A contact preserving the Gibbs law within each fibre fixes the odds. Common activation requires a further [supply rule](Supply.md).

On the four-site star let $p$ be this Gibbs law. The strictly positive distribution

$$
p_\epsilon(\sigma)=p(\sigma)+\frac{\epsilon}{16}\sigma_0\sigma_1\sigma_2\sigma_3,\qquad 0<|\epsilon|<(1-v)^3
$$

has identical proper marginals, precision and dark profile. Yet the central conditional mean shifts by $`\epsilon\sigma_1\sigma_2\sigma_3/(1+v^2\sum_{i<j}\sigma_i\sigma_j)`$ with the sum over neighbours. Conditional independence of branches given the root excludes this term. Another possible assumption is maximum entropy at fixed edge correlations. Since $\log p$ is constant plus pair terms, every such law $q$ satisfies $H(p)-H(q)=D(q\Vert p)\ge0$ with equality only at $p$.

## 5. When even retuning the edges fails

On a ring of length $L$ the even subsets are the empty set and full ring. The two paths give $K_{ij}=(v^l+v^{L-l})/(1+v^L)$ for separation $l$. Multiplication verifies

$$
\rho K^{-1}=\frac{1+v^L}{1-v^L}[(1+v^2)I-vA].
$$

A length-dependent scale repairs precision but leaves the dark-profile failure. At $v=1/2$ the triangle gives $\mathcal E_r=1/6$ and the square $45/578$. On any edge $`K_{ij}=(v+K^-_{ij})/(1+vK^-_{ij})\ge v`$, strictly on cycles. Applying the tree diagonal and adjacency formula $G_0$ therefore gives $`(G_0K)_{ii}=\rho-v\sum_{j\sim i}(K_{ij}-v)`$, strictly below $\rho$ on a cycle. A graph with a leaf and a cycle rules out even a common rescaling.

**A missing three-sign term can force a nonedge coupling.** Join two nonadjacent hubs to the same three intermediate sites, forming $K_{2,3}$. Given the three signs $y$, the hubs are independent with the same conditional mean $f(y)=\ell\sum y_i+\beta y_1y_2y_3$, where $\beta=-2v^3/(1+3v^2)$ by [the junction law](../../collection/Inside-Branches/Fork.lean). Regress each hub linearly on the intermediates. Their residual covariance is exactly the squared projection error of $f$, strictly positive since the cubic term is nonzero and all configurations occur. The Schur complement is positive definite with a positive off-diagonal. Its inverse is the hub block of $K^{-1}$ with a negative off-diagonal. At $v=1/2$ the rescaled nonedge entry is $-76/1125$. No sum of Gram contributions supported on single sites or existing edges can generate that entry. Compare [inverse covariance and graphical structure](https://arxiv.org/abs/1212.0478).

[The standard-library calculation](../../collection/Inside-Branches/tree.py) checks all 44 connected labelled graphs through four sites at $v=3/5$, every root and orientation, then selected trees and loops at two further biases. [The results](../../collection/Inside-Branches/tree.txt) use rational arithmetic for identities and decimal display for frequencies. These are model checks.
