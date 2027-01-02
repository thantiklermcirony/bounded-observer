# Two spatial harmonics expose the total hidden in a dense record

**R599 · Nonlinear tidal response and a sharp recovery limit for a specified optical pointer**

[Calculation](mix.py) · [Transcript](mix.txt) · [Supporting identities](Mix.lean) · [Lean audit](Mix-log.txt) · [Dense array](../Draft-R598/Many.md) · [Optical launch](../Draft-R598/Nine.md)

In the dense array a short alternating pattern puts a large signal outside the band used for recovery. Squaring the local level mixes this carrier with the message. The exact material evolution does this in the first time derivative of a tidal measurement. Two harmonics at one **positive** time then separate three quantities, the gas label, the imbalance between alternating blocks and the recorded total. In particular, no rearrangement in this family can erase the total from those two ideal readings.

How much does this cost a quantum record? In a model in which two Gaussian pointers are the only probes, we can give the optimal leading coefficient of the loss. A superposition of at most 18 arrangements per total suffices. The observer reading the probes can distinguish all six gases while the recovered register keeps its coherence to within a few parts per million at the design size. The coefficients of the **classical** reading come from the coupled equations. The pointer law and its noise are extra inputs. When a [quadratic spatial channel](Carrier.md) operates alongside these pointers, a different code retains the inverse-size rate under a composition assumption.

## 1. What the square of the level reveals

Keep $N=10^6 r=4M$ cells, $r$ a positive integer, spacing $\delta=2\pi/1000$ and level unit $h=17.56406/3200000$. The integer levels are those of the [R595 spectrum](../Draft-R595/Spectrum.md). Write

$$
 A=(6626,1220,6626,0),\quad B=(6622,1229,6622,0),\quad
 C=(A+B)/2,\quad d=B-A=(-4,9,-4,0).
$$

Block $i$ has $\epsilon_i=(-1)^i$, a bit $s_i$, $t_i=s_i-1/2$ and entries $y_{4i+a}=\epsilon_i C_a+d_a t_i$ for $a=0,\ldots,3$. The four options are $A,B$ on even blocks and $-B,-A$ on odd ones. Thus

$$
 n=\sum_j y_j=\sum_i t_i,\qquad R=\sum_i\epsilon_i t_i.
$$

We target the 31 possible totals $n$ with $|n|\le10000$. The numbers of ones on even and odd blocks are $M/4+(n+R)/2$ and $M/4+(n-R)/2$. Hence $R\equiv n\bmod 2$, $|R|\le M/2$, and every parity-compatible $|R|\le17$ is available.

Use two **unnormalized sampled** quadratures at wave numbers 125 and 375,

```math
 Q_m(f)=\sum_{j=0}^{N-1}\cos(\pi m(j-1)/4)\, f_j,\qquad
 b_m=2\cos(\pi m/4)=\pm\sqrt 2,\qquad m=1,3 .
```

The middle of each block has weight $\epsilon_i$, the two adjacent sites have weights $\epsilon_i b_m/2$, and the last site has weight zero. Summing gives

$$
 Q_m(y)=M(1224.5+6624 b_m)+(9-4 b_m) R,\qquad
 \boxed{Q_m(y^2)=(22041-52992 b_m)n.}
$$

Indeed, the square is $`C^2+d^2/4+2\epsilon_i C d\,t_i`$ entrywise. The first two terms cancel upon alternating the blocks. The last term removes the alternating sign of the quadrature. More generally, writing a four-vector as a polynomial in $z$ in increasing powers and taking products of entries before evaluation,

$$
 \sum_j y_j^2 z^j=(C^2+d^2/4)(z)\sum_i z^{4i}
       +(2Cd)(z)\sum_i t_i(-z^4)^i .
$$

Multiplying a Fourier argument by either carrier phase flips the sign of its fourth power. Thus the block spectrum shifts between the carrier and low wave numbers. At the two exact carriers the squared term reads the zero mode of the bits. The columns multiplying $R$ in the linear reading and $n$ in the square have determinant $777528\sqrt2$.

Use the [constrained launch](../Draft-R597/Witness.md) with $D=1$, reader mass $999/1024$, coefficient $1/16+x$ and axial expansion $9/8+25x/432$, where $x=h y_j$ at the samples. For the transverse tidal difference $E$ of R598 the responses relative to $x=0$ are

