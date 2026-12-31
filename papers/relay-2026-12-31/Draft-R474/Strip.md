# Can the earlier two fields mark a stationary bit?

**R474 · [Guide](README.md) · [Stationary bands](strip.py) · [Finite calculation](finite.py)**

The [R473 pair](../Draft-R473/Turns.md) has a known strip with 128 phase increments of equal size. One profile makes a complete turn. The other reverses after 64 increments. Every local unsigned loop cost agrees. The older comparison gave a reader a new choice at every query. Here a prepared packet and a fixed coupling carry out the comparison without that sequence of decisions.

## 1. A different experiment from the five cells

Take $N=1920$ sites, the initial phase $-\pi/2$, and the start of the strip at $z=896$. Put
$$
 \phi_{896+j}=-\pi/2+2\pi f(j)/128,\qquad 0\le j\le128,
$$
with $f(j)=j$ for the full turn and $f(j)=\min(j,128-j)$ for the reversal. Elsewhere keep the initial phase. Multiplication by $e^{i\phi_z}$ defines $T_4$. For now use $T_1=T_2=I$.

One stationary two-state register starts in state zero. Modify $T_3$ so that crossing from 855 to 856 flips this bit, as does the inverse crossing. The location is 40 steps before the strip. This apparatus has **one specially placed bond**. The source field is fixed. It differs from the translation-invariant three-state tape of [Main](Main.md).

Start the carrier to the left of the bond, away from the ring seam. Advancing by one on a double ring of length $2N$ represents the exact joint motion. For lifted coordinate $x$ the physical site is $x\bmod N$ and the bit is one precisely when $`(x-856)\bmod 2N<N`$. The field repeats identically on the two sheets. A transmitted packet leaves a different answer from a reflected packet. Even after a circuit of the ring the lifted description is valid. A return crossing can undo the answer.

## 2. Why these profiles separate

In the [transfer notation](Resonance.md), the lead has $B=2,d=-s$, where $s=\pm1$. At $E=\sqrt3$, $\cos k=3/4$. Put
$$
 u=E-s,\quad v=E+s,\quad X=(4-E^2)/2,\quad Y=\sqrt{uv-X^2}.
$$
The right-moving transfer vector in the lead is $(1,(X+iY)/u)^t$. The speed is positive on the band used below since the lead relation is $E^2=6-4\cos k$. If the product of the 127 interior transfers is $`\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)/D`$ with common positive denominator $D$, define
$$
 K=u(d-a)-2Xb,\qquad J=u(uc+vb)+XK .
$$
Conjugating by the matrix of this lead vector and its conjugate gives
$$
 |\beta|^2=(J^2+Y^2K^2)/(4u^2Y^2D^2),\qquad
 \mathcal T=1/(1+|\beta|^2).
$$
For either spin sector, the [integer interval calculation](strip.txt) encloses the entire band $|E-\sqrt3|\le1/50$. It gives
$$
 \mathcal T_{\rm full}<10^{-14},\qquad 1-\mathcal T_{\rm reversal}<1/101.
$$
Thus the stationary test succeeds with better than 99.5% accuracy for this pair at equal priors. In the full turn the local phase crosses $\pi$, where the chosen energy is below the local propagating band. In the reversal the phase stays between $-\pi/2$ and $\pi/2$. This explains the design. The stated numerical bounds use the full products, not an inference from local dispersion alone.

[strip.py](strip.py) encloses the increment by five successive half angles from $\pi/2$. All subsequent interval operations round outwards with 384 binary places. The transfer numerator entries are formed as polynomials in $E-\sqrt3$ before bounding their values on subintervals. It checks coverage of a dyadic superset of the entire band. This avoids treating a grid of selected energies as a proof about the intervening values.

## 3. Finite ring and finite-width packet

[The independent time evolution](Finite.md) gives a finite arm of the experiment. It uses the same incident preparation for both profiles and reads only the one bit. Declare a full turn on zero and reversal on one. At any one tick from 13,644 through 13,772 the probability of a correct answer exceeds **99.8683% on the full turn** and **99.3338% on the reversal**. These bounds count the entire wave, including the unobserved portion still in the apparatus. They do not assume that the input has exact spectral support in the certified band.

## 4. A three-dimensional compatibility result and its cost

The one-dimensional calculation alone has no four-link index. To recover the [earlier finite field](../Draft-R473/Field.md), use the two transverse shifts of its strip version on an even $L$ by $L$ torus, with the boundary phase on $T_1$ and ordinary $T_2$. Keep $N=1920$ independently of $L$. The index proof there allows two independent uniform pair sizes $L^2,N\ge64$ after deforming the spacings. The commutator estimate also works at the two chosen lengths. Thus the original spatial field has $|\nu|=1$ or zero according to the profile. The full-turn and reversing fields are on the same geometry.

Let the same bit couple to every crossing of the marked plane. In its $X$ eigenbasis the link actions have twists $+1$ and $-1$. Each twist can be reached continuously without changing the loop costs or closing the gap. Hence the overlap index on the register including this bit is twice the original. This conclusion concerns $K=\chi(3I-\sum D_j)$, while propagation uses $H=\chi(4I-\sum D_j)/8$. These two operators share the transports. A single bit does not in general measure an arbitrary index. It distinguishes two promised fields whose indices are already calculated.

The transverse packet is a product of normalized Dirichlet sines on $B$ consecutive sites in each axis, away from the boundary edge. Explicitly $g(j)=\sqrt{2/(B+1)}\sin(\pi j/(B+1))$ for $1\le j\le B$, zero outside. Each transverse shift or its inverse changes this profile by norm at most $\pi/(B+1)$, since the squared difference is $2-2\cos(\pi/(B+1))$. Take the product with the **physical** one-dimensional packet, including all routes, at launch. The comparison dynamics with identity transverse shifts preserves the transverse profile. The two changed routes are orthogonal, and $W$ has factor $1/\sqrt2$ multiplying the change in $S$. Telescoping for $t$ ticks therefore costs at most

```math
 \|(W_{\rm spatial}^t-W_{\rm line}^t)\Psi\|
 \le t\pi/(\sqrt2(B+1)).
```

No support restriction on the actual spatial motion is used in this bound.

For $B=2^{21}$ and $L=B+2$, this is less than 0.0147 up to tick 13,772. The larger line failure amplitude is below $\sqrt{0.0067}<0.082$. Even after adding 0.0147, the success in the spatial system exceeds 99% for both promised profiles. This very large system is an analytic existence bound. It was not allocated or simulated in full.

**Locality price.** A bit coupled across an entire plane is an extended detector. It can be represented with local link flips by putting a two-state memory on each marked edge. Restrict to the two-dimensional code spanned by the products with all memories in the same $X$ eigenstate. A single edge flip has the same action throughout the code. A coherent equal superposition of the two products gives logical zero, and an opposite relative sign gives logical one. The answer is the product of the physical $Z$ readings. This requires a specially correlated initial plane and collective comparison of its records. The index statement for this version is confined to the invariant code. The three-dimensional result supplies no free, point-local preparation or readout of this code.
