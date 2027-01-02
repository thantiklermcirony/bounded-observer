# A coherent record can evade the single-string limit

**R598 · A recovery independent of the gas label**

[Arithmetic](many.py) · [Transcript](many.txt) · [Lean support](Dicke.lean) · [R597 single-string limit](../Draft-R597/Gap.md) · [Spatial model](../Draft-R597/Band.md)

A reading can be represented by a total, with many different arrangements realizing the same total. The environment can learn a great deal about the arrangement while learning little about the total. The important resource is keeping a **superposition** of arrangements until recovery. Here a fixed decoder recovers even quantum superpositions of the totals, with a worst entanglement infidelity bound decreasing inversely with the size of the array. This changes the class of encodings in R597.

Equal-weight superpositions at fixed population are Dicke states. They have a precedent in the thermodynamic code of [Faist and colleagues](https://preskill.caltech.edu/pubs/preskill-2020-continuous.pdf). See also [approximate error correction](https://arxiv.org/abs/0907.5391). The proof here treats simultaneous correlated Gaussian dephasing and unknown quadratic phases in a specific array. We make no priority claim.

## 1. Put the levels in blocks of four

Use the [31 original levels](../Draft-R595/spectrum.py) expressed as centered integer offsets times $`h_*=17.56406/3200000`$. Put
$$
 A=(6626,1220,6626,0),\quad B'=(6622,1229,6622,0),
 \quad\delta=B'-A=(-4,9,-4,0).
$$
In an array of $M$ blocks with $M$ even, a bit $s_i=0,1$ selects $A,B'$ on even blocks and $-B',-A$ on odd ones. With $t_i=s_i-1/2$, this is
$$
 y_i=(-1)^i(A+B')/2+\delta t_i.
$$
Every entry is allowed. Since the carrier sums to zero and the difference sums to one, a string of Hamming weight $k=M/2+n$ has exactly the desired total offset $`h_* n`$. The codeword for $n$ is the uniform normalized superposition of **all** strings at weight $k$. Use the original 31 choices of $n$ or any integers between $-10000$ and $10000$. Distinct weights have orthogonal support. One introduces no extra copies of an unknown state.

For contiguous blocks $N=4M=10^6 r$, the carrier has period eight and zero average. Its first possible positive wave number is 125. At every retained wave number $l$ in $[4,32]$ or in the original $[2,2.001)$ only the bit part contributes. At $\theta=2\pi l/1000$, the magnitude of the four-point multiplier is $9-8\cos\theta$. The new Fourier index on the block grid is the original index modulo $M$. There are no collisions in this band including its reflection. Unitary Fourier normalization gives a squared amplitude factor of $M/N=1/4$.

## 2. Channel and numerical hypotheses

For any one gas label write the spatial channel on matrix entry $s,s'$ as multiplication by

```math
 \exp\{- (s-s')^T H(s-s')+i[f(t)-f(t')]\},\qquad
 f(t)=t^T B t + q\sum_i(-1)^i t_i .
```

Here $H,B$ are real symmetric circulants with $H$ positive semidefinite. They and $q$ can all depend on the label. The phase of the desired uniform signal has been removed. The estimates below use the operator norm. Assume

```math
 \|H\|\le a,\quad H_{ii}\le D,\quad \|B\|\le b/2,\quad
 a=.033,\quad D=.0075,\quad b=.0016,\quad |q|\le.001.
```

In the contiguous case $q=0$ and both matrices kill the constant vector. By [the quadratic model](../Draft-R597/Band.md), the eigenvalues on the selected frequencies and their reflections are respectively

```math
 \frac{h_*^2}{4}(9-8\cos\theta)^2 W_l^2(C_l,\Lambda_l)
```

and zero elsewhere. Here $W_l$ is the slice average. The stated caps follow from $0\le C_l\le3.2\cdot10^9$, $|\Lambda_l|\le7.7\cdot10^7$ and at most $28002 r$ positive frequencies in $[4,32]\cup[2,2.001)$. This includes $[4,32]$ alone. The [wide-band intervals](broad.txt) and [earlier intervals](../Draft-R597/adjoint.txt) supply the caps. The diagonal of $H$ is its mean eigenvalue. These response bounds are inputs to [the arithmetic](many.py).

The more general case allows sparse blocks with a residual alternating phase, provided the displayed matrix and phase caps hold. Sampling a grating sparsely can fold the carrier and the constant mode into the retained waves. Checking the new matrices is essential.

## 3. Guarantee and resource cost

Let $p_n$ denote the populations of the logical input. A single coherent decoder, independent of all the channel parameters, has spatial entanglement infidelity bounded by

```math
 1-F_{\rm e}\le \min\{1,\ d^2\sum_n p_n n^2/M\}.
```

Here $F_{\rm e}$ is squared overlap with a purification of the desired state, including any reference. The decoder corrects the spatial part **for each** fixed classical gas preparation. It makes no claim about a superposition of gas preparations.

| Conditions | $M\ge250000$ | $M\ge10^8$ |
|---|---:|---:|
| Contiguous, $[4,32]$ with or without $[2,2.001)$ | $d=.39$ | $d=.26$ |
| General matrix bounds above, including sparse blocks | $d=.90$ | $d=.74$ |
| Contiguous, only $[6,12]$, with the smaller caps below | $d=.047$ | $d=.025$ |

For the last row assume $C_l\le180000000$, $|\Lambda_l|\le15000000$ and at most $6001 r$ positive frequencies. Then one may take $(a,b,D)=(.00142,.000237,.000069)$. The worst second moment is $10^8$. The nominal design has $\sum p_n n^2<20200000$. The bounds are uninformative at some smaller sizes.

With the contiguous design, nominal weights and $N=10^{13}$ the upper bound for **gas decision error** is below $5.6\cdot10^{-7}$ in the combined R597 model for $[4,32]$ under the large caps. To check this, add the following amplitudes before squaring:

```math
 d\sqrt{\sum p_n n^2/M}
 +\sqrt{2\nu\,504/N+(17.56406/320)^4(51041/N)^2}
 +4.2/\sqrt N+3\cdot10^{-12}.
```

Here $`\nu=h_*^2\sum p_n n^2`$. The homogeneous state, conditioned on any string at fixed weight, depends only on $`h_* n`$. It is a possible extra reference in the spatial estimate. The remaining terms are the homogeneous comparison and nominal polar decision bounds in [R597](../Draft-R597/Five.md), with unchanged net source. The physical cost of preparing, preserving and reading such a large correlated state is open.

These are statements inside the quadratic spatial model. A rapidly alternating carrier may couple very strongly outside the projected band. Nonlinear mixing may also return it to low frequencies. A phase offset constant across the bits would imitate the desired signal. The proof specifically allows an alternating offset. The resource increase and limits on the environment matter.

## 4. Transport between populations

Write the dephasing as a classical real Gaussian $g$ with covariance $2H$, so the wavefunction for weight $k$ is
$$
 v_k(s,g)=\binom Mk^{-1/2}\mathbf1_{|s|=k}\ e^{i[f(t)+g\cdot t]} .
$$
This vector lives in the sector tensored with the square-integrable functions of $g$. Tracing out that function space gives the specified kernel, including coherences across different sectors. No measurement of $g$ is used.

Let $L_k$ be the restriction of the sum of bit raising operators, multiplied by $2/M$, from weight $k$ to $k+1$. Pad each sector with unused dimensions to the same finite size, and extend its polar isometry to a unitary $U_k$ between the padded spaces. The decoder coherently stores the weight as the output label and moves the residual state to weight $M/2$ by consecutive $U_k$ or $U_k^\dagger$. This uses all intermediate weights as mathematical spaces, including weights absent from the input. Discard the residual space only after transport.

Here is the estimate that removes an unknown attenuation. If for some $\lambda>0$ both residuals $L_k v_k-\lambda v_{k+1}$ and $L_k^\dagger v_{k+1}-\lambda v_k$ have norm at most $\epsilon$, then

```math
 \|U_k v_k-v_{k+1}\|\le2\epsilon/\lambda.
```

Indeed on a singular direction of singular value $z\ge0$, twice the sum of squared residuals is
$$
 (z+\lambda)^2|x-y|^2+(z-\lambda)^2|x+y|^2
$$
for the corresponding components $x,y$. Sum and integrate. [Lean](Dicke.lean) checks the scalar inequality and finite sum over real components. It applies separately to real and imaginary parts including at zero singular values.

It will suffice to prove $2\epsilon/\lambda\le d/\sqrt M$. The triangle inequality then puts the transported residual state for $n$ within $|n|d/\sqrt M$ of the same normalized central vector. Different logical labels remain orthogonal. With arbitrary reference vectors the squared distance to the ideal output tensored with that central vector is at most $d^2\sum p_n n^2/M$. Projecting away from the desired purification can only reduce that squared distance. This proves the stated entanglement bound once the adjacent estimate is established.

## 5. Exact residual formula

Write $T=B-B_{ii}I$, $\eta_i=q(-1)^i$ and $`w_i=2(Tt)_i`$. A single flip changes the quadratic phase by $\pm w_i$. The diagonal term cancels since $t_i^2=1/4$. Set
$$
 c_k=2\sqrt{(M-k)(k+1)}/M.
$$
The ratio $(L_k v_k)(s,g)/v_{k+1}(s,g)$ at a weight $k+1$ output is exactly $c_k F$, where

```math
 F=\frac1K\sum_{i\in S}e^{-i(g_i+\eta_i+w_i)},
 \qquad S=\{i:s_i=1\},\quad K=k+1 .
```

The ratio for the adjoint at weight $k$ has the positive exponential and $`S=\{i:s_i=0\}`$, $K=M-k$. This follows by listing the possible flips and taking the ratio of binomial normalizations. The squared residual divided by $c_k^2$ is the mean square deviation of $F$ from $\lambda/c_k$, over the Gaussian and a uniform subset $S$ of size $K$. Write $L_0=.45$ for the smaller size range and $.499$ for the larger one. Both $K/M$ and $1-K/M$ are at least $L_0$ on all adjacent steps used.

For either ratio and a summand chosen from $S$, the other $M-1$ bits always have exactly $k$ ones. Their contribution to $w_i$ has a common distribution over $i$ by circulant symmetry. Write $m_j=\mathbb E e^{iw_i}$ when the other bits have $j$ ones. Then the two means are complex conjugates,

```math
 e^{-H_{ii}}\cos(q)\,m_k\qquad\text{and}\qquad
 e^{-H_{ii}}\cos(q)\,\overline{m_k}.
```

Choose $\lambda$ to be $c_k$ times their common real part. This choice is for analysis only.

## 6. The imaginary part is small enough

Use the constants
$$
 (u,p)=(1,4)\ \text{in the contiguous case},\qquad (u,p)=(2,7)\ \text{in the general case}.
$$
The row $v$ of $T$ with its zero diagonal deleted has $`\|v\|_2\le b/2`$, $\left|\sum v_i\right|\le ub/2$, and $`\|T\|\le b`$. The improved first row-sum bound uses $B\mathbf1=0$. In the general case $\mathbf1$ is an eigenvector of $B$ and its eigenvalue is bounded by $b/2$ in magnitude. Conditional on the number of ones, $w_i$ is the dot product of $v$ with an exchangeable sign vector on $M-1$ positions of fixed sum. The covariance vanishes on the constant vector and has norm at most $(M-1)/(M-2)$ on its orthogonal complement by permutation invariance and the trace. Thus

```math
 \mathbb E w_i^2 \le \frac{M-1}{M-2}\|v\|_2^2+\left|\sum v_i\right|^2
 \le u^2 b^2.
```

In particular
$$
 \lambda/c_k\ge A_0=(1-D)(1-q^2/2)(1-u^2 b^2/2)>0.
$$

To compare $m_j$ and $m_{j+1}$ add a uniformly chosen one among current zeros. Its phase increment is $2v_l$. Conditionally, the sum of $v_l$ over zeros is $(\sum v_l-w_i)/2$. By the second-order exponential remainder and the previous bound,
$$
 |m_{j+1}-m_j|
 \le \frac{ub/2+ub+b^2/2}{M-1-j}
 \le \frac{p b}{M}
$$
between the two populations $k$ and $M-1-k$, since the denominator is at least $.45M$. Complementing all other bits gives $m_{M-1-k}=\overline{m_k}$. Thus the difference between the complex mean and the chosen real target is at most $`20001\,p b/(2M)`$.

## 7. Concentration over the signs

Write $`\mathrm{Var}\, F=\mathbb E|F-\mathbb E F|^2`$. Separate it into variance of the Gaussian mean over $S$ and mean Gaussian variance at fixed $S$. First consider the Gaussian mean, which is $e^{-H_{ii}}$ times the average of $c_i=\exp[\pm i(\eta_i+w_i)]$ over $S$.

For any function $G$ on uniform size-$`K`$ subsets, a random exchange of $a_1\in S$ with $a_2\notin S$ giving $S'$ satisfies

```math
 \mathrm{Var}\,G\le(K/2)\mathbb E|G(S')-G(S)|^2.
```

To prove the bound reveal the $K$ elements in a random order and add the variances of the orthogonal increments of the conditional mean. At each step take two independent choices for the next element. The conditional variance of their conditional expectations is half the mean squared difference. Couple completions by transposing the two choices. Jensen's inequality bounds this difference by that of the completed values. When the completed sets differ, their pair has the uniform exchange distribution after averaging over the past, by permutation symmetry. This gives the inequality for complex values as well.

Apply it to the average of $c_i$. Before division by $K$, replacing one summand costs at most $2(ub+|q|)$ in root mean square, by comparing the removed value and the newly evaluated added value each with one. For the remaining summands $t$ changes by $\pm(e_{a_2}-e_{a_1})$. The absolute second-order remainder in their total costs at most

```math
 2\|T(e_{a_2}-e_{a_1})\|_2^2\le4 b^2.
```

For the linear part let $z=T^T(\mathbf1_S c)$, so $`\|z\|_2\le b\sqrt K`$. The first-order bound in root mean square is
$$
 2\left(b\sqrt{K/(M-K)}+b+b/2\right)\le7b .
$$
Indeed the mean squares of $z_{a_2}$ and $z_{a_1}$ are bounded by using the uniform choice outside and inside $S$ respectively. Omitting the removed summand costs at most $b/2$ inside the parentheses since $T_{a_1 a_1}=0$ and each other entry is bounded by $b/2$. Consequently

```math
 \mathrm{Var}_S\mathbb E_g F\le V_s/K,\qquad
 V_s=\tfrac12\left[(7+2u)b+2|q|+4b^2\right]^2.
```

## 8. Concentration over the field

Put $D_0=H_{ii}$. At fixed $S$ the covariance matrix of the Gaussian phase factors has entries
$$
 e^{-2D_0}\left(e^{2H_{ij}}-1\right).
$$
The entrywise powers $H^{\circ l}$ have operator norm at most $aD_0^{l-1}$ for $l\ge1$. Indeed entrywise multiplication by $H$ preserves positive order by representing $H$ as a Gram matrix and summing diagonal congruences. Apply this to successive bounds by multiples of the identity. The exponential series therefore gives a total norm bound $2a$ and a bound $2aD$ from terms $l\ge2$, using $1-(1+x)e^{-x}\le x^2/2$ for $x\ge0$. At $D_0=0$ the covariance is zero. Since $`\|\mathbf1_S c\|_2^2=K`$, the general bound is $`\mathbb E_S\mathrm{Var}_g F\le V_g/K`$ with $V_g=2a$.

If $H\mathbf1=0$ and $q=0$, the first-order term admits a sharper estimate. For uniform $S$,

```math
 \mathbb E\mathbf1_S^T H\mathbf1_S
 =KD_0(M-K)/(M-1),\qquad
 \mathbb E\|\mathbf1_S(c-1)\|_2^2\le K b^2
```

where the second bound uses $u=1$. Apply the triangle inequality in root mean square after multiplying by $H^{1/2}$, then add the bound for terms $l\ge2$. One may use
$$
 V_g=2\left(\sqrt{D(1-L_0+.001)}+b\sqrt a\right)^2+2aD .
$$

Combining the two variance estimates and the squared imaginary bias gives the sufficient condition

```math
 d^2 \ge \frac{4}{A_0^2}\left[\frac{V_s+V_g}{L_0}
   + \frac{(20001\,p b/2)^2}{M}\right].
```

The [rational checks](many.txt) verify all table entries. This proves the adjacent estimate and finishes the recovery proof.

The proof controls a passive field acting once, with arbitrary ideal joint operations before and after. It supplies neither a local circuit depth nor a bound on nonlinear mode mixing. In particular the limit $M\to\infty$ in this channel does not assert uniform physical validity of the perturbation expansion. The mathematical conclusion is that a positive asymptotic error floor for all single strings can coexist with vanishing error for coherent sums of strings in the very same channel.