$$
 \Delta E(0)=-25x/576,\qquad
 \Delta\dot E(0)=255x/512+625x^2/124416 .
$$

In particular the squared contribution above has a fixed nonzero multiplier in the exact derivative, independently of the gas.

## 2. Two numbers at a common finite time

Put a constant plateau of half-width $3\delta/8$ around each sample, interpolating smoothly in each gap by a weighted average of the adjacent levels. Taking a symmetric transition with mean weight $1/2$ preserves the integrated total. Evaluate at

$$
 T=1/512 < 3\delta/8 .
$$

Use the homogeneous interiors of [R598, section 4](../Draft-R598/Nine.md). In each interior the axial expansion stays positive, so the axial null distance is at most $T$. The causal material above cutoff and all stream motions obey this bound. The computation only needs these local solutions. It holds for any unique causal continuation realizing those data. No global regularity through the steep transitions or spatial integral of the evolved field is assumed.

For gas $`\beta\in\{-1,-1/2,-1/3,0,1/2,1\}`$ let $f(y)=E_\beta(T,h y)$. Form two-vectors $a,b,g,w$ for $A,B,-A,-B$, respectively, by summing within a block without the alternating sign. For example $a_m=f(1220)+b_m f(6626)$ and $w_m=f(-1229)+b_m f(-6622)$. Counting populations gives the exact two readings

```math
 \begin{aligned}
 Z_\beta &= (Q_1(f),Q_3(f))=M c_\beta+u_\beta R+v_\beta n,\\
 c_\beta &=(a+b-g-w)/4,\\
 u_\beta &=(b-a-w+g)/2,\qquad
 v_\beta=(b-a+w-g)/2 .
 \end{aligned}
```

This reduction holds for **any** common local scalar function. An affine function has $v=0$. The full evolution has

```math
 \|u_\beta\|<3.51\,10^{-6},\quad
 \|v_\beta\|<3.15\,10^{-11},\quad
 2.08\,10^{-11}<\kappa_\beta:=
 \frac{|\det(u_\beta,v_\beta)|}{\|u_\beta\|}<2.082\,10^{-11}.
```

