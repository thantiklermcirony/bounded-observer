# How much a hidden sector can change a later response

**Daniel John Murray · The Bounded Observer · R219 · Analytical draft for review**

[Guide](README.md) · [Exact shape test](Shape.md) · [Finite experiments](Windows.md)

An exact inference from a normalized response is helpful only if small coefficient errors carry information too. We give estimates uniform in the actual number of fields. The constants depend on ranges and on the chosen chart. They need not be small.

## 1 · A quantitative form of the surface test

Use [Shape §1](Shape.md). Fix $\Lambda,\gamma,C>0$. Assume $`\|M\|\le\Lambda`$, $M>0$, all $`\|\alpha_i\|\le C`$, $\gamma I\le G_i\le C^2 I$. Choose the candidate in a compact subset of the permitted coupled two-field laws with $`g_*`$ bounded away from zero. A positive uniform lower bound on the eigenvalues of the **full** mass matrix is not required. Write $\epsilon$ for the maximum discrepancy of the coefficients of $`J,J_*`$ through spatial degree eight and $\rho$ degree four.

For sufficiently small $\epsilon$ there is a two-dimensional plane with the candidate dynamics up to $O(\epsilon)$ in all projected coefficients and $O(\sqrt\epsilon)$ in all matrices coupling the plane to its orthogonal complement. These are operator norm estimates. For any bounded temporal interval and bounded spatial frequency range the bare scalar impulse responses in spatial Fourier coordinates agree to $O(\epsilon)$ uniformly. The proof also supplies the short-time bounds needed to recover the coefficients from finite records.

First, the discrepancy in $\alpha_1,G_1,\mu$ is $O(\epsilon)$ by the first two coefficients in [Shape §2](Shape.md), using the uniform nonzero size of the quadratic part of $Q_1$. We use coefficient norms truncated to spatial degree eight. Products and inversions at constant coefficient one are bounded on bounded coefficient sets. The degree-three to degree-eight comparisons in (1) there have errors $O(\epsilon)$, so the test polynomial (2) gives

$$
 \sum_{i>1} u_i^2\mathbb E P(X_i)=O(\epsilon).
$$

On the allowed compact geometry ranges one has

```math
 \mathbb E P(X_i)\ge c\big(\|\alpha_i-\alpha_{2,*}\|^2+\|G_i-G_{2,*}\|^2\big)
```

for some uniform $c>0$. Here is the local step. Parametrize $G_i=H_i^2$ by its symmetric positive square root. At the target $H$, the differential of the ellipsoid equation evaluated at $\alpha_i+H_i\omega$ is

```math
 2\omega^TH^{-1}(\delta\alpha+\delta H\,\omega).
```

If its weighted square integral vanishes, the expression vanishes on the sphere since the weight $`|X_*|^4`$ can vanish at most at one point. Odd and even parts give $\delta\alpha=0$ and $H^{-1}\delta H+\delta H H^{-1}=0$. Diagonalize $H$ to see that every entry of $\delta H$ vanishes. Thus the differential in the weighted norm has strictly positive least singular value, uniformly by compactness. Equivalently one can differentiate the smooth residual $`|X_i|^2[(X_i-\alpha_{2,*})^TG_{2,*}^{-1}(X_i-\alpha_{2,*})-1]`$. The local lower bound follows by Taylor expansion, and the global one follows by compactness and the exact surface test. Passing from $H_i$ to $G_i$ costs a bounded factor.

Consequently for $\Delta_i=Q_i-Q$ we have $`\sum u_i^2\|\Delta_i\|^2=O(\epsilon)`$.

## 2 · The plane seen by the observer

From the reciprocal identity

$$
 \frac1{Q_i}=\frac1Q-\frac{\Delta_i}{Q^2}+\frac{\Delta_i^2}{Q^2 Q_i}
$$

and (1) of [Shape](Shape.md), multiply by $Q^2$ to obtain

```math
 (W-W_*)(Q-Q^2 Q_{1,*})-\sum u_i^2\Delta_i=O(\epsilon).
```

The homogeneous term of degree six in the first bracket is nonzero. It is a product of nonzero quadratic polynomials. Its norm has a positive minimum by compactness. Since the sum has degree at most two, $`W=W_*+O(\epsilon)`$ and $\sum u_i^2\Delta_i=O(\epsilon)$. In particular $W>0$. Put $w=u/\sqrt W$. The drift matrices and matrices of principal spatial coefficients have the required bounds when compressed to the plane of $e,(0,w)$. Indeed their hidden diagonal averages have errors $O(\epsilon)$ by the preceding identity and the bound on average squared drift differences. Their off-plane columns have norm $O(\sqrt\epsilon)$ by the squared bound.

