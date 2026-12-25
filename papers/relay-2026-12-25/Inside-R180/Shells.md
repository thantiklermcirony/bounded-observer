# What changes when every species has every spatial mode?

**R180 · Common spatial spectrum, rest calibration and the high-frequency limit**  
[Guide](README.md) · [Continuum law](Limit.md) · [Static and dynamical data](Readout.md) · [Checks](shells.py) · [Recorded output](shells.txt)

A clock can weigh the same in two model worlds when only the spatially constant modes are retained. Give every field the same additional spatial wave. **For the two assignments from R179, the clock now weighs differently at every positive bare inertia.** The distinction holds for any nonzero wave number, including a whole common list. Yet the relative contrast can tend to zero as more waves are included.

The result depends on how a hidden field acquires its frequency. Here the three old frequencies become positive rest masses. This changes the physical model. The inference does not follow from putting identical massless fields in a bigger box.

## 1. The measured quantity

Use units $\hbar=1$ with frequencies in units of $k_0=3\sqrt2/4$ and all other quantities in corresponding model units. Give every species the same spatial operator, with wave numbers $\kappa_\ell\ge0$ counted once per real oscillator including multiplicities. Write $s=\kappa^2$, $u_i=\mu_i^2$ for the squared rest mass, and
$$
 \omega_i(s)=\sqrt{s+u_i},\qquad
 \gamma_i(s)=b_i\sqrt{s+u_i}.
$$
The positive $\mu_i$ contribute to the stiffness, so the quiet classical background for the massive fields is $U_i=0$. The clocks still couple through the derivative term. Use the free clock, rest oscillator vacuum and regular low-momentum Legendre transform of R179, *Legendre* §§5–6. The observable is the curvature of the ground energy at zero clock momentum. With bare clock inertia $M>0$ and a finite retained list, this inverse effective mass is

```math
 F(M)=\mathbb E\frac{1}{M+S}
     =\int_0^\infty e^{-Mt}D(t)^{-1/2}\,dt,\qquad
 S=\tfrac12\sum_{\ell,i}\gamma_i(s_\ell) Z_{\ell i}^2,\qquad
 D(t)=\prod_{\ell,i}(1+\gamma_i(s_\ell)t).                       \tag{1}
```

The $Z_{\ell i}$ are independent standard real Gaussians. This follows because the clock kinetic term at order $p^2$ is $p^2/[2(M+\sum b_iP_{\ell i}^2)]$ and the vacuum momentum variance is $\omega_i/2$. The Laplace transform of each Gaussian square gives one factor in (1). A mass comparison needs an independently known $M$ and control of changes in other terms in the action.

The two assignments are

| Rest mass $\mu_i$ | $32 b_i$ in A | $32 b_i$ in B |
|---:|---:|---:|
| $1/2$ | 2 | 4 |
| $1$ | 4 | 1 |
| $2$ | 1 | 2 |

At $\kappa=0$ the unordered products $32 b_i\mu_i$ are $1,2,4$ in both. Every constant-shell rest measurement in (1) agrees. The separate lists of masses and couplings agree as well.

## 2. A strict comparison for any positive shell

For one shell put $x=\sqrt{s+1/4}$, $y=\sqrt{s+1}$, $z=\sqrt{s+4}$. The products in units of $1/32$ are $(2x,4y,z)$ versus $(4x,y,2z)$. The excess of the sum in B over A, in these units, is
$$
 2x-3y+z=\frac{3}{z+y}-\frac{3/2}{x+y}.
$$
It is positive exactly when $2x+y>z$. There is equality at $s=0$ and strict inequality for $s>0$, since $x/z$ and $y/z$ increase.

The sums of the squared products agree since $\sum b_i^2(s+u_i)$ agrees. The product of all three agrees as well. Consequently the first and second elementary symmetric functions are both strictly larger in B on each positive shell. For the second use $2e_2=e_1^2-\sum\gamma_i^2$. The cubic coefficient is identical. Thus $D_B(t)>D_A(t)$ for all $t>0$ as soon as any positive shell occurs. Multiplicity and any common positive weight multiplying all couplings on a given shell preserve this comparison. Hence for every $M>0$,
$$
 \boxed{F_A(M)>F_B(M)\quad\Longleftrightarrow\quad
          \text{at least one retained shell has }\kappa>0.}       \tag{2}
$$
B has the larger effective inertia. This is a comparison of two specified assignments. A single number need not identify an arbitrary spectrum.

### A finite accuracy certificate

