# The mass ratio can survive a broken mirror

[Map](../README.md) · [Two rulers](../Shape/README.md) · [Kinematics](../Escape/README.md) · [Direct integration](check.py) · [Checks](results.txt)

**The height of a spectrum near each of its two ends can encode the mass ratio even when the interior peak gives the wrong answer.** The shape assumption needed here is local to the two ends. In the usual quadratic example the count rate also falls so fast at both ends that the mathematical inverse may be nearly unusable at realistic resolution.

Use [Shape](../Shape/README.md) notation. Let $M>m>0$, $q=m/M$, $u=(M^2-m^2)/(2M)$, $s=2M(E+F-u)$, and $H$ the photon count density per linear energy. Write $v=4EF-s$ and $L=u-E$. At fixed $E$ put

$$
w=T(E)-L=\frac{2E(u-E)}{M-2E},\qquad F=L+t w,\qquad 0\le t\le1.
$$

Then $s=2Mtw$ and $v=2(M-2E)(1-t)w$ identically. The flat energy measure contributes $`w\,dt`$ to the marginal. As $E$ approaches zero the entire interval shrinks to $(E,F)=(0,u)$. As $E$ approaches $u$ the interval shrinks to the swapped point $(u,0)$.

## A sixth root from two fading signals

Assume a squared amplitude $W=s^2 A(E,F)$ with $A$ exchange symmetric, continuous and strictly positive at both corners. In the interior $A$ can depend on the energy split. In particular $[1+\xi(E-F)^2/M^2]^2$ with $\xi=20$ moves the peak in the [explicit counterexample](../Shape/results.txt).

```math
H(E)=C(2M)^2 w^3 \int_0^1 t^2 A(E,L+tw)\,dt .
```

At either end the integral tends to $A(0,u)/3$ by uniform continuity near the two corners and exchange symmetry. Meanwhile $w(\epsilon)/w(u-\epsilon)\to (M-2u)/M=q^2$. Hence

$$
\boxed{\frac mM=\lim_{\epsilon\downarrow0}
\left[\frac{H(\epsilon)}{H(u-\epsilon)}\right]^{1/6}} .
$$

A common scaling of energies or overall event rate cancels. Equal-width integrated edge bins have the same limiting ratio since both leading terms integrate as the fourth power of the width. Dividing the bin width by ten thus costs roughly a factor of ten thousand in edge counts at fixed total exposure. A spread of shifts, noise, background, energy cuts, an uncertain endpoint or a detector with different responses at the two ends is a serious obstacle.

## What defeats the inference

If instead $W=s^j v^{2-j} A$ for $j=0,1,2$, the marginal acquires the extra factor $(M-2E)^{2-j}$ and a beta integral with equal endpoint limits. The low-to-high ratio becomes $q^{2j+2}$. All three count spectra still fall cubically. Measuring the power alone cannot identify which root to take. For a sum of these terms with nonnegative coefficients and the stated corner behavior, the limit $R$ is a weighted average of the three ratios with weights proportional to the high-end leading coefficients. This gives the weaker enclosure

$$
\sqrt R\le q\le R^{1/6}.
$$

These are mathematical alternatives with symmetric nonnegative on-shell weights. A local microscopic theory can constrain them further. For $q=0.4$ and the shifted peak example the correct sixth-root method gives about 0.508 at a distance 5% of the endpoint energy from either end and 0.401 at 0.05%. Using the same rule on a pure $v^2$ example tends instead to 0.737.

## Which extra record is decisive?

Even recording **both energies** does not in complete generality fix the masses. Hold $u$ fixed and choose $`2u<M'<M`$, with $m'=\sqrt{M'(M'-2u)}$. The lower limit $L$ is unchanged and $T'(E)=(u-E)/(1-2E/M')$ in the new model lies above the old upper limit. Here the prime labels the other model. Its allowed energy domain contains the original one. An unrestricted exchange-symmetric weight can be copied onto the old domain and set to zero elsewhere, adjusting normalization. Smooth weights supported strictly inside the old region suffice. This example deliberately drops the nonzero corner and full-support assumptions. Both masses and opening angles can change with the entire joint energy distribution fixed.

Measure the opening angle as well in a source rest frame. Each event then gives $s=2EF(1-\cos\vartheta)$ and

$$
E+F=u+\frac{s}{2M}.
$$

Two events with distinct $s$ fix the slope and intercept, hence both masses, without a model for the emission weight. The mass ratio again survives a shared energy rescaling if the rest-frame angles are known. Further events test the line. Distinguish this paired-event measurement from the two horizontal rulers applied to a population of individually recorded photons.
