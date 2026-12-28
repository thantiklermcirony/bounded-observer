# Reading the stationary space with a finite clock

[Guide](README.md) · [Return theorem](Return.md) · [Exact integer example](Finite.md) · [Walk simulation](walk.py) · [Run](walk.txt)

## A reversible step

Take $T=\mathcal H/\Lambda$ from Return with $\Lambda$ larger than the maximum absolute row sum. For every site $i$ in the incidence network reserve slots $(i,j)$ for each neighbour and a private slot with a spare mate. The isometry $A$ maps input $i$ to amplitudes $\sqrt{|T_{ij}|}$ on its outgoing slots, plus $\sqrt{1-\sum_j|T_{ij}|}$ on its private slot. Columns have unit norm and disjoint support.

The swap $S$ sends $(j,i)$ to $(i,j)$ with phase $T_{ij}/|T_{ij}|$ and swaps each private pair. It is a Hermitian involution with $A^\dagger SA=T$. Use the unitary

$$
U=S(2AA^\dagger-I).
$$

One step uses one local reflection and a move across at most one incidence. The encoded first step is $A^\dagger U A=T$. Thus the probability of finding the output in encoded port $e$ after one step from encoded input $i$ is $|T_{ei}|^2$. Probability outside the encoded outputs remains in the accounting.

Since $UA=SA$ and $U^2A=2UAT-A$, compression gives $A^\dagger U^k A=\mathcal T_k(T)$ for Chebyshev polynomials. In particular the two-step vertex-to-face block tests cancellation. Each eigenvalue $\lambda$ of $T$ has two walk phases $\pm\arccos\lambda$ in the generated subspace. Near zero the magnitude of the angle derivative is one, so the two long-wave slopes both acquire the factor $1/\Lambda$. Additional unused modes of the dilation are irrelevant to encoded launches. [Walk.lean](Walk.lean) checks the first steps, reversibility and the encoded return criterion.

## Which probability to count

Put $W=-U^2$. Launch encoded input $i$ and use $s$ coherent clocks of $N$ terms. Prepare a uniform superposition of all strings of times from 0 through $N-1$. Apply $W$ raised to the sum of their times and undo clock preparation. The probability of all clocks returning to their initial state is

```math
r_i=\left\|\left(\frac1N\sum_{k=0}^{N-1}W^k\right)^s A|i\rangle\right\|^2.
```

Count the successes among **all** trials. One clock also suffices if one can prepare the square roots of the probabilities of the summed times, then unprepare them. Its dimension is $s(N-1)+1$, and its longest branch takes $2s(N-1)$ walk steps. This cost excludes state preparation, controls, repetitions, transport of records and resetting. The general matrix construction fits finite quantum probability, where these probabilities are traces of the prepared states against projections. Choosing this particular apparatus and supplying coherent control are further assumptions.

On the spectral weight of $\lambda$, the filter multiplies by

$$
\left|\frac{\sin(N\arcsin\lambda)}{N\lambda}\right|^{2s}
$$

with value one at zero. This follows from summing the geometric series on either phase. It lies between zero and one. Each $r_i$ bounds the true stationary weight $h_i$ from above. For fixed positive $s$ it approaches $h_i$ on a finite system as $N$ grows.

## A stopping rule and the price of its premise

Assume the calibrated ranks in Return. In one sector let $d$ be its trace, equal to 1 on vertices, 1 on faces or 2 on edges. Use upper enclosures $y_i\ge r_i$ capped at one. Then

$$
\max\left(0,d-\sum_{j\ne i}y_j\right)\le h_i\le y_i.
$$

This is the known trace minus the most all other sites could hold. A total upper sum below $d$ is inconsistent with the premises. No lower frequency gap is required. As the excess $\sum y_i-d$ shrinks, propagate the intervals through the products and triangle formulas of [Finite](Finite.md). Report an undecided result whenever they are too wide. A fixed measurement error can prevent convergence.

The [phase control](Bands.md) shows why rank calibration matters. On a twisted finite cell the trace premise can fail even with identical one-step probabilities and exact corner cancellation. One can measure the two loop phases and compensate in a controllable test cell. Another option computes the signed model using the strengths and tests the actual return data separately.

The 324-mode walk was simulated explicitly on the small grid. The larger runs used its spectral response. On the refined grid the first tested single average meeting the one-percent width rule required 131072 terms. Six 128-term averages achieved the target at 1524 steps, with interval 0.2476405 to 0.2479987. A tolerance of one millionth in each probability widened that to 0.2153733 to 0.2658480. This is a floating-point sensitivity study. The small-grid [integer certificate](Finite.md) has independent arithmetic.