Write $m_X=\mathbb E S_X$ for each assignment. Positivity of the coefficient differences gives $D_B-D_A\ge2(m_B-m_A)t$. Also $D_B\le e^{2m_B t}$. Rationalize the difference of inverse square roots in (1), bounding the denominator by $2D_B^{3/2}$. This yields
$$
 F_A-F_B\ge\frac{m_B-m_A}{(M+3m_B)^2}.                             \tag{3}
$$
For one shell each at $\kappa=0,1$ with multiplicity one and $M=1$,
$$
 m_B-m_A=\frac{2\sqrt5-3\sqrt2}{64},\qquad
 m_B=\frac{7+4\sqrt5+\sqrt2}{64}.
$$
Equation (3) exceeds $0.001$. The R179 ground-energy bound makes this a finite comparison. For $p=1/64$, the secant $2[E(p)-E(0)]/p^2$ estimates $F(1)$ with error at most
$$
 \max\left(\frac{p^2}{1-p^2},\frac{p^2}{32}\right)+\frac{4\varepsilon}{p^2}
 <0.00041
$$
if each energy has absolute error at most $\varepsilon=10^{-8}$. Here the lowest excitation gap is $1/2$ and $b_{\max}=1/8$. The two predicted intervals are disjoint. The required precision and the ability to prepare and compare momentum-fiber ground energies are assumptions.

## 3. What the full lists determine

At a finite cutoff, exact $F(M)$ over positive $M$ determines precisely the multiset of positive $\gamma$ with multiplicities. Indeed distinct polynomials $D$ with constant term one would give a difference of inverse square roots with a first nonzero Taylor term $c t^q$ at the origin. The difference of the transforms times $M^{q+1}$ would tend to $c q!$ as $M\to\infty$, by splitting off the exponentially small tail and integrating the Taylor expansion. The roots of $D$ then give the products. A zero coupling leaves no factor. If nested cutoff data are available, divide consecutive polynomials to extract the products of each new shell, keeping track of its spatial multiplicity.

### How many distinct shells suffice?

Let there be $n$ active species and set $a_i=b_i^2>0$. Shell measurements give the characteristic polynomial
$$
 P(Y,s)=\prod_{i=1}^n [Y-a_i(s+u_i)] .
$$
It has degree at most $n$ in $s$. Values at $n+1$ distinct shell levels determine it by interpolation. Unique factorization into monic linear factors in $Y$ then recovers every pair $(a_i,u_i)$, including repetitions. This is a sufficient count with shell resolution. The number $n$ itself follows from the number of active products on a shell of known spatial multiplicity.

If the two separate lists of $a_i$ and $u_i$ are already known among the active species, the difference of two candidate polynomials has degree at most $n-2$ in $s$ for $n\ge2$. The constant term in $Y$ is assignment-independent. In each coefficient of $Y^{n-j}$ with $1\le j\le n-1$, the leading $s^j$ term is also assignment-independent. Thus $n-1$ distinct levels suffice. For distinct assignments agreeing at $s=0$ there can be at most $n-3$ further exceptional positive levels when $n\ge3$.

**In particular the three-species phenomenon is general.** For any two different assignments of the same three positive couplings to the same three positive masses agreeing in products at zero, no positive shell can have equal product multisets. The sums of squares and triple products still agree shell by shell. Equality of the sums would force agreement of all three elementary symmetric functions, which has just been ruled out. The sum difference is continuous and therefore has one strict sign over $s>0$. This proves strict separation by any bare inertia for the cumulative list too. It places no lower bound independent of the parameters.

Even when individual shells are not accessible, two fixed distinct finite species lists can be separated by their exact mass curves at **all sufficiently large sharp spatial cutoffs**, provided the shell sequence tends to infinity. If their counts differ, polynomial degrees already separate them. Otherwise there is a power $1\le j\le n$ for which the difference of the power sums of $a_i(s+u_i)$ is a nonzero polynomial in $s$, by the elementary symmetric identities. Its highest term gives a fixed sign bounded away from zero for large $s$. Summing over successive shells eventually overwhelms the finite initial segment. This claim concerns a fixed pair of competitors. It gives no uniform cutoff for all possible unknown lists.

### Why a universal finite count fails

For **any** finite set of distinct shell levels $s_1,\ldots,s_q$ with $q\ge1$, there exist different, possibly much larger, positive species lists agreeing even on each individual shell, with identical separate lists of couplings and masses. Include zero among the levels if its products must match too.

Choose $q+2$ distinct positive numbers $v_0,\ldots,v_{q+1}$. Define $f_1(v)=1$ and $f_{j+1}(v)=s_j+v$. For each permutation $\pi$ of the indices make a species
$$
 u=v_{\pi(0)},\qquad a=\prod_{j=1}^{q+1} f_j(v_{\pi(j)}).
