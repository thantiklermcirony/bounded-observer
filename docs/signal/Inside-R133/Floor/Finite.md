[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R133/Floor/Finite.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# The cost of a limit that a reader cannot reach

[Theorem](README.md) · [Calculations](../../../../papers/signal-2026-12-25/Inside-R133/Floor/check.py) · [Output](../../../../papers/signal-2026-12-25/Inside-R133/Floor/check.txt)

Work on integer labels with the shift $U|j\rangle=|j+1\rangle$ and diagonal target charge $K|j\rangle=F_j|j\rangle$. The charge increase after normalization is

$$
\Delta_j(b)=
\frac{G_j-4\sum_{n\ge1}|c_{2n}(b)|^2 A_{2n}(j)}{1+2b^2}.
$$

Positive means that a first unread record adds charge. Negative means that the sign postulate fails.

## A wrong law passes every test above a fixed blur

Consider the nonnegative, nonquadratic ladder
$$
F_j=j^2+\delta(1-(-1)^j),\qquad 0<\delta<1/2.
$$
Here $G_j=1+2\delta(-1)^j>0$. All the even steps used in the Fourier sum are blind to the alternating perturbation. Their contribution is precisely the quadratic one, $2\langle |w_b'|^2\rangle$. Thus

$$
\Delta_j(b)=
\frac{2b(\sqrt{1+b^2}-b)+2\delta(-1)^j}{1+2b^2}.
$$

For the integral, subtract $2\langle |w_b'|^2\rangle$ from one and use $\langle(b^2+\cos^2 s)^{-1}\rangle=1/(b\sqrt{1+b^2})$, obtained by the tangent substitution on a quadrant.

The mark **passes at every translate** exactly when

```math
b\ge b_*=\frac{\delta}{\sqrt{1-2\delta}}.
```

The expression $b(\sqrt{1+b^2}-b)=1/(\sqrt{1+1/b^2}+1)$ is increasing. At any nonzero minimum blur some positive perturbation therefore survives every available sign test, even with zero statistical error. For this diagonal model the averaged sign inequality on basis launches extends to all finite-support launches by averaging their translates with the squared amplitudes. It extends by truncation to launches of finite second moment.

For $\delta=0.1$, all blurs down to $0.12$ miss the failure. At $0.05$ every odd site breaks the rule. Other tests, such as comparing nearby charge gaps, can reveal it without reaching this blur. This impossibility concerns certification from just the sign tests.

## Eight labels give a strict counterexample with no limiting operation

Use an eight-site ring. Label charges from site zero onward by
$$
(0,1,16,16,16,16,16,1).
$$
Pair each target with its complement to 16, as in R132. On the matched labels let $U$ be the cyclic shift, identity elsewhere. Every function of this mark commutes with the full charge. The filter can be completed to a binary measurement by the complementary square root in the same algebra. The memory is degenerate. All charge changes below have an equal and opposite supply change.

At site zero the ordinary first mark costs $+1$. The sharp local growth is quartic through distance two. Set $b=1/4$. Write $a_l=w_b(t+l\pi/4)$ for the eight eigenphases. The amplitude of $W_t|0\rangle$ at site 2 is, up to conjugation,
$$
\frac{a_0-a_2+i(a_3-a_1)}4.
$$
Here $a_0-a_2=\cos(2t)/(a_0+a_2)$ and $a_3-a_1=\sin(2t)/(a_3+a_1)$. Both denominators are at most $\sqrt{2+4b^2}=3/2$ by Cauchy–Schwarz. The squared amplitude is at least $1/36$. Site 6 has the same squared amplitude. The input energy before normalization is at least $32/36$, whereas the output energy is exactly $1/2$. The common squared norm is $1/2+b^2=9/16$. Hence

$$
\Delta_0(b)\le-56/81
$$

**at every offset**. A single offset suffices here. This is a finite possible physical model and an explicit disproof of automatic first-record positivity. We have supplied the energies, the reversible shift, coherent controls, state preparation and fresh memories. The result is not an experimental measurement. A competing unbounded quadratic ladder would give positive change for this blur, but implements different boundary conditions. The sign test at one setting does not certify a dispersion law.

The reading has different **distributions** before and after. Comparing the output of an arbitrary nonlinear meter in place of the energy mean is generally invalid. [Exchange](../Swap/README.md) explains when the mean can be tested inside a closed shell.
