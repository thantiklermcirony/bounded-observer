# How close must the third step come to home?

**Daniel John Murray · Bounded Observer R517 · Supplement for review · 31 December 2026**

[Exact theorem](Draft-R517/Three.md) · [Device errors](Draft-R517/Errors.md) · [Calculations](R517-return.py) · [Replay](R517-return.txt)

A comparison almost reaches the theoretical limit. Does the clock almost come back? The answer depends on what else we require of the motion. Even one two-level reference, left untouched, can change the best guarantee.

## 1. Statement and price of the result

Work here in ordinary finite complex matrix theory. Take one positive trace-preserving linear map $T$ on the full matrix algebra and density matrices
$$
Y=T(X),\quad Z=T(Y),\quad W=T(Z).
$$
Compare independent preparations by the ideal swap projections, retaining one record after the first comparison. Define

```math
\delta=\mathrm{Re}\,\mathrm{Tr}(XYZ)+1/8
       =2(9/16-\Pr[\text{opposite signs}]),\qquad D=\tfrac12\|W-X\|_1 .
```

The trace norm is denoted by $`\|\cdot\|_1`$. The distance $D$ bounds the change in probability of every binary measurement. The trace expression follows by applying the signed return $(XY+YX)/2$ and comparing with $Z$.

**Theorem.** The worst possible $D$ at small deficit $\delta$ has the following orders. The constants are independent of finite dimension. Both powers are attained already in dimension two.

| Assumption on the repeated step | Worst return distance |
|---|---|
| Positive and trace preserving | $\Theta(\delta^{1/4})$ |
| Also positive on the single joint input specified in Section 4, acting on the system alone | $\Theta(\sqrt{\delta})$ |

Every completely positive trace-preserving quantum channel meets the stronger condition. The larger class includes mathematical alternatives that fail on entangled inputs. Dividing the deficit by 16 improves the two power-law bounds by factors of 2 and 4 respectively. An individual clock can return perfectly at a nonzero deficit.

The [exact device theorem](Draft-R517/Return.lean) starts earlier, without matrices. This extension uses the matrix model and an ideal comparator throughout. The proof below and [numerical examples](R517-return.txt) await independent review. The extension has yet to be formalized in Lean.

## 2. Replacing the triple by a plane with controlled error

Write $X_i=X,Y,Z$ cyclically. Specializing the identity in [Section 3 of the main paper](Draft-R517/Three.md) gives
$$
24\delta=\sum_i\left(4\mathrm{Tr}(X_i U_i^2)+1-\mathrm{Tr}(X_i^3)\right),\qquad
U_i=X_{i+1}+X_{i+2}-X_i/2.
$$
Every term is nonnegative. Take unit eigenvectors $p,q,r$ of the respective largest eigenvalues and let $P,Q,R$ denote their rank-one projections. Since $\lambda_{\max}(X_i)\ge\mathrm{Tr}(X_i^2)\ge\mathrm{Tr}(X_i^3)$,

```math
e_0=\|X-P\|_1+\|Y-Q\|_1+\|Z-R\|_1
=2\sum_i(1-\lambda_{\max}(X_i))\le48\delta .
```

Expanding the spectral mixtures expresses $\delta$ as an average of nonnegative pure deficits. The leading term has weight at least $1-e_0/2$. For $\delta\le1/96$ this gives

```math
0\le\delta_0=\mathrm{Re}\,\mathrm{Tr}(PQR)+1/8\le\delta/(1-24\delta)\le4\delta/3 .
```

Larger deficits can be covered by increasing the absolute constants since $D\le1$.

Let $a=|\langle p,q\rangle|$ and $b=|\langle q,r\rangle|$. On the span of $p,q$, the vectors $p\pm q$ after aligning phases give eigenvalues $(a^2\pm a)/2$ of $(PQ+QP)/2$ whenever the vectors are nonzero. Thus $\delta_0\ge(a-1/2)^2/2$ by testing on $r$. The same argument applies to each pair. All three amplitudes lie in $[1/3,2/3]$ and $|a-b|\le2\sqrt{2\delta_0}$.

Set $S=P+Q+R$, $B=S-3I/2$ and $\kappa=\sqrt{6\delta_0}$. The pure-state identity gives

```math
\|Bp\|^2+\|Bq\|^2+\|Br\|^2=\kappa^2.
```

