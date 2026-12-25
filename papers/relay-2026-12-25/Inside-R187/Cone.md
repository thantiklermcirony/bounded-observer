# A score that requires two paths

**Daniel John Murray · Bounded Observer · R187 · An operational locality criterion**

[Guide](README.md) · [Score](Three.md) · [Causal network](Network.md) · [Past cone](Horizon.md)

A nearly maximal three-register score forces large influences from **each** source, if their labels are independently selectable. This result uses a table of responses and no prior metric, dimension or notion of a straight line. It ties the proposed measurement to the physical question of when the receiver can possess it.

## 1. What the receiver must be able to tell apart

Let $z_{uv}$ be the complex coherence measured at a receiver with two possible binary source choices $u,v$. Assume both quadratures refer to the same receiver state for each choice, with $|z_{uv}|\le1$. Include all trials and use the same read and calibration. Arrange the four values in a matrix with rows $(a,b)$ and $(c,d)$. The score of [Three §5](Three.md) is
$$
 R=(|ad-bc|+|ad|+|bc|)/2 .
$$
For source B, whose choice changes rows, let $D_B$ be the largest trace distance between the two possible receiver states with the other source fixed. Define $D_C$ by changing columns instead. Each is at least half the largest corresponding coherence difference by measuring the appropriate transverse quadrature. Equivalently the result applies directly to maximum event probability differences whenever these quadrature measurements are available.

**Sharp bound.** For $`1<R\le2`$, both $D_B$ and $D_C$ are at least
$$
 d(R)=\sqrt{\frac{1-\sqrt{1-(R-1)^2}}{2}} .
$$

**Proof.** Put $s=(a+c,b+d)$ and $w=(a-c,b-d)$. The parallelogram identity gives $`\|s\|^2+\|w\|^2\le8`$. The determinant satisfies $`|ad-bc|=|\det(w,s)|/2\le\|w\|\|s\|/2`$ by Cauchy–Schwarz. Also $`\|w\|^2\le8D_B^2`$. If $D_B\ge1/\sqrt2$ the claim already holds. Otherwise $t(8-t)$ is increasing up to $t=4$, so

```math
 (R-1)^2\le |ad-bc|^2/4
 \le \|w\|^2(8-\|w\|^2)/16\le4D_B^2(1-D_B^2).
```

Invert on the increasing branch and transpose the table for C.

For equality take pure equatorial states with $a=d=e^{i\alpha}$, $b=c=e^{-i\alpha}$, $0\le\alpha\le\pi/4$. Then $D_B=D_C=\sin\alpha$ and $R=1+\sin(2\alpha)$. No larger uniform lower bound is possible.

## 2. When this implies an arrival time

If the true $R$ exceeds 1.5, each source can change some receiver probability by more than 0.2588 with the other fixed. An ideal $R>1.998$ requires more than 0.6843. These are statements about true responses. A measured estimate $\widehat R$ with certified error $e$ only gives $d(\widehat R-e)$ when $\widehat R-e>1$. Thus the threshold 1.5 with the conservative 0.48 error in Three gives a lower bound just above 0.010, at the stated joint confidence. It does not certify the ideal margin.

Suppose the two messages are chosen independently at events B and C, and the receiver is read at event A. Arbitrary prior shared randomness and entanglement are permitted, independent of those choices. In a local network the state at A cannot respond to a choice outside its past. Consequently $R>1$ requires A in the intersection of the two causal futures. If $t_B,t_C$ are launch times on a calibrated common clock and the available paths require delays $\tau_B,\tau_C$, then
$$
 t_A\ge\max(t_B+\tau_B,\ t_C+\tau_C).
$$
No comparison between the source sites themselves is implied. For example two messages can meet at the receiver, which can generate any table by preparing the appropriate state. The bound certifies necessary influences and cannot reconstruct their individual mechanisms.

## 3. Where the implication stops

The three-register homogeneous action supplies internal labels in one cell. It supplies no experimenter who can choose those labels at spacelike separation. A high score in that model is therefore consistent. If one were to extend it as the unconditional evolution of distant, independently operable bits before causal contact, the inequality rules out that extension.

A future joint selection can also create a high table from records that were locally featureless. Let a uniformly drawn classical sign $s$ set a fair local $X$ result, and keep only outcomes with $s=uv$. The retained $X$ means are $uv$, which factor and on their own give $R=1$. To obtain the sharp high-score case instead draw uniformly one of the two equatorial states of §1 and retain it precisely when the sign of its angle equals $uv$. The unconditional receiver is unchanged by any choice. The selected table reaches $R=2$ at $\alpha=\pi/4$. It takes information from both choices to identify the selected subensemble. The lower bound belongs to the event where the table is independently available, including any success record necessary for its use.

This distinction is why the time of recording, the time of transmission and the time when an observer can sort the records must all be specified.
