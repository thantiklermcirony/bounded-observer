# How an apparently perfect clock can mislead us

**R488 · Counterexamples and intervention tests**

[Main theorem](Main.md) · [Direct circuits](rivals.py) · [Results](rivals.txt) · [First overload](Capacity.md)

## 1. Same single-pair curve, twice the gap

Use hidden energies $-g,0,0,g$, with basis $\ell,a,b,u$ in this order. A common energy shift is immaterial. Prepare $x=(a+b)/\sqrt2$, which has a single energy. Use the following signed permutation as the identical visit, with the first digit denoting the carrier.

| Input | Output | Input | Output |
|---|---|---|---|
| $0\ell$ | $0\ell$ | $1\ell$ | $0a$ |
| $0a$ | $0b$ | $1a$ | $0u$ |
| $0b$ | $-1\ell$ | $1b$ | $1a$ |
| $0u$ | $-1b$ | $1u$ | $1u$ |

Here a minus sign is a phase on the entire output vector. The map is unitary and conserves energy. At gap phase $t=n\phi$, the two singlet survival amplitudes along $a,b$ are $(1+e^{it})/(2\sqrt2)$ and $(1+e^{-it})/(2\sqrt2)$ in some order. Thus escape is $\sin^2(t/2)$. Choose $\phi=\pi/4$. Every single reading agrees with the centered three-level flip ladder at $\phi=\pi/8$. The two-pair zero-delay test fails with probability $15/16$, as the [direct check](rivals.txt) shows.

## 2. Without the double control, any one disagreement is possible

Use five ladder levels, center start, and four energy-degenerate visit labels cycling from 0. At every visit flip and shift on each resonant link, then advance the label. On labels 2 and 3 apply extra factors $e^{i\alpha a}$ and $e^{i\beta a}$ to input bit $a$ before the flip. This is one fixed unitary on the enlarged register.

Starting from label 0 the entire one-pair curve is unchanged. In the two-pair trial the last visits now apply the extra phases to the partners. All four possible input words stay inside the ladder. The answers are independent with probabilities $\sin^2(t+\alpha/2)$ and $\sin^2(t+\beta/2)$. At any preselected gap, $\alpha=-2t$ and $\beta=-2t+2\arcsin\sqrt d$ give disagreement $d$ for any $0\le d\le1$. These are different devices for different choices. They do not realize arbitrary functions of the delay. The extra phases generally spoil the zero-delay control. The single-pair test restarts from label 0, so these data alone cannot certify reuse.

## 3. What the earlier examples still teach

The [passive phase counter](../Draft-R486/Test.md) reproduces every independent-pair table at every width when visits apply the same carrier phase at each endpoint without changing the counter. At the first overload of the smallest conserving ladder that counter still predicts perfect return at zero delay. There is also a short direct distinction. The phase counter preserves energy basis bits. The centered swap ladder flips them until it encounters an endpoint.

The [rotating qubit](../Draft-R486/Main.md) gives the same single curve and perfect zero returns, yet two simultaneous pairs always agree. It violates the conclusion of R488 because its tick and visits do not meet the combined energy assumptions of the theorem. Measuring the clock curve alone therefore cannot validate that conservation model.