$$
Use even permutations for one world and odd for the other. Swapping positions 0 and $j$ reverses parity and leaves $a f_j(u)$ unchanged. This matches the list of $a$ and every observed list $a(s_j+u)$. Swapping two positions away from zero matches the masses. Yet the joint lists differ for generic positive $v$. For fixed position zero, different assignments to the other positions give different product polynomials by factorization into the distinct variable-shift factors. The constant slot holds the sole unused variable. Avoiding the finitely many accidental numerical equalities suffices. Units here are fixed before forming the products, and a common scale factor on $a$ is harmless.

The replay constructs examples with 12 species for levels $0,1$ and 60 species for levels $0,1,4$. This ambiguity concerns which measurements were made, even with perfect precision.

### An infinite list can also lose its labels

An infinite multiset of squared products **without shell labels** can agree despite different pairings. Take one common abstract spatial spectrum $s_\ell=\ell$ for $\ell=0,1,\ldots$. Here are two lists of $(a,u)$,

```math
 \begin{aligned}
 X&=((8,1),(9,2),(4,4),(6,2),(3,3)),\\
 Y&=((8,2),(9,1),(4,2),(6,3),(3,4)).
 \end{aligned}
```

The separate lists and the $s=0$ products agree. Each species contributes the tower $a(\ell+u)$. Start with the same towers $a(\ell+1)$ on both sides. The missing finite prefixes in both cases are the multiset $3,4,6,6,8,9,12$. The unlabelled infinite lists therefore match exactly. The shell at $s=1$ distinguishes them. Comparing by common spatial cutoff and comparing after discarding the spatial label are different operations. The example is a statement about lists, with no assumption that an unregulated product in (1) is measurable.

## 4. Which distinction survives a high-frequency limit?

Return to the A and B table. Assume a locally finite common spectrum tending to infinity. At each finite cutoff permit also common nonnegative shell weights $w_\ell\le1$ multiplying the couplings in (1). The sharp cutoff has weight one on retained shells. A taper changes the modeled coupling to high modes. Set
$$
 W=\sum_{\kappa_\ell>0} w_\ell\kappa_\ell,\qquad
 U=\sum_{\kappa_\ell>0} w_\ell/\kappa_\ell,\qquad
 c=\tfrac12\sum_i b_i=\frac7{64},\qquad
 \delta=\tfrac14\sum_i(b_i^B-b_i^A)u_i=\frac3{256}.
$$
Assume $W\to\infty$. All multiplicities are included. Then $m_A/W,m_B/W\to c$ by $\sqrt{\kappa^2+u}/\kappa\to1$ and local finiteness.

### Leading response

For any such sequence, even if one shell dominates, at fixed $M>0$,
$$
 F_A,F_B\to0,\qquad W(F_A-F_B)\to0 .
$$
Indeed put $t=x/W$ in (1). For each species the product over positive shells is at least $1+b_i x$, since $\omega_i\ge\kappa$. The rescaled integrands are bounded by $\prod_i(1+b_i x)^{-1/2}$, integrable here because three couplings are positive. Pair the two lists by equal $b$. Their summed absolute product difference divided by $W$ tends to zero, since frequency differences are $o(\kappa)$ at high frequencies. For each fixed $x$ the two log integrands therefore differ by $o(1)$, using the unit Lipschitz bound of $\log(1+y)$ on $y\ge0$. Dominated convergence gives the result.

A sharp condition for the standard leading constant is
$$
 W F_X(M)\longrightarrow 1/c
 \quad\Longleftrightarrow\quad
 \frac{\max_\ell w_\ell\kappa_\ell}{W}\longrightarrow0,\qquad X=A,B .   \tag{4}
$$
Use $\gamma$ below for the weighted products. The condition is equivalent to $\max\gamma/W\to0$. Then $\sum(\gamma/W)^2\to0$, and $\log(1+y)=y+O(y^2)$ gives limiting integrand $e^{-cx}$. Conversely if some $\gamma/W\ge d>0$ along a subsequence, the difference between the linear term and the logarithm is at least $dx-\log(1+dx)>0$ for $x>0$ from that term alone. The integrand is bounded below by $e^{-(M+m_X)x/W}$ everywhere and gains the factor $\exp[(dx-\log(1+dx))/2]$ on $1\le x\le2$. Its integral cannot converge to $1/c$. Thus universality of the leading constant requires a condition on mode weights, even though the pairing is erased at that order.

### The first difference

