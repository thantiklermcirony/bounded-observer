[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Returns/Driver.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Three readings of the same collision

[Joint result](../../collection/Inside-Returns/SignalLaw.lean#L111) · [Reversible device](Device.md) · [Generator test](Test.md) · [Two times](TwoTimes.md) · [Simulation](../../collection/Inside-Returns/driver.py) · [Results](../../collection/Inside-Returns/driver.txt)

A reversible device can carry a probability distribution, propagate a signed wave or generate motion under a fixed Hamiltonian. The three accounts share eigenvectors on the observed space after a weighting by equilibrium. Their clocks differ in a calculable way.

## 1. What has to be prepared

Let $J$ add a ready supply to a finite target. Write $U$ for a Hermitian involution on the enlarged state space. Let $K_{yx}$ be ordinary transition probabilities, $p=\sqrt\pi$ a strictly positive stationary amplitude vector, $D=\mathrm{diag}(p)$ and $A=J^\dagger UJ$. With the measurement and quiet-state requirements in [QuietLift](../../collection/Inside-Returns/QuietLift.lean), $DA=KD$. See [a counterexample to weaker calibration](Challenge.md).

Let $R=2JJ^\dagger-I$. Time is dimensionless with unit coefficient on $U$.

| Operation | Reading |
|---|---|
| Replace the supply on each ordinary trial | $K^n$ on population columns |
| Reuse it with a reflection $R$ after each collision | $J^\dagger(RU)^nJ=T_n(A)$ on amplitudes |
| Allow the constant Hamiltonian $H_0=R-U$ to act | $J^\dagger e^{-itH_0}J$ on amplitudes |

The second row is the established [projected quantum walk](https://arxiv.org/abs/1804.02321). The third is related to the square-root spectral mechanism of [gap amplification](https://arxiv.org/abs/1110.2494). A mathematical reflection or the difference of two unitaries can be expensive to implement physically.

## 2. A fixed generator

Use $RJ=J$, $R^2=U^2=I$ and $RUJ=2JA-UJ$. Then

$$
H_0J=J-UJ,\qquad H_0Jp=0,\qquad H_0^2J=JB,\qquad B=2(I-A).
$$

[FixedFlow](../../collection/Inside-Returns/FixedFlow.lean) checks the square relation and its iteration. For a finite matrix the exponential series converges absolutely. Its even and odd powers give

$$
J^\dagger e^{-itH_0}J
=\cos(t\sqrt B)-i(I-A)\frac{\sin(t\sqrt B)}{\sqrt B}.
$$

Use the continuous value $t$ for the sine quotient at zero. For an eigenvalue $\lambda$ of $A$, the reflection walk has phase angle $\theta=\arccos\lambda$. The fixed generator has absolute frequency $\omega=\sqrt{2(1-\lambda)}=2\sin(\theta/2)$. The Poisson update process of unit rate has decay exponent $1-\lambda=\omega^2/2$. A walk with angle $\theta$ and a static device with frequency $\omega$ generally disagree at integer times. The static device is a separate proposal.

**What a distance looks like in continuous time.** Let $C_k$ be the ordinary equilibrium correlation between two signs at graph distance $l$, $G=C_0$, and $M_k$ the reflection-walk signed overlap. Put $F(t)$ equal to their cosine overlap for $H_0$ with the same pulse states. [ConeTime](../../collection/Inside-Returns/ConeTime.lean) and [Delay](../../collection/Inside-Returns/Delay.lean) give $C_k=G$ through $l$ and $M_{l+1}-G=2^l(C_{l+1}-G)<0$ under the attractive redraw assumptions. In the cosine series the term of order $2k$ uses $(-2)^k(I-A)^k$. The lower moments cancel in the binomial expansion. Thus

$$
F(t)-G=\frac{2(M_{l+1}-G)}{(2l+2)!}t^{2l+2}+O(t^{2l+4}).
$$

The derivative order carries the distance. A continuous response can be arbitrarily small at early times. The discrete delay alone gives no invariant speed or metric in spacetime.

## 3. A precise connection to relaxation

Let $T$ be a centred Gaussian variable of variance $s$. Taking the expectation of each spectral phase gives the scalar factor $\exp(-s\omega^2/2)$. Equivalently

$$
D J^\dagger \mathbb E[e^{-iT H_0}]J D^{-1}
=e^{-s(I-K)}=e^{-s}\sum_{n\ge0}\frac{s^n}{n!}K^n .
$$

For a diagonal entry the factors of $D$ cancel. The mean signed amplitude equals the probability of returning to the original configuration after a Poisson-distributed number of fresh collisions. This identity averages amplitudes. A probability experiment with random elapsed time averages a squared modulus.

The [four-site calculation](../../collection/Inside-Returns/driver.txt) uses the 8,192-dimensional permutation of the [six-bit device](Device.md), restricted after verification to its 31-dimensional accessible space for the spectral integral. Start with the centre opposite every leaf. With variance 1.5 the mean amplitude and Poisson return both give **0.2638647561**. The mean probability is **0.7218534216**. Squaring the mean amplitude gives **0.0696246095**.

## 4. What fixes the generator?

The family $H_z=H_0+z(I-R)$ for real $z$ has the same first action $H_zJ$ and compressed second moment $J^\dagger H_z^2J=B$. Each generator annihilates $Jp$. With $L=UJ-JA$ one has $J^\dagger L=0$, $L^\dagger L=I-A^2$ and

$$
H_z^2J=JB-2zL,\qquad J^\dagger H_z^4J=B^2+4z^2(I-A^2).
$$

[FixedFlow.chosen](../../collection/Inside-Returns/FixedFlow.lean) gives the exact selection at nonzero $L$ if the full square relation is required. For **any** Hermitian $H$ and any Hermitian target $B$, put $M_k=J^\dagger H^kJ$. The [trace theorem](../../collection/Inside-Returns/PortMoment.lean#L30) gives

```math
\Delta=\mathrm{tr}(M_4)-2\mathrm{tr}(M_2B)+\mathrm{tr}(B^2)
=\|H^2J-JB\|_F^2 .
```

Zero is equivalent to $H^2J=JB$. Then $M_{2k}=B^k$ and $M_{2k+1}=M_1 B^k$ for every $k$. One scalar criterion and a measured first compression determine the entire compressed evolution for the specified target. The scalar itself involves weighted matrix data. [Test](Test.md) gives a finite-time alternative with calibration bounds. [Two times](TwoTimes.md) starts directly with return measurements.

**A rival.** For $z=1$, $H_1=I-U$ and every state returns exactly at $t=\pi$. At $v=24/25$ the prepared centre-opposite state returns with probability **0.5735192582** for $H_0$. Both choices have second moment **1.7814769280** in that state. The fourth moments are **3.1856829644** and **7.1259077120**. A preserved equilibrium and matching initial motion leave a genuine choice.

The fixed generator removes the requirement of a fresh intervention at each step during evolution. The procedure still relies on a specified apparatus and preparation. The model leaves open the origin of that apparatus, the graph, the energy scale, the supply of ready registers and any universal preference for $H_0$.