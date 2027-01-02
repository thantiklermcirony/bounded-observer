# What was already known about a traveling phase meter

**R561 · Literature and scope check · 2 January 2027**

R560 grants its reader the final return operator up to phase. A device that acts at each return has a different input. A useful comparison is to hold the same physical path fixed and ask which intermediate interactions the device requires.

## Closest technical precedents

**Turning noncommuting operators into diagonal signals.** Zhou, Zhang, Preskill and Jiang use two codewords whose probe states are purified in orthogonal auxiliary spaces. Every operator on the probe has zero off-diagonal matrix elements between the codewords. The difference of its two diagonal entries is a linear functional of that operator. This is the central algebra behind a phase meter with two branches. [Equations 24–28 and the surrounding construction](https://arxiv.org/pdf/1706.02445#page=6). For several signals, Górecki and colleagues study independent and joint codes and explicitly construct purifications on orthogonal ancillary sectors. [Section on separate protocols](https://arxiv.org/pdf/1901.00896#page=4) and [equations 81–82](https://arxiv.org/pdf/1901.00896#page=20).

**Keeping the signal through frequent interventions.** Li, Herrera-Martí and Kwek derive the effective Hamiltonian on a subsystem invariant under a repeated quantum operation, including projection as a special case. [Equations 2 and 5](https://arxiv.org/pdf/1305.2464#page=2). Möbus and Rouzé prove inverse-step-count convergence bounds for repeated interventions alternating with a fixed contraction semigroup. [Their theorem and setting](https://arxiv.org/abs/2111.13911). For changing generators, the time-dependent result of Möbus and Wolf assumes Lipschitz continuity. [Theorem 2](https://arxiv.org/pdf/1901.09393#page=6). A different door choice at every step can violate that regularity. A bound uniform over such sequences needs its own argument.

**Extracting a coefficient from unknown dynamics.** Odake and colleagues simulate a linear transformation that retains one chosen coefficient of an unknown Hamiltonian and encodes it in a one-qubit rotation. Their protocol uses repeated access to the same seed evolution and a separate estimation stage. [Single-parameter example](https://arxiv.org/pdf/2303.09788#page=4). Do and colleagues experimentally isolated a dynamical phase during frequent projections in a condensate. [Measured phase shifts and controls](https://arxiv.org/pdf/1903.05122#page=3). Neither result is an experimental test of the five-door model.

## A direct check for a changing sequence

Consider a specific implementation with projected codewords. Let $V$ encode orthonormal labels into purifications of states $\rho_a$ with mutually orthogonal auxiliary supports. A successful projection back into that code after one unlabeled unitary $U$ gives

```math
 V^\dagger (U\otimes I)V=\mathrm{diag}_a\mathrm{tr}(\rho_a U).
```

All branches use the same unknown operation. A scalar phase of $U$ multiplies the whole code by that phase and disappears from the density matrix. A device that instead assumes an arbitrary unknown operation can be switched coherently on only one branch must specify extra access. [Araújo and colleagues give the circuit obstruction](https://arxiv.org/abs/1309.7976).

For $U=e^{i\epsilon Y_i}e^{-i\epsilon Y_j}$ with both generator norms bounded by $B$, set $h_a=\mathrm{tr}(\rho_a(Y_i-Y_j))$. As functions of $\epsilon$, the diagonal amplitude and $e^{i\epsilon h_a}$ agree through first order. Both second derivatives have magnitude at most $4B^2$ by unitarity and the product rule. Thus the one-step amplitude error is at most $4B^2\epsilon^2$. A telescoping product of contractions bounds the operator error of the **unnormalized all-success branch** by $4RB^2\epsilon^2$ for any sequence of $R$ steps. Its success probability is at least $(\max(0,1-4RB^2\epsilon^2))^2$. This particular bound assumes ideal projections. Other implementations need their own error and resource accounting.

The ideal phases sum with signed tallies because the same $\rho_a$ and $Y_i$ recur. The occupations of different doors need never be supplied as input. To recover positions, the measured **relative** phases must still separate the desired tallies at the stated resolution, including phase wraps. A phase in a quantum state does not by itself supply a reliable single-trial classical answer.

**Scope for a contribution.** Credit diagonal compression, Zeno dynamics and parameter sensing explicitly. The useful project-specific test is whether a specified internal device can retain the desired distinctions uniformly over all permitted routes while paying for preparation, clocking, calibration, interference, failures and any discarded information. The literature above motivates the construction. It supplies no priority claim or derivation of those physical resources from boundedness.
