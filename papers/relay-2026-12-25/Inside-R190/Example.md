# Recovering the two energies and predicting an unseen ordering

**Daniel John Murray · The Bounded Observer · R190 · Worked calculations**

[Guide](README.md) · [Spectral proof](Two.md) · [Geometry proof](Geometry.md) · [Exact recovery](recover.py) · [Unseen predictions](geometry.py)

## 1. The same two energies from two different views

Normalize energy by $s=25/8+(15/8)t$. The R189 energies $5/4$ and 5 become $-1,1$. Use two input directions with relative components $(4,1)$ and $(-1,4)$ in that eigenbasis. Normalize each. No direction or detector coefficient is used by the inverse.

For an arbitrary two-level clock in the basis of a port, put $d$ equal to the complementary diagonal and $b^2$ equal to the squared off-diagonal magnitude. Assume $b>0$. The inverse of the normalized latent response has the form $a-t+b^2/(t-d)$. If the complex return is the same at two distinct settings $u,v$, the invertible fixture cancels and

$$
 (u-d)(v-d)=-b^2.
$$

For two different repeated values recorded at $(u,v)$ and $(r,s')$, obtain

$$
 d=(uv-rs')/(u+v-r-s'),\qquad b^2=(d-u)(v-d).
$$

Let the two recovered pairs be $(d,b^2)$ and $(e,c^2)$. The same determinant must equal both $(T-d)d-b^2$ and $(T-e)e-c^2$, where $T$ is the unknown trace. Thus $T=d+e+(b^2-c^2)/(d-e)$ when $d\ne e$.

| View | First repeated value at | Second repeated value at | Recovered $d$ | Recovered $b^2$ |
|---|---|---|---:|---:|
| A | $-1/17,\ 19/17$ | $11/17,\ 31/17$ | $15/17$ | $64/289$ |
| B | $-31/17,\ -11/17$ | $-19/17,\ 1/17$ | $-15/17$ | $64/289$ |

The trace is zero and the determinant is $-1$. The original energies follow. View A alone gives the strict lower threshold $325/68$ on the upper energy in physical units. The other view moves that threshold to the unique value 5. These crossings are designed examples. Finding them in an unknown device is a separate search. The [fixed-sample calculation](recover.txt) also solves examples with two through eight energy levels by rational interpolation.

### Stability from bracketed observations

Use the lossless fixtures $Y=(1-iZ)/(1+iZ)$ with $Z=2F+1/3$ for A and $Z=3F/2-1/2$ for B, in normalized units. For each displayed crossing $`t_*`$ use the corresponding fixed target phase $`Y_*`$ and evaluate $`\mathrm{Im}(\overline{Y_*}Y)`$ at $`t_*\pm0.001`$. At every left end the result exceeds $0.0006$, at every right end it is below $-0.0006$. These inequalities are exact rational checks. They allow strictly smaller absolute errors in the signed quadrature with a calibrated phase target.

Why does this certify a crossing? For the stipulated contact orientation $F$ increases between poles, and the continuous reflection phase turns clockwise even across a pole. The two signs therefore require passage through the target, irrespective of an additional winding. This step uses orientation and a continuous lossless response. Complex gain with arbitrary drift would invalidate it.

Treat the eight crossing locations as independent intervals of radius $0.001$ in $t$. [Interval arithmetic](recover.py) gives original energies in **[1.202, 1.298]** and **[4.952, 5.048]**. The arithmetic lower endpoint for the high energy is well above 3.75. This is an uncertainty guarantee for the stated model and brackets, with no experimental error estimate implied.

## 2. Reconstructing an unknown overlap

In [the synthetic test](geometry.py) the two physical input columns are $(1,1)$ and $(1+i,2)$. The reconstruction receives none of these numbers. It gets 15 specified mixtures and five samples per mixture at physical settings 6 to 10. Each mixture gets its own unknown fractional-linear map. Two controls have the same energy levels. Control 0 is diagonal. Control 1 is conjugated by a real rotation. The measurement tables are generated separately. In each case the inverse first finds the response lines and their common polynomial. It then obtains the mean energy on each label mixture from the numerator direction and that polynomial.

Normalize $G_{11}=1$. For a Hermitian matrix $H$ with diagonal $a,b$ and upper entry $c+id$, the measurement on $(1,t+iu)$ is $a+b(t^2+u^2)+2ct-2du$. Each recovered mean $m$ gives one linear equation $z^\dagger K z=m z^\dagger G z$, with $K=V^\dagger X V$ in the same units. Each of the two controls yields exactly

```math
 G=\begin{pmatrix}1&3/2+i/2\\3/2-i/2&3\end{pmatrix}.
```

The two label states overlap with squared normalized magnitude $5/6$. Assuming orthogonal inputs would give a different geometry. The Gram determinant is $1/2$, so both states together span the clock. The generator on label coordinates is $G^{-1}K$ and is Hermitian in the recovered inner product. [Lean](TwoViews.lean) checks that seven of the scalar equations already force these entries and each energy form in the high-contrast design.

## 3. A test using a new preparation, effect and order

Advance each control for $4\pi/15$ in units with $\hbar=1$. After dropping the same global phase, each step has matrix $(25I-8X_j)/15$ because its two energy phases differ by $\pi$. This law of time evolution is supplied. The fit never uses a time sequence. It predicts the transition probability from input label $z$ to output label $r$ by

$$
 \frac{|r^\dagger G U_b U_a z|^2}{(r^\dagger G r)(z^\dagger G z)},\qquad
 U_j=(25 I-8G^{-1}K_j)/15 .
$$

The first example uses cosine and sine $3/5,4/5$ in the rotation, $z=(1,-i)$, $r=(1+2i,-2+3i)$. Neither is one of the 15 fitted mixtures. Direct propagation in the original model agrees with both predicted probabilities exactly, $44053/153125$ for 0 then 1 and $76309/153125$ in reverse.

**A second example was designed for contrast after the first test.** Set the rotation's cosine and sine to $12/13,5/13$. Use $z=(2,-1)$ and $r=(3+i,-2)$. With the latent input map these are proportional to the first axis and the difference of the axes. The physical control matrices, after removal of the common phase, are

```math
 U_0^{\rm phys}=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
 U_1^{\rm phys}=\frac1{169}\begin{pmatrix}119&120\\120&-119\end{pmatrix}.
```

The difference output has probabilities **$1/57122$** and **$57121/57122$** in the two orders. The reconstruction uses only the separately generated response tables. Direct evaluation uses the known simulation matrices. Their exact agreement demonstrates inversion in a specified model. The contrast was engineered, the data are synthetic, and this is not an independent discovery of a physical law. No energy-spectrum comparison alone would distinguish the two controls.
