# When two readers cannot hide their dependence

**R359 · A sharp observable constraint with unknown preparations**

[Two-reader supply](Batch.md) · [Base square](../Inside-R358/Square.md) · [Lean components](Joint.lean) · [Log](Joint-log.txt) · [Matrix and population checks](joint.py) · [Output](joint.txt)

Suppose we lower the preparation cost of two simultaneous readers by sharing a single supply. Do their internal correlations have to show up in the answers? **Yes, in a specific range, even when the source states are unknown.** Pooling the trials into a single average can conceal the effect. Keeping the questions and input buttons separate recovers a sharp bound.

## 1. What to measure

Use the simultaneous model of [Batch](Batch.md) with two parallel squares, minority fraction $1/4$ and target visibility $q=5/6$. Each square has two senders, two readers, three ordinary links and one link with a first-axis reversal. Each position has its own fixed preparations, reader registers and questions. The route pair can select an arbitrary joint coupling. Require the local reduced channel on each route to be independent of the other route and of the other input, on all product inputs. The two presented states are products and the two measurements are local product measurements. The supply is prepared once per pair independently of the routes and labels. The population ratio of the supply is at most $K$. The questions are chosen after delivery without loss or selection.

For a fixed route pair each side has twelve settings, a choice of one of four labels and one of three questions. Let $`p_i,p'_j`$ be the probabilities of positive answers at those local settings. From the joint positive probability form

```math
C_{ij}=\Pr(+,+\mid i,j)-p_i p'_j,\qquad
R=\sqrt{\frac1{144}\sum_{ij} C_{ij}^2}.
```

Using both match indicators instead changes row and column signs and leaves $R$ unchanged. Take $R_{\max}$ over the sixteen possible route pairs. No sector readout or orientation calibration enters this statistic. Use probabilities conditional on the frozen settings, without pooling the 144 cells.

**Theorem.** Let every local answer probability be within $\eta$ of the scaled target on both squares. For $33\le K\le81$ and $0\le\eta\le1/180$, set

```math
w=\tfrac34-3\sqrt3\,\eta,\qquad
G=\frac{9(2w-1)}{K-9}-(1-w)^2 .
```

The exact least $R_{\max}$ is

$$
\boxed{\frac{\max(0,G)}{27}}.
$$

At zero error this is $(81-K)/[432(K-9)]$. At ratio 33 at least one pair of settings on some pair of routes has a joint positive probability differing from its product by at least $1/216$, about **0.463 percentage points**. Allowing 0.5 percentage points of local error leaves a gap above 0.340 percentage points. At ratio 81 independence is possible. At exact local targets ratio below 33 is impossible by Batch. This theorem makes no claim about the entire region below 33 for inexact targets.

## 2. Why unknown inputs do not eliminate the signal

Work on either position. Let $S$ have the four tetrahedral sign columns $(+++),(+--),(-+-),(--+)$. The actual $3\times4$ matrix of input Bloch vectors can be written

```math
R_{\rm in}=A S/\sqrt3+r\mathbf 1^T,\qquad
A=(\sqrt3/4)R_{\rm in} S^T,\qquad \|A\|_F^2\le3.
```

The last inequality follows by subtracting the centroid from four vectors of norm at most one. The three reader expectations on a qubit input with Bloch vector $z$ are $Tz+b$. The resulting vector has length at most one, since any real unit combination of the three sharp anticommuting questions squares to identity. Comparing opposite inputs gives $`\|T\|_{\rm op}\le1`$.

If $O$ is the requested signed permutation and $E$ the three by four expectation table, then

$$
M=(\sqrt3/4)ES^T=TA,\qquad
O^TM=qI+(\sqrt3/4)\Delta S^T,\quad |\Delta_{ij}|\le2\eta .
$$

The operator norm of the perturbation is at most $6\eta$, by the Frobenius bound on $\Delta$ and $`\|S\|_{\rm op}=2`$. Thus the determinant sign is fixed, and $A$ has least singular value at least $q-6\eta\ge4/5$. The sign of $A$ is fixed at each source. In majority reader coordinates the product of the four signs of $\det T$ is negative on each square. Choose one link on each square with $\det T<0$. On these two routes the favourable sector is the minority.

