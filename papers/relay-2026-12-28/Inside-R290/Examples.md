# What the boundary means for a measurement

R290 · [Criterion](Criterion.md) · [Try the calculation](index.html) · [Evidence map](Checks.md)

## A rational return can be tested with answers alone

Suppose $a=(n-1)/n$ with $n\ge2$. Prepare a uniform superposition of the $n$ binary words with a single one. A sharp $P$ meter produces exactly one no. A sharp $Q$ meter never does. For a given one-no output, its amplitude in the rotated basis is

$$
 \frac{c^n-(n-1)s^2c^{n-2}}{\sqrt n}.
$$

One history stays in place. The other $n-1$ histories must each move a one, incurring opposite crossing signs. At $c^2=(n-1)/n$ the sum vanishes. Thus count no answers. Exactly one identifies $P$. Every other count identifies $Q$.

This remains valid for meters retaining private memory if each output projector intertwines with its designated input projector on all relevant states. Explicitly $FV=V(P_j\otimes I)$ with the memory included, and likewise for no. Slide the product of output projectors through the sequence to the input. It gives precisely the product of the input projectors. The output bits alone suffice. Conversely a universal exact procedure for this device class would work for the two canonical rotations followed by basis measurements. Those measurements are available in the larger laboratory. Hence the [rational condition](Criterion.md) is necessary and sufficient for this whole class at rational overlap, with the specified access to the known readers before the first contact. No extension of that sufficiency to arbitrary irrational returns and destructive meters is claimed.

One preparation uses a known $Q$ reader on two zeros, retaining signal zero to leave answer amplitudes $(s^2,c^2)$. Do this on $n$ pairs and accept weight one on the answers using a single flag without revealing the position. Success is $n a^2(1-a)^{2n-2}$. This is expensive.

A better method uses the first minus bit of R289. Start a zero carrier and blank bit. Apply $m$ pairs of known reader toggles for $P$ then $Q$ into the same bit. Yes versus no toggles are interchangeable by a basis flip. Condition on the carrier becoming one. Only the minus component of the bit can rotate the carrier. Its probability of success is $\sin^2(2m\chi)/2$. Choose $m$ nearest $\pi/(4\chi)$ here so the probability is at least one quarter. Produce $\lceil\log_2 n\rceil+1$ such bits. Keep one for phase kickback to turn the rest into plus bits by controlled flips. From the resulting uniform index measure only whether the index is below $n$. On success a basis permutation with blank wires converts it to the desired word. Everything finishes before the unknown device is contacted. For $n=12$, allowing 32 tries per sign raises the preparation probability from roughly $1.83\times10^{-23}$ in the direct filter to about 75%, using at most 960 known toggles. Storage, permutations and carrier preparation are extra costs.

## What if the overlap is slightly wrong?

For an actual overlap $b$ and the same normalized input, the wrong one-no probability on the $Q$ label is exactly

$$
 L_n(b)=b^{n-2}(n b-(n-1))^2 .
$$

The $P$ answer is still exact. Compare $a=3/4$ with $b=751/1000$. The first passes the exact criterion and the second fails it. Yet the four-carrier test at the second setting misses on the $Q$ label only about nine times per million. The jump in perfect decidability coexists with a smooth probability of error. [Numerical replay](weight.txt) includes 55 complete tensor calculations.

For imperfect transfer, run the same source in calibration and decision. At a privately chosen contact compare the designated input question by a trusted projective measurement with the reported answer. Write $p_i$ for this mismatch probability. Require identical initial states and processes, with no trial-type tag. Purify all outputs. Compare a coherent copy of each output bit with instead copying the ideal input answer just before that contact. Move copies from last to first. Earlier copies are on detached registers and later input copies on untouched carriers. At the changed slot the two yes columns differ by $FV-VP_j$, whose squared norm on the prefix is $p_i$ by orthogonality of the two mismatch sectors. The no columns have the opposite difference. Hence the vector chord has squared length $2p_i$ and the angle is $\arccos(1-p_i)$.

By the angle triangle inequality, the actual error angle is bounded by the ideal error angle plus the sum of these angles. Indeed projecting onto an event gives a pair of norm components whose scalar product is at least the real overlap by Cauchy–Schwarz. Concavity of $\arccos(1-p)$ on $[0,1]$ bounds the sum by $n\arccos(1-\bar p)$. For the $Q$ label the bound is therefore

