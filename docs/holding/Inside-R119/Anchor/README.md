[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R119/Anchor/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# When the width of the clock is hidden

[Calculation](../../../../papers/records-2026-12-25/Inside-R119/Anchor/check.py) · [Replay](../../../../papers/records-2026-12-25/Inside-R119/Anchor/check.txt)

A single quantum signal carries a plus or minus phase. The observer can tell the sign as accurately as its clock permits using the same apparatus for many different clocks. Asking for the physical signal back on the same trial changes the problem.

Give the observer one of two clocks, with the same lowest energy and either three or five occupied levels. For each clock separately, an optimal reader can give back the signal on **every** correct decision. Hide which clock was prepared, and an observer with one fixed reader necessarily loses some of those successes.

| Equiprobable clock choices | Best mean probability of a correct sign and a returned signal |
|---|---:|
| Choose a different operation for each clock | 89.328305% |
| Use one operation, preserving optimal sign accuracy for each | 87.583807% |
| Use one operation, allowing some decisions to be sacrificed | 87.691496% |
| Use one operation with an extra coherent two-level signal as a replacement | 89.328305% achievable, with the larger resource |

The first three values are optimized under the stated model. The fourth uses an added energy range of one signal gap. We prove that this extra range is **the least possible** for a common independent resource to recover both original success rates. A different way to recover them is to give the observer information about which clock it has. If all the clocks start at the same energy, even an internal quantum tag must distinguish their different widths perfectly.

## 1. A single operation and a genuine return test

The two signs $s=\pm1$ have equal probability and give the qubit $|s\rangle=(|0\rangle+s|1\rangle)/\sqrt2$, with energies 0 and 1. A preparation $x$ supplies the pure, independent clock
$$
 |c^x\rangle=\sum_{j\in I_x} a_j^x|c_{j,x}\rangle,\qquad a_j^x>0,\qquad \sum_j (a_j^x)^2=1.
$$
The vector at energy $j$ is normalized and includes any phase. Zero pad the amplitudes off the finite consecutive integer interval $I_x$. Use a common energy-conserving isometry $U$ with two degenerate output labels, no setting supplied in addition to the clock, and arbitrary final residual systems. All auxiliaries except the prepared clock start in a common stationary state. An initial pure stationary energy offset is suppressed. A stationary mixture is a mixture of such operations. Displacements or motional degrees of freedom that carry no internal charge may be included as degeneracies. Any motion that contributes coherence to the conserved charge must be counted.

Write $U_s$ for the component of $U$ with output label $s$, omitting the label vector thereafter. The unnormalized correct branches are $Y_s^x=U_s(|s\rangle|c^x\rangle)$, with residuals $z_s^x=(\langle s|\otimes I)Y_s^x$. Define

```math
 P_x=\tfrac12\sum_s\|Y_s^x\|^2,\qquad F_x=\tfrac12\sum_s\|z_s^x\|^2 .
```

The first tests the label alone. The second requires the correct label and a projection of the signal onto its original pure state in the free comparison frame. All trials count. The clock can change. This test permits replacement of a known member of a pair. It supplies no guarantee on a superposition entangled with an outside reference.

In each interior total energy $n$ the basis directions are $u_n^x=|0,c_{n,x}\rangle$ and $v_{n-1}^x=|1,c_{n-1,x}\rangle$. The difference between the two restricted input density matrices is $a_n^x a_{n-1}^x$ times the exchange of these directions. Its two eigenvectors are $(u_n^x\pm v_{n-1}^x)/\sqrt2$. Optimizing the effect within each sector gives
$$
 F_x\le P_x\le D_x=\sum_n q_n^x,\qquad q_n^x=\tfrac14(a_n^x+a_{n-1}^x)^2 .
$$
The $q_n^x$ include the two one-direction boundary sectors. The sign measurement can be fixed for every positive amplitude profile on a common nondegenerate ladder with aligned phases. Its interior eigenvectors are independent of those amplitudes. To achieve $D_x$, a fixed reader has to send each occupied interior decision eigenvector entirely to its own label, since both eigenvalues there are nonzero.

**The clock family.** With $M+1$ occupied levels starting at $b$, take $K=M+2$, $\theta=\pi/K$ and
$$
 a_{b+j}=\sqrt{2/K}\sin((j+1)\theta),\qquad 0\le j\le M .
$$
These populations maximize $D$ on this ladder. Indeed $2D-1=\sum_j a_ja_{j+1}$ is the Rayleigh quotient for the path matrix with off-diagonals $1/2$, whose sine eigenvectors have eigenvalues $\cos(l\pi/K)$ for $`1\le l<K`$. For this profile $D=(1+\cos\theta)/2$ and

```math
 \sqrt{q_{b+n}}=\sqrt{2D/K}\sin((n+1/2)\theta),\qquad 0\le n<K .
```

Use **even** $M\ge2$ throughout the width and offset theorems below. In this case every individual profile has $F=D$ available. To see why, solve
$$
 (d_n+d_{n-1})/2=q_n,\qquad d_n=0\quad(n\notin I).
$$
With $c=\cos\theta$, the solution on the interval is
$$
 d_{b+j}=\frac{D}{K}\left[1-\frac{\cos(2(j+1)\theta)}c+(1-1/c)(-1)^j\right].
$$
Substitution verifies both endpoints and all equations. The entries are positive. For odd $j$ this follows from $1-\cos(2(j+1)\theta)>0$. For even $j$ the bracket is at least $2-2c$. The total is $D$. These are squared residual amplitudes **before** normalization by the probability of a correct answer. The construction in Section 2 realizes them. For odd $M$ the alternating sum of the $q_n$ is nonzero and the recurrence already fails for a single clock.

The trivial zero-width sign clock has $K=2$, $q_b=q_{b+1}=1/4$, $d_b=1/2$. It can be included in the common-start theorem of Section 2 by these direct values. It needs no division by $\cos(\pi/2)$.

## 2. Exact compatibility of several clocks

Let $\Pi_n$ project the output signal and all residual systems onto total internal energy $n$. Put $A_j^{xy}=\langle c_{j,x}|c_{j,y}\rangle$ when the two intervals share level $j$.

**The criterion.** A single reader attains $F_x=D_x$ for every profile if and only if there are positive semidefinite matrices $H_j$ on the preparation indices, with diagonal $d_j^x$ (zero off $I_x$), satisfying

```math
 (H_n+H_{n-1})_{xy}=2\sqrt{q_n^x q_n^y}\ A_j^{xy}
 \qquad\text{whenever } j\in I_x\cap I_y,\quad n\in\{j,j+1\}.
 \tag{1}
```

This is a finite test. The output residual space needs sufficient degeneracy to realize the matrices. A common dilation can always be enlarged by empty levels and inert states.

**Necessity.** Equality forces $Y_s^x=|s\rangle z_s^x$ for both signs. The product has no total energy outside the incident range, so the residual lives on $I_x$. The interior decision condition and the two boundary input amplitudes imply

```math
 U_su_j^x=\frac{\Pi_j Y_s^x}{\sqrt{2q_j^x}},\qquad
 U_sv_j^x=\frac{s\,\Pi_{j+1} Y_s^x}{\sqrt{2q_{j+1}^x}} .
 \tag{2}
```

In an interior sector $U_su_n^x=sU_sv_{n-1}^x$ since $U_s$ kills the opposite decision vector. At a boundary only one term was present, so no assumption of a fair guess at that boundary is required.

Set $`(H_j)_{xy}=\tfrac12\sum_s\langle z_{s,j}^x|z_{s,j}^y\rangle`$ using the residual components at energy $j$. Preservation of inner products of the $u_j$ across preparations gives the first equation of (1), and of the $v_j$ gives the second. On the diagonal the recurrence fixes the required $d_j^x$ uniquely.

**Sufficiency.** Choose vectors $z_j^x$ with Gram matrix $H_j$ and use the same residual vectors for both signs. Set $Y_s^x=|s\rangle\sum_j z_j^x$. Prescribe the outputs by (2). The $u,u$ and $v,v$ inner products agree by (1). The $u,v$ cross terms cancel upon summing over $s$ since their two contributions differ by a sign. Different total energies are orthogonal. Thus the input and output Gram matrices agree in every sector, even for linearly dependent inputs. Extension of each isometry completes the reader. The correct branches have the required form by direct substitution. This argument also proves the single-clock claim.

### A common lowest energy forces an exact width tag

On a shared interval, (1) at adjacent levels forces $A_j^{xy}=\alpha$ constant. Write $a,b$ for the first and last shared levels, $`h_n=(H_n)_{xy}`$, and $w_n=\sqrt{q_n^xq_n^y}$. Then
$$
 h_n+h_{n-1}=2\alpha w_n,\qquad a\le n\le b+1,\qquad h_{a-1}=h_{b+1}=0 .
$$
Hence
$$
 \boxed{\alpha S=0,\qquad S=\sum_{n=a}^{b+1}(-1)^{n-a}w_n.} \tag{3}
$$
Take profiles at the same lower endpoint with $`K<L`$, $\theta=\pi/K$ and $\phi=\pi/L$. Set $B=2\sqrt{D_xD_y/(KL)}$. Summing the product of the two sine waves gives
$$
 \frac{S}{B}=\frac{1+\cos(K\phi)}4
 \left[\sec\frac{\theta-\phi}{2}-\sec\frac{\theta+\phi}{2}\right]<0 .
$$
For example one may use $\sum_{n=0}^{K-1}(-1)^n\cos((n+1/2)t)=(1-\cos(Kt))/(2\cos(t/2))$ for even $K$.

Thus **distinct widths starting together require orthogonal clock directions on every shared level**. If there are $m$ distinct widths, the common lowest eigenspace must have dimension at least $m$. Conversely tagging each width by an orthogonal direction at every occupied energy permits separate operations by direct sum. The tag can cost zero energy, but its dimension is a physical resource. Extra output space alone is insufficient.

For a check confined to the first interior total energy, suppose the same direction is occupied at each common level. The mean ground output fraction of the two decision vectors there would have to be
$$
 \frac{d_{b+1}}{2q_{b+1}}=1-\frac{1}{(1+2\cos(\pi/K))^2}
$$
where $b$ here is the common starting energy. That number changes strictly with width.

## 3. Moving the clocks on the ladder

Disjoint clock supports allow separate operations, even if the corresponding *total* energy intervals touch. Their prescribed output residuals can be made orthogonal. For overlapping supports, a common one-dimensional clock direction on each level never works for different intervals. At an endpoint of one interval interior to the other, take the ground input for a lower endpoint or the excited input for an upper endpoint. Equation (2) requires one outgoing signal energy there for the endpoint profile, and positive weight on both energies for the interior profile. The input direction cannot meet both demands.

If additional clock directions are available, the classification changes. For a pair with $S=0$, define $r_{a-1}=0$ and $r_n=2w_n-r_{n-1}$ up to $b+1$. A common nonzero overlap $\alpha$ is allowed exactly when
$$
 |\alpha|\le1,\qquad |\alpha r_j|^2\le d_j^x d_j^y\quad(a\le j\le b).
$$
This is positivity of the two-by-two $H_j$ in (1). All $d_j$ in the shared interval are positive, so sufficiently small nonzero overlaps work. If $S\ne0$ only orthogonal directions work. For three or more clocks use the simultaneous matrix condition (1).

**Which pairs have zero alternating sum?** Keep both widths even. Define
$$
 G=\tfrac14\left[\sec((\theta+\phi)/2)-\sec((\theta-\phi)/2)\right]>0 .
$$

* **One interval contained in the other.** Let $K\le L$, and let the shorter interval start $h$ levels after the longer starts. The product-to-sum calculation gives $S/B=-G[\cos(h\phi)+\cos((K+h)\phi)]$. This vanishes exactly when their centers coincide, including identical intervals.
* **Intervals cross.** Index the left interval by $K$ and the right by $L$. Let $N$ equal the number of shared clock levels plus one, so $2\le N<\min(K,L)$. Over the common total energies the two sine factors are $\sin((N-n-1/2)\theta)$ and $\sin((n+1/2)\phi)$, $`0\le n<N`$. Their alternating product sums to

```math
              S/B=G\,[\cos(N\theta)-(-1)^N\cos(N\phi)] .
```

Indeed expand the product as half the difference of cosines and sum each geometric progression with ratio $-e^{-i(\theta\pm\phi)}$. Since both angles lie in $(0,\pi)$, even $N$ requires $K=L$, while odd $N$ requires
$$
                     \boxed{1/K+1/L=1/N .}
$$

For example take clock levels $0,1,2$ and $1,\ldots,11$. Then $K=4,L=12,N=3$ and a tag overlap of $1/2$ is possible. The two upper bounds on $|\alpha|^2$ from the shared levels are $2/(1+\sqrt2)$ and $(1+\sqrt6-\sqrt2)/(1+\sqrt2)^2$, both above $1/4$. Shortening the second interval to $1,\ldots,9$ removes the cancellation. These arithmetic coincidences concern interference of two finite profiles with an exact return requirement. They imply no universal restriction on physical energy spacings.

## 4. How far from equality?

Here is a quantitative version for two widths starting at zero. It allows position-resolved and energy-dependent operations, arbitrary discarded degrees of freedom, and different input directions in degenerate clock levels. For $`K<L`$ define
$$
 \epsilon_x=D_x-P_x,\qquad \ell_x=P_x-F_x,\qquad \delta_x=D_x-F_x,\qquad
 T=\sqrt{D_y\delta_x}+\sqrt{D_x\delta_y}.
$$
Then with $S$ as in (3),

```math
 |A_0^{xy}S|\le(\sqrt3+9/\sqrt2)\,T. \tag{4}
```

When the overlaps $A_j^{xy}=\alpha$ are constant on all shared levels, the stronger bound is $`|\alpha S|\le\sqrt3\,T`$. In particular, for identical directions and positive amplitudes,
$$
               \frac{\delta_x+\delta_y}{2}\ \ge\ \frac{S^2}{6(D_x+D_y)} .
$$
This is a general lower bound. Section 5 gives a much tighter optimum in one example.

**Proof.** Suppress the profile index. In the direct sum over signs introduce unit vectors

```math
 X_n^0=(U_s u_n)_s,\qquad X_n^1=(sU_s v_{n-1})_s
```

whenever the indicated input exists. Also put

```math
 B_n=(\Pi_n Y_s/\sqrt2)_s,\qquad
 Z_n=(\Pi_n(|s\rangle z_s)/\sqrt2)_s .
```

Then $B_n=(a_n X_n^0+a_{n-1}X_n^1)/2$, with absent terms omitted. The definitions give

```math
 \epsilon_n=q_n-\|B_n\|^2
       =\tfrac14 a_na_{n-1}\|X_n^0-X_n^1\|^2,\qquad
 \sum_n\epsilon_n=\epsilon,\qquad \sum_n\|B_n-Z_n\|^2=\ell .
```

Use zero for the boundary $\epsilon_n$. Choose either available $X_n$ at each sector. The squared distance from $B_n$ to $\sqrt{q_n}X_n$ is at most $2\epsilon_n$, since each interior neighboring sine-amplitude ratio and its reciprocal are at most two. This follows from the sine addition recurrence with nonnegative neighbors. Therefore

```math
 \left(\sum_n\|\sqrt{q_n}X_n-Z_n\|^2\right)^{1/2}
 \le\sqrt{2\epsilon}+\sqrt\ell\le\sqrt{3\delta}.
```

All total energies are included, with the first vector taken as zero off the input support. The target may have components there. On the full range $\sum_n(-1)^n\langle Z_n^x|Z_n^y\rangle=0$ even with those components, because the two signal energies contribute equally with opposite signs for each residual energy.

Choose $X^0$ on the shared clock levels $0,\ldots,K-2$ in both profiles and $X^1$ at $K-1$ in both. Their cross inner products are $\alpha_n=A_n^{xy}$ on the shared levels and $\alpha_{K-2}$ at the last total energy. Write $\widehat\alpha_n=\alpha_{\min(n,K-2)}$. Subtract the zero target sum above, apply Cauchy–Schwarz and use $`\sum_n\|Z_n\|^2=F\le D`$ to get

```math
 \left|\sum_{n=0}^{K-1}(-1)^n w_n\widehat\alpha_n\right|\le\sqrt3\,T.
```

This proves the constant-overlap case directly.

For arbitrary tags, the two interior choices give
$$
 \sum_{n=1}^{K-2} w_n|\alpha_n-\alpha_{n-1}|\le (3/\sqrt2)T .
$$
Indeed replace $X_n^0$ by $X_n^1$ in each factor in turn, apply Cauchy–Schwarz, and use $`q_n\|X_n^0-X_n^1\|^2\le (9/2)\epsilon_n`$, since $(a_n+a_{n-1})^2/(a_na_{n-1})\le9/2$.

The $w_n$ are unimodal by log concavity of the sine factors on the occupied interval. Every alternating tail starting at $i$ has magnitude at most $3w_i$. On the decreasing side the bound is $w_i$. On the increasing side, subtract the preceding prefix of magnitude at most $w_i$ from $S$ and use
$$
 \frac{|S|}{w_0}=\frac{1+\cos(K\phi)}{\cos\theta+\cos\phi}\le\sqrt2.
$$
Expand $\widehat\alpha_n=\alpha_0+\sum_{i=1}^{\min(n,K-2)}(\alpha_i-\alpha_{i-1})$. The coefficient on each increment is precisely the corresponding alternating tail. The triangle inequality gives (4). A stationary mixture obeys the same inequality by concavity of the square root.

For a menu of $m$ different widths with a common lowest energy, (4) bounds their pairwise lowest-level overlaps. If all such upper bounds are at most $\mu\le1$, the lowest-level dimension is at least $m/[1+(m-1)\mu^2]$. The Gram matrix has trace $m$ and sum of squared eigenvalues $\mathrm{tr}(G^2)\le m+m(m-1)\mu^2$. Cauchy–Schwarz on its nonzero eigenvalues gives the rank bound.

**The quadratic dependence on overlap is sharp in order.** Consider a pair with internal tags independent of clock level and constant overlap $\alpha$. From the stronger bound, the mean deficit is at least $|\alpha S|^2/[6(D_x+D_y)]$. For a matching order of magnitude, choose tag phases and a tag basis in which the two unit tags have coefficients $(\cos t,\sin t)$ and $(\sin t,\cos t)$, with $\sin(2t)=|\alpha|$ and $0\le t\le\pi/4$. Read this basis or coherently control the two individual optimal operations, keeping the tag. The wrong operation is selected with probability
$$
        \sin^2t=(1-\sqrt{1-|\alpha|^2})/2
$$
on either input. The individual deficit is at most $D_x\sin^2t$ or $D_y\sin^2t$, respectively. For fixed different widths these upper and lower bounds both scale as the square of the tag overlap near zero. This construction presumes that the tag is accessible inside the apparatus.

## 5. The exact price on an ordinary ladder

Take aligned nonnegative clock amplitudes on the same nondegenerate levels $0,\ldots,m$. Keep the operation fixed across all preparations. It may depend on total energy and use arbitrary residuals. Let $t_n^0$ be the output probability of finding signal energy zero on the basis input $|0,n\rangle$. Let $t_n^1$ be that same output probability on $|1,n-1\rangle$, with output labels ignored. One may set $t_0^0=1$ and $t_{m+1}^1=0$ when optimizing. For any profile the optimal simultaneous upper envelope is
$$
 \boxed{F_x\le\frac18\sum_{j=0}^m
 \left(a_j^x\sqrt{t_j^0}+a_{j-1}^x\sqrt{t_j^1}
       +a_{j+1}^x\sqrt{1-t_{j+1}^0}
       +a_j^x\sqrt{1-t_{j+1}^1}\right)^2.} \tag{5}
$$
Undefined terms multiplying absent amplitudes are zero. The same choices of fractions work across the whole menu.

**Upper bound.** Group the residuals $z_s^x$ at energy $j$ into the direct sum over $s$. Expanding both the input and the test signal gives four terms, each with a factor $1/2$. Their respective norms before that factor are the four summands in the bracket. Apply the triangle inequality and include the prior factor $1/2$. Before fixing the endpoints, there can also be single-component rows at $j=-1$ and $m+1$ if external residual levels are supplied. The squared diagonal terms of (5) plus these two extra rows sum to a constant because each input fraction occurs with its complement. Taking $t_0^0=1,t_{m+1}^1=0$ can only increase the cross terms and suppresses the two exterior rows.

**Attainment for every profile together.** Use one residual direction per energy and set
$$
 U_s|i,n-i\rangle=\frac{s^i}{\sqrt2}
 \left(\sqrt{t_n^i}|0,n\rangle+s\sqrt{1-t_n^i}|1,n-1\rangle\right).
$$
Summing over $s$ gives orthonormal input columns. Terms in each residual projection add with identical phase, saturating (5). The operation does not condition on the unknown $x$.

If the decision itself must be optimal for every profile, then $t_n^0=t_n^1=t_n$ wherever an interior sector occurs, since $U_su_n=sU_sv_{n-1}$. Suppose the largest profile is positive on all levels so every interior sector occurs. The construction satisfies that condition, and (5) becomes

```math
 F_x\le \frac{D_x}2+\sum_{j=0}^m
      \sqrt{q_j^x q_{j+1}^x\,t_j(1-t_{j+1})},
      \qquad t_0=1,\quad t_{m+1}=0 .
```

For either task, the envelope in (5) is concave in the fractions. Each expanded product is a geometric mean of two nonnegative affine functions, with nonnegative multiplier. Maximizing a weighted mean is therefore a finite concave maximization with a global tangent certificate. In the same way one can maximize the minimum score by bounding a common lower score in every profile.

### Equal mixture of three and five levels

Choose the two sine clocks with $K=4,6$ on a ladder starting at zero, with no other input information. Their populations are $(1/4,1/2,1/4)$ and $(1/12,1/4,1/3,1/4,1/12)$. The results are

```math
\begin{aligned}
 \text{Separate designs}\quad &\tfrac12+(\sqrt2+\sqrt3)/8,\\
 \text{Fixed, optimal decisions}\quad &[0.875838067979217,\ 0.875838067979218],\\
 \text{Fixed, any decisions}\quad &[0.876914959078690,\ 0.876914959078691].
\end{aligned}
```

The [calculation](../../../../papers/records-2026-12-25/Inside-R119/Anchor/check.py) uses fixed rational proposals for the four or eight interior variables. For the average $f$, a tangent at $t$ bounds the optimum by

```math
 f(t)+\sum_i\max\{0,\ (1-t_i)\partial_i f(t),\ -t_i\partial_i f(t)\}.
```

All fractions at the proposals are strictly between zero and one. An integer square-root calculation gives outward rational bounds for every needed square root of a rational, including the derivative terms. The proposal itself gives a lower bound. The [transcript](../../../../papers/records-2026-12-25/Inside-R119/Anchor/check.txt) contains both brackets. An independent matrix calculation verifies the realizing isometries, their energy conservation and the actual signal projections.

## 6. Paying for the missing operation

A common *independent* coherent auxiliary can change the answer. On the aligned ladder consider two distinct even widths with the same lowest energy and no tag. The goal now is to reach at least the respective **original** $D_x$ for the joint score, without requiring the auxiliary back.

**Less than one gap cannot suffice.** The success probability is invariant under time translating the auxiliary alone by any integer multiple of $2\pi$ in units of the inverse signal gap. Indeed the input ladder and signal are then unchanged as density matrices, the isometry conserves total energy and the final test commutes with this translation. Averaging the translates removes every coherence of the auxiliary except between energies separated by an integer. At occupied width strictly less than one, a finite auxiliary reduces to a stationary mixture, including any degeneracy. Each pure stationary component gives another fixed isometry after subtracting its known energy offset. Every component is bounded by $D_x$ for each profile. Meeting both upper bounds would require the same component to attain equality simultaneously, already excluded in Section 2.

**One gap suffices.** Supply one additional qubit in $|+\rangle$. Perform the fixed optimal sign measurement on the original clock and signal. Swap the spare qubit into the signal and apply a phase flip $Z$ to that qubit if the answer was minus. The two gaps agree, the swap conserves energy, and the controlled phase flip commutes with energy. Every correct answer now passes the signal test. The [direct calculation](../../../../papers/records-2026-12-25/Inside-R119/Anchor/check.py) realizes this on both profiles with one isometry. This is a replacement strategy requiring a coherent spare on each trial. The target probabilities refer to the original clocks. We make no optimality claim for the enlarged clock budget.

**A borrowed pure reference returned exactly cannot do this at any finite width.** Suppose the spare $b$ is returned in its exact pure state on every tested input $i$ and no conditioning on a successful answer. The complete output factors as $Y_i\otimes b$. Compare inner products of input $i$ with a time translate of input $j$ and use conservation. Both sides contain the factor $\langle b|e^{-itQ_b}|b\rangle$, nonzero near zero. Cancel it. The remaining finite sums of exponentials agree on an interval and hence their energy coefficients agree separately. The original inputs and $Y_i$ have equal Gram matrices in each sector, giving an isometry without the spare. This argument allows arbitrary other discarded registers in $Y_i$. It does not assume that returning the marginal of a mixed reference removes its correlations.

## What this establishes

The prerequisite for an optimal return can be information about the preparation itself. It can arrive as a perfectly distinguishable tag, a location on an energy ladder or, in some shifted examples, partially overlapping internal states. Alternatively the observer can consume an additional coherent resource and replace the qubit. These options are physically distinct. The results assume quantum probabilities, the chosen generator, a pure sign pair, complete access within energy sectors and a specified return test. They do not establish that every physical observer has to perform this task.
