# Five forward calls without free branch preparation

**R577 · Exact reference test against the eight isospectral alternatives**  
[Nine hypotheses and lower bound](Nine.md) · [Three-tick instrument](Internal.md) · [Checks](five.py) · [Transcript](five.txt)

The six-call reference test in section 2 of [Nine](Nine.md) can save one call by moving its final detector. Keep the original first launch. Replace the first call of the **second** round by known operations, and count arrival one site behind the stored origin in the direction indicated by the outgoing spin. This reaches the five-call lower bound for the binary decision. It gives a single acceptance bit. Label identification is a separate task.

## The replacement

Write $R=\exp(\mathrm i xX)$ on spin at a ring frequency $x=0,\pm2\pi/3$. On the ring this means displacement by $s$ on the spin line $X=s$ and $R^3=I$. Suppress the conserved record. In computational branch order, the signed tick $B_D$ and the available lower-branch correction $L$ are

```math
 B_D=\begin{pmatrix}0&RY\\YR&0\end{pmatrix} C_D,\qquad
 L=\mathrm{diag}(I,R^{-1}).
```

Use the same $J$ as in Nine, reflection about the stored site $o$ together with $Y$ on spin. On a launch at $o$ the reflection fixes the site. The plus branch makes $C_D$ act trivially there. In each frequency, suppressing the common Fourier weight of the launch, one therefore has

```math
 B_D|+\rangle\psi=\frac1{\sqrt2}
 \begin{pmatrix}RY\psi\\R^{-1}Y\psi\end{pmatrix},
 \qquad
 L^2J|+\rangle\psi=\frac1{\sqrt2}
 \begin{pmatrix}Y\psi\\RY\psi\end{pmatrix}.
```

Thus $G=L^2J$ reproduces the first signed output up to the common displacement $R^{-1}$ acting on both branches. This equality applies on the specified launch at the origin. It does not require controlling arbitrary branch inputs.

## Why the change can be left to the detector

The remaining two-call schedules, including the corrections, are

$$
 T_{00}=L E_D E_D,\qquad T_{11}=J B_D J B_D .
$$

Both commute with the common $R$. Every untwisted tick preserves the spin line and commutes with the shift since $[D,X]=0$. A signed tick reverses the spin line and intertwines $R$ with $R^{-1}$. The operation $J$ commutes with $R$ because it reverses both the site displacement and the spin line. The two reversals from the signed ticks therefore cancel. These identities persist under coherent programme control and projection back onto the initial programme.

Run the first three-call round unchanged. Reject on failure. Success restores the site and programme, with plus branch and spin map $K=f(D)Y$, where $f(z)=(1+z+z^2)/3$. On this successful subspace run $G$ and then the same two-call controlled schedules. Test the programme for return to its uniform vector. Simultaneously test

$$
 \Pi_o=\sum_{s=\pm1}|o-s\rangle\langle o-s|\otimes I_{\rm branch}
                   \otimes (I+sX)/2 .
$$

This is the ordinary home projector conjugated by the common displacement $R^{-1}$. A joint coincidence measurement suffices, with no actual application of $R$. The accepted state is the original two-round accepted state displaced by $R^{-1}$. Its total probability, including the first test, is

$$
 |f(d_+)f(d_-)|^2
$$

for every spin input, including one entangled with an untouched record. Exactly one of the nine hypotheses passes with certainty and the other eight have probability zero.

## Cost and scope

The worst case uses three plus two calls to the unknown walk. The first signed call of the first round still counts. Section 3 of [Nine](Nine.md) requires four informative forward uses after that prescribed launch, because the reference indicator on the two cube-root phases contains the Fourier character with exponents $(2,2)$. This proves optimality in that access model.

Compared with section 2 of Nine, the known gates $J$ and $L$ must be reusable between rounds, with $L$ applied twice on every programme label. The new detector must resolve the final site jointly with the spin line of $X$ or implement the corresponding coincidence projector. If only unconditioned home detection is available, this saving has not been shown. The construction needs neither arbitrary branch preparation nor inversion of the unknown walk. It still needs coherent mark coupling, the calibrated conditional displacement, the matched origin and programme coherence. The [matrix tests](five.txt) checked the joint detector at all three origins, all nine labels and 128 arbitrary diagonal phase pairs. These are model calculations.
