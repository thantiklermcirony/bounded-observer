# Two clock rates and one ordering that every detector can test

**Daniel John Murray · The Bounded Observer · R320 · Theorem and proposed model test**

[Guide](README.md) · [Static definitions](Contrast.md) · [Finite protocol](Timed.md) · [Lean](Slice.lean) · [Checks](pattern.py) · [Exact example](exact.txt)

Take two tangential field types from the [static model](Contrast.md). One samples integer offsets and the other samples half-integers. In each case the real symmetric matrices $Q_x\succeq0$ sum to $I$ and $|x|\le R$. Assume $R\ge1/2$. Their first moments $D_c=\sum_x x Q_{c,x}$ are equal. The common value is unrestricted. This condition can be weakened in section 4.

**Result.** There is a periodic arrangement using only the two rates $1/(1+b)$ and $1/(1-b)$ in equal numbers, $`0<b<1`$, such that for **every real unit detector** $u$,

$$
 \boxed{\mathcal E(u)=u^\top(M_1+M_2)u\ \ge\ \frac{b^2}{\pi^2 R^2}.}
$$

Here $M_c=I-\overline{A_c^{-1}}$ is the deficit in compliance relative to a directly sampled scalar rule, since the mean reciprocal rate is one. The two readings use the same detector. Only a radius bound is required to select the pattern. The detector, dimension, effects and common first moment can be selected after the arrangement is announced. An arbitrarily large number of additional identical field copies cannot reduce this bound at fixed radius. This is a test at the scale of the sampling cells. It is consistent with vanishing discrepancies in a smooth continuum limit.

## 1. A qualitative proof without a given grid

The [formal theorem](Slice.lean) first dispenses with the lattice. Consider any two finite, mutually disjoint sets of real labels. Factor $Q_i=U_i^\top U_i$ and require $\sum_i U_i^\top U_i=I$. A test row $s$ assigns positive reciprocal rates $r_{si}$. Assume the mean of each column is one and the columns are linearly independent within each family. Drive by $u$ and solve $\sum_i r_{si}^{-1} Q_i v_s=u$. Then

```math
 \sum_s\langle u,u-v_s\rangle=
 \sum_{s,i} r_{si}^{-1}\|U_i v_s-r_{si} U_i u\|^2.
```

If the left side vanishes, each $U_i v_s=r_{si}U_i u$. A left inverse of $r$ now constructs vectors $p_i$ with $U_j p_i$ equal to $U_i u$ at $j=i$ and zero elsewhere. Hence $\sum_i p_i=u$ and $D p_i=x_i p_i$. Apply the same argument to the second family. Equal first moments would decompose the same nonzero vector into two mutually orthogonal subspaces, since the labels are disjoint. This is impossible.

A single changed layer already provides independent columns if no distinct offsets on a grid coincide modulo the period. For a change of rate from 1 to $1+t$ at that layer, $t>-1$, $t\ne0$, one can also compare with the actual mean reciprocal rather than normalizing to one. The translated columns are constant plus a nonzero multiple of distinct point indicators. They are independent because the full square matrix has nonzero eigenvalues $-t/(1+t)$ and $L-t/(1+t)$. The exact compliance deficit for this profile is

$$
 M=\frac{t^2}{L(1+t)}\sum_x Q_x(I-Q_x)(I+tQ_x)^{-1}.
$$

This follows by inserting each changed multiplier $I+tQ_x$ once in the average. Such a test gets diluted for large $L$. The following balanced arrangement avoids that loss.

In Lean, **response_separation** covers the single-change case by completing a square. **loss_squares** proves the displayed residual identity together with **calibrated_loss**. **orthogonal_readable** certifies the linear decoder given orthogonal centred columns of equal nonzero squared norm. **two_profiles** proves strict separation for the combined reading with the stated inputs. The hypotheses include the response equation. In our finite application positive quadratic forms make that equation uniquely solvable. The particular sign pattern, quantitative constant, field interpretation and timing estimates below have paper proofs.

