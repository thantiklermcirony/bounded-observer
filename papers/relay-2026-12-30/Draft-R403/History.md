# The entire record under repeated readings

**Daniel John Murray · Bounded Observer R403 · 30 December 2026 · Working theorem**

[Network theorem](Loops.md) · [Lean identities](History.lean) · [Simplest joint experiment](Parity.md) · [Calculations](parity.py) · [Results](parity.txt)

A clock is itself part of the world it measures. If each link obeys the two saturation rules of the network theorem, a single return curve determines how all the measured stations respond to any sequence of complete joint readings. This extends the single-interval calculation in Parity. The initial outcomes depend on the preparation. The rule **after the first joint reading** holds even with an arbitrary initial state and correlations with a reference outside the observed system.

## 1. Protocol and prediction

Keep one fixed generator and the same measured signs. Read the whole component by a joint projective measurement. Between successive readings allow free evolution for any chosen duration $t$, including a choice based on previous classical results. Require each completed reading to leave the system in the reported joint sector, with no change to the subsequent dynamics. For $d\ge2$, represent the two groups by $A,B$.

Within either group every relative sign is conserved, so all signs in that group repeat or change together. For a given transition set $a=+1$ if the first group repeats and $a=-1$ if it changes. Define $b$ in the same way for the second. Put
$$
 c=C(t),\quad u=C(t-T),\quad v=C(t+T),\quad p=c^2-uv .
$$
Conditional on **any possible previous history** and the next delay, the law of the next changes is

```math
 K_t(a,b)=\frac{1+(a+b)c+ab\,p}{4}. \tag{1}
```

For one group at $d=1$, all signs change together with probability $(1-C(t))/2$.

Thus the probability of an entire record is its initial outcome probability times the product of these transition probabilities, or zero if any step contradicts a conserved relative sign. For a fixed sequence of waits the changes on distinct steps are independent. For adaptive choices use the chosen wait at each step. This describes a process with repeated interventions. One must not compose the probabilities across a time at which nobody made the measurement.

## 2. Sector proof

Take $D=A(T)$ and $L=BD$. The network theorem gives
$$
 B(t)=L A(t+T),\quad A(t)=cA+uD+E,\quad A(t+T)=vA+cD+F .
$$
The orbit of $A$ is Clifford, $A$ and $D$ are orthogonal, and $E,F$ belong to the remaining orbit directions. Both anticommute with $A$ and commute with $B$. The latter follows from the single odd direction of [R402](../Draft-R402/Route.md) for the link from $B$ to $A$.

Write the two conjugation signs under $A,B$ respectively.

| Operator | Under $A$ | Under $B$ |
|---|---|---|
| $A$ | $+$ | $+$ |
| $D$ | $-$ | $-$ |
| $E,F$ | $-$ | $+$ |
| $L=BD$ | $-$ | $-$ |

Let $P$ be a nonempty joint sector projector with representative outcomes $r,s$. Conjugation signs multiply. A term odd under either sign vanishes when sandwiched by $P$. Therefore
$$
 P A(t)P=crP,\qquad P B(t)P=csP.
$$
In $A(t)L A(t+T)$ only $A L D=AB$ and $D L A=-AB$ have positive signs in both columns. Consequently
$$
 P A(t)B(t)P=(c^2-uv)rsP .
$$
The evolved projector for the next representative outcomes $ar,bs$ is $(I+ar A(t))(I+bs B(t))/4$. Its compression to $P$ is exactly $K_t(a,b)P$. All further outcomes in those groups follow from the conserved products. This scalar identity gives (1) for any state supported on $P$, including the conditional state after an arbitrary preceding sequence. Induction proves the history law. The one-group case uses the same single-sign compression.

The Lean checks cover the four conjugation terms in the product, their compression after multiplication by four, the endpoint signs and the scalar probability formula. The orbit, sector interpretation and induction over histories are written mathematics.

## 3. What one person alone cannot infer

For a single observed sign $S$ the orbit anticommutator implies
$$
 P_r S(t)P_r=r C(t)P_r,\qquad P_r=(I+rS)/2 .
$$
Thus even an arbitrarily long sequence of readings of this one sign, with delays chosen from its earlier outcomes, has transition probabilities $(1+a C(t))/2$ for the repeat or change bit $a$. No other station is read in this protocol.

Now compare the coupled model with a product of separate copies of the one-sign apparatus, one for each observed station. Use tracial preparations in both worlds. Every one-station experiment of this kind has identical probabilities in the two models. No rule that only sees one such stream can distinguish them. With separate generators, distinct signs in the product world never influence one another.

**Joint test.** Use three stations with $C(t)=\cos^2 t$ and $T=\pi/2$. In the coupled network exactly one group changes at every step of length $T$. In the product world the three changes are independent fair signs. For a specified grouping the chance that the product model matches all $n$ steps is $(1/4)^n$. If the grouping is inferred from the same observations, accept any of the three possible splits provided it is present at every step. The probability becomes $3(1/4)^n$ for $n\ge1$, less than $0.003$ at five steps. This comparison uses six joint readings of the three signs, counting the initial one. It is exact under the two ideal alternatives.

The conclusion is about identifiable information. Agreement with the full history law would still leave a rival classical generator. It can retain the current signs, sample two change bits from (1) using the supplied delay and update the two groups. The equation neither derives the control of time nor certifies the underlying motion uniquely. A stronger discrimination would need restrictions on rival memory, access to timing or permitted interventions. A different question is what internal observers can achieve when reading one another consumes resources and the timing and recording devices are made from the same physical system.
