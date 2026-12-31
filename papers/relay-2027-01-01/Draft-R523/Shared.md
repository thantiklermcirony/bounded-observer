# A shared fact with no certain individual label

**R523 · Exact agreements between finite observers**  
[Clock constraint](Clock.md) · [Reference cost](Seed.md) · [Checked coordinates](Relations.lean) · [Matrix algebra](Lines.lean) · [Replay](orbit.py)

## One example first

A three-level memory advances by one position and picks up a third-turn phase when it wraps. Its three possible phase settings advance a driven two-level record by $1/9$, $4/9$ or $7/9$ of a turn per press. All three give the same coarse record after three presses. The settings are represented by orthogonal quantum states.

Imagine that Alice and Bob can manipulate the memory with exact operations built from a field containing the third-turn phase but missing the ninth-turn phase. Can they discover which setting they have? For any finite sequence of those tests, every outcome possible on one setting is possible on all three. Probabilities can differ substantially.

Give them two registers and joint access. They can now learn with certainty which column of the following table they occupy. The column labels describe how the second phase follows from the first. The row remains uncertain.

| First phase in turns | Same | Raise first phase factor to power 4 | Raise it to power 7 |
|---:|---:|---:|---:|
| 1/9 | 1/9 | 4/9 | 7/9 |
| 4/9 | 4/9 | 7/9 | 1/9 |
| 7/9 | 7/9 | 1/9 | 4/9 |

The difference between exact and statistical knowledge is essential here. Shared facts have a strictly stronger **zero-error** status than individual names in this particular experiment. We now characterize all of them.

## Setup and theorem

Keep $b=3^r$, $q=3n/b>1$, $M=bq=3n$, $\xi=e^{2\pi i/b}$ and $\zeta=e^{2\pi i/M}$ from [Clock.md](Clock.md). Take the admissible coefficient field $K$ closed under conjugation and containing $\sqrt3$ for normalizations. Adjoining this square root to a field with $\xi$ cannot fill a missing cubic extension, by the degree bound. Define a multiplicative group of size $q$,

```math
H=\{1+bt\bmod M:0\le t<q\}.
```

All elements are units. On $q$ coordinates let $S$ shift forward, multiplying by $\xi$ when wrapping. Its normalized eigenvectors

$$
v_a=\frac1{\sqrt q}\sum_{\ell=0}^{q-1}\zeta^{-a\ell}|\ell\rangle,\qquad a\in H
$$

are orthonormal by the geometric sum, with eigenvalues $\zeta^a$. Each drives a possible exact fine step in [Seed.md](Seed.md). We are given $k\ge1$ registers promised to be in a product of these eigenstates with labels $a_1,\ldots,a_k$. Readers have no other correlated label information. A finite transcript uses apparatus effects over $K$ on the supplied registers. Arbitrary classical processing of discrete outcomes is allowed. For attainability we allow all unitaries over $K$ in the stated coordinates, including a specific decoder below.

**Theorem.** Every label function readable with zero error factors through

$$
(a_1^{-1}a_2,\ldots,a_1^{-1}a_k)\in H^{k-1}.
$$

Conversely the entire tuple can be read exactly, reversibly, by $k-1$ two-register operations followed by ordinary basis readings. Thus the finest error-free partition has **$q^{k-1}$ cells**, each containing $q$ possible absolute assignments. This counts facts about the promised labels, without limiting how many arbitrary messages could be sent using unrelated encodings.

## Why all absolute names remain uncertain

Since $\xi$ has no cube root in $K$, $X^q-\xi$ is irreducible by the repeated cubic degree argument. Its roots $\zeta^g$, $g\in H$, belong to $K(\zeta)$. For each $g$ there is therefore a field automorphism $\sigma_g$ fixing $K$ and sending $\zeta$ to $\zeta^g$. On this extension it commutes with complex conjugation, as can be checked on coefficients and on $\zeta$. It sends the product projector $P_{\mathbf a}$ to $P_{g\mathbf a}$.

For a fixed finite transcript with effect $E$ over $K$ its probability obeys

```math
p(g\mathbf a)=\mathrm{tr}(E P_{g\mathbf a})=
\sigma_g\!\left(\mathrm{tr}(E P_{\mathbf a})\right).
```

Consequently the zeros coincide. This holds for adaptive finite histories by following each unnormalized branch before dividing by any success probability. A history of positive probability cannot certify a function that differs between these two assignments. Allowing a random finite stopping time with countably many histories and almost sure termination leaves this conclusion intact. The same reasoning covers repeated access to finitely many copies sharing the same labels.

Two assignments have identical displayed ratios precisely when one is a simultaneous multiplication of the other. This proves the upper bound. It even excludes a single conclusive outcome identifying an absolute setting when the procedure is allowed to abstain otherwise.

## An explicit reader and writer

Define a two-register unitary by its action on an orthonormal basis,

$$
D(v_a\otimes v_c)=v_a\otimes |a^{-1}c\rangle .
$$

Here the second output is an ordinary indexed record of the element of $H$. Although the basis vectors use the missing phase, the device itself has entries in $K$. In physical coordinates its entries are