## 2. A spatial pattern using two rates

Let $n$ be a power of two at least $\lfloor2R\rfloor$. Starting with $A=B=(1)$, repeatedly replace the pair by $`(A B,A\,(-B))`$ until each word has length $n$, where juxtaposition means concatenation. This is a standard [Golay complementary pair](https://doi.org/10.1109/TIT.1961.1057620). Its two aperiodic autocorrelations sum to zero at each nonzero lag. Indeed their polynomials on the unit circle change from $A(z),B(z)$ to $A(z)\pm z^m B(z)$ at current length $m$. The sum of squared moduli doubles and stays constant.

Form the cyclic sequence of length $L=8n$

$$
 f=( A,\ B,\ A,\ -B,\ -A,\ B,\ -A,\ -B ).
$$

This sequence has equal numbers of each sign. Its cyclic autocorrelations vanish at all lags from 1 through $n$. Within blocks this follows by complementarity. At block boundaries the four ordered sign pairs occur once each for transitions from $A$ to $B$ and once each for transitions from $B$ to $A$, including the last to first. Thus all cross terms cancel, including at lag $n$. The same observation proves that every window of span at most $n$ occurs as often as its negative. Repeating the whole period preserves both facts.

Set $r_j=1+b f_j$, $N_j=1/r_j$. Centred translates at any two offsets on one grid are orthogonal if the offsets are distinct. They have common squared norm $Lb^2$. This supplies the decoder in section 1.

## 3. From the pattern to a matrix bound

Write
$$
 F_j=\sum_x f_{j+s_x} Q_x,\qquad S=\sum_x Q_x(I-Q_x).
$$
Then $-I\preceq F_j\preceq I$, $A_j=(I-bF_j)/(1-b^2)$ and $\overline{I-F_j^2}=S$. The last identity uses the vanishing shifted correlations and does not assume that different effects commute. The matrix $F_j$ occurs as often as $-F_j$. Average the two inverses to obtain

```math
 M=b^2\,\overline{(I-F_j^2)(I-b^2 F_j^2)^{-1}}\succeq b^2 S .
```

An upper bound is $b^2 S[(1-b^2)I+b^2S]^{-1}$. To see this put $Z_j=I-b^2F_j^2$ and use $\overline{Z_j^{-1}}\succeq(\overline Z)^{-1}$. The latter follows by applying the nonnegative square identity of [the static calculation](Contrast.md) to the compression of a block diagonal matrix into the constant vectors, or by averaging $`\|Z_j^{-1/2}u-Z_j^{1/2}(\overline Z)^{-1}u\|^2`$.

## 4. Why the two grids cannot both be sharp

Let $P=UU^\top$ be the range projection of the stack, $P_x$ its ambient block coordinate projections and $X$ multiplication by $x$ on the stack. Put $q_x=Q_x u$, $D=U^\top X U$ and $V=U^\top X^2 U-D^2$. The two identities

```math
 (D-xI)q_x=-U^\top X(I-P)P_xUu,\qquad
 \sum_x\|(I-P)P_x Uu\|^2=u^\top S u
```

follow by expanding the projections. Since $`\|U^\top X(I-P)\|^2=\|V\|\le R^2`$,

```math
 \sum_x\|(D-xI)q_x\|^2\le\|V\|\,u^\top S u.
```

Work in an eigenbasis of $D$. At eigenvalue $\lambda$ let $a_x$ be the corresponding scalar components of $q_x$. Their sum is the component of $u$. For integer offsets,
$$
 \frac{\sin^2(\pi\lambda)}{\pi^2}|\sum_x a_x|^2
 \le \sum_x(\lambda-x)^2|a_x|^2 .
$$
When $\lambda$ is an integer this follows immediately. Otherwise apply Cauchy–Schwarz with weights $\lambda-x$. The needed inequality $\sum_x(\sin(\pi\lambda)/(\pi(\lambda-x)))^2\le1$ follows by projecting $e^{i\lambda t}$ onto the orthonormal exponentials $e^{ixt}$ on $[-\pi,\pi]$ with normalized measure. For the half-integer family replace the sine by cosine.

For common $D$ the two squared trigonometric terms add to one on every eigenvector. Thus

```math
 \sum_{c=1}^2 \|V_c\|\,u^\top S_cu\ge 1/\pi^2 .
```

Combining this with section 3 proves the result. It is possible to substitute the smaller $`\max_c\|V_c\|`$ for $R^2$ if the filters are known.

**Calibration tolerance.** Suppose instead that $`\delta=\|D_1-D_2\|`$ in operator norm. The same lower bound holds with the numerator 1 replaced by $1-\sin(\pi\min(\delta,1/2))$. Indeed the sum of the two squared functions on $u$ is at least $`1-\tfrac12\|\cos(2\pi D_1)-\cos(2\pi D_2)\|`$. The path of unit vectors $e^{2\pi i[(1-t)D_1+tD_2]}u$ has length at most $2\pi\delta$. Differentiate the exponential by inserting $2\pi i(D_2-D_1)$ between two unitary factors and integrating the insertion position from zero to one. This identity also follows term by term from the power series. On the real unit sphere of the complex space the angle between endpoints is at most the path length, so the chord is at most $2\sin(\pi\min(\delta,1/2))$. Taking the operator norm and then the Hermitian part gives the claimed estimate. At $\delta=1/2$ the point samples at 0 and $1/2$ both reproduce the reference exactly.

## 5. Connecting the vacuum and the detector

In R319 the weak-source bare vacuum coefficient $\mathcal C$ for the six independent electric and magnetic clock multipliers satisfies

```math
 \mathcal C\ge c_0\,\min_Y\sum_c\|D_c-Y\|_F^2,\qquad c_0=e(1-9t)/48>0 .
```

Here $e$ is the mean free lattice frequency over the Brillouin zone and $t$ is the frequency-weighted mean of $n_1^2 n_2^2$ for the unit vector $n$ in the direction of $`(2\sin(p_i/2))_i`$. See [the vacuum derivation](Vacuum319.md). This is a separate input from the weak sinusoidal calculation at fixed mode count, positive identical free channels and fixed subtraction. It implies $\delta^2\le 2\mathcal C/c_0$ for any selected pair. Consequently
$$
 \boxed{\frac{\pi^2R^2}{b^2}\mathcal E(u)+
          \pi\sqrt{2\mathcal C/c_0}\ge 1 .}
$$
The detector term uses a finite binary pattern. The vacuum term uses the long-wave weak response of the **same** rules. The conclusion does not require setting $\mathcal C$ to zero first. An additional independent energy contribution would change this comparison. Neither the lattice nor its clock weights are derived from observer assumptions.

## 6. An exact counterexample to the sufficiency of one ordering

Use the [parity family](Contrast.md) with four fields and $R=2$. Drive the second polynomial channel. Use $b=1/2$ and 32 layers. Each profile contains sixteen clocks of rate 2 and sixteen of rate $2/3$. With alternating signs the odd-index grid has a square isometry. On the other grid the omitted direction is even under reflection and the second polynomial is odd. A translated alternating pattern on its five nodes is even. The omitted component therefore vanishes in this detector, even at finite contrast.

With the sequence of section 2, exact rational elimination gives
$$
 \mathcal E_{\rm alternating}=0,\qquad
 \mathcal E_{\rm paired}=\frac{28285144375}{625055282566}
 \simeq0.045252228345.
$$

The [fraction calculation](exact.py) uses the unnormalized binomial polynomial basis. It is independent of the [floating point comparison](pattern.py). The minimum over **all** unit detectors on the second profile is about 0.038974, compared with the certified floor $1/(16\pi^2)\simeq0.006333$. The reference compliance for each field type is one. These are summed deficits over two separate drives, not a fractional change in light speed.

The [finite-duration experiment](Timed.md) estimates this quantity from actual evolution in the specified model. An apparatus that cannot write the pattern, address both types or maintain the same detector may not be able to make the comparison.
