# Two ticks, one changed phase, opposite answers

**Primary experiment for the R576 measurement branch**  
[Underlying finite walk](../Draft-R576/Realize.md) · [Coefficient check](turn.py) · [Results](turn.txt) · [Count tests](power.txt)

Take a ring with three locations. A walker leaves one location. Change a phase attached to an internal mark, wait two ticks without looking in between, then ask only whether the walker came back to that location.

We construct two 24-dimensional unitary models in the **same basis**. Every allowed launch has the same full state after the first tick in either model, including when the phase is changed. With no phase change, arbitrary further experiments restricted to the port register agree. Yet at one setting the two-tick return probabilities are **1 and 0**. A phase reference in a second arm is unnecessary for this comparison.

This is a test of two explicitly constructed dynamics. Building them on a quantum computer would check the circuits and the observation protocol. Deciding which law nature uses would require finding and calibrating an independently specified system to which these two alternatives apply.

## 1. The two candidates

Use marks $r=(i,j,k)$ with three signs, and let $S$ advance the location by one. Use the direction of the first mark for the physical ring shift. The other integer marks are retained as internal path labels. In these formulas $\mathrm i$ is the imaginary unit.

**Branch model.** Write $K_r$ for the eight-dimensional coefficients $U_r\otimes I_2$ of [the two-order construction](../Draft-R576/Realize.md) including its spectator. The launch at a site has internal state $g=|+\rangle\otimes|\Phi^+\rangle$. The phase-controlled walk is
$$
 W_B(y)=\sum_r S^i\otimes e^{\mathrm i j y}K_r .
$$

**Reflection model.** In an eight-label coin let $h$ be uniform on all signs, $R=2|h\rangle\langle h|-I$, and
$$
 F(y)|v,r\rangle=e^{\mathrm i j y}|v+i,-r\rangle,\qquad W_A(y)=F(y)(I\otimes R).