Let $M,N$ be the projections onto the spans of $p,q$ and $q,r$ respectively. With subscript $F$ for Frobenius norm, $P+Q\ge(1-a)M\ge M/3$ implies $`\|BM\|_F^2\le3(\|Bp\|^2+\|Bq\|^2)`$ by tracing against $B^2$. The rank is at most two. Also $(I-M)Br=-(I-M)r/2$. Therefore

```math
\begin{aligned}
\|S-3M/2\|_1&\le\|BM\|_1+\|R(I-M)\|_1\\
&\le\sqrt6\sqrt{\|Bp\|^2+\|Bq\|^2}+2\|Br\|\le\sqrt{10}\,\kappa=:K .
\end{aligned}
```

The same bound holds for $N$ by cyclic permutation.

A positive trace-preserving map contracts trace norm on Hermitian inputs by applying it to the positive and negative parts and using the triangle inequality. Consequently

```math
E_1=\|T(P)-Q\|_1\le e_0,\quad E_2=\|T(Q)-R\|_1\le e_0,\quad E=E_1+E_2.
```

Now $T(X+Y+Z)-(X+Y+Z)=W-X$. Approximate the sum by $3M/2$ inside the map and by $3N/2$ outside it. This gives

```math
\boxed{2D\le2(e_0+K)+\tfrac32\|T(M)-N\|_1.}
```

## 3. An isolated positive step

Set $`\ell_0=\|P-Q\|_1=2\sqrt{1-a^2}`$ and $`\ell_1=\|Q-R\|_1=2\sqrt{1-b^2}`$. Define

```math
D_0=(P-Q)/\ell_0,\quad D_1=(Q-R)/\ell_1,\qquad
\tau=\|T(D_0)-D_1\|_1\le(E+|\ell_0-\ell_1|)/\ell_0.
```

Thus $\tau=O(\sqrt\delta)$. The states $M/2\pm D_0$ and $N/2\pm D_1$ are rank-one projections because the normalized differences have eigenvalues $\pm1/2$ on their planes. Write
$$
m=T(M)/2,\quad c=N/2,\quad u=T(D_0),\quad v=D_1.
$$
Both $m\pm u$ are states. Adding their purities gives $`\|m\|_F^2+\|u\|_F^2\le1`$. Pair each with $c\mp v$ and add the nonnegative overlaps to get $\mathrm{Tr}(mc)\ge\mathrm{Tr}(uv)$. Since $`\|c\|_F^2=\|v\|_F^2=1/2`$ and $`\|v\|_{\rm op}=1/2`$,

```math
\|m-c\|_F^2\le-4\mathrm{Tr}[v(u-v)]-\|u-v\|_F^2\le2\tau .
```

The negative part of $m-c$ has rank at most two. A larger negative subspace would intersect the orthogonal complement of $N$, where the quadratic form is nonnegative. Since the difference has trace zero, its trace norm is twice the trace of its negative part. Hence $`\|T(M)-N\|_1\le8\sqrt{\tau}`$. This proves the fourth-root upper bound without a dimension factor.

## 4. One two-level reference suffices

Choose phases successively so $\langle p,q\rangle=a$ and $\langle q,r\rangle=b$ are real and positive. The extra assumption is that applying $T$ to the second part of
$$
|\psi\rangle=(|0\rangle\otimes p+|1\rangle\otimes q)/\sqrt2
$$
gives a positive matrix. Equivalently with $H=T(|p\rangle\langle q|)$,

```math
A=\begin{pmatrix}T(P)&H\\ H^\dagger&T(Q)\end{pmatrix}\ge0.
```