Assume the right side of (4) and $U\to\infty$. Uniformly for $M/W\to a\ge0$ with finite $a$, the limits are
$$
 W F_X(M)\to\frac{1}{a+c},\qquad
 \boxed{\frac{W^2}{U}\big(F_A(M)-F_B(M)\big)
                \longrightarrow \frac{\delta}{(a+c)^2}.}          \tag{5}
$$
The first follows as above. For the second expand $\omega_i=\kappa+u_i/(2\kappa)+O(\kappa^{-3})$ at high frequency. Thus $m_B-m_A=\delta U+o(U)$. The sum of absolute product differences paired by coupling is $O(U)$. The finite low-frequency part is harmless, and the high-frequency remainder divided by $U$ is bounded by a constant times the inverse square of the starting wave number of that tail.

Interpolate the products linearly between A and B in this coupling order. Along the interpolation, uniformly over the products $\gamma_j$,

```math
 W^2\partial_{\gamma_j}F
 =-\frac12\int_0^\infty
 \frac{x e^{-Mx/W}}{1+\gamma_j x/W}
 \prod_\ell(1+\gamma_\ell x/W)^{-1/2}\,dx
 \longrightarrow-\frac{1}{2(a+c)^2}.
```

Here the product is over all mode and species pairs. To justify the extra factor of $x$, choose $d>0$ so small that $c/(2d)>2$. Eventually all $\gamma_j/W\le d$ and their sum is at least $c$. By concavity,
$\log(1+\gamma_j x/W)\ge(\gamma_j/W)\log(1+dx)/d$.
This bounds the product by $(1+dx)^{-c/(2d)}$. The bound remains integrable with the extra $x$. On compact $x$ intervals convergence is uniform. Integrating the derivative along the interpolation proves (5) including the sign.

At fixed bare inertia the measured ratio obeys
$$
 \frac{W}{U}\frac{F_A-F_B}{F_A}\to\frac3{28},\qquad
 \frac{F_B^{-1}-F_A^{-1}}{U}\to\frac3{256}.
$$
A growing difference in effective inertias is compatible with a vanishing relative difference in the measured inverse inertias. Rescaling all couplings by $1/W$ instead of multiplying the response is another operation. Its response is exactly $W F_X(MW)$ by (1). It tends to $1/(M+c)$ under (4), erasing the pairing at leading order again.

### A three-dimensional example and a regulator check

Assume the spatial counting law $N(L)\sim C L^3$ with $C>0$, and use a sharp cutoff at $L$. Partial summation gives $W\sim3CL^4/4$, $U\sim3CL^2/2$. For example subtract $`\int_0^L N(x)\,dx`$ from $LN(L)$ for the first identity, counting positive modes only. The second follows by adding $`\int_0^L N(x)/x^2\,dx`$ to $N(L)/L$. Thus
$$
 F_X\sim\frac{256}{21 C}L^{-4},\qquad
 F_A-F_B\sim\frac{128}{49 C}L^{-6},\qquad
 L^2\frac{F_A-F_B}{F_A}\to\frac3{14}.
$$
For $`w_\ell=(1-\kappa_\ell/L)_+`$ the corresponding $W,U$ are the averages of the sharp sums over cutoff from 0 to $L$. Their leading coefficients divide by five and three respectively. The last limit changes to $5/14$. The calibrated $W/U$ limit stays $3/28$. Hence a contrast rescaled by the nominal bandwidth alone can depend on the profile. Even a known mathematical coefficient does not supply the experimental precision needed to resolve a shrinking signal.

For illustration the [replay](shells.txt) uses one zero mode and multiplicity $n^2$ at each positive integer wave number $n$, so $C=1/3$. At $L=256$ and $M=1$ the two bandwidth-scaled contrasts are about $0.21337$ and $0.35684$. After calibration the values are $0.10710$ and $0.10705$. The script uses two resolutions of a truncated quadrature for this illustration. Only the separate finite list tests and the two-shell inequalities use exact arithmetic.

## 5. What the dispersion law contributed

If the frequencies instead have the form $\omega_i(\kappa)=c_i\kappa$ with $c_i$ in the ratios $1/2,1,2$, the same assignment table gives identical products on every positive shell. Exclude the zero oscillator for this massless comparison. Every finite rest response (1) then agrees. If all species have identical dispersion, swapping couplings between identical free fields is simply relabelling. The massive example is different because the common spatial term enters **inside** the square root alongside an intrinsic species mass.

This calculation supplies conditional distinctions for a specified free clock and independent vacuum modes. It does not establish how a detector selects the shell list, how bare parameters would be matched across physical regulators, or how clocks and gravity behave in an unregulated field theory.

[Exact list checks and numerical examples](shells.py) · [Replay output](shells.txt)