The [script](mix.py) encloses the 48 responses with [R598's interval equations](../Draft-R598/nine.py) for the [R595 material](../Draft-R595/Material.md). It checks strict enclosure of the integrated vector field within a box of radius $10T$ about the initial data, verifies positivity and cutoff conditions, then evaluates the Taylor series through degree 13 at launch with the degree-14 remainder enclosed over that box. Interval operations round outwards on the $10^{-32}$ grid. Each resulting component of $c,u,v$ has internal width below $10^{-26}$. A separate floating-point check with the eight streams, coordinate metric and normal curvature agrees within $10^{-12}$ per response. The intervals carry the precision claim.

For distinct gas labels $j,k$, project the difference of two candidate $Z/M$ perpendicular to $u_j$. Its absolute value is at least

```math
 \frac{|\det(u_j,c_j-c_k)|-\tfrac12|\det(u_j,u_k)|}{\|u_j\|}
 -\frac{\|v_j\|+\|v_k\|}{25} >4.18\,10^{-9}.
```

Here $|n|/M\le1/25$, and the calculation checks all 30 ordered pairs. Within the correct gas, projection perpendicular to $u$ removes **all** arrangement dependence and leaves a signed slope of magnitude $\kappa$ per unit of $n$ in the unnormalized readings. The minimum gap in the 31 totals is two. With exact calibration an absolute error in $Z$ of Euclidean norm below $`1.9\,10^{-11}`$ suffices to recover the gas and total. Then the much larger coefficient $u$ resolves $R$ as well. This requires increasing precision on the average $Z/M$. Measuring the gas alone is much easier.

## 3. What the two readings cost a coherent record

Make a separate model assumption. For each classical gas label use the isometry

```math
 |y\rangle\longmapsto |y\rangle\,|\psi_{Z_\beta(y)}\rangle,
 \qquad |\psi_z(q)|^2=\frac{1}{2\pi M\sigma^2}
             \exp\!\left(-\frac{\|q-z\|^2}{2M\sigma^2}\right),
 \qquad \sigma=10^{-7},
```

where the amplitudes are the positive square roots. A uniform signal phase depending on $\beta,n$ may also be carried along. The recovery sees the register alone. A separate observer can read the pointer coordinates. For any input, the pointer distribution is a mixture over orthogonal words. Choosing the nearest gas set fails with probability bounded by

```math
 \Pr(\|q-Z\|\ge 2\,10^{-9} M)
 =\exp[-M(2\,10^{-9})^2/(2\sigma^2)]\le e^{-50}.
```

Tracing out that measurement gives the same register state as tracing the unmeasured pointers. The recovery result below is unconditional.

Use the [reference test](../Draft-R598/Rate.md) $\sum_n\sqrt{p_n}|n\rangle_{\rm ref}|n\rangle$ for a fixed distribution $p$. Let $L_M(p)$ be the infimum over isometric encoders supported on the indicated motif strings of exact total $n$ and trace-preserving register recoveries, of the maximum over the six gases of the infidelity with the ideal phased pure state. Fidelity here is the expectation of the target projector. Both maps must be common to all six. Write $+$ for gas $+1$. Then

```math
 \boxed{\lim_{M\to\infty} M L_M(p)=
 \frac{\kappa_+^2}{4\sigma^2}\mathrm{Var}_p(n).}
```

The limit runs through the allowed sizes. The same result for the worst pure input with arbitrary reference replaces the variance by $10000^2$.

### Lower bound

For gas $+$ rotate the pointer axes along and perpendicular to $u_+$. The transverse factor, after removing a constant translation and fixing orientation, is a pure Gaussian displaced by $\kappa_+ n$, independent of the arrangement. Even if the gas were known to the decoder, these factors stay outside its control. Dilate recovery to an isometry. Projection onto the target leaves a vector of the form $\sum_n p_n |\psi^\perp_{\kappa_+ n}\rangle |e_n\rangle$ with $`\|e_n\|\le1`$, obtained by projecting each remaining output onto its own ideal logical component. Bounding its squared norm by the sum of Gaussian overlaps gives

```math
 L_M(p)\ge 1-\sum_{n,n'} p_n p_{n'}
 e^{-\kappa_+^2(n-n')^2/(8\sigma^2 M)}
 \ge\frac{\kappa_+^2\mathrm{Var}_p(n)/(4\sigma^2)}
 {M+\kappa_+^2\,20000^2/(8\sigma^2)} .
```

The last step uses $1-e^{-x}\ge x/(1+x)$ and the mean square difference of two independent totals.

### A common encoder and recovery attaining the leading term

Choose the slope

```math
 \rho=-\frac{u_+\cdot v_+}{\|u_+\|^2}
 \simeq 6.727746119372\,10^{-6}.
```

For gas $+$ this removes the parallel part of $v_+$. For the other five the interval test gives strictly smaller residuals. Thus $`\max_\beta\|v_\beta+\rho u_\beta\|=\kappa_+`$. We want a distribution of $R$ with mean $m=\rho n$, which obeys $|m|<0.1$. The two parities of $n$ need different supports. A fixed arrangement fails to realize the desired mean in general.

Use $`S=\{-16,-14,\ldots,16\}`$ on even totals and $`S=\{-17,-15,\ldots,17\}`$ on odd totals. For $r\in S$ take

```math
 \ell_r(x)=\prod_{a\in S\setminus\{r\}}\frac{x-a}{r-a},
 \qquad P_r(m)=\mathbb E[\ell_r(m+G)],\qquad G\sim\mathcal N(0,6)
```

with variance six. Polynomial interpolation gives $\sum_r P_r(m) H(r)=\mathbb E[H(m+G)]$ for every polynomial of degree at most 16. This includes normalization. Positivity needs a separate check. Writing $P_r(m)=\sum_k b_k m^k$, rational arithmetic verifies $b_0-\sum_{k>0}|b_k|/10^k>0$ on both supports. The same coefficient bounds give $`\mathbb E|R-m|^{18}<4.93\,10^{14}`$.

For each $(n,r)$ choose **one** allowed word, for instance by putting the required ones first within each parity of blocks. Encode $n$ by summing these words with amplitudes $\sqrt{P_r(m)}$. Distinct totals have disjoint supports. Decode each word coherently to its total and an arrangement index. Conditioned on the total, rotate the arrangement space so the nine vectors

$$
 \sum_{r\in S}\sqrt{P_r(m)}(r-m)^j |r\rangle,\qquad j=0,\ldots,8,
$$

are mapped to the same nine vectors for every $n$. This is possible because their Gram matrices are the centered moments through degree 16 and agree exactly. Extend on orthogonal complements after padding the smaller space to dimension 18. Discard the arrangement space. These maps use the calibrated family, never the actual gas.

### Error of the construction

After removing the common translation $M c_\beta$, the pointer shift is

$$
 (v_\beta+\rho u_\beta)n+u_\beta(r-m).
$$

For comparison only, replace $n$ in the first term by the prior mean $\bar n$. The Gaussian overlap and orthogonality of the words bound the resulting norm error by $`\kappa_+\sqrt{\mathrm{Var}_p(n)}/(2\sigma\sqrt M)`$. Expand the remaining translation in $r-m$ through degree eight. After recovery the polynomial terms are common to every $n$ by the Gram alignment. They factor out of the target state. The projector orthogonal to the target kills that whole vector even without normalizing the polynomial approximation.

For a unit direction the Fourier generator of pointer translations has Gaussian variance $1/(4\sigma^2 M)$ in the initial packet. Use the scalar exponential Taylor remainder $|x|^9/9!$ in this representation, the eighteenth moment $17!!/(2\sigma\sqrt M)^{18}$ and orthogonality of the words. The remaining norm error is bounded by

```math
 B_M=\frac{\sqrt{4.93\,10^{14}\,17!!}}{9!}
 \left(\frac{3.51\,10^{-6}}{2\sigma\sqrt M}\right)^9
 <3\,10^{-8}(250000/M)^{9/2}.
```

Consequently $`L_M(p)\le(\kappa_+\sqrt{\mathrm{Var}_p(n)}/(2\sigma\sqrt M)+B_M)^2`$, proving the limit. The same upper argument works for a pure state with arbitrary reference vectors attached to the logical labels. The variance is bounded by $10000^2$, attained by equal mass on the extremes, which also supplies the lower test.

| Test | Limit of $M$ times loss | Optimal loss at $M=250000$ in parts per million |
|---|---:|---:|
| [R595 nominal probabilities](../Draft-R595/spectrum.py) | 0.21668032373… | 0.866713 to 0.866776 |
| Worst pure input and reference | 1.08294415177… | 4.331739 to 4.331898 |

The finite intervals use the tighter rational moment bounds in the script. A direct floating-point control constructs the rotations by QR decomposition, traces the Gaussian overlap matrix and discarded arrangement, and checks the nominal loss for all six gases. Another control evaluates both square responses on every eight-block bit string.

## 4. Adding a quadratic spatial channel to the two optical probes

There is also a joint rate result under an explicit composition assumption. Take the [carrier theorem](Carrier.md) with circulant dephasing $H_j$, quadratic phase $B_j$ and alternating angle $q_j$ satisfying its hypotheses. Add the section 3 pointers as a **separate environment conditioned on the same word**. Assume no change to either response from the presence of the other. Use the uniform Dicke encoder of the carrier theorem. This time the small-support moment code is unnecessary.

First omit the pointer shift $v_j n$. The common shift $M c_j$ is immaterial to register recovery. Gaussian overlap for the remaining shift $u_j R$ simply adds

```math
 H'_j=\frac{\|u_j\|^2}{8 M\sigma^2}\,\epsilon\epsilon^\top,\qquad
 \epsilon_i=(-1)^i
```

to $H_j$. This matrix is positive, circulant and has norm below $154.01$ independently of size. Neither $B_j$ nor $q_j$ changes. The carrier theorem gives a common recovery with some finite amplitude constant $d'$ for the enlarged norm cap. Its conclusion holds in the pointer representation because it concerns the reduced state of the register and reference. Restoring $v_j n$ changes the joint vector by at most $`\|v_j\|\sqrt{\sum p_n n^2}/(2\sigma\sqrt M)`$, by orthogonal words and Gaussian overlap. An isometric implementation of the same recovery preserves that distance. Thus

```math
 1-F_{\rm e}\le (d'+0.0001575)^2\,\frac{\sum_n p_n n^2}{M}
```

for all sufficiently large allowed sizes. The lower test of section 3 still applies because the transverse pointer is a pure factor at fixed total for gas $+$. With a nonzero variance this pins the joint optimal loss to order $1/M$. The sharp leading coefficient for the joint problem remains open.

An alternative avoids the large increase in norm cap. Traced dephasing from $`H'_j`$ is exactly averaging an extra alternating angle of Gaussian standard deviation $`\|u_j\|/(2\sigma\sqrt M)<17.55/\sqrt M`$. For the common calibration of [Carrier, section 9](Carrier.md), shifts up to half a radian retain $\cos q>0.87$ in the rotated frame. The unsplit recovery bound holds uniformly there, with the original matrix caps and this weaker cosine margin. The probability of larger shifts is less than $2\exp[-M/(8\cdot17.55^2)]$, below $2e^{-101}$ from $M=250000$ onward. Count those trials as total loss. This adds the tail probability to the first recovery infidelity before taking the square root and adding the $v_j n$ amplitude cost. No pointer measurement or angle estimate is used.

This composition controls these two specified nonlinear readings alongside the quadratic modes. It says nothing about the rest of a nonlinear field, changes in the spatial response caused by the readings, or access to local copies of all sampled values.

## 5. A sharper probe sees parity even outside the motif

A separate launch test illustrates why precision and the number of quadratures matter. Allow **any** integer word of total $n$. Take both real and imaginary parts at 125 and 375 with phases $\exp(i\pi m j/4)$, $m=1,3$. Express the unnormalized four-vector $F$ in integer level units, using the known linear tidal coefficient at launch. Let $c_i$ be the sum on sites congruent to $i$ modulo 8 and set $d_i=c_i-c_{i+4}$ for $0\le i<4$. Then $F=T d$, where column $i$ of $T$ consists of the real and imaginary parts of the two phases at $j=i$. Directly $T^\top T=2I$. Thus

$$
 S=\mathbf 1^\top T^\top F/2=\sum_{i=0}^3 d_i\equiv n\pmod2 .
$$

The coefficient vector of this linear functional is $(1,1+\sqrt 2,1,\sqrt 2-1)/2$ and has squared norm two. For a separate Gaussian pointer with independent rms error $\sigma_F$ in each of the four coordinates, compute $S_{\rm obs}$ and use a binary test with probabilities $(1\pm\cos(\pi S_{\rm obs}))/2$. Its conditional probabilities are $(1\pm(-1)^n\eta)/2$, $\eta=e^{-\pi^2\sigma_F^2}$, for **every** arrangement. In the reference projection argument, split each environment vector by the two square roots of these measurement effects. Each piece has squared norm at most its outcome probability, since register projection can only decrease that norm. Cauchy–Schwarz bounds the opposite-parity overlaps by $\sqrt{1-\eta^2}$. Hence loss is at least

$$
 2p_{\rm even}p_{\rm odd}(1-\sqrt{1-\eta^2}).
$$

For the nominal probabilities and $\sigma_F=0.1$ this exceeds 288224 parts per million. This example demands fixed resolution on the raw sum, hence resolution proportional to $1/N$ on the average. It is a different measurement from section 3.

More generally, for $D$ dividing $N$ use all nonzero harmonics of the period-$`D`$ grid. Inverting this discrete Fourier transform with zero constant coefficient gives $c_i-n/D$ on each residue class. An absolute error below $1/(2D)$ on one such value determines $n\bmod D$ by multiplying by $D$, rounding and negating. The choices $D=64$ and $25$ together give 87 independent real coordinates and determine $n\bmod 1600$. The 31 allowed totals all have distinct residues.

## 6. Scope and replay

The two-harmonic map gives a nonlinear obstruction for the entire dense motif family, including uniform Dicke states. The 17- or 18-word construction attains the optimal leading coefficient for the **separate pointer model**. Its sparse arrangement choices have no guarantee against the other spatial modes. The joint bound of section 4 instead uses all words in a fixed population sector. No physical probe, control budget, quantum gravitational dynamics or empirical noise floor follows from this calculation. The finite-time result uses classical evolutions evaluated separately. A superposition of words does not by itself specify how a spacetime is sourced.

Run **python -B mix.py** with NumPy, SciPy and the sibling R595 and R598 drafts present. The [transcript](mix.txt) reports rounded intervals, with the tests performed before display rounding. [Mix.lean](Mix.lean) uses Mathlib for 15 supporting algebraic and arithmetic identities. The interval integrations, decoder and asymptotic argument are outside that formalization.
