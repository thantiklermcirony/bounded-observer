# One geometry from two kinds of experiment

**R169 · Main conditional theorem · [Joint.common in Lean](Joint.lean)**

[Overview](README.md) · [Example code](joint.py) · [Output](joint.txt) · [Formal scope](Checks.md)

A laboratory can learn a metric from energy levels. A different laboratory can infer one by deforming fields. Even if each separately finds a quadratic law, the metrics need not coincide. Here is an explicit sufficient test for equality, including the off-diagonal entries. The shared data are moving energy costs on the same momentum settings.

## 1. Three inputs that can fail separately

**Spectral measurements.** In a fixed energy convention use the Hermitian family $H(p)=B+A(p)$ of [Energy](Energy.md), after removing the common scalar drift in the frequency comparison. Assume the two measured totals in that study vanish, and let $z$ minimize the mean squared energy. Denote the slope Gram matrix by $G_{ij}=\tau(A_i A_j)$. The technology must cover the whole specified internal sector. The theorem infers this Gram matrix as the coefficient of the common squared energy shift.

**Static measurements.** Use the [coupled field test](Cost.md). The velocity range along axis $i$ has endpoints $-b_i,a_i$, with $a_i,b_i>0$. Put

$$
s_i=(a_i+b_i)/2,\qquad w_i=(a_i-b_i)/2.
$$

At the positive endpoint let $u_i$ denote a maximizing velocity, recorded as a row of components. Supply the positive cost inequalities and vanishing pooled excess. For a unit field polarization $k$ after kinetic normalization, let $S_{k,ij}$ be its relaxed stiffness and $W_{k,i}$ its mixed coefficient. The static calculation alone implies

$$
W_{k,i}=w_i,\qquad
S_{k,ij}=s_i u_i(e_j)-a_i w_j.
$$

**Comparison across the two sectors.** In matched units, check $`\|A_i\|^2=s_i^2`$ at the axes and require the support inequalities

```math
\big(s_i+t[u_i(e_j)-w_j]\big)^2
\le \|A_i+t A_j\|^2,\qquad \|X\|^2=\tau(X^2).
\tag{1}
```

Use both signs of $t$ near zero. The formal theorem uses every real $t$. These are one-sided inequalities around contact, not equality of the unknown mixed entries. An independent physical source for (1) is admissibility of the same positive endpoint velocities for the signed microscopic branches, after matching the drift to $w$. Indeed after the spectral test the relative principal frequencies are $`\pm\|A(p)\|`$ when both signs occur. Nonnegative costs for positive excitations and the corresponding holes then give $`|(u_i-w)(p)|\le\|A(p)\|`$. Alternatively check the norm inequalities by measured second moments. [Envelope](Envelope.md) explains a way of securing contact and a common drift from an additional return experiment.

The two laboratories must identify their momentum variables and energy units. The algebra does not make unrelated preparations comparable. If a different scalar drift can be added independently to each, the result in a common frame has not been established.

## 2. The common law

At $t=0$ both sides of (1) coincide. Their difference is a nonnegative quadratic, so its first derivative vanishes there. This determines the cross terms:

$$
G_{ij}=s_i\big(u_i(e_j)-w_j\big)=S_{k,ij}+W_{k,i}W_{k,j}.
$$

Hence **for every momentum and every covered polarization**

$$
\boxed{\displaystyle
H(z+p)^2=H(z)^2+\sum_{ij}p_i p_j
       (S_{k,ij}+W_{k,i} W_{k,j})I .}
$$

The scalar field characteristic polynomial in a unit polarization is $(\lambda-w(p))^2-G(p,p)$. The two experiments give the same cone when $G$ is positive definite and their energy conventions are matched. With a constant drift restored, the microscopic frequency on a mass block is $w(p)$ plus a signed root of $m^2+G(p,p)$, up to a fixed reference offset. The shared Gram matrix is positive definite when the slope map is injective. In position variables relative to the drift it gives the spatial form $G^{-1}$.

[Joint.common](Joint.lean) proves the boxed equality and the entry identity from the stated inner product and static hypotheses. It imports the sum-of-squares and polarization results in [Scatter](Scatter.lean), [Shell](Shell.lean) and [Tangent](Tangent.lean). An abstract centered symmetric product is supplied together with its diagonal relation to a square. The interpretation as Hermitian matrices uses the normalized trace inner product. The scalar theorem uses a finite set of field test vectors. Positivity and polarization extend it to the matrix result as in [Cost](Cost.md). The application to measured systems, the spectral and variational identifications and the nonlinear continuation in [Hand](Hand.md) require their own arguments.

## 3. A prediction on a setting away from the axes

The [example](joint.py) starts with measured endpoint magnitudes $a=(5/2,7/4,3/2)$ and $b=(3/2,9/4,5/2)$ and the rows

```math
U=\begin{pmatrix}5/2&3/4&-1/2\\3/2&7/4&1/2\\1/2&3/4&3/2\end{pmatrix}.
```

Here $w=(1/2,-1/4,-1/2)$ and the reconstructed matrix is

```math
G=\begin{pmatrix}4&2&0\\2&4&2\\0&2&4\end{pmatrix}.
```

At $p=(1,-2,3)$ the predicted drift is $-1/2$. The predicted increase in squared energy after removing drift is **24 on every mass block**. The [replay](joint.txt) constructs a consistent eight-component generator with masses 1 and 3 and obtains squared energies 25 and 33. It is a deliberately matched synthetic check. A second microscopic generator with form $4I$ agrees on every axis and predicts 56 at this setting. It fails (1) for $i=1,j=2,t=1$, where $9>8$.

For a real test, determine the velocity rows and the reference energy convention before predicting the oblique response. Fit no new entry from the test direction. Preserve uncertainty on the support rows and the two totals. A response outside the propagated interval would reject at least one common assumption, even if both experiments individually fitted quadratic laws.

## 4. Where the explanation ends

The hypotheses are empirically substantive. At matched axial widths the local two-sided inequality in (1) directly constrains the mixed term. It carries precisely the extra information needed to exclude the oblique alternative. Bounded readout, a common clock, equilibrium at rest or reversible conversion alone has not supplied it. A microscopic theory would need to explain why the same velocity costs are physically available and why both positive excesses disappear. That is the outstanding selection problem. A local characteristic cone also does not determine curvature, an absolute metric scale or a gravitational equation.
