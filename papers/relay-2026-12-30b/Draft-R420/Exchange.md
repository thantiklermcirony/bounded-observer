# Can a second copy supply the bias?

**Daniel John Murray · Bounded Observer R420 · 30 December 2026 · Internal mathematical draft for review**

[Guide](README.md) · [R418 static bias](../Draft-R418/Static.md) · [R419 varying preparations](../Draft-R419/Single.md) · [Calculation](exchange.py) · [Output](exchange.txt)

**Yes, if the two copies have different absolute drift rates.** Suppress the free motion of one copy, let the other evolve and couple them by a fixed exchange. The fourth derivative of their joint return sees the signed third moment. Higher derivatives reveal every subsequent odd moment by the same mechanism. Let both copies evolve identically and the exchange becomes invisible to this test.

The conclusion is about recovering information. The exchange dynamics give different return probabilities from a projector bias. They remove the need to synthesize a new interaction for each prepared ray.

## 1. One experiment, two exchange strengths

Use a finite Hermitian $H$, a repeatable pure source $\psi$ and a fixed identification of the two copies. Define
$$
 S(x\otimes y)=y\otimes x,\qquad
 K_g=aH\otimes I+bI\otimes H+gS,\qquad
 C_g(t)=|\langle\psi\otimes\psi,e^{-itK_g}\psi\otimes\psi\rangle|^2 .
$$
All parameters are real and calibrated. Keep $K_g$ constant throughout each wait. For $a=1,b=0$ take one run type with $g=0$ and one with $g\ne0$. More generally, **any two distinct strengths** work at fixed $|a|\ne|b|$. Either setting can be run first.

**Theorem.** For $|a|\ne|b|$ the two exact probability curves determine the spectral measure of $H$ seen by $\psi$ up to translation. For at most $m\ge2$ distinct visible energies, derivatives at zero through order $2m$ suffice. This order is sharp for derivative data. When $|a|=|b|$, even all strengths and times can fail to distinguish different measures.

The source supplies two identical pure preparations per trial. No operation copies an arbitrary unknown input. A projection onto the initial pair, or an equivalent preparation reversal and binary test, is still required. Knowing the state vector numerically is unnecessary if this physical test is available. Supplying that test for an unknown preparation is a separate problem. The exchange commutes with the additive bare energy $H\otimes I+I\otimes H$. Supplying a different generator for the wait remains a physical assumption. A copy with zero free drift still participates in the exchange.

## 2. Why the odd moments survive

Subtract the single-copy mean energy, which changes $K_g$ only by a scalar. Write $X,Y$ for independent draws from this centered measure with moments $\mu_j$, so $\mu_0=1,\mu_1=0$. Put $A=aX+bY$ and $A'=aY+bX$. In the weighted energy representation the initial pair is the constant function one, the independent terms multiply by $A$, and $S$ interchanges $X,Y$. This follows by using the normalized projections of $\psi$ into the occupied eigenspaces on each side. Degenerate and invisible directions outside that product span play no role.

For the centered generator use $A+g(S-I)$ with moments $\nu_j$. For even $r$,
$$
 L_r(g)=(-1)^{r/2}C_g^{(r)}(0)
       =\sum_{j=0}^r(-1)^j\binom rj\nu_j\nu_{r-j}.
$$
Multiplication of the amplitude and its conjugate gives the identity. The end terms give $2\nu_r$ and $\nu_1=0$. In particular $L_2=2(a^2+b^2)\mu_2$.

For even $r\ge4$ define
$$
 D_r=r(a^{r-1}+b^{r-1})-2\sum_{j=0}^{r-1}a^j b^{r-1-j}.
$$
Then
$$
 \boxed{L_r(g)/2=(a^r+b^r)\mu_r-gD_r\mu_{r-1}
          +F_r(g;\mu_0,\ldots,\mu_{r-2}).} \tag{1}
$$
To see this, the term without exchange is $\mathbb E A^r$. The cross terms containing a power $r-1$ vanish by centering. A single insertion of $g(S-I)$ gives the sum of

```math
 g\,\mathbb E\left[A^j(A')^{r-1-j}-A^{r-1}\right],\qquad 0\le j<r .
```

