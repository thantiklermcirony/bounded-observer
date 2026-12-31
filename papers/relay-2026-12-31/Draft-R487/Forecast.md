# A fourth reading held out of the fit

**R487 · Test design for imperfect returns**

[Main theorem](Main.md) · [Internal pairing under error](Near.md) · [Lean](Forecast.lean) · [Reproduce](forecast.py) · [Output](forecast.txt)

Use the same finite model, allowing $p_0>0$. If possible, choose independently and uniformly on each trial whether **both** visits use $R$ or **both** use $R^\dagger$. Keep the hidden tick running forward. Write $y_n$ for the resulting mean escape probability. A self-inverse visit already gives this statistic. Otherwise the inverse is an extra laboratory operation. The final section handles forward-only access.

For any $1/3\le c\le1$ set $a=8c+12c^2$, $b=16c(1+c)^2$. Then
$$
\boxed{y_4\ge y_0+a(y_2-y_0)-b y_1.}
$$
At $c=1/\sqrt2$ these coefficients are $6+4\sqrt2$ and $16+12\sqrt2$. If $y_0\le0.001$, $y_1$ is within 0.001 of $(2-\sqrt2)/4$ and $y_2$ is within 0.001 of $1/2$, then **$y_4>0.9447$**. These are illustrative intervals on true probabilities. No physical data were used.

## A possible test

Choose the control, delay settings, tolerance, number of independent runs and the model before collecting data. Keep the fourth-delay answers sealed until the prediction has been computed. For four groups of $N$ independent, identically prepared trials each, the probability that any observed proportion misses its own mean by more than $e$ is at most $8\exp(-2Ne^2)$ by Hoeffding and a union bound. Radius 0.001 at joint coverage of at least 99% costs 3,342,306 trials per group under this conservative method. The worked intervals above apply when the actual confidence intervals fit inside them.

Compute a lower prediction with the lower endpoint of $y_2$ and upper endpoints of $y_0,y_1$. If the fourth upper confidence endpoint lies below it, the specified model and procedures fail the check at the stated level. A pass allows multiple implementations. Systematic gate errors, drift, dependence across trials and an unfaithful inverse all require separate controls. The [R486 passive experiment](../Draft-R486/Test.md) asks a different question.

## Derivation and sharpness

Keep $P,Q,T$ of [the main proof](Main.md). Swapping carriers fixes $J$ and commutes with $T$. Under that swap the inverse-visit protocol interchanges $P,Q$. Thus its escape probability is the original formula evaluated at $-n$. Put $M=(P+Q)/2$, $D=(P-Q)/2$ and $C=(T+T^{-1})/2$. Then

```math
\|D\|^2=y_0/2,\qquad y_n=1-\langle M,T^n M\rangle+\langle D,T^n D\rangle.
```

The symmetric part of $T^n$ is the polynomial $T_n(C)$. Let $\mu_M,\mu_D$ be the finite positive measures of squared component norms in the eigenspaces of $C$. Then $y_n-y_0$ is the integral of $1-T_n(x)$ against $\mu_M-\mu_D$. On $[-1,1]$,
$$
f(x)=1-T_4(x)-a(1-T_2(x))+b(1-x)=8(1-x)(x-c)^2(1+x+2c).
$$
Also $2b-f(x)=(1+x)[b+(1-x)(2a-8x^2)]\ge0$. Hence the gap between $y_4$ and its lower bound is $`\int f\,d\mu_M+\int(2b-f)\,d\mu_D\ge0`$.

A controlled phase flip and a register rotation by $\arccos(c)/2$ attain the bound. For a nonzero zero-delay penalty, use a hidden bit. A visit applies the phase flip when the bit is 1, then toggles the bit. Each tick also toggles it. With either direction for the visits, a pair escapes exactly for even delays. Thus $y_0=y_2=y_4=1$, $y_1=0$, also equality. Mixtures of the examples and an idle device retain equality. The coefficient on $y_0$ cannot be reduced uniformly in magnitude with the others fixed.

## If only forward visits are available

Write $k=4c(3+4c)$ and $\ell=16c^2+8c-1/(1+c)$. For the original probabilities,
$$
p_4\ge p_0+a(p_2-p_0)-b p_1+\ell p_0-k\sqrt{p_0p_2}.
$$
To check this, put $J_s=(T-T^{-1})/2$, a skew operator commuting with $C$ and satisfying $`J_s^*J_s=I-C^2`$. Since $T^2P-Q=2T(J_s M+CD)$,
$`p_2=2\|J_s M+CD\|^2`$. The forward gap $p_4-p_0-a(p_2-p_0)+bp_1$ equals the preceding averaged gap plus
$$
2\langle D,J_s q(C)M\rangle,\qquad q(x)=8x^3-(4+2a)x+b .
$$
Subtract $`2k\langle D,J_s M+CD\rangle+2\ell\|D\|^2`$. On a $C$-eigenspace the remaining diagonal coefficients are $f(x)$ and $d(x)=2b-f(x)-2kx-2\ell$. They are nonnegative, with $f(x)d(x)\ge(1-x^2)(q(x)-k)^2$. Indeed, writing $t(x)=8(x^2+cx+c^2)-(4+2a)$ gives
$$
q(x)-k=(x-c)t(x),\qquad
8(1+x+2c)d(x)=(1+x)t(x)^2+16c(k-\ell)(1-x).
$$
Here $k-\ell=4c+1/(1+c)>0$. The remaining quadratic form is positive semidefinite. Cauchy–Schwarz on the subtracted cross term proves the inequality.

The square root matters. For $c=1/\sqrt2$, write $\theta=\pi/4$. In the carrier basis let $R$ apply $H_1=e^{i\eta Z/2}$ to a hidden qubit on 1 and $H_0=XH_1$ on 0. Use Pauli $X,Z$ and $V=e^{-i\theta Z/2}$. The two branches of the singlet apply $H_1V^nH_0$ and $H_0V^nH_1$. Their normalized trace overlap gives $p_n=(1-\cos(n\theta-\eta))/2$. As $\eta$ decreases to zero through positive values, the forward gap divided by $\sqrt{p_0p_2}$ tends to $-k$ by differentiation. Consequently a correction merely proportional to $p_0$ would fail. [Numerical and interval checks](forecast.txt)