$$
The shift is a Hermitian involution. The representation is a version of a [Szegedy walk](https://arxiv.org/abs/quant-ph/0401053). Use the fixed unitary $V|s\rangle=\sqrt8 K_{-s} g$ on the coin. The orthogonality and equal norms in the construction give $V^\dagger V=I$ and $Vh=g$. Below we conjugate $W_A$ by $I\otimes V$ so both experiments use the same internal launch and basis.

For each travelling mark the reflection walk now produces exactly $K_r g$. This proves equality after a single tick, for every phase, every starting site and any coherent combination of those launches. The result compares dynamics under the specified phase controls. Arbitrary access to other initial internal states is outside the claim.

## 2. Why waiting alone does not help

Put $g_X=(I\otimes X\otimes I)g$. For either model with $y=0$, sum the four coefficients having first sign $i$. On the ordered pair $g,g_X$ the sum acts as
$$
 g\mapsto (g+i g_X)/2,\qquad g_X\mapsto(g_X+i g)/2 .
$$
Here $i$ denotes the sign. For the branch model this follows by summing the other two projectors. For the reflection model $V^\dagger g_X$ has components $-i/\sqrt8$ on labels with first sign $i$, and the reflection reverses this mean-zero vector. Alternatively [the script](turn.py) checks the identities with integer entries after rescaling.

Consequently the subspace of locations tensored with the span of $g,g_X$ is common and invariant. The two restrictions agree. Arbitrary port-only operations, including interspersed measurements and adaptation to prior port outcomes, cannot move the state out of this subspace. Every untwisted experiment of that form gives the same record distribution even if continued forever.

## 3. Why a single quarter turn suffices

In the reflection basis let $J$ launch $h$ at the chosen port $v$. The two-step result is

```math
 W_A^2 J=2 F J D-J,\qquad D=J^\dagger F J=\cos y\,(S+S^\dagger)/2.
```

Here $J$ denotes the full launch isometry in the matrix identity. At the original port each of the eight amplitudes has magnitude $`|\cos y\,e^{\mathrm i j y}-1|/\sqrt8`$. The return probability is therefore $\sin^2 y$.

For the branch walk transform the ring coordinate to frequency $x$. Suppressing the spectator, the squared walk has two diagonal branch blocks
$$
 e^{\mathrm i x X}e^{2\mathrm i yY}e^{\mathrm i x X},
 \qquad e^{\mathrm i yY}e^{2\mathrm i x X}e^{\mathrm i yY}.
$$
At return take the average over ring frequencies. Rings of size at least three annihilate the harmonics at twice the first frequency. The first block leaves $\mathrm i Y\sin(2y)$ by anticommutation, the second leaves zero. The initial branches have equal norm. Hence

| Path phase | Reflection return | Branch return |
|---|---:|---:|
| 0 | 0 | 0 |
| $\pi/4$ | 1/2 | 1/2 |
| $\pi/2$ | 1 | 0 |
| General $y$ | $\sin^2 y$ | $\sin^2(2y)/2$ |

Thus an observer who can prepare the calibrated launch and change this one phase needs at most two ticks and one site readout in the ideal binary comparison. One tick from the specified launch cannot suffice, even with an unrestricted final measurement. This does not exclude a third model copying both observations. The detector here reads the **whole site**. It differs from a projection back onto $g$ or a two-arm reference comparison.

## 4. Calibration and possible failures

A practical comparison should hide the model label, randomize the three phases, include both equal-probability controls, hold the number of ticks fixed and read all trials. A control engineered by the same source that labels the model cannot serve as independent physical evidence. Predeclare how location, phase, timing and readout errors are bounded.

At a setting $\pi/2+\epsilon$ with $|\epsilon|\le0.1$ radians, the reflection model misses with probability at most 0.01. The branch model returns with probability at most 0.02. If each implemented step differs in operator norm by at most $\eta$ from the appropriate phase-shifted step, two-step state error is at most $2\eta$ by telescoping. Pure-state trace distance bounds the additional probability error by the same amount. Add a separately bounded binary readout error. These are sufficient model-dependent bounds. Unknown extra modes or leakage to an unconstrained control register invalidate the comparison.

[Exact binomial thresholds](power.py) give additional designs for the earlier interferometric comparisons. For the new whole-site endpoint, if both per-trial errors are bounded by 2%, a single trial has error at most 2% under either specified alternative. Three independent identical trials and majority vote reduce that bound to 0.1184%. This excludes calibration cost.

At $\pi/2$ only signs and a common phase are needed in the second mark. In the reflection basis the only additional gate multiplies each label by $\mathrm i j$. In the branch walk the middle spin factor is $\mathrm iY$. Check both circuit translations on the same prepared state before using the truth table. The equality at $\pi/4$ is a useful check against a detector biased toward one answer.

## 5. A held-out prediction with two different phase settings

Let the first and second tick carry phases $y_1,y_2$. Keeping the same launch, the ordinary return laws become
$$
 p_A=\sin^2 y_1,\qquad p_B=\tfrac12\sin^2(y_1+y_2).
$$
The reflection calculation has amplitude $e^{-\mathrm i j y_2}(\cos y_1-e^{\mathrm i j y_1})/\sqrt8$ on local label $(i,j,k)$. The branch calculation adds the two angles in the upper block. The lower block still averages to zero. A projection back onto the original internal launch at the starting port instead gives $\sin^2 y_1\sin^2 y_2$ and 0, respectively. In the second case the pilot spin has zero mean $Y$. Thus the quarter-turn endpoint works even with the original rank-one launch detector. Switching from $(0,\pi/2)$ to $(\pi/2,0)$ changes the reflection model's whole-site probability from 0 to 1 and leaves the branch model at 1/2.

## Scope of the rival

The reflection model does **not** have the branch model's independent conserved qubit. At uniform ring momentum and zero twist, mark reversal has four positive and four negative eigenvectors, while the reflection is positive only on the uniform coin. Their product has multiplicities 5 and 3. On the three-ring the two other Fourier sectors each add three positive and three negative directions besides the two travelling eigenvalues. Thus the full zero-twist multiplicities 11 and 9 remain odd, excluding a commuting full two-dimensional matrix algebra acting unitally. This test compares systems using a shared observational interface. It does not establish ambiguity between two dynamics that both obey the stronger conserved-qubit requirement.

[The second comparison](Hidden.md) imposes that requirement on both walks, matches their untwisted frequencies and finds an exact contrast of 75 percentage points.