For the mass term let $Bw=mw+v$, $w^Tv=0$, $`Z=\|v\|`$, $E=\epsilon+\sqrt\epsilon Z$. With $D=Q_h^{-1}$ as before, put $r=Dw-w/Q$. The same estimates give

```math
 \|r\|=O(\sqrt\epsilon),\qquad w^Tr=O(\epsilon).
```

For vector polynomials the norm is the maximum ordinary vector norm of their coefficients. The operator coefficients of $D$ are diagonal and bounded independently of dimension. Hence

```math
 \begin{aligned}
 w^T D B D w &=m/Q^2+O(E),\\
 w^T D B D B D w &= Q^{-2}\left(m^2/Q+v^T D v\right)+O(E).
 \end{aligned}
```

For the second identity expand $BDw=(mw+v)/Q+Br$. The term with $w^TDv$ equals $r^Tv$ inside the coefficient pairing and has size $O(\sqrt\epsilon Z)$. The potentially larger term $w^TDBr$ equals $(mw+v)^Tr/Q+r^TBr$ and is also $O(E)$. All other omitted terms are bounded by $O(\epsilon+\sqrt\epsilon Z)$.

Comparing the order-three coefficients in $F=JF(\rho,0)$ now gives $`m=m_*+O(E)`$ by the nonzero fourth term of $`1/Q^2-Q_{1,*}`$. At order four we obtain (3) of [Shape](Shape.md) with error $O(E)$. The eighth moment in any fixed unit direction is bounded below by a positive constant using $G_i\ge\gamma I$. Thus

$$
 Z^2\le C_0(\epsilon+\sqrt\epsilon Z).
$$

Solving the quadratic inequality gives $Z=O(\sqrt\epsilon)$ and $E=O(\epsilon)$, also when $\epsilon=0$. This proves the block estimates, including the projected mass. Nowhere is a bound on the number of complementary fields introduced.

## 3 · Uniform response and Taylor bounds

For fixed $z$ in a bounded complex ball, write $A=\mathrm{diag}(\alpha_i\cdot z)$ and $B_z=\mathrm{diag}(z^TG_i z-(\alpha_i\cdot z)^2)$. The impulse response is the observed coordinate of the solution

$$
 y''=2Ay'+(B_z-M)y,\qquad y(0)=0,\quad y'(0)=e .
$$

Use a first-order matrix on $(y,y')$ with norm bounded uniformly on the ball. The corresponding response is one matrix element of its exponential. Decompose the generator into its blocks relative to the plane and its complement in both slots. The off-block terms are $O(\sqrt\epsilon)$. The generator with these terms removed restricts to the candidate generator up to $O(\epsilon)$ on the plane. The first variation of the observed response in the off-block direction is zero. Reflection of the complement reverses these terms while preserving the two measured vectors.

More explicitly, for each power $n$, replacing the full generator by the block version costs at most $C\epsilon n(n-1)C_1^n$ in its observed entry, by the second derivative bound for the matrix power on the intervening segment. Replacing the projected block then costs $C\epsilon n C_1^n$. The derivative bounds follow by inserting perturbations in all possible positions in the product. Norms are independent of matrix size. The same bounds up to constants hold for all spatial coefficients through degree eight by taking a fixed complex polydisc and using the coefficient formula on its boundary. Increasing $C_1$ absorbs the factors polynomial in $n$.

Two consequences follow.

- The scalar response difference is bounded by $C_2\epsilon e^{C_3 t}$ on such a ball for $t\ge0$. On $z=-ik$ this gives the claim for bounded spatial frequency. Time convolution gives the same linear dependence for a future input of bounded integrated norm on a fixed time interval within that band.
- In the normalized inverse-frequency series $p^2R(p,z)$, the difference of every $p^{-j}$ coefficient through spatial degree eight is bounded by $C_4\epsilon C_5^j$. Indeed the zeroth time coefficient of the observed impulse vanishes, and the remaining time Taylor coefficients multiplied by factorials are the matrix power entries just bounded.

For $\epsilon$ above the smallness threshold both upper estimates follow by the individual generator bounds with larger constants. This extension makes the coefficient estimates global on the stated ranges. It does not assert an approximate plane for a poor fit.

The order estimates say nothing about the absolute size of the constants in a real apparatus. In particular the proof can deteriorate for weak coupling, small spatial stiffness or insufficient calibration. It does not justify continuation of a noisy fit to unbounded frequency or arbitrarily late times.