Its pure powers $X^{r-1},Y^{r-1}$ give the stated coefficient. Two or more insertions leave at most $r-2$ powers of energy. This also bounds the needed moments in the interior terms of $L_r$. For a direct evaluation of $F_r$, put the two still unknown moments equal to zero, iterate $f\mapsto Af+g(f(Y,X)-f(X,Y))$ starting at one and replace $X^iY^j$ by $\mu_i\mu_j$ when taking expectations.

Put $s=(a+b)/2$ and $d=(a-b)/2$. Expanding the finite sum gives
$$
 D_r=2r\sum_{j=1}^{r/2-1}\frac{2j}{2j+1}
      \binom{r-1}{2j}s^{r-1-2j}d^{2j}.
$$
All exponents of $s$ are positive odd integers. Hence $D_r$ is nonzero precisely when $|a|\ne|b|$. Subtraction between the two strengths after removing $F_r$ recovers $\mu_{r-1}$, then (1) gives $\mu_r$. At $a=1,b=0$ we have $D_r=r-2$.

**At fourth order** the exact difference from zero exchange is
$$
 L_4(g)-L_4(0)=-4g(a+b)(a-b)^2\mu_3+4g^2(a-b)^2\mu_2 .
$$
Indeed $(S-I)$ kills the initial vector and $(S-I)^2=2(I-S)$. At $a=1,b=0$ the centered fourth moment becomes $\mu_4-2g\mu_3+2g^2\mu_2$. The projector experiment gives only $g^2\mu_2$ in the last term. Treating the two experiments as exactly the same dynamics would bias the inferred skewness.

## 3. What fixes the last derivative?

Moments through $2m-1$ suffice among measures on at most $m$ points by applying a Vandermonde matrix to the union of two candidate supports. Without an initial size bound, increase the order until the first singular Hankel matrix $`(\mu_{i+j})_{i,j=0}^m`$ appears. A kernel vector gives a nonzero polynomial of zero expected square. Every compatible positive measure lies on its real zeros. At the first singular index the actual measure has $m$ distinct atoms, and their masses follow by interpolation. A variance of zero already identifies a deterministic energy up to translation. This stopping test uses exact arithmetic.

For sharpness use the [R418 chain](../Draft-R418/Static.md) with $m$ sites, nonzero real consecutive couplings $w_1,\ldots,w_{m-1}$ and all diagonal entries zero except the last, $+c$ or $-c$ with $c\ne0$. Start at the first site. Successive powers reach each new site with nonzero coefficient, giving $m$ visible energies. The earliest walk that can use the last site's diagonal and return has length $2m-1$. Its moment difference is $2c\prod_j w_j^2$. Alternating site signs conjugate one chain into the negative of the other, so all even moments agree. Equation (1) gives identical lower derivatives at every strength. At $r=2m$ the absolute difference is
$$
 4|gcD_{2m}|\prod_j w_j^2 .
$$
This proves sharpness for nonzero exchange and unequal absolute rates. A finite number of trials cannot certify an exact zero derivative.

## 4. When exchange hides the answer

If $a=b$, the drift commutes with $S$ and the input belongs to the symmetric subspace. Exchange contributes only a phase, giving
$$
 C_g(t)=|\langle\psi,e^{-iatH}\psi\rangle|^4
$$
at every strength. For $a=-b$ restrict the evolution to a pair of energies $X,Y$ and their swapped order. On their symmetric combination the return amplitude is

```math
 \cos(\omega t)-ig\,\frac{\sin(\omega t)}{\omega},
 \qquad \omega^2=g^2+a^2(X-Y)^2 ,
```

with the continuous value at zero. This follows by squaring the two-by-two generator. Averaging over ordered pairs gives the full amplitude, including equal energies. Again only the distribution of gaps enters.

Take the two uniform lists $(0,1,4,10,12,17)$ and $(0,1,8,11,13,17)$ from [R417](../Draft-R417/Echo.md). Their multisets of signed differences coincide. The adjacent spacings are respectively $(1,3,6,2,5)$ and $(1,7,3,2,4)$. No translation or reflection identifies them. Both excluded rate choices therefore miss the arrangement of gaps. With $(a,b,g)=(1,0,1)$ the first list's fourth derivative minus the second's is $-360$.

## 5. If the observer has only one nonzero exchange strength

