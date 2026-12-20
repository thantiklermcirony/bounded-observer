# Grouping a conserved table in four dimensions

Resolution supplement to [Grouping](Grouping.md) and [Moving boundaries](FRONTS.md).

A [separate argument](FACES.md) uses the raw rows on different faces at just one scale. [Loop readings](FaceGeometry.md) explain the difference between the two instruments.

There are two different experiments. One can group the readings along a *known* front and prepare the same sharp jump again. Or one can use a fixed local device on *every* four-dimensional field and ask for exact conservation on the coarser grid. The second device exists, but in general it spreads a sharp jump. Applying it to both the input and output still gives a test of a delay.

## A positive rule, with the positions specified

Write $E_i f(x)=f(x+e_i)$, $s=(-1,1,1,1)$ and $d_i=s_i(E_i-1)$. Tables are symmetric and their signed divergence has column $j$ equal to $\sum_i d_i T_{ij}$. Use a common integer factor $q\ge2$ in all four coordinates. The output is indexed by $y$, sampled at $x=qy$ after filtering. Put

```math
A_i=\frac{1+E_i+\cdots+E_i^{q-1}}q,\qquad
K_{ij}=\prod_{k=0}^3 A_k^{\,2-[k=i]-[k=j]},\qquad
(\mathcal C_q T)_{ij}(y)=(K_{ij} T_{ij})(qy).
```

Each component averages with nonnegative weights totalling one. The same formula holds after exchanging $i,j$. This uses six one-dimensional means with repetitions. For example $K_{00}=A_1^2 A_2^2 A_3^2$ and $K_{01}=A_0 A_1 A_2^2 A_3^2$. These are independent shifts and sums. No length metric is used. Here “positive” describes the averaging weights only. Matrix positivity is a separate issue below.

The coarse signed forward difference divided by $q$ pulls back to $A_i d_i$. Since $A_i K_{ij}=\prod_k A_k^{2-[k=j]}$ is independent of $i$,

```math
\frac1q (D_{\rm coarse}\mathcal C_qT)_j(y)
=\left[\left(\prod_k A_k^{2-[k=j]}\right)(D_{\rm fine}T)_j\right] (qy).
```

Thus conservation holds exactly, including on compatible periodic grids. A common translation of the filter is free. The displayed indexing uses future times. Shifting all four-dimensional stencils by $-2(q-1)e_0$ uses only present and past times.

The mean sample offset for entry $ij$ is $(q-1)\mathbf 1-(q-1)(e_i+e_j)/2$, where $\mathbf 1$ has four ones. With the forward-difference convention, assign this entry the position $x-(e_i+e_j)/2$. Taking a forward difference in $i$ then centres its contribution at $x-e_j/2$, independently of $i$. After grouping, the mean physical position is $qy+(q-1)\mathbf1-q(e_i+e_j)/2$. This is the same placement in coarse units up to one common origin shift. It describes an indexing convention, without claiming a particular apparatus.

Two successive groupings compose exactly, $\mathcal C_p\mathcal C_q=\mathcal C_{pq}$. In a single coordinate $A_p(z^q)A_q(z)=A_{pq}(z)$, since $qu+v$ visits each offset exactly once for $`0\le u<p`$, $`0\le v<q`$. The component exponents stay the same.

## Necessity for filters acting separately on entries

Assume a fixed finite translation-covariant stencil followed by sampling at $qy$. Require conservation for **all** symmetric conserved fields, or on all periodic grids with periods divisible by $q$. In symbols replace $E_i$ by $z_i$, so $d_i=s_i(z_i-1)$ and $b_i=s_i(z_i^q-1)/q=A_i d_i$. A single mode $T(x)=S z^x$ requires

$$
S d=0\quad\Longrightarrow\quad (K(z)S)b=0 .
$$

Real and imaginary parts supply real tests. Identities on roots of unity extend to Laurent polynomial identities by density after clearing denominators. Sampling cannot hide a nonzero result on a single mode.

Suppose each entry has its own Laurent multiplier $P_{ij}=P_{ji}$. For any distinct $i,l$, take $S=vv^{\mathsf T}$ with $v=d_l e_i-d_i e_l$. The two relevant columns force $A_i P_{ij}=A_l P_{lj}$ for $j=i,l$. Fixing $j$ and pairing every other index with $j$ gives $A_i P_{ij}=A_j P_{jj}$. Symmetry therefore makes $A_i A_j P_{ij}$ one polynomial $B$, independent of both indices. Every $A_i^2$ divides $B$ by the diagonal equations. The four coordinate polynomials are pairwise coprime. Hence

$$
P_{ij}=H K_{ij},\qquad H(1,1,1,1)=1
$$

for one common Laurent multiplier $H$ when constants are preserved. Conversely every such $H$ works. There is no nonzero common convolution on the entries alone, even with signed weights. For example the mode $z=(2,3,1,1)$ with amplitude $vv^{\mathsf T}$, $v=(2,1,0,0)$, has $v^{\mathsf T}d=0$ but $q v^{\mathsf T}b=3^q-2^{q+1}+1>0$. A common box mean does not annihilate that mode. Component-dependent translations of a common mean also fail, since distinct $A_i$ are not associates. For each coordinate, some entry requires support of span at least $2(q-1)$ along that coordinate, by multiplication of extreme Laurent powers. The positive rule achieves that bound on every axis.

## Even mixing the ten entries has a cost

Now allow any finite linear stencil $K(z)$ taking symmetric tables to symmetric tables, preserving constants and satisfying the mode test above. Here $K$ denotes the general matrix of filters. Let $`a_i\in\{0,1\}`$, $a\ne0$, $n_i=s_i a_i$, and $J$ be a symmetric jump with $Jn=0$. For the phase $r=a\cdot x$ write

$$
K(t^{a_0},\ldots,t^{a_3})J=\sum_l P_a(l)t^l .
$$

**Every entry is divisible by $A_q(t)^2$**, where $A_q(t)=(1+t+\cdots+t^{q-1})/q$. This conclusion is restricted to the conserved jump directions $J$.

To prove it, take any nontrivial $`q`$th root $t_0$ and put $`z_*=(t_0^{a_i})_i`$. Here $d\ne0$ but $b=0$. Choose $k$ with $`d_k(z_*)\ne0`$ and form $P=I-e_k d^{\mathsf T}/d_k$ locally. Then $PJP^{\mathsf T}$ kills $d$ and equals $J$ along the phase curve, since $d=(t-1)n$ there. The four entries of $b$ are local analytic coordinates by their nonsingular diagonal derivative. In those coordinates $W=K(z)(PJP^{\mathsf T})$ is symmetric and $W(b)b=0$. Its constant term vanishes. Its linear term has coefficients $L_{ijk}$ symmetric in $i,j$ and antisymmetric in $j,k$, hence zero by cycling these exchanges. Thus $W$ vanishes to at least second order. On the curve this gives a double zero at every $t_0$, proving the divisibility.

In particular no such stencil can equal the one-dimensional $q$-term mean on **every phase profile** with any one nonzero conserved amplitude, since that mean has only simple zeros. A nonzero projected entry has phase support span at least $2(q-1)$. This also rules out a stencil inside a single $q^4$ block, by taking a phase along one coordinate. These restrictions require arbitrary conserved tests. A device designed only for the named fronts need not obey them.

## Matrix positivity is impossible on the unrestricted class

Even with entry mixing, no such stencil can keep every positive semidefinite conserved table positive semidefinite. Here all positivity statements concern the ordinary quadratic form of the symmetric table. The counterexample uses bounded periodic fields.

Take $\theta=2\pi/L$ with $L$ an arbitrarily large multiple of $q$, $w=\exp(i\theta)$, $z=(w^2,w,w^3,1)$, $h=1+2\cos\theta$ and $v=(h,h,1,0)^{\mathsf T}$. With $S=vv^{\mathsf T}$,

$$
v^{\mathsf T}d=w^3-h w^2+h w-1=(w-1)(w^2-2w\cos\theta+1)=0 .
$$

