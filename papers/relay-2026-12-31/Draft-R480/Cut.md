# Thirteen possible ages, then fourteen

**Daniel John Murray · R480 · Finite qubit example**

[Dimension theorem](Dimension.md) · [Apparatus and basis](Turn.md) · [All spins](Spin.md) · [Ranks](cut.py) · [Optimum](best.py)

Use the [turning source](Turn.md) with turn $M=(3I-4iY)/5$ after every interaction. One known spin in the active two-dimensional sector, one carrier, both display signs prepared in the right Bell state. There is no access to the clock. We are now allowed full access to the final carrier, source and displays **before** measuring the signs. No information about the source was kept elsewhere.

## 1. Why dimension 20 is enough for the strongest reader

Let $V_0$ insert the launch spin, route and vertex, leaving the source free. Write $U$ for the step on the positive right flip sector. On the other right sector the step is $Z_z U Z_z$. Because $Z_z V_0=V_0$, the full evolving state for the Bell preparation is the image of $U^t V_0$ under the fixed isometry
$$
       \psi\longmapsto (|++\rangle_X\psi+|--\rangle_X Z_z\psi)/\sqrt2 .
$$
This isometry preserves the entire quantum state. The spin sector remains fixed and the active 20-dimensional space in [the exact calculation](Turn.md) is invariant. Any operation on the full output restricts to a contraction on this space. Conversely any such contraction extends by zero on its orthogonal complement. Thus restricting the rank calculation to 20 dimensions gives the same recovery problem even when every surviving physical degree of freedom is available.

## 2. Sharp threshold

Recovering **all** possible qubit states requires a single recovery independent of the state. A known window start can be undone by a common inverse power. The [general criterion](Dimension.md) gives the dimension of the available lists of success amplitudes as $2r-h$. Here $r$ is the launch span rank and $h$ the scalar-identity constraint rank.

| Consecutive possible ages | Launch rank | Constraint rank | Available dimension |
|---:|---:|---:|---:|
| 10 | 20 | 30 | 10 |
| 13 | 20 | 39 | 1 |
| 14 | 20 | 40 | 0 |

[Integer elimination](cut.txt) verifies the table separately for the three spin preparations in [Turn](Turn.md). The transcript pair $(x,y)$ denotes $`xe_0-i\sqrt5\,ye_1`$ up to normalization and phase. [The uniform proof](Spin.md) gives the same last two rows for **every** known pure spin, and identifies exceptional spin rays for the first row. A full-rank mixed launch spin with its label and purification inaccessible has a sharp boundary of six ages, with zero possible success at seven. The latter result also holds for an inverse required to work across all spin choices.

One more age can matter even if that age is given a tiny positive probability. This is because an exact success operation must act correctly or vanish on each supported history. It cannot cancel a positive error contribution by averaging it against another history. There is no corresponding claim that approximate recovery drops abruptly.

## 3. How often the last allowed inverse works

Take a uniform window of 13 ages. The allowed nonzero recovery matrix $K$ is unique up to a scalar on the occupied input space. The [exact calculation](best.py) solves the 39 homogeneous equations and sets one nonzero coordinate of $K$ to one. Any list of successful Kraus operators restricts to multiples of this solution. Their squared coefficients must sum to at most the reciprocal of its squared operator norm. One operator scaled to norm one reaches the bound.

The work coordinates have metric $H=B^\dagger G B$ from [Turn](Turn.md). Let $\gamma_t I=K U^t V_0$ using normalized input columns. The optimum over all exact recovery operations with success flag is

```math
 p_*=\frac{\sum_{t=0}^{12}|\gamma_t|^2}{13\,\lambda_{\max}(K H^{-1}K^\dagger)} .
```

The calculation cancels the common normalization of $K$, restores the per-tick powers omitted in the rank check, and bounds the two-dimensional eigenvalue by integer square roots. It verifies every scalar identity before taking the ratio.

| Launch spin in the Hadamard basis | Lower bound | Upper bound |
|---|---:|---:|
| $e_0$ | 0.099360007982 | 0.099360007983 |
| $e_1$ | 0.004962931639 | 0.004962931640 |
| $(e_0-i\sqrt5 e_1)/\sqrt6$ | 0.007111644625 | 0.007111644626 |

[Probability transcript](best.txt). The first row is the best of the three listed examples. No optimization over all spin directions is claimed.

## 4. Beyond the chosen angle

For the three explicit spins the same last two ranks hold for almost every fixed source turn. Write the unnormalized turn as $aI-i(bX+cY+dZ)$ with real parameters. The active space is fixed and the $t$-th launch columns are homogeneous of degree $t$. Each nonzero rank minor detected at the chosen turn is therefore a polynomial witness. The complement of the simultaneous full-rank set has measure zero. This argument for the three fixed launches alone would not justify the all-spin result. The latter uses the separate certificate for the specified turn.

The threshold concerns a specified finite encoding, a fixed repeated unitary and an absent timestamp. If the tick is available the inverse unitary is available in principle. If the initial spin is entangled with another accessible auxiliary system, the specified launch problem changes. The conclusion does not constrain an experiment that supplies a protected copy of the qubit.