```math
\langle \ell,h|D|i,j\rangle =
\frac1{q\sqrt q}\sum_{a\in H}\zeta^{a(i+hj-\ell)}
=\begin{cases}
\xi^{(i+hj-\ell)/q}/\sqrt q & q\mid i+hj-\ell,\\
0 & \text{otherwise}.
\end{cases}
```

This is a geometric sum. Reusing the first register with each subsequent register yields all the ratios. Copying those basis records to blank memories and applying the inverse decoders restores the original eigenstates on promised inputs. The number of registers, blank memories, common wiring, gate synthesis and transport are real requirements. On a coherent superposition of different relationships, copying creates correlations.

### No new gate for each decoder size

There is a direct finite-alphabet reading, even if an arbitrary dense matrix over $K$ is unavailable. Write $q=3^t$. Given $v_a,v_c$, begin with $h=1$. At digit $i=0,\ldots,t-1$ the difference $c-ah$ is divisible by $b3^i$. On the two registers apply the controlled operation

$$
(S_1^{-h}S_2)^{q/3^{i+1}} .
$$

Its eigenvalue on this input is $\omega^d$, with $d=(c-ah)/(b3^i)\bmod 3$. Prepare a three-level probe in the uniform superposition and for probe value $u=0,1,2$ apply the operation to power $u$. The inverse ternary Fourier transform reads $d$ with certainty. Replace $h$ by $h+b3^i d$. Since $a\equiv1\bmod3$, the next divisibility follows. After $t$ probes $c\equiv ah\bmod M$. Both eigenstates survive. Negative powers require the available inverse shift. A controlled shift is a physical assumption here, explicitly constructed on a known memory.

For fixed $b$, store each register in $t$ ternary digits. Any power $S^e$ is addition of $e$ modulo $q$ with phase $\xi^{\lfloor(\ell+e)/q\rfloor}$ on input $\ell$. Reduce $e$ modulo $M$ first. A reversible carry circuit can compute the wrap digit with a carry chain on $O(t)$ scratch digits, apply the corresponding power of the fixed phase $\xi$, then uncompute. Modular addition can likewise compute the result into a blank register, swap and erase the old input via subtraction. At each position the sum digit and carry are functions of a bounded number of digits, so a fixed collection of reversible three-valued truth tables suffices. This gives $O(t^2)$ elementary operations and $O(t)$ writable digits per relative reading, including digit updates for fixed $b$. Multiplication by $q/3^{i+1}$ simply shifts digits. Each probe and its readout must be supplied or reset. The reader uses a controller with growing storage, a fixed ternary transform, reversible digit gates and a controlled coarse wrap phase. No fine phase is supplied. [Digit checks](digits.py) · [Transcript](digits.txt)

### Preparing a shared relationship from within

There is even a way to prepare a specified relationship without an outside supplier of named eigenstates. Start with $|0\rangle|0\rangle$, a uniform coherent sum over all pairs in the eigenbasis. The digit tests project onto a uniformly random relative value $h$. The ideal conditional state is the normalized sum of $v_a\otimes v_{ah}$ over $a$. It has maximally mixed marginals. Neither register has a preassigned pure setting in this description.

For a desired $h_0$, act on the second register by $v_c\mapsto v_{gc}$ with $g=h_0 h^{-1}$. In coordinate form this unitary takes $|i\rangle$ to $\xi^{(i-g\ell)/q}|\ell\rangle$ where $\ell=g^{-1}i\bmod q$. This follows by substituting the eigenvectors. It is an exact permutation with coarse phases. Integer multiplication, modular inversion of a known unit and a reversible phase calculation suffice. The measured value and any scratch storage count in the preparation budget. Alternatively, $D^\dagger(|0\rangle\otimes |h_0\rangle)$ gives the same state directly.

The resulting relationship can be read again by another observer with joint access and the same controls. Three named registers obey $h_{12}h_{23}=h_{13}$. Conversely consistent edge ratios on a connected comparison graph with identity product around every loop determine the labels up to one common multiplication. Fix one vertex label and multiply along paths. The loop condition gives path independence. This result describes agreement in a specified measurement protocol. Communication, common encoding and access to registers are premises. Spatially separated local readers without a shared operation require another analysis.

## Why this is a zero-error result

There is no corresponding ban on learning a single absolute setting statistically. For example, use it to drive a balanced two-state probe. The balanced projector has entries $1/2$ in the two-state basis. One may also adjoin $\sqrt2$ to prepare it with a Hadamard gate, again leaving the cubic degree unchanged. Compare the phase with offsets $0$ and $2\pi/3$. The two return probabilities determine the cosine and sine of the phase, so distinct settings produce distinct pairs of probabilities. With stable repeated inputs or a reusable programmed shift, sample means separate this finite list at arbitrarily low positive risk. No finite sample certificate of certainty follows. A supplied known eigenstate, extra controls containing the missing phase, side information that breaks the promise, or a different preparation can alter the conclusions.

The symmetry here preserves zeros and can change probabilities. Treating it as an ordinary physical rotation that preserves all outcome statistics would lose the main distinction. For related work on physical symmetries and relational quantities see [Loveridge, Miyadera and Busch](https://arxiv.org/abs/1703.10434). We have assumed finite quantum mechanics and a specified arithmetic of controls. This is an example of how finite observers can establish exact relations, with no claim that nature enforces this particular arithmetic.