Replacing $w$ by $w^q$ in that polynomial gives $q v^{\mathsf T}b\ne0$ for $L>2q+2$. The two fine fields $`(1\pm\mathrm{Re}\, z^x)S`$ are conserved and positive semidefinite. Their coarse outputs must add to $2S$. If both outputs were positive semidefinite at each site, each would have range in the single line spanned by $v$ because their sum has rank one. The coarse oscillating Fourier coefficient $K(z)S$ would thus be a multiple of $S$ (the two conjugate frequencies are distinct). Conservation forces that multiple to vanish since $v^{\mathsf T}b\ne0$. Let $L\to\infty$. Continuity of the finite symbol and $K(1)=I$ imply the limit is the nonzero matrix generated by $(3,3,1,0)^{\mathsf T}$, a contradiction.

This does not assert the witness lies in the narrower cone of attainable gas tables. For a physical mixture one must separately establish that the device stays in the admissible set.

## A sharp jump cannot stay aligned in all the tests

Let $U(r)=1_{r\ge0}$, with the same start of the second plateau on both grids. Write $Y_a(r)=\sum_l P_a(l) U(qr+l)$, the coarse jump with its constant background removed. The sums over the $q$ residue classes of $l$ are all $J/q$, by vanishing at nontrivial roots of unity and preservation of constants. Hence the integrated change from the aligned sharp jump is

$$
B_a=\sum_{r\in\mathbb Z}\big[Y_a(r)-J U(r)\big]
=\sum_l P_a(l)\lfloor l/q\rfloor
=\frac{\sum_l lP_a(l)-(q-1)J/2}{q}.
$$

The sums have finite support after subtraction. The floor identity holds also for negative offsets. The first moment $\sum_l lP_a(l)$ is linear in $a$ for fixed $J$, since each fine offset $h$ contributes $a\cdot h$ times its coefficient.

Use the actual comparison $X=0$ to $X=E_{22}$ in the moving-front coordinates, with the common scale removed. Then $J=(e_0+e_1)(e_0+e_1)^{\mathsf T}$. The three phases $a=e_0+e_1$, $c=e_2$ and $a+c$ correspond to the unambiguous faces $(0),(1),(0,1)$. They all conserve this same jump. Additivity of the first moment gives

$$
B_{a+c}-B_a-B_c=\frac{q-1}{2q}J.
$$

At least one $00$ component has absolute integrated error at least $(q-1)/(6q)$ in these units. This holds even for signed component mixing and any fixed common translation. A separate adjustment to the alignment for each front changes the experiment. A sharper support argument for nonnegative projected weights is immediate. Exact reproduction of $U$ would require all weight within $0,\ldots,q-1$, which contradicts the double zero bound.

## A delay test that survives broadening

Group **both** records by the same device. The coarse input is now $Y_a$ and can be spread out. For a moving front $a_0=1$, a one-fine-tick delay before grouping gives $\sum_l P_a(l)U(qr+l-1)$. A one-coarse-tick delay after grouping gives $Y_a(r-1)$. Subtract the latter from the former and sum over layers. The answer is exactly

```math
\sum_{r,l}P_a(l)\,1_{\{1\le qr+l\le q-1\}}
=\left(1-\frac1q\right)J .
```

Every residue except zero is counted once. It is the **integrated** discrepancy, independent of the permitted filter, its sign and its offset. The immediate law commutes exactly. With $q=2$ and the normalized $E_{22}$ moving example above, the positive rule gives $00$ weights $(1,2,1)/4$. Its coarse input already reads $1/4$ one layer before the aligned jump. The integrated delay discrepancy is $1/2$. The original scaled $D_{00}$ jump of 16 would give 8.

This tests the *same number of ticks* at both resolutions if the grouped measurement really applies the same response to the grouped input. A fixed physical lag, a resolution-dependent response, missing trigger calibration, or a different grouping device can invalidate that identification. On a periodic profile isolate a single crossing before summing, since the other jump cancels the signed result. The broadened table need not itself be an admissible gas history.