Write $A=U H$ with $U$ orthogonal and $H$ positive, and set $B=H^{-1}$. Its eigenvalues lie between $1/2$ and $5/4$, using $`\|A\|_F\le\sqrt3`$. Hence $`\|B-(7/8)I\|_{\rm op}\le3/8`$. For a sign column $s$, each entry of $Bs$ differs from the corresponding entry of $(7/8)s$ by at most $3\sqrt3/8<7/8$. This preserves every coordinate sign. Therefore

```math
\sum_{i,p}|(BS)_{ip}|=\mathrm{tr}(BSS^T)=4\mathrm{tr}\,B.
```

With $`\|\cdot\|_*`$ denoting the sum of singular values, this gives a sharper estimate than the operator norm error alone,

```math
\|T\|_*=\|O^T M B\|_*
\ge\mathrm{tr}(O^T M B)\ge(q-2\sqrt3\,\eta)\mathrm{tr}\,B .
```

Let $`x=(\|T\|_*-1)/2`$ and $`N=\|B\|_F/\sqrt3`$. The product of the eigenvalues of $B$ is at least one by the arithmetic-geometric mean inequality on the squared singular values of $A$. Thus their sum and the sum of their three pair products are both at least three. For $m=q-2\sqrt3\eta\ge4/5$ we obtain

```math
x\ge w=(3m-1)/2,\qquad
\mathrm{tr}\,B\le3+\tfrac52(x-w),\qquad
3N^2\le(\mathrm{tr}\,B)^2-6 .
```

Squaring the proposed upper bound now gives $N\le1+\tfrac52(x-w)$. Use $y,N'$ for the second position.

## 3. A theoretical score connects the hidden flags to the measured covariances

Use the normalized Choi state of the joint channel, obtained by feeding in half of each of two independently normalized Bell pairs and retaining the other halves. Tracing out both references gives the output on the two mixed probes. This state is only a proof device.

Let $W$ be the orthogonal polar factor of $T$, so $`\mathrm{tr}(W^TT)=\|T\|_*`$. On the local reference and reader define

```math
X=\frac12\left(\sum_{ij} W_{ij}\,\sigma_j^T\otimes\gamma_i-I\right).
```

Here $\sigma_j$ are the Pauli matrices and $\gamma_i$ the fixed reader observables. Its mean is $x$, using the normalized Bell trace identity. On a favourable copy the rotated Pauli triple has the matching orientation. The sum inside the parentheses before subtracting identity is unitarily equivalent to four times the Bell projector minus identity. On an unfavourable copy a single reflection acts as a transpose up to rotations, giving twice the swap minus identity. The eigenvalues of $X$ are therefore $1,-1,-1,-1$ on a favourable copy and $0,0,0,-2$ on the others. In particular $X\le F$, where $F$ is the first favourable flag projector. Use $Y\le F'$ on the second side.

