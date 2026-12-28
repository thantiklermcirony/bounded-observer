# Which motion did the observer actually test?

**Daniel John Murray · Bounded Observer · Synthesis of R327–R329 · 28 December 2026 · Local research edition**

[Programme overview through R326](https://github.com/thantiklermcirony/bounded-observer/blob/dc9726d12532a99372050cae0b67f54ad4112e5e/docs/programme-overview.md) · [Try the two clocks](Inside-R329/index.html) · [Reproduce the example below](intervene.py) · [Results](intervene.txt)

Imagine a reader whose notebook always agrees with a book. Did the reader consult the book or arrive with a copy? An observer can test that by changing a page. But if the reader and book interact between observations, an experiment timed to whole ticks can miss even a real response to the change.

These studies ask what the observer must prepare, what the record can establish, and which possibilities remain physically indistinguishable until someone builds a different test.

| Question | Result in the model | What it needs |
|---|---|---|
| [Can a hidden clock arrange a late surprise?](Inside-R327/Delay.md) | Five perfect steps followed by 75% failure on a specific sixth-step comparison require at least 1.939 bits of initial order, rounded. | A hidden memory, fixed unitary tick and the specified launch and Bell comparison. |
| [Did the reader need access to the source?](Inside-R328/Source.md) | In a six-bit example, complete blocking costs at least 11.392 bits of joint order. Access to every letter reduces the minimum to 9.574. The histories can be identical. | A conserved source, all other degrees counted, a prescribed sequence of ages and a fixed readout. Order is the entropy deficit relative to the uniform state. |
| [Can a record predict an unread time?](Inside-R329/Width.md) | With occupied energy width at most 1.34π in radians per tick, three certain readings 001 put the probability of on halfway between the two zeroes between about 10.94% and 11.25%. | A calibrated width, a fixed Hamiltonian and unprobed duration tests. No prior return condition is needed. |
| [Can the inference run backwards?](Inside-R329/Witness.md) | A 450-trial plan can reject a dimensionless energy variance of at most three. Its false rejection probability is bounded by 3.2% under the stated null. | Calibrated time, one fixed detector and independent repeatable preparations. No independent energy measurement is needed for this direction. |

## One apparatus that joins the questions

Let a source bit $X$ and a private reader bit $Y$ be equal at launch, with each common value equally probable. The reader also has a three-position clock $J$ starting at 0. The display shows blank at positions 0 and 1, then the stored letter $Y$ at position 2. The whole space has dimension 12. The launch has entropy one bit, so its deficit is $\log_2 6$. This is exactly the [R328 minimum](Inside-R328/Source.md) for a blocked bit with two blank positions and one visible position.

Use the centered Fourier generator $K$ of [R329](Inside-R329/Spectral.md) on $J$, with eigenvalues $-2\pi/3,0,2\pi/3$ in radians per tick. Denote its projectors onto the lowest and middle energies by $P_-$ and $P_0$. Let $M$ project onto $X\ne Y$. Compare

```math
 B_{\rm free}=I\otimes K,\quad
 B_{\rm middle}=I\otimes K+2\pi M\otimes P_0,\quad
 B_{\rm edge}=I\otimes K+2\pi M\otimes P_- .
```

Each term added commutes with the first term. Exponentiation at a whole tick makes it exactly invisible. All three mechanisms have the **same sampled unitary on every input**. On the undisturbed launch $M$ vanishes, so all three even give the same joint state at every real time. Each attains the least energy variance $v_3=8\pi^2/27$ on that launch.

### Change the source alone

Invert $X$ immediately after launch, leaving the reader alone. Now $M$ acts as identity. Under the middle lift the probability that the clock displays a letter at half a tick jumps from $1/9$ to 1. For the independent clock it stays $1/9$. The reader need never look at the source during this measurement. The source can affect the **timing** of a displayed copy even though the eventual letter still comes from private memory.

A stronger example uses the lowest lift. Its three occupied energies after the flip are $0,2\pi/3,4\pi/3$. Subtracting their mean restores the centered grid. The two launches have the **same minimum spread separately** and every ordinary position probability agrees for all times. Centering permutes the three frequencies cyclically, multiplying each position amplitude by a phase. There is still a measurable difference.

At half a tick project only the clock onto $\chi=e^{-iK/2}|0\rangle$. For the independent mechanism the answer is yes with certainty, with or without a flip. For the lowest lift the probability is 1 without the flip and $1/9$ with it. One of three equal-amplitude spectral components has reversed sign, so the overlap with $\chi$ is $(1+1-1)/3$. The effect on the reader is the same for both trials. This is a new choice of measurement, and its physical availability matters.

The simulated apparatus uses the intervention and this additional measurement as inputs. The [script](intervene.py) checks the sampled operators, 701 undisturbed amplitude comparisons, 501 extra position comparisons and the changed readout. These are synthetic tests of a written construction.

## The condition that closes the loophole

Let a source-only intervention $F$ be unitary and commute with the whole tick $U$. The sampled dynamics of R328 with a blocked source bit meet this condition for a flip of that bit. Use the equal mixture

```math
 \bar\rho=(\rho+F\rho F^\dagger)/2.
```

**One common interval.** If the occupied dimensionless energies of this mixture fit in an interval of width strictly below $2\pi$, the entire fractional motion on these inputs commutes with the intervention in the following sense.

```math
 e^{-isB}F\psi=F e^{-isB}\psi\qquad(\psi\in\mathrm{supp}\,\rho,\ s\in\mathbb R).
```

Indeed, on the two launch supports a common function of $U$ gives the fractional evolution. Assign to each active phase its sole occupied energy representative in the common interval. The resulting function of the sampled unitary commutes with $F$. Reader-only effects therefore cannot distinguish the flip at any time. This argument does not require an exact word.

The lowest lift hits the boundary exactly. The individual launches have widths $4\pi/3$ but the mixture has width $2\pi$. The strict common bound cannot be enlarged to include equality.

**One pooled variance.** Alternatively suppose the same binary age readout gives 001 with certainty on both launches. Let $V$ be the variance of $B$ in $\bar\rho$. For any reader effect at half a tick let $d$ be the absolute probability change due to $F$. With $C=0.5059992\ldots$ from [the half-tick estimate](Inside-R329/Half.md),

```math
 d\le 2\sqrt{C(V-v_3)},\qquad
 V\ge v_3+\frac{d^2}{4C}.
```

To see this, center $B$ using the mean in the mixture and call the corresponding tick $W$. Put $L=(2I+2W-W^2)/3$. The [pointwise residual inequality](Inside-R329/Half.md) and the two vanishing moments for the pooled word imply that the mean of the two squared norm errors in replacing the centered half evolution by $L$ is at most $C(V-v_3)$. For mixed states take a purification and its image under $F$ on the system. Since $L$ commutes with $F$, the distance between evolving the flipped vector and flipping the evolved vector is at most the sum of the two errors. Cauchy–Schwarz bounds that sum by $2\sqrt{C(V-v_3)}$. Both exact vectors are unit and the reader effect commutes with $F$. Their distance bounds the probability difference.

A change of $8/9$ therefore requires pooled variance of at least about 3.315 in these units. For the lowest lift the actual pooled value is $v_3+\pi^2/9\simeq4.021$. The variance in each arm separately is only about 2.924. The additional term is variance of the two arm means. The common generator and common energy origin matter. The bound is a sufficient exclusion tool. Tightness for every possible intervention has not been shown.

## What this settles for the larger programme

It is possible for two candidate mechanisms to agree perfectly on a person's entire unperturbed history and to disagree on what would happen if that person changed something. In the example, even changing it and watching the usual display continuously can miss the effect. A measurement sensitive to the relative phase reveals it. A resource limit established jointly for the two preparations can rule it out. This is a specific mathematical statement about access, preparation and causal inference. It says nothing by itself about subjective experience or a privileged place in space.

The next question is whether the same physical dynamics can generate the timing reference, controlled source change and phase-sensitive comparison used in the argument, together with the record of which trial was run. A primitive instruction to perform a half-tick operation would assume a major part of what needs explaining. More generally the project still needs a physical selection of the dynamics and matter content, the observed large-scale geometry and history, and an account of living and experiencing observers. These questions remain open in the [programme overview](https://github.com/thantiklermcirony/bounded-observer/blob/dc9726d12532a99372050cae0b67f54ad4112e5e/docs/programme-overview.md).

## Reading and checking

1. [R327 guide](Inside-R327/README.md) · [Replay](Inside-R327/Checks.md) · [Report](R327-checks.txt)
2. [R328 guide](Inside-R328/README.md) · [Replay](Inside-R328/Checks.md) · [Report](R328-checks.txt)
3. [R329 guide](Inside-R329/README.md) · [Replay](Inside-R329/Checks.md) · [Report](R329-checks.txt)
4. Run **python -B intervene.py** with NumPy and compare with [the saved calculation](intervene.txt). The joint argument on this page is a written proof. The three studies contain 103 checked Lean statements in total. Only the mathematical steps identified in each guide have been checked in Lean.

All numbers on this page are mathematical examples or proposed tests. The framework has yet to select one physical dynamics from its starting assumptions.
