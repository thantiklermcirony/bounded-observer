# A second encounter on the original ring

**R476 · [Guide](README.md) · [Integer calculation](ring.py) · [Output](ring.txt) · [Selected algebra](Pointer.lean)**

The [main device](Main.md) adds paths. Can an ordinary travelling probe see a relative phase if the original rule acts uninterrupted? Here the only active signs on the [R474 ring](../Draft-R474/Main.md) are two adjacent detector cells. We supply their state $\Psi_\eta=(|+-\rangle+\eta|-+\rangle)/\sqrt2$ with $\eta=\pm1$. The probe starts in a known superposition coming from the two sides. Its preparation is the same in both cases. There is no source or mirror in this experiment.

**Result.** With 1,026 positions the probability of finding the carrier on the correct side **and** recovering the original detector state exceeds 0.99969125 for either label at any one of 129 specified ticks. The ordinary position test alone does at least this well. Reading at the earlier chosen tick gives success below 0.535 for the same side rule. This places no ceiling on different probes or other measurements at early times.

## 1. Designing the pulse

Use the [stationary transfer frame](../Draft-R474/Resonance.md) with $E=2\sin(k/2)$, $u=\cos(k/2)$, $`0<k<\pi`$. For sign $q$ set $M_q=M(4/3,q\sqrt5/3)$. Express $M_{-q}M_q$ in the free travelling basis with first column $(\alpha_q,\beta_q)^t$. Multiplication gives
$$
 \beta_q=e^{ik/2} b_q,\qquad
 b_q=\frac{3E^2-10}{8u}+
       q\frac{\sqrt5 E(16-3E^2)}{32u}.
$$
Solving the two boundary equations maps incoming amplitudes from left and right into outgoing amplitudes towards right and left by

```math
 U_q=\frac1{\bar\alpha_q}
 \begin{pmatrix}1&\bar\beta_q\\-\beta_q&1\end{pmatrix}.
```

In the basis with second amplitude multiplied by $e^{ik/2}$, the numerator becomes real with upper entry $b_q$ and lower entry $-b_q$. The determinant identity gives $|\alpha_q|^2=1+b_q^2$.

In the doubled ring, a free excursion to the next copy of the pair encounters the opposite sign order. Both outgoing directions traverse the same blank length. A wave emitted to the right comes back from the left and conversely, giving a common propagation phase in this ordering. Write $x=b_+,y=b_-$. Apart from that phase the two encounters yield the same matrix in either order,

```math
 \frac1{\overline{\alpha_+\alpha_-}}
 \begin{pmatrix}1-xy&x+y\\-(x+y)&1-xy\end{pmatrix}.
```

The input vector is proportional to $(1,\eta)^t$ in one copy. The other copy has the same vector multiplied by $\eta$. If $1-xy+x+y=0$, the positive input leaves towards the left and the negative towards the right. The two copies retain their relative sign. The squared column norm of the numerator is $(1+x^2)(1+y^2)$.

The cancellation has one root in this band. Substitution gives
$$
 16(1-xy+x+y)=4/u^2+8/u+53-48u-21u^2-45u^4 .
$$
This expression decreases strictly for $`0<u<1`$ from positive infinity to $-49$. Exact rational substitution brackets its zero between 0.79491881065507 and 0.79491881065508. Thus $k$ is about 1.30384515355. The stationary calculation suggests the finite preparation. The probability certificate below does not require perfectly separated scattering events.

## 2. Finite launch and read

Take $N=8n+2$, $d=4n$ and active cells at $d,d+1$. Use the normalized physical state defined by the integer arrays in [the launch routine](ring.py). In design terms, the left packet is centred at $d-1-2n$, with phase $e^{ikj}$ at offset $j$ and spinor $(1,i e^{-ik/2})$. The right packet is centred at $d+1+2n$ with opposite wave number, spinor $(1,-i e^{ik/2})$ and amplitude factor $e^{ik/2}$. The offsets account for the transfer frame $(u_{z-1},v_z)$. The common taper is $\cos^2(\pi j/(2n))$ for $`|j|<n`$. The grid uses $\cos k=0.2637918310$ before integer rounding and the positive imaginary time eigenvalue with real part $(1+\sin(k/2)/4)/2$. The arrays define the state exactly.

For the first lifted word use $+,-$ on the two active sites. On the left, the two sheets represent $+,-$ and $-,+$. On the right, crossing both signs has exchanged those labels. Thus the first-sheet right packet carries factor $\eta$, and the second sheet is the first times $\eta$. This is the same physical carrier multiplied by the prepared Bell state for each hypothesis. There is no advance signal-dependent adjustment of the probe.

Score left $[0,d)$ for positive, right $[d+2,N)$ for negative. At the later centre tick first remove $g+1$ sites at both ends of the scoring interval, with $g=n/2$ for the final design. Combine the two sheet amplitudes with relative factor $\eta$ **before** taking the squared norm and divide by two for the Bell projection. On the right the exchange contributes only an overall sign. The protected part is at least $g+1$ steps from the active region and seam. Forward or inverse motion has range one and leaves the detector untouched on this part for $g$ ticks. Its orthogonal complement stays orthogonal under evolution. Thus the projected mass bound works throughout the stated interval for a single read.

Use the [coefficient recurrence and error proof](../Draft-R475/Finite.md) with $m=2N$, $C=2^{45}$ and $Q=23184$. The per-step drift is bounded by $3(\lceil\sqrt m\rceil+C/(96Q^2))/2$. The initial norm bounds, stencil cap and protected probability are evaluated with integer and rational comparisons. A projection is a contraction, so subtract the accumulated drift once from the protected norm before squaring. For the earlier test add the drift to an upper bound on the selected norm, summing both sheet masses without requiring detector recovery.

| Positions | First tick | Earlier side success below | Later centre ± guard | Joint success above, both inputs |
|---:|---:|---:|---:|---:|
| 258 | 2,106 | 0.53648372 | 6,319 ± 32 | 0.97998820 |
| 258 | 2,106 | 0.53648372 | 6,319 ± 16 | 0.99438976 |
| 514 | 4,213 | 0.53521154 | 12,638 ± 32 | 0.99877188 |
| 1,026 | 8,425 | 0.53488842 | 25,276 ± 64 | 0.99969125 |

The first, wider guard missed the intended 99% certificate. We narrowed the guard after that test, then checked larger rings. The shorter window is a design choice. These trials use an ideal prepared pair and a clean path around it. The [charge constraint](Sectors.md) explains why installing other active signs can change the question.