As these act on separate factors, $(I-X)(I-Y)\ge(I-F)(I-F')$. Write $s,t$ for the favourable probabilities, $h$ for both and $n$ for neither. We have $s\ge x,t\ge y$. The mixed-input ratio constraint $9h\le Kn$ of Batch then gives

$$
\mathrm{Cov}(X,Y)\ge n-(1-x)(1-y)
\ge \alpha(x+y-1)-(1-x)(1-y),\qquad
\alpha=\frac9{K-9}.
$$

How can we use an unknown $W$? The proof needs only a bound on the size of its coefficients. Set

$$
c=(\sqrt3/4) W A^{-T} S .
$$

Its row sums vanish and $c R_{\rm in}^T=W$. To see the exact score identity, use the local centered output operator $\gamma_i/2$ for the indicator minus $1/2$. In the Choi representation the input label contributes $2\rho_p^T$. Summing their tensor products with coefficients $c_{ip}$ gives $X+I/2$. The same holds for the other side. Product inputs and local questions give the joint product of these operators. Marginal independence lets us subtract the product of the same local means in every cell. Flattening the coefficient arrays into vectors gives

```math
\mathrm{Cov}(X,Y)=c^T C c'
\le\|c\|_F\|c'\|_F\|C\|_F=27 NN' R ,
```

because $`\|c\|_F=(3/2)N`$. The experimenter never needs to reconstruct these coefficients.

## 4. The price of uneven preparations cancels

Put $u=x-w,v=y-w$ and $b=1-w$. Both $u,v$ lie between zero and $b$. If $G>0$, subtract $G(1+5u/2)(1+5v/2)$ from the lower bound for the theoretical covariance. The remainder is

$$
(\alpha+b-5G/2)(u+v)-(1+25G/4)uv.
$$

Here $1/4\le b\le3/10$, $\alpha\le3/8$, $G\le1/8$ and $\alpha\ge2G+1/8$. The first coefficient is at least $5/16$. Since $2uv\le(3/10)(u+v)$ and $(3/20)(1+25/32)<5/16$, the remainder is nonnegative. Combining the two covariance bounds gives $R\ge G/27$. If $G\le0$, nonnegativity suffices. The [Lean file](Joint.lean) checks the scalar inequalities after the stated reductions.

## 5. Equality and a failed shortcut

Designate one label out of four at each position. Put total mass $h=\max(w^2,K(2w-1)/(K-9))$ on both designated, $w-h$ on each singly designated class, and $1-2w+h$ on neither. Distribute uniformly within classes. In the correlated case the per-direction populations are decreasing by the bounds on $w,K$ and have ratio $K$. In the independent case the ratio is $9w^2/(1-w)^2\le K$. This is one spectrum before all choices.

On each route put the designated label into the favourable sector. Use the target at visibility one for that label and $1/3$ on every other label, with independent controls. These operations are possible on either type of remaining copy. With tetrahedral preparations the visibility is $(1+2w)/3=m$, at the allowed error. Every local matching probability changes by $1/(3\sqrt3)$ between the two types of label. Thus every absolute conditional covariance on every route pair is $(h-w^2)/27=\max(0,G)/27$.

**Why taking the mean can fail.** The [reproducible counterexample](joint.py) uses $K=80$ and $A=\mathrm{diag}(.99,1.0049,1.0049)$ with physical tetrahedral images. Work in target-corrected coordinates. Put $p_i=(1-q/A_{ii})/2$, $s=1-\sum_i p_i$, $h=80(2s-1)/71$ and $n=1-2s+h$. Give the four sector classes masses $h,s-h,s-h,n$, uniform within each. The population ratio is 80. A good copy applies no axis error. A bad copy flips a single axis, with unconditional axis masses $p_i$. These are proper signal rotations in their respective frame conventions. When both copies are bad, flip axis one at both. This is feasible since $p_1>n$. On singly bad events allocate the remaining masses. The local expectations exactly match the required scale.

On the other route pairs use the same marginal channels. A minority-favourable route keeps the heavy label. For a majority-favourable route randomly permute the labels so the single bad slot has probability $1-s$, between the heavy and light populations. Mix the remaining three uniformly. Sample the same marginal axis errors conditional on a bad copy. Uniform randomization within each sector makes the complete local output channel invariant across the other route. All needed probabilities are rational, so uniform controls suffice. The joint coupling when both minority routes are selected can depend on both labels, as permitted here.

On the two minority routes the covariance of the pooled match indicators with independent uniform settings is about $-0.00001092$. The positive bound on the root mean square is about $0.00003260$. The actual root mean square is about $0.006607$. The positive and negative contributions can cancel in the pooled average. The counterexample is kept in the [test log](joint.txt).

## 6. What would count as evidence?

A low enough upper confidence bound on every route pair's $R$, together with independently justified population-ratio and marginal-error limits, could exclude this entire physical model. Substituting sample frequencies into a nonlinear statistic does not supply such a bound. The sixteen pairs and 144 cells per pair are part of the comparison. A large measured covariance alone cannot identify a common supply. Shared drift, correlated choices and signalling can also produce dependence. The [pooled score](Pool.md) and [finite protocol](Trial.md) give a separate practical decision at a smaller ratio. [Ceiling](Ceiling.md) extends the exact magnitude theorem to a simultaneous peak constraint. The result is conditional, with simulated checks and no laboratory observations.