**A preparation that works at both resolutions.** In the two-copy gas take phase $t+x_1$ and $X=u E_{22}$, with $u=4$ for eight layers followed by $u=0$ for eight, periodically. In the integer units of the supplement the physical increment is $16uJ$. All nonzero entries have projected weights $(1,2,1)/4$ at $q=2$. The coarse sequence is exactly

$$
(4,4,4,3,0,0,0,1).
$$

All changes have a unique moving speed since different $u$ give different time charges. The adjacent changes at the intermediate values are harmless. In the second substep the forward comparison can only request speed one or no change and hence makes no stationary swap. The backward comparison sees the intended moving transition. The checker runs the same [untagged update](twins.py) forward and backward for the full period on each grid. At the rising crossing, grouping the delayed fine $D_{00}$ gives 48, while delaying the coarse $D_{00}$ gives 16. Immediate readings agree at 64. This example uses integer preparations beyond the original twelve and establishes that the two input histories are available in this model. Whether actual readings commute with grouping remains a separate experimental question.

If instead only the **residual** on separately prepared aligned jumps is assumed to commute with the positive rule, the vanishing argument in [Grouping](Grouping.md) still works. For $m=\sum_i a_i$, the projected kernel of entry $ij$ is $A_q^{2m-a_i-a_j}$. When $m=1$ the conserved residual has zero row and column in the active direction by its zero tails. All potentially nonzero entries therefore have exponent at least two. After $n$ iterations the kernel is that same power of $A_{q^n}$, with maximum weight at most $q^{-n}$. A fixed strip of $W$ layers contributes at most $Wq^{-n}$ times its maximum. The tail bound and the finite-error estimate $B\le n\delta+Wq^{-n}B$ follow. Here agreement of residuals is a separate assumption. Raw sharp-step self-reproduction cannot justify it for the three faces above.

## What full consistency across scales would buy

There is a conditional result for **all** inhomogeneous tables. Use the positive rule with its displayed indexing. Suppose a single continuous finite-window response $F$ acts on the tables alone, on all real symmetric conserved fields, with the same rule at all sites and resolutions. Assume the uniform calibration $F(S)=C+\kappa S$ on every constant table, and

$$
F(\mathcal C_q T)=\mathcal C_q F(T)
$$

for every periodic conserved field with periods divisible by $q$. Then $F(T)=C+\kappa T$ exactly on every conserved field. No linearity of $F$ is needed. The uniform calibration can separately be obtained under unrestricted conserved slab tests as in the argument below. The twelve measurements alone do not give the unrestricted calibration.

**Proof.** Fix a real periodic conserved $T$. For $Q=q^n$ lift each Fourier term $S\exp(i\theta\cdot y)$, with $\theta_j\in[-\pi,\pi]$, to frequency $\theta/Q$ on a grid of periods multiplied by $Q$. Let $u_j=A_Q(\exp(i\theta_j/Q))$. Its magnitude is at least $2/\pi$ by the sine formula, with value 1 at zero. Divide each amplitude $S_{ij}$ by $\prod_k u_k^{2-[k=i]-[k=j]}$. This inverts the positive filter at that frequency. The lifted amplitude kills the fine divergence covector, since it is $\mathrm{diag}(u) S\mathrm{diag}(u)/\prod_k u_k^2$ and the coarse covector is $Q\mathrm{diag}(u)d_{\rm fine}$. Sum the lifted terms and take real parts, including at any Nyquist frequency. The resulting real conserved $T_Q$ satisfies $\mathcal C_Q T_Q=T$.

The finite sum has bounded amplitudes uniformly in $Q$ for this fixed $T$. Differences across a fixed window tend uniformly to zero as $Q$ grows. By continuity on bounded finite windows and the constant calibration, $`\|F(T_Q)-C-\kappa T_Q\|_\infty\to0`$. Iterate the assumed identity $n$ times. The positive filter is a contraction in entrywise maximum norm, giving

```math
\|F(T)-C-\kappa T\|_\infty
\le \|F(T_Q)-C-\kappa T_Q\|_\infty\longrightarrow0 .
```

For a general conserved field, choose a finite box containing the readout window and centre. The project's [open-box reconstruction](Box.md) represents that patch by the conserved geometric output of finitely supported steps. Periodize the steps on a sufficiently large box so no translated copy touches the window or its two forward increments. The periodic output agrees on the patch. Finite dependence transfers the result to the original field.

The strong inputs here include arbitrary real amplitudes, preparation of the fine lifts, a table-only rule and exact agreement under regrouping. The lifts may use amplitudes outside the attainable finite gas range. Conservation by itself gives none of these. This theorem makes the missing identification explicit and supplies a falsifiable consequence for a fixed tick delay. It does not establish a physical scaling law.

[Independent arithmetic checks](coarse.py) cover the stencil, the three fronts, the delay sum and the support obstruction on examples. The general arguments above are mathematical derivations.

## Uniform calibration in the unrestricted domain

Suppose additionally that the response is symmetric and conserved on all real symmetric conserved histories. For a constant input $S$ call the uniform output $\Phi(S)$. Use every phase $\sum_{i\in I}x_i$ with $I$ a singleton or a pair, joining two constant tables with the same signed row sum $`\sum_{i\in I}s_i S_{i,*}`$. Arbitrarily wide bands ensure that the same signed sums agree for the outputs by the [front argument](FRONTS.md). Then subtract $\Phi(0)$ and argue as follows.

1. For $`I=\{i\}`$, the output row i depends only on the input row i. Symmetry therefore makes each off-diagonal output entry a function $f_{ij}$ of the single entry $S_{ij}$. Indeed one can join any proposed i and j rows that agree at their shared off-diagonal entry in one symmetric table.
2. For three distinct indices i,j,k choose $`I=\{i,j\}`$. Change $S_{ik}$ by t and $S_{jk}$ by $-s_is_jt$, changing the transposed entries as well. The test gives
$$
s_i[f_{ik}(a+t)-f_{ik}(a)]+s_j[f_{jk}(b-s_is_jt)-f_{jk}(b)]=0
$$
for arbitrary a and b. Vary a with b fixed and conversely. Each increment is independent of its starting value. Such increments are additive in t and hence odd. Substitution equates the two increment functions. Symmetry and connectivity among unordered pairs of indices give the same additive function g for every off-diagonal entry.
3. To vary an off-diagonal entry $S_{ij}$ without changing output entry ii, choose $`k\notin\{i,j\}`$ and repeat step 2 with $`I=\{i,k\}`$ changing $S_{ij},S_{kj}$. The output entry ki stays fixed because the input entry ki stays fixed. The signed sum in output column i therefore keeps ii fixed. The diagonal output ii consequently depends only on $S_{ii}$.
4. For $`I=\{i,j\}`$ change both $S_{ii},S_{jj}$ by t and the symmetric entries $S_{ij},S_{ji}$ by $-s_is_jt$. The signed row sum is preserved. The column i equality now forces the increment of output ii to be $g(t)$. The calibration makes g continuous. Additivity then gives $g(t)=\kappa t$ by rational approximation.


## A local version without arbitrary amplitudes

Suppose the premises instead hold in an open entrywise box around a constant table. Assume the uniform affine law there and use only fields taking values in that box. The conclusion holds on some smaller open neighbourhood of that constant, for a fixed finite response window.

To prove this, consider the vector space of restrictions of conserved perturbations to a finite box containing the window and its centre. Pick a basis and a conserved extension of each basis element. The open-box construction and periodization used above give periodic representatives with one common period. Extend by linear combinations. In finite dimension the sum of the absolute Fourier coefficients of these representatives is bounded by a constant times the largest absolute perturbation on the original box. This constant is fixed by the window and the chosen basis.

Each inverse lift above amplifies an individual coefficient by at most $(\pi/2)^6$. Thus by taking the original perturbation sufficiently small all lifted fields stay in the assumed open box with room to spare. All intermediate grouped fields do too, since each entry is a convex combination of that entry. Apply the same continuity argument on a closed smaller box. This proves exact agreement on sufficiently small conserved perturbations, conditional on consistency on all of those periodic lifts. A discrete collection of admissible gas inputs need not contain an open box. No assertion of physical availability follows.