This follows from complete positivity, in the standard sense of [Watrous, Chapter 2](https://johnwatrous.com/wp-content/uploads/TQI.pdf#page=90). The argument needs this single matrix, which depends on the leading eigenvectors. Preparing and certifying that particular input could itself be difficult. A classically randomized choice between $p$ and $q$ loses the off-diagonal blocks.

Allow even a nonzero defect $`\eta=\mathrm{Tr}\, A_-`$, the sum of absolute negative eigenvalues of the **unnormalized** block. Factor the positive part

```math
A_+=A+A_-=\binom{U}{V}\begin{pmatrix}U^\dagger&V^\dagger\end{pmatrix}.
```

Then $`\|U\|_F^2,\|V\|_F^2\le1+\eta`$ and $`\|H-UV^\dagger\|_1\le\eta`$ by compression. Moreover

```math
\|(I-Q)U\|_F^2\le E_1+\eta,\qquad
\|(I-R)V\|_F^2\le E_2+\eta .
```

For example, trace the upper diagonal block against $I-Q$. The contribution of $T(P)-Q$ is at most $E_1$. Truncate $UV^\dagger$ first at its left end and then at its right end. Using $`\|CD^\dagger\|_1\le\|C\|_F\|D\|_F`$ and $QUV^\dagger R=\gamma|q\rangle\langle r|$ gives

```math
\|H-\gamma|q\rangle\langle r|\|_1\le w=\eta+2\sqrt{(1+\eta)(e_0+\eta)}.
```

Taking traces yields $|a-b\gamma|\le w$ because $T$ preserves trace. It follows that

```math
\|H-|q\rangle\langle r|\|_1\le L=w+(w+|a-b|)/b .
```

Use the projection formula
$$
(1-a^2)M=P+Q-a(|p\rangle\langle q|+|q\rangle\langle p|)
$$
and its counterpart for $N$. Apply $T$ and subtract, using $`\|N\|_1=2`$. This gives

```math
\boxed{\|T(M)-N\|_1\le\frac{E+2aL+2|a-b|+2|a^2-b^2|}{1-a^2}.}
```

For $\eta=0$ the right side is $O(\sqrt\delta)$. More generally the two estimates together give

```math
D=O\left(\min\{\delta^{1/4},\sqrt\delta+\sqrt\eta\}\right).
```

The last estimate uses $D\le1$ for large errors. No optimal dependence on $\eta$ is claimed. A defect here quantifies a mathematical consistency failure of the proposed map on that input. It cannot be interpreted directly as a frequency of negative events.

If a context changes between runs but the construction holds in each, apply the bounds conditionally, then average and use concavity of the powers. Thus the mean return distance is bounded using the mean deficits. Conditional independence of preparations and one fixed step within each run still matter. An observed frequency must be converted into a confidence bound with a specified sampling model.

## 5. Explicit qubit bounds and sharp examples

Here $p,q,r$ denote the Bloch vectors of $X,Y,Z$, with lengths at most one. For $T(v)=Lv+d$ put $h=\sqrt{8\delta}$. Direct expansion in the Pauli basis gives

```math
h^2=\|p+q+r\|^2+\sum_{v=p,q,r}(1-\|v\|^2),\qquad
T(r)-p=(L-I)(p+q+r)+3d .
```

A ball-preserving affine map has $`\|L\|_{\rm op}\le1`$. Thus $`D=\|T(r)-p\|/2\le h+3\|d\|/2`$. In two dimensions the observed ideal swap means even determine $D^2=[G(X,X)+G(W,W)-2G(X,W)]/2$. In higher dimensions this combination only measures half the squared Frobenius distance.

**Positive case.** For $h\le1/16$ each squared chord differs from 3 by at most $2h+3h^2$. Indeed $`\|p-q\|^2=2(\|p\|^2+\|q\|^2)-\|p+q\|^2`$, with $`\|p+q\|^2`$ within $2h+h^2$ of $`\|r\|^2`$, and the purity deficits share one budget. Set $`s=\|q-r\|/\|p-q\|`$. Apply the map to both unit vectors along the first chord and add squared lengths. This gives

```math
\|d\|^2\le1-s^2\le\frac{4h+6h^2}{3-2h-3h^2}\le2h.
```

Consequently $D\le4\sqrt h$ for all $h$, using $D\le1$ outside the small range.

**Reference case.** Let $\eta=0$ and $h\le1/16$. Normalizing the three vectors changes their total length by $`e_0=\sum(1-\|v\|)\le h^2`$, equal to the sum of trace norm errors. The two ket overlap amplitudes from Section 2 are half the lengths of the corresponding normalized Bloch vector sums. Thus each is within $(h+h^2)/2$ of $1/2$. They lie in $[0.46,0.54]$, with $|a-b|\le1.07h$. With $M=N=I$, Section 4 yields $w\le2h$, its scalar error bound $L\le9h$ and $`\|T(I)-I\|_1\le22h`$. Since $`\|d\|=\|T(I)-I\|_1/2`$, we get $D\le18h$, again trivial for larger $h$. These constants are conservative.

**Why the fourth root cannot improve.** Take pure planar vectors of angles $-2\pi/3-\theta,0,2\pi/3-\theta$ with small $\theta>0$. In the input orthonormal frame along $p+q,p-q$ the first two vectors are $(a,\pm b,0)$. In the output frame along $q+r,q-r$ the last two are $(c,\pm d,0)$. Use positive coordinates $a,b,c,d$ in this example. Set
$$
s=d/b,\quad t=s^2a/c,\quad v=\sqrt{s^2-t^2}=s\sqrt{1-s^2}/c .
$$
Map input coordinates to output coordinates by
$$
(\xi,\upsilon,\zeta)\longmapsto (c+t(\xi-a),s\upsilon,v(\xi-a)).
$$
Its squared output norm is exactly $1-s^2+s^2(\xi^2+\upsilon^2)$ with $s<1$. It defines a positive trace-preserving map by linear extension on matrices and takes $p$ to $q$ and $q$ to $r$. Here $h=2\sin(\theta/2)$. Also $s=\sin(\pi/3-\theta/2)/\sin(\pi/3+\theta/2)$, so $1-s^2$ is of order $\theta$. The out-of-plane component of $T(r)-p$ has magnitude $v|\xi(r)-a|$ with $\xi(r)-a\to-3/2$. Thus $D$ is at least a positive multiple of $\sqrt h$. The reference bound shows these maps cannot remain valid quantum channels at small angles.

**Why the square root cannot improve.** Use a unitary Bloch rotation of angle $2\pi/3+\theta$ at every step with a pure equatorial starting vector. Then $`h=|1+2\cos(2\pi/3+\theta)|\sim\sqrt3\,\theta`$ and $D=|\sin(3\theta/2)|$. This realizes the stronger exponent.

## 6. A hidden distinction that defeats extrapolation

If the comparator itself is only approximately known, the preceding inference can fail by a fixed amount. Consider three classical labels, each carrying a qubit. A state is a list of three positive blocks of total trace one. Write $S(X)=\sum_i X_i$ here. With probability $1-\epsilon$ discard both labels, perform the ordinary comparison on the summed matrices and put its surviving qubit in block 1. With probability $\epsilon$ keep the ordinary block-diagonal swap comparison on the full states, with arithmetic ignored return and blockwise Jordan product. Both branches are physical. The mean sign is
$$
G_\epsilon(X,Y)=(1-\epsilon)\mathrm{Tr}(S(X)S(Y))+
\epsilon\sum_i\mathrm{Tr}(X_iY_i).
$$
For every $\epsilon>0$ it is positive definite on signed records. At zero, all comparison-only transcripts reduce to the ordinary qubit case. Grouping and reuse then hold on signs, and the small probe matrices in [the finite-error analysis](Draft-R517/Errors.md) are positive semidefinite. On this compact state base their errors at positive $\epsilon$ vanish uniformly by polynomial dependence, including the matrix correction in that analysis. This example uses approximate device laws.

Prepare three pure trine states in blocks 1, 2, 3 respectively as $X,Y,Z$. Use one channel that reads the label, replaces 1 by $Y$, 2 by $Z$ and 3 by $Z$. It follows that $T(X)=Y,T(Y)=Z,T(Z)=Z$. The blockwise signed product vanishes on disjoint labels. The first surviving signed qubit in the label-discarding route sits in block 1, distinct from the last input in block 3. Thus
$$
\mathbb E[ab]=-(1-\epsilon)^2/8,\quad
\delta=\epsilon(2-\epsilon)/8,\quad
G_\epsilon(X,W)=(1-\epsilon)/4,\quad G_\epsilon(X,X)=1 .
$$
The final comparison error stays at least $3/4$ while the statistic and comparator-only tests approach their ideal values. The actual full-state trace distance is one throughout. The channel is allowed to read precisely what the comparator usually ignores.

**Consequence for observers.** Every trusted prediction needs a domain of replacement. Two records that look alike under repeated comparisons may cease to look alike after an intervention. A useful next experiment interleaves the actual step with the checks on returned records. A test of the comparison device alone cannot bound how strongly a later operation uses a hidden label.

## 7. Replay and scope

Run the following in the extracted review folder with Python and NumPy, assertions enabled.

~~~text
python -B R517-return.py
~~~

The [saved output](R517-return.txt) covers the two sharp families, 500 noisy qubit channels, a rational check and matrix calculation of the hidden-label example, and 200 checks of the higher-dimensional estimates. These examples check calculations. The dimension-independent quantifiers rely on the written inequalities. There has been no hardware test. AI tools assisted with derivation, internal review, writing and calculations.