There is a second route if the preparation can be varied coherently. Take $a=1,b=0$ and fix $g\ne0$. For the probe family $Jx$ of [R419](../Draft-R419/Single.md), each launch now uses two copies of $Jx$. **If $J^\dagger HJ$ is nonscalar, one and the same static $K_g$ works for all preparations.** The seven-ray reconstruction in R419 still recovers the compressed spectral weights up to translation, with sufficient derivative order $2r+4$ for at most $r\ge2$ visible energies per queried ray. This statement requires the coherent preparation and joint return test for each ray. It makes no assertion of one-strength recovery from an isolated ray.

Here are the changes needed in the proof. Use the uncentered single-copy moments $a_j$ of a ray, $m=a_1,n=a_2$, and the uncentered moments $b_j$ of the exchanged pair. On each circle $a_j$ is affine in the sine and cosine. The fourth-derivative formula differs from the projector version by $2g^2(n-m^2)$ in $L_4$ and therefore has unchanged third harmonic. Initial calibration is identical. To check all higher orders, set
$$
 F_0(z)=1,\qquad F_p(z)=\sum_{j\ge0}\binom{j+p-1}{p-1}a_jz^j\quad(p\ge1).
$$
Expanding the inverse of $I-zK_g$ on a pair of energies gives
$$
 \sum_j b_j z^j
 =\sum_{p\ge0}(gz)^{2p}F_{p+1}F_p
   +\sum_{p\ge0}(gz)^{2p+1}F_{p+1}^2 .
$$
Indeed the scalar integrand before averaging is $(1-zY+gz)/[(1-zX)(1-zY)-g^2z^2]$. Thus every $b_j$ has harmonic degree at most two. Its first terms are
$$
 b_j=a_j+g\sum_{i+l=j-1}a_i a_l
          +g^2\sum_{i+l=j-2}(i+1)a_i a_l+\cdots .
$$

Use the notation of R419 section 3. Two raw lists agree through $k-1$ for odd $k\ge3$. Write $A=k+1$, $\ell=A+4$, $`u=[m]_1\ne0`$, $`v=[n]_1`$, $R_s=\Delta L_s/2$. The $g$ term above agrees with the projector case. Once $R_A=0$ we again have $\Delta a_k=c$ constant and $\Delta a_{k+1}=c(A m+(A-2)g)$. The top harmonic table through row 3 is unchanged. Setting $`[R_{A+2}]_2=0`$ therefore gives

```math
 x_*=[\Delta b_{k+2}]_1=c\left(\tfrac12 A(A+1)v+hgu\right),
 \qquad h=\frac{2A}{A+2}+\frac{5A(A+1)}6 .
```

In row 4 replace the two second harmonics by

```math
 [b_4]_2=2guv+2g^2u^2,\qquad
 [\Delta b_{k+4}]_2=2gux_*+2gAcuv+(A^2-A-4)g^2cu^2 .
```

For the second identity the $g$ term contributes $`2g u[\Delta a_{k+2}]_1+2gAcuv`$ and the $g^2$ term contributes $(k+4)Ag^2cu^2$. Higher exchange powers can only pair $\Delta a_{k+1}$ with a constant or $\Delta a_k$ with an affine term. Both third harmonics in row 5 are zero. The extra products at $k=3,5$ have the same lower degree bounds as in R419.

Consequently $`[R_\ell]_3=cg^2u^3K_{\rm ex}`$, with the mixed $u^2v$ coefficient still zero and

```math
 \begin{aligned}
 K_{\rm ex}
 &=-\ell(2h+A^2-A-4)+4A\binom\ell2-h\binom\ell3+2A\binom\ell4\\
 &=-\frac{\ell}{18(A+2)}
 (y^5+18y^4+145y^3+504y^2+628y),\qquad y=A-2>0 .
 \end{aligned}
```

This coefficient is nonzero. Use the exchange moment series for trial predictions and $K_{\rm ex}$ in the last division of the [R419 decoder](../Draft-R419/Single.md). Its remaining steps, including the passage from moments to spectral weights, apply unchanged.

The [exact checks](exchange.py) compare the two-strength decoder with direct pair evolution, test the sharp derivative threshold on finite chains, compare the equal-gap lists and independently evaluate the modified one-strength coefficient. The one-strength decoder also recovers all moments through order $2m$ on five synthetic circles with weights affine in $\cos\theta$ and $m=2,\ldots,6$ energies. The general complex-circle conclusion rests on the written proof. [Transcript](exchange.txt). No hardware test or noise guarantee is claimed.