```math
 \Pr(\text{wrong})\le\sin^2\!\left(\min\{\pi/2,\arcsin\sqrt{L_n(b)}+n\arccos(1-\bar p)\}\right).
```

For $P$ use zero in place of $L_n$. These are population guarantees under stated premises. A finite data analysis would need uncertainty bounds on both inputs.

## Which rational fractions of a turn work?

Let $\chi/\pi=h/M$ in lowest terms with $`0<h/M<1/2`$. Write $u=e^{2i\chi}$, a primitive $`M`$th root of unity. Then $y=-((1+u)/(1-u))^2$. **The only excluded denominators are powers of a single odd prime.**

Here is a direct proof. When $M$ is even, $2=1-u^{M/2}$ is divisible by $1-u$ in the ring of algebraic integers. So is $1+u=2-(1-u)$. When $M$ has distinct prime divisors $p,q$, the sum of the $p$ powers of $u^{M/p}$ vanishes. Subtract it from $p$ to see that $1-u$ divides $p$. It also divides $q$ and hence one by Bézout. These cases give algebraic integers.

For $M=p^j$ with $p$ odd, the minimal polynomial of $u$ is $\Phi_M(X)=\sum_{i=0}^{p-1}X^{iM/p}$. Irreducibility follows by Eisenstein after replacing $X$ by $X+1$. Modulo $p$ the translated polynomial is a pure power and its constant is $p$. Thus the products of the conjugates of $1-u$ and $1+u$ are $p$ and one respectively, by evaluation at $1$ and $-1$. The absolute norm of $y$ in this field is $1/p^2$. An algebraic integer has integer norm, which rules this out.

Consequently 12° works, 20° does not and 22.5° works. The 20° device remains distinguishable with arbitrarily small error by repeating a basis test. Knowing which angles are exact requires more information than a finite-precision angle estimate.

[angles.py](angles.py) constructs integer witnesses independently from the imaginary part of $(\cot\chi+i)^M$ by separating the smaller denominators. It gives the same verdict for all 198 denominators from 3 to 200. [View the factors](angles.txt).

## The cost of 12°

For $\chi=\pi/15$ the witness is $y^4-28y^3+134y^2-92y+1$. The same equipment that allows identification at all can impose a large cost.

| Method | Calls to the unknown device | Requirement |
|---|---:|---|
| [General deterministic construction](direct.py) | 516 | A polynomial witness and basis permutations |
| [Companion matrix](routes.py) | 390 | Prepared polynomial vector |
| [Three paths](routes.py) | 15 | Four bits and basis permutations |
| [Optimal without known reader](bare.py) | **12** | Three bits and basis permutations suffice |
| [Optimal with known reader](eight.py) | **8** | Six bits, successful pre-contact sign preparation and 22 additional known Q operations |

The twelve-call circuit is an explicit list of twelve permutations that surround full device calls. The return polynomial in $z=\tan\chi$ after removing the nonzero factor $c^{12}$ is exactly $1-28z^2+134z^4-92z^6+z^8$. At eleven calls the coefficient of degree two would force the starting word to be paired with the same other word eight times. This restricts the possible fourth-order returns. In the tight case at most 130 remain where 134 are needed. The [proof and exhaustive check of 165 placements](bare.py) treat arbitrary finite width and adaptive basis measurements.

With a known reader [eight.py](eight.py) loads a minus bit by a successful pre-contact herald. Two known rotations prepare two index bits. Depending on them a third bit selects a net turn of $2j\chi$ on the payload, with $j$ from zero through four. All eight calls occur in every branch. Conjugating a call by ordinary bit flips reverses its rotation. Inverting the index preparation makes the overlap against the starting word the weighted mean of $\cos(2j\chi)$. The weights and exact cancellation are in the script. The [Lean certificate](Record.lean) factors the resulting polynomial at the primitive fifteenth roots.

Seven calls cannot separate the outputs even with unrestricted controls at 12°, since the total angle is at most 84°. The same circuit works at all eight primitive representatives. The field-embedding argument in the script gives the same lower bound there under the stated equipment restrictions. Thus the known reader saves four calls to the unknown device. A complete cost comparison must include its own operations and unsuccessful preparation attempts.
