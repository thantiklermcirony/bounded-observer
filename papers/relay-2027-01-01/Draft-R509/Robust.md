# An error bound for a comparator tested with its own sign

**R509 working note.** One zero on an identical pair leaves an ambiguity even with exact probabilities. Testing the mean false-difference rate on the same $m$ labels used for discrimination removes it. The other $m^2-m$ labels participate in the table and return tests without a prescribed sign rate. The estimates below use no known inputs, calibrated output measurements, complete positivity or covariance.

## Model and observables

Let the carrier be a complex Hilbert space of dimension $d\le m$, with $m\ge2$. The same memoryless device is used throughout. Its two branches $F_\pm$ are positive real-linear maps on the full joint Hermitian space to one carrier. Their sum $N$ preserves trace. Independently randomize the input order fairly on every use and analyze the resulting swap-invariant maps. All product preparations are independent, including the two random choices when preparing two copies of a midpoint.

Write $S$ for swap, $P_\pm=(I\pm S)/2$, $`M=(\mathrm{Tr}_1+\mathrm{Tr}_2)/2`$, and $`E=F_-^*(I)`$. Thus $0\le E\le I$. The targets are
$$
F_\pm^0(W)=M(P_\pm W P_\pm),\qquad E^0=P_-.
$$
There are $n=m^2$ fixed unknown density matrices $\rho_i$. Measure the minus table

```math
p_{ij}=\mathrm{Tr}\,E(\rho_i\otimes\rho_j)=\mathrm{Tr}\,A_i\rho_j,\qquad
\mathrm{Tr}\,A_i X=\mathrm{Tr}\,E(\rho_i\otimes X).
```

Each $A_i$ is an effect. Ignore the sign of a first use on two copies of $\mu_{ij}=(\rho_i+\rho_j)/2$, then compare the retained output with a fresh label $k$. Write $q_{ijk}$ for that second minus probability, including $i=j$. Form
$$
r_{ijk}=q_{ijk}-(p_{ki}+p_{kj})/2,\qquad
z_{ijk}=2r_{ijk}-(r_{iik}+r_{jjk})/2.
$$
On the first $m$ designated labels alone measure
$$
\alpha=\frac1m\sum_{i=1}^m p_{ii},\qquad
h=\frac12-\frac{1}{m(m-1)}\sum_{1\le i\ne j\le m}p_{ij}.
$$
Keep $h$ signed. The device can exceed the ideal distinct-pair rate if it leaks on the symmetric subspace.

## Certificate

Set $s=\sigma_{\min}(p)>0$. If $|r_{ijk}|\le\epsilon$ for all triples, take

```math
\delta=\min\{2,\ 3(n/s)^3\epsilon\}.
```

A weighted replacement for $\delta$ appears below. Define
$$
L=2(\sqrt\alpha+2\sqrt\delta)^2,\quad
B=m(m-1)(h+L),\quad
C=m\alpha+m(m-1)L,\quad
\eta=\sqrt{2(m-1)B/m}.
$$
These quantities obey $B\ge0$ under the model. If $\eta<1$ put

```math
e=\min\{1,\ \max(B,C)/(1-\eta)^2\}.
```

Otherwise take $e=1$. The conclusions are $d=m$ and, on **every joint density** $W$,

```math
\|N(W)-M(W)\|_1\le\delta,\qquad
\|E-P_-\|_\infty\le e,\qquad
\|F_\pm(W)-F_\pm^0(W)\|_1\le\min\{2,\delta+e\}.
```

For some orthonormal basis $`(v_i)_{i=1}^m`$ the designated labels obey, with $b=2B$,

```math
\max_{1\le i\le m}\|\rho_i-|v_i\rangle\langle v_i|\|_1
\le\min\{2,\ 2b+2\sqrt{b+b^2}\}.
```

In particular exact data $\epsilon=\alpha=h=0$ fix both averaged branches and an orthonormal set of labels up to the choice of basis. No input eigenbasis appears in the tests. These single-use bounds concern unnormalized outputs, before conditioning on a potentially rare result.

## A weighted inversion of the observed table

Choose positive weights $w_i$ summing to one and $D=\mathrm{diag}(\sqrt{w_i})$. Optionally center the table by $c\in[0,1]$. Define
$$
T=D(p-c\mathbf1\mathbf1^\top)D,\quad
\kappa=\sigma_{\min}(T),\quad
a=\max(c,1-c),\quad
R=\left(\sum_{ijk}w_iw_jw_k z_{ijk}^2\right)^{1/2}.
$$
Whenever $\kappa>0$, even if the uncentered table was singular, use

```math
\boxed{\delta=\min\{2,\ a^2R/\kappa^3\}.}
```

Uniform weights with $c=0$ give $\kappa=s/n$ and $R\le3\epsilon$. For $c=1/2$ the centered table is proportional to the expected sign. This option can help when the uncentered table has a small singular value. One may minimize the valid bounds over weights and centers.

Indeed $T$ pairs the vectors $\sqrt{w_j}\rho_j$ with $\sqrt{w_i}(A_i-cI)$ in a real space of dimension $d^2$. Invertibility gives $d=m$ and two bases. For any Hermitian $X$,

```math
\|X\|_1\le \kappa^{-1}
\left(\sum_k w_k|\mathrm{Tr}(A_k-cI)X|^2\right)^{1/2}.
```

To see this, expand $X=\sum_j x_j\sqrt{w_j}\rho_j$. The weighted observation vector is $Tx$, and $`\|X\|_1\le\sum_j\sqrt{w_j}|x_j|\le\|x\|_2`$.

Expand $W=\sum_{ij}H_{ij}\sqrt{w_iw_j}\rho_i\otimes\rho_j$. Measuring it mathematically against the tensor products of the weighted centered effects gives $THT^\top$. Its Frobenius norm is at most $a^2$ since each unweighted observable has operator norm at most $a$. Hence $`\|H\|_F\le a^2/\kappa^2`$, including for entangled $W$.

Put $J=N-M$. Midpoint polarization and swap invariance give $`z_{ijk}=\mathrm{Tr}\,A_kJ(\rho_i\otimes\rho_j)`$. Centering does not change these readings because $J$ has traceless outputs. Cauchy–Schwarz on the $ij$ sum bounds the weighted observation norm of $J(W)$ by $`\|H\|_F R`$. The previous inversion proves the stated $\delta$.

## Two superpositions control symmetric leakage

For unit vectors $x,y$, abbreviate $x\otimes y$ by $xy$ and let

```math
g_x=\|E^{1/2}xx\|^2,\qquad
\ell(x,y)=\|E^{1/2}P_+xy\|^2.
```

Choose the phase of $y$ so $\langle x,y\rangle$ is real. The two vectors $x+y$ and $x-y$ are orthogonal. Set $u=xx+yy$, $v=xy+yx$. Then $u\pm v=(x\pm y)^{\otimes2}$. Take an output projection $Q$ containing $x+y$ in its range and $x-y$ in its kernel. The choice is possible also if one vector vanishes. Define $`D_1=F_-^*(Q)`$ and $`D_2=F_-^*(I-Q)`$. Both are positive and sum to $E$.

The ideal return on a pure square lies on its own line. For any effect the error of a normalized return probability is at most $\delta/2$ by tracelessness. Since $0\le F_-(W)\le N(W)$ on positive inputs, this gives

```math
\|D_1^{1/2}(u-v)\|^2+\|D_2^{1/2}(u+v)\|^2
\le \tfrac\delta2(\|x-y\|^4+\|x+y\|^4)
=4\delta(1+|\langle x,y\rangle|^2).
```

Apply the reverse triangle inequality to the direct-sum vectors $(D_1^{1/2}u,D_2^{1/2}u)$ and $(D_1^{1/2}v,-D_2^{1/2}v)$. It follows that

```math
\left|\|E^{1/2}u\|-2\sqrt{\ell(x,y)}\right|
\le 2\sqrt{\delta(1+|\langle x,y\rangle|^2)}.
```

Two consequences will be needed. First, for arbitrary $x,y$,
$$
\sqrt{\ell(x,y)}\le(\sqrt{g_x}+\sqrt{g_y})/2+\sqrt{2\delta}.
$$
Second, when $x\perp y$, both $y$ and $iy$ have real overlap with $x$. The bound applies to $xx+yy$ and $xx-yy$ with identical $\ell$. Average their squared norms and use the parallelogram identity to obtain
$$
\sqrt{g_x+g_y}\le2\sqrt{\ell(x,y)}+2\sqrt\delta.
$$
The latter inequality also holds for $x=y$ because $\ell(x,x)=g_x$.

To handle mixed labels draw $x$ from an orthonormal eigenbasis of $\rho_i$ with its eigenvalue probabilities. Write $g_i=\mathbb E g_x$ and let $\ell_{ij}=\mathrm{Tr}(P_+EP_+)(\rho_i\otimes\rho_j)$, the mean of $\ell(x,y)$ under independent draws. For two draws from the same label the vectors are equal or orthogonal. The second inequality and the triangle inequality in mean square yield
$$
\sqrt{2g_i}\le 2\sqrt{\ell_{ii}}+2\sqrt\delta\le 2\sqrt{p_{ii}}+2\sqrt\delta.
$$
Here $E$ is block diagonal by swap invariance. Now draw $i,j$ uniformly among distinct designated pairs, then draw $x,y$. Both index marginals are uniform. Applying the first inequality in mean square gives

```math
\sqrt{\mathrm{avg}_{i\ne j}\ell_{ij}}\le
\sqrt{\mathrm{avg}_i g_i}+\sqrt{2\delta}
\le\sqrt{2\alpha}+2\sqrt{2\delta}.
```

This proves the bound $L$ without any lower bound on individual eigenvalues.

## Discrimination and the retained branches

Use only the designated indices in this section. Write $E_s=P_+EP_+$, $K=P_--P_-EP_-\ge0$, $`k_{ij}=\mathrm{Tr}\,K(\rho_i\otimes\rho_j)`$ and $U=\sum_i\rho_i$. For every pair,

```math
p_{ij}=\ell_{ij}+(1-\mathrm{Tr}\,\rho_i\rho_j)/2-k_{ij}.
```

Summing over distinct ordered pairs gives

```math
\tfrac12\sum_{i\ne j}\mathrm{Tr}\,\rho_i\rho_j+\sum_{i\ne j}k_{ij}
=m(m-1)h+\sum_{i\ne j}\ell_{ij}\le B.
```

Also $`\sum_{i\ne j}\mathrm{Tr}\,\rho_i\rho_j=\|U-I\|_F^2+\sum_i(1-\mathrm{Tr}\,\rho_i^2)`$ and $`k_{ii}\le(1-\mathrm{Tr}\,\rho_i^2)/2`$. Consequently

```math
\tfrac12\|U-I\|_F^2+\mathrm{Tr}\,K(U\otimes U)\le B,\qquad
\mathrm{Tr}\,E_s(U\otimes U)\le C.
```

Since $\mathrm{Tr}(U-I)=0$, each eigenvalue deviation is at most $`\sqrt{(m-1)/m}\|U-I\|_F`$ in absolute value. For $\eta<1$, $U\otimes U\ge(1-\eta)^2 I$, so $K,E_s$ have traces at most $B/(1-\eta)^2,C/(1-\eta)^2$, respectively. The two blocks of $E-P_-$ are $E_s,-K$, giving the claimed $e$.

Swap averaging kills all cross-block terms of each branch. On a density, the difference $F_-(W)-N(P_-WP_-)$ is the positive leakage $F_-(P_+WP_+)$ minus the positive loss $F_+(P_-WP_-)$. Their summed traces are $\mathrm{Tr}(E_s+K)W\le e$. For the other sign this difference reverses. The $N$ error on a projected subnormalized input is at most $\delta$ times its trace, which proves both branch bounds.

Finally choose principal eigenpairs $(\lambda_i,u_i)$ of the designated states. We have $`\sum_i(1-\lambda_i)\le\sum_i(1-\mathrm{Tr}\,\rho_i^2)\le b`$. The matrix $X$ with columns $\sqrt{\lambda_i}u_i$ satisfies $`\|X^*X-I\|_F^2\le b^2+b`$ by the diagonal bound and the total distinct overlap bound. Choose a unitary polar factor $V$ of $X$, extending over any kernel. Comparing singular values yields $`\|X-V\|_F\le\|X^*X-I\|_F`$. Its columns $v_i$ satisfy $`\sqrt{1-|\langle u_i,v_i\rangle|^2}\le\|\sqrt{\lambda_i}u_i-v_i\|`$. Combining the pure-state trace distance formula with $`\|\rho_i-|u_i\rangle\langle u_i|\|_1=2(1-\lambda_i)`$ gives the label estimate.

## From trial counts

For independent repetitions of each setting, let $J_0$ count the observed Bernoulli means and $M_t$ count trials at setting $t$. With failure probability at most $\beta$, all empirical means are simultaneously within $\sqrt{\log(2J_0/\beta)/(2M_t)}$ of their probabilities by Hoeffding and a union bound. If a common radius is $u$, use
$$
\kappa\ge\sigma_{\min}(D(\widehat p-c\mathbf1\mathbf1^\top)D)-u,\quad
R\le\widehat R+4u,\quad
\alpha\le\widehat\alpha+u,\quad h\le\widehat h+u.
$$
The singular-value correction uses the Frobenius bound on the weighted entrywise errors. Each $r$ error is at most $2u$. Substitution gives $z_{ijk}=2q_{ijk}-(q_{iik}+q_{jjk}+p_{ki}+p_{kj})/2$, so each $z$ error is at most $4u$. Use a positive lower bound for $\kappa$ and the upper bounds for the other inputs. These simultaneous inequalities hold even for weights and centering chosen after inspecting the data. If the singular-value margin vanishes the calibration is inconclusive.

## Why one zero is insufficient

For an orthonormal basis $(e_i)$ choose $A=t|e_2\rangle\langle e_2|$ with $`0<t<1`$, $r=1-t/m$. Consider

```math
F_-(W)=\mathrm{Tr}_2[(I\otimes\sqrt A)P_+WP_+(I\otimes\sqrt A)]
+r\mathrm{Tr}_2(P_-WP_-),\qquad F_+=M-F_-.
```

Both maps are completely positive. The complement replaces $A,r$ by $I-A,1-r$, since the partial traces agree on each projected block and $M$ kills the cross terms. All returns are exact. The minus probability on $xx$ is $\langle x|A|x\rangle$, which vanishes on $e_1$ and equals $t$ on $e_2$. For $i\ne j$ the probability is $[r+(A_{ii}+A_{jj})/2]/2$, with average $1/2$.

Complete the basis labels with the normalized projectors on $e_i+e_j$ and $e_i+i e_j$ for $`i<j`$. These $m^2$ states span the Hermitian space. At $t=0$ the table pairs this basis under $`(X,Y)\mapsto(\mathrm{Tr}\,X\mathrm{Tr}\,Y-\mathrm{Tr}\,XY)/2`$, which is nondegenerate for $m\ge2$. Continuity preserves full rank for sufficiently small positive $t$. Thus even a full-rank table and exact returns cannot turn the single zero into a uniform zero.
