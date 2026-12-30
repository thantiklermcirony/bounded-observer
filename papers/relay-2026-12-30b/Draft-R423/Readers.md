# Can a second observer trust the first observer's bit?

**Daniel John Murray · Bounded Observer R423 · 30 December 2026 · Written result for review**

[Guide](README.md) · [Device](Flow.md) · [A finite example for one read](Certificate.md) · [Checks](readers.py) · [Output](readers.txt)

Knowing that a flag is usually right when inspected once does not make a long sequence of readings safe. A measurement can change the state seen by the next visitor. For the [marked particle](Flow.md) one can control **all errors in any finite schedule** at once.

## 1. The reading protocol

Choose any finite sequence of times in the last quarter of the run. Give each visitor a new blank bit. At the chosen instant copy the flag in its specified binary basis, leaving the two basis values unchanged. Retain each copy out of contact with the machine. The visitor interprets the complementary bit as before. This gives the same joint probabilities as successive projective measurements of the flag. It copies a classical label, never an arbitrary quantum state.

The read times and ideal copies are external resources. No bound on the number of readers can be inferred for hardware with a fixed interaction strength or storage budget. Between readings the autonomous generator stays the same. There is no feedback into the machine. If a reader uses earlier classical results only to choose the next time or stop, the probability of any error is determined by the schedule along the all-correct branch.

## 2. A bound independent of the number of copies

Fix a signal. Write $H$ for its dimensionless generator, $\psi(t)$ for the uninspected unit vector, $P$ for the projection onto the correct flag label, and $a,b$ for the first and last reads. Then

```math
 \Pr(\text{at least one wrong copy})
 \le \|(I-P)\psi(a)\|^2+\left(\int_a^b\|[P,H]\psi(t)\|\,dt\right)^2 .
```

After the first copy the branch with a wrong label has squared norm equal to the first term. Its record never changes again. Follow the other branch without renormalizing. Compare it, with all read bits included, to $P\psi(t)$ tensored with correct copies so far and blanks yet to come. The initial distance is zero. At each copying instant both vectors undergo the identical isometry, because the comparison vector has only the correct label. The distance does not jump. Between copies the comparison vector has Schrödinger residual $[P,H]\psi(t)$ tensored with the fixed bits. Variation of constants and unitarity bound the increase of distance by the integral. Project at the end onto records with a later wrong label. This kills the comparison vector. Squaring and adding the orthogonal first-error branch proves the bound, without independence between reads.

## 3. Crossing the threshold is rare

Use $3U/4\le a\le b\le U$, $R=hU/\pi$ and the [current estimate](Current.md). Only the link carrying the flag fails to commute with $P$. On the legal ordered sector the commutator acts only on configurations with $K_D=q-1$ or $q$, and is a signed partial exchange with norm at most $h$. Consequently

```math
 \|[P,H]\psi(t)\|^2\le h^2\Pr(K_D\in\{q-1,q\}).
```

The probability on the right is taken in the uninspected state. For equality with the left side divided by $h^2$, restrict instead to $K_{D+1}=q-1$ with exactly one of $D-1,D$ occupied. This is exactly when the mark can hop across.

On the low band $K_D\le q$ implies $K\le q+D-1\le R/2$. On the high band $K_D\ge q-1$ implies $K\ge 2R/5-1$. The exponential moment estimates in [Flow](Flow.md) give upper bounds $e^{-R/50}$ and $2e^{-R/50}$ respectively, the latter allowing one rank of slack. Thus

$$
 \Pr(\text{any error})\le
 [1+2(hU/4)^2] e^{-R/50}.
$$

The prefactor is a quadratic in $R$. For sufficiently large $R$ the entire expression is at most $e^{-R/100}$. One allowed schedule consists of a single read at any chosen time, so the one-reader lower bound still applies. Even with this stronger requirement the optimal order in the stated device class is

$$
 JT=\Theta_\delta(D+\log(1/\epsilon)).
$$

This proof does not establish the same numerical percentage for repeated visits to the [105-position example](Certificate.md).

## 4. Where the result stops

The retention interval is finite and the machine grows with the requested horizon. For a fixed finite isolated generator, simultaneous approximation of its finitely many eigenphases gives arbitrarily late times when the state returns as close as desired to launch. For example, subdivide the phase torus into successively finer boxes and subtract two integer times in one box. The resulting return times grow along a subsequence or some integer time is an exact period. At launch the low-band flag gives the wrong answer. A permanent record for a visitor arriving at any later time therefore fails in this construction.

The [small calculation](readers.py) compares the residual argument against explicit sequences of projections, including a frequently changing flag. It also checks the commutator support on occupation configurations. The theorem uses the integral above, independent of numerical sampling.
