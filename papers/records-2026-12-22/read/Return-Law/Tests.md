[All studies](../../ORDER.md) · [Original source](../../collection/Return-Law/Tests.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How to detect a false reset

[Guide](README.md) · [Return proof](Return.md) · [Real geometric argument](Geometry.md) · [Calculation](../../collection/Return-Law/returnlaw.py) · [Output](../../collection/Return-Law/returnlaw.txt)

## 1. Two quantities in place of an entire matrix

Use a receiving direction $b$ normalized to one at launch. For the symmetric kinetic law define

```math
 g_1=b^T M_*^{-1} b,\qquad g_2=b^T M_* b .
```

One measures the inverse kinetic response of the selected channel. For instance the sum of squared direct responses to a complete unit input basis gives $g_1$ after removal of the common propagation factor. The second is twice the calibrated local kinetic energy of unit velocity along $b$ at zero gradient in the same units. They are not scalar reciprocals in general. The measurement of $g_2$ requires independent access to the energy or the kinetic matrix. A single sign bit cannot supply either calibration.

For $`x=C_* b`$ and $`y=C_*^{-T} b`$ their overlap is one. Thus
$$
 \boxed{g_1+g_2-2=|x-y|^2\ge0 .}
$$
These two measurements suffice to test exact return of the selected direction. There is no requirement to restore every hidden channel. Conversely measuring only $g_1$ can be deceptive. For the [open shear path](../Area-Detector/Transfer.md),

```math
 C=Q(s/2)\begin{pmatrix}1&s\\0&1\end{pmatrix},\quad b=e_1 .
```

Here $g_1=1$ throughout. At $s=\pi$ one sees a perfect quarter turn and the same first gain, yet $g_2=1+\pi^2=10.8696\ldots$. Reading just the one gain would appear to violate the closed threshold by a factor of nearly 49 in area.

## 2. Finite tolerances

Let $\epsilon$ be an established upper confidence bound for $g_1+g_2-2$ including systematic calibration errors. Put $r=\mathrm{arsinh}(\sqrt\epsilon/2)$. The [reciprocal trajectory argument](Geometry.md) gives
$$
 \angle(b,x)\ \le\ 
 \sqrt{\pi^2+(\ell+r)^2}-\pi+\arctan(\sinh r).
$$
Indeed the descending leg loses at most $r$ of its cost, and the angle between the half-sum and $x$ is at most $\arcsin(\tanh r)=\arctan(\sinh r)$. The inequality holds even if the two gains are individually far from their nominal values, though it may then give no useful restriction. Use the sine after clipping the angle at $\pi/2$ for a normalized cross response. This bound requires no estimate of the number of fields.

Take the same flat-approximation budget $S=2\pi$ as [chapter 24 §6](../Area-Detector/Transfer.md), so $\ell\le\pi$. If both quadratic readings are at most 1.001, the angle is at most 76.747° and normalized cross amplitude below 0.97337. A deliberately conservative certificate uses $r\le\sqrt{0.002}/2<0.02237$ and $\arctan(\sinh r)\le0.02237$. It gives amplitude below 0.9735. Allow the same finite packet margin 0.00301 as in that chapter, including its shape, spacing and derivative premises. The normalized amplitude is then below **0.977**. A reading of at least **0.982** with total absolute measurement error at most 0.005 would contradict the joint assumptions. Measurement uncertainty in the area budget must either be negligible within this margin or be included in the upper value of $S$.

For piecewise smooth continuous $M$, the potential in the parallel frame of chapter 24 may have atoms at changes of slope. Specifically with $L=U^{-1}$ and $H=L'L^{-1}$ in ordinary time it is $dH+H^2dt$. The transformed displacement is continuous at each kink and its velocity jumps by $\Delta H$ times that displacement. Include every $`\|\Delta H\|`$ in the total variation budget in addition to the smooth integral. The successive cone estimate still has the factorial bound because two insertions at exactly the same time vanish by the zero-displacement initial condition of the retarded sine kernel. Ordered distinct times have mass at most the total mass to the corresponding power divided by the factorial. A many-step path may fail the prescribed budget. The table of ideal step costs in [Return](Return.md) does not guarantee the finite-packet margin for such paths.

## 3. A handed receiver needs both signs

With a handed term use [BothWays](BothWays.md), $M(0)=I$, $B(0)=0$. At the endpoint put $e_\pm=E_\pm(0)b/\sqrt2$ and

```math
 g_\pm=e_\pm^T\mathcal M e_\pm
      =1+\tfrac12\|M^{-1/2}((M-I)b\mp B b)\|^2 .
```

This follows by completing the square. Since $\eta e_\pm=\mp e_\pm$ and $\mathcal M^{-1}=\eta\mathcal M\eta$, the inverse test on exactly the same doubled vector just repeats its gain. Both readings can be one despite a large error in the ordinary field. Checking $g_+=g_-=1$ is equivalent to checking $Mb=b$ and $Bb=0$. This restores precisely the needed column without measuring all the hidden couplings.

**Explicit failure.** With $b=(1,0)^T$, $u=s/2$, use

```math
 M=\begin{pmatrix}1&u\\u&1+u^2\end{pmatrix},\quad
 B=\begin{pmatrix}0&-u\\u&0\end{pmatrix},\quad
 U_+=\begin{pmatrix}1&-u\\0&1\end{pmatrix}.
```

The normalized speed is one, the transport equation holds and $g_+=1$ throughout. But $g_-=1+2u^2$ and the ordinary row has direction $(1,-u)/\sqrt{1+u^2}$. At $s=2$ its cross amplitude is $1/\sqrt2$.

**Finite tolerances for the ordinary front.** Write $x=\mathcal U^T e_+$ in the initial plus and minus frame as $(p,q)$, and put $z=U_+^T b$. The reciprocal vector is $(p,-q)$ since $\mathcal U$ preserves $\eta$. The embedding equation in BothWays gives
$$
 p=U_+^T(b+Mb+Bb)/2,\qquad q=U_-^T(b-Mb+Bb)/2.
$$
Since $U_\pm U_\pm^T=M^{-1}$, we have $`\|q\|^2=(g_+-1)/2`$, $`\|p\|^2=1+\|q\|^2`$ and $`\|p-z\|^2=(g_--1)/2`$. Use the half-sum direction in [Geometry](Geometry.md) with $`r=\mathrm{arsinh}\|q\|`$. When $`\|p-z\|<\|p\|`$, the triangle tangent to the ball about $p$ yields
$$
 \angle(b,z)\le\sqrt{\pi^2+(\ell+r)^2}-\pi+
 \arcsin\sqrt{\frac{g_--1}{g_++1}} .
$$
Swap the signs for reverse propagation. For $g_\pm\le1.001$ both $r$ and the final correction are below $0.02237$ radians. At $S=2\pi$ the same conservative **direct-front** ceiling 0.9735 applies. A finite packet with a handed interaction needs its own tail estimate before using the packet threshold in §2.

## 4. What the tests actually check

[returnlaw.py](../../collection/Return-Law/returnlaw.py) constructs products of 4 to 500 symmetric positive matrices with a right-angle endpoint. It separately generates five random symmetric steps in each of six dimensions, followed by a positive left polar correction restoring the entire kinetic form. For this numerical test the sequence has six factors and the dimensions are 2, 3, 5, 10, 20 and 32. It evaluates [the gap series](Return.md) through index 8,192 by multiplying exponentials with imaginary parameters. The discarded contribution above $N\ge2$ is at most $8.1\ell^2/(\pi^3 N)$. Indeed for $j\ge3$, $j^2/(j^2-1)\le9/8$ and $j^2/(j^2-4)\le9/5$, while the sample defect is at most two. This is a numerical cross-check of a proved identity, not laboratory evidence or simulation of an actual imaginary coupling.

[geometry.py](../../collection/Return-Law/geometry.py) checks the real-variable construction, finite sensitivity ceiling and approximate returns separately. [bothways.py](../../collection/Return-Law/bothways.py) recovers the symmetric and antisymmetric couplings of the four-field example and reintegrates the two directional equations. [cost.py](../../collection/Return-Law/cost.py) checks conservative finite-error arithmetic and the energy balance in [ClockCost](ClockCost.md). In a physical comparison, ruling out the joint premises would still leave open whether the material law, the timing, the energy condition or the inferred geometry failed.
