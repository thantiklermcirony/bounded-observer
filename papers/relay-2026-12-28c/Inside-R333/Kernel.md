# Every display can be prepared. Which can run forever?

**Daniel John Murray · The Bounded Observer · R333 · Mathematical result**

[Lean source](Kernel.lean) · [Axioms for all 29 statements](Kernel-log.txt) · [Founding Law](https://github.com/thantiklermcirony/bounded-observer/blob/dc9726d12532a99372050cae0b67f54ad4112e5e/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean)

Suppose we can program a different operation for each reading. The same finite room can then give **any** distribution over its pointers, including the triangle rule and its rivals. Now ask for a button that applies the same reversible operation each time. With three buttons that each push a different share towards one indefinitely, the best possible worst-case absolute error per share is **two thirds**. Even an enormous finite room has this limit. Always answering one third achieves it.

## What the founding Law allows

The theorem `arbitrary_displays` uses the actual `one_law_iff_quantum` with the identity representation on the full algebra of complex $n\times n$ matrices. The weight of the whole room is $`W(M)=\mathrm{Tr}\,M`$. Choose the same initial pure state $P_a=e_ae_a^\dagger$ and the same complete, mutually orthogonal pointer projections $P_i=e_ie_i^\dagger$ throughout.

Take any index set of settings and any nonnegative shares $p_i(s)$ summing to one. For each setting put $v_i=\sqrt{p_i(s)}$, $w=e_a+v$ and

$$ U_s=I-\frac{ww^\dagger}{1+v_a}. $$

Since $w^\dagger w=2(1+v_a)$, this reflection is self-adjoint and squares to the identity. Its row $a$ is $-v^\top$. Thus

$$ W(P_a U_s P_i U_s^\dagger)=p_i(s). $$

The distinction between the whole and the prepared reading matters. When any share lies strictly between zero and one, `selector_not_law` proves that $M\mapsto W(P_aU_sMU_s^\dagger)$ cannot itself be the whole Law. The Law assigns integer weights to projections.

The settings enter through a chosen family of operations. The proof supplies no internal mechanism to store that family, calculate the shares or choose an operation. Thus the founding rule alone leaves the calibration undecided.

## What repeated operation forbids

Fix one unitary $V$ on a finite room, a continuous readout $F$ and a nondecreasing target $p(k)$ for all integer ticks $k\ge0$. Suppose $|F(V^k)-p(k)|\le\varepsilon$ at every tick. Then for every $L$,

$$ F(I)\ge p(L)-\varepsilon,\qquad p(L)-p(0)\le 2\varepsilon. $$

To see why, take a convergent subsequence $V^{n_j}\to A$ by compactness. Then $AA^\dagger=I$. For fixed $L$, the powers $V^{n_{j+L}-n_j}$ approach $I$, and each exponent is at least $L$. Continuity and monotonicity give the first inequality. Comparing at zero gives the second. Lean checks this argument in `return_floor` and `ceiling`. The theorem `reading_ceiling` specializes it to the real trace with any fixed preparation and question.

Now start each trial from a common preparation. Give each of $m$ shares its own fixed repeatable command $V_i$, even allowing the different commands to fail to commute. Suppose its target share increases monotonically to one along repetitions of that command. The preceding inequality gives $F_i(I)\ge1-\varepsilon$ for every $i$. Since the initial readings sum to one,

$$ m(1-\varepsilon)\le 1. $$

Lean checks this implication in `many_commands`. For $m\ge2$ a constant uniform display attains the resulting bound $1-1/m$ over arbitrary normalized targets. It can be prepared once by the reflection above, then left unchanged. This upper bound and the following application are written arguments.

## The triangle test

Start with equal calibrated readings. Command $i$ multiplies both other readings by $q>1$ at each tick. The R332 angle formula at $(1,q^k,q^k)$ gives

$$ p_i(k)=\frac{2}{\pi}\arctan\frac{q^k}{\sqrt{1+2q^k}}. $$

It increases to one, since $x^2/(1+2x)$ increases without bound for $x>0$. Apply the same experiment with each site in turn. The minimum worst-case absolute error over sites, commands and all ticks is exactly $2/3$. This is a supremum over arbitrarily long trials. The proof gives no practical return time.

Each trial is read at its endpoint. The hypothesis includes the controller in the finite closed unitary evolution. Intermediate irreversible measurements, fresh records, externally changing controls and a finite deadline require separate analysis. The obstruction tests the proposed implementation of scaling. A static angle rule can still hold.

## Replay

Use the research repository's pinned subproject `papers/one-law-2026-12-17/formal` with Lean 4.37.0-rc2. From that directory, build the dependency once, then replace the last argument below with the absolute path to this file's companion Lean source.

```text
lake build InsideKernel.Law
lake env lean -j3 -DwarningAsError=true /absolute/path/to/Kernel.lean
```

The saved log uses a prebuilt copy with the same Law source. Every reported axiom list contains only propext, Classical.choice and Quot.sound.
