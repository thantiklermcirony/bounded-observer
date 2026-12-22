# Can a memory measure the law that moves it?

**Daniel John Murray · Bounded Observer · 23 December 2026 · R18 · Research note**

[All three studies](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/memory-2026-12-23/README.md) · [Try the model](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Store/index.html) · [Proof guide](Checks.md) · [Combined theorem](GapRead.lean) · [Apparatus and clock calculations](Apparatus.md) · [Numerical record](store.txt)

Imagine a memory bit that flips when a pair of systems rearranges. The bit has its own energy gap, so a reading can mix up the cost of moving the systems with the cost of changing the memory. **Run the experiment again with the memory labels reversed.** The contribution from the memory changes sign. The energy change we want stays the same. With the right second measurement we can separate them without knowing how long either run took.

This note gives an exact test of a proposed relationship between probabilities and energies in a finite model. It also shows why simply adding a battery to our previous experiment can erase the entire distinction. All numbers below are calculated. No experiment has been performed.

## 1. The smallest example in this note

Prepare two independent three-level systems with probabilities $p=(25,20,16)/61$ in the energy basis. The states $11$ and $02$ have exactly the same probability $400/3721$. In energy units fixed by the first gap, take levels $(0,1,e)$. Rearranging $11$ into $02$ costs $v=e-2$. The model $e=2$ places the energies on a straight line against $-\log p$. The rival $e=3$ misses by one unit. Both are legitimate finite Hamiltonians.

Couple only $|11,1\rangle$ and $|02,0\rangle$. Here the last digit is the memory, initially 1. Take its two levels to have equal energy for this first illustration. Measure the fraction $d$ of bits that flipped. On fresh trials from the same preparation and timing distribution, measure a signed correlation $y$ between the two sides of this exchange. Section 2 specifies how. With nonzero coupling $g$ the exact balance is

$$
(e-2)d+g y=0.
$$

**If the memory has actually changed, the correlation is zero exactly when the energy spacing fits the probabilities.** No magnitude of $g$ is needed for this zero test. Without a flip rate above zero, the two cases can give the same answer. With finite data the experiment can place a bound on a departure from zero.

For $g=1/(2\sqrt3)$ and a uniform phase over a full cycle of both models the calculations give the following means.

| Last energy | Fraction flipped | Mean signed correlation | Last energy recovered with known $g$ |
|---|---:|---:|---:|
| 2 | 5.3749% | 0 | 2 |
| 3 | 1.3437% | −0.046548 | 3 |

This is an 18-dimensional comparison. The [216-dimensional comparison](Apparatus.md) uses different probes and a different memory gap. The earlier coherent comparison of order in *Inside-Pace* is a third experiment.

## 2. Why the calculation works

Set $\hbar=1$. Write $L$ and $R$ for two known energy eigenstates of a system or for two words of equal length in independent copies with additive energies. Let $v=E_R-E_L$. The bit has Hamiltonian $K=k|1\rangle\langle1|$. Put $A=|L,1\rangle$, $B=|R,0\rangle$ and $Y=|A\rangle\langle B|+|B\rangle\langle A|$. During a run the generator is fixed,

$$
G=H\otimes I+I\otimes K+gY.
$$

The initial system is diagonal and the bit is prepared in 1. Apart from $A,B$, the basis states are stationary. The two-state block, after subtracting its first energy, is

```math
\begin{pmatrix}0&g\\g&v-k\end{pmatrix}.
```

The change in the bare energy is $(v-k)d$ since the population of $B$ increases by $d$ and that of $A$ falls by the same amount. The initial mean of $Y$ is zero. Conservation of the **full** mean energy gives

```math
(v-k)d+g y=0,\qquad y=\langle Y\rangle,\qquad
v=k-g\,y/d\quad(d>0).
```

This argument needs no prescribed time distribution. The identity is linear in the two readings before division, so it survives an arbitrary common average. Take the ratio of the means. To check the size of the signal, subtract the block midpoint and square the remaining matrix. The square is $\Omega^2 I$ with $\Omega^2=g^2+(v-k)^2/4$, giving

$$
d(t)=p_L \frac{g^2}{\Omega^2}\sin^2(\Omega t).
$$

The probability $p_L$ is the initial weight of the participating left state. Averaging the sine squared to one half gives the table. For $e=2,3$ the frequencies here are $g,2g$ respectively.

**Readout.** The projector onto a flipped bit and $Y$ generally do not commute. Use independent preparations, randomise the measurement setting independently of the wait, and measure one setting per trial. The eigenstates of $Y$ in the block are the symmetric and antisymmetric superpositions, with outcomes $+1$ and $-1$. Outside the block the outcome is 0. For the two-copy example an alternative is to measure the three local observables $X_{01},X_{12},X_{01}$ and multiply their outcomes, where $X_{ij}=|i\rangle\langle j|+|j\rangle\langle i|$ on each factor. All additional off-diagonal terms of their product have zero expectation for this preparation and this isolated coupling. The simulation checks equality of the two averages. Extraneous coherences could invalidate that simplification. The phase convention and measurement axes must be controlled independently.

## 3. Reverse the bit

Run a second configuration from bit 0, coupling $|L,0\rangle$ to $|R,1\rangle$. Keep the same system, bit splitting and coupling. Use $a,b$ for the respective transfer probabilities, $y,z$ for the two signed correlations. Each orientation needs matched timing between population and correlation trials. The two orientations may have different waiting distributions.

$$
(v-k)a+gy=0,\qquad(v+k)b+gz=0.
$$

For $a,b>0$ and $g\ne0$, addition and subtraction give

$$
S=-\frac12(y/a+z/b)=v/g,\qquad
T=\frac12(y/a-z/b)=k/g.
$$

The ratio $S/T$ gives $v/k$ when $k\ne0$. With any stable splitting, including zero, the test $yb+za=0$ is equivalent to $v=0$. The latter form avoids numerical division. Its sensitivity still deteriorates at low transfers.

The key difference from the previous order test is that the experiment deliberately lets the interaction carry energy. The Hamiltonian is constant during each exposure. Preparation, switching between configurations and reading an interaction observable remain laboratory resources. No assumption of a self-preparing, self-reading universe follows from this example.

## 4. The finite test for all levels

Take a strictly positive finite probability distribution on a **specified** energy basis. Choose an anchor level $o$. Perform the two orientations with $L=o$ and $R=i$ for each other level. These probes require only one copy plus the bit. The two-copy variant in section 1 tests an additive equality directly. The general reconstruction has two versions.

* With the same nonzero $g$ across all probes, use $S_i$. The unknown splitting may differ by edge if it stays fixed under reversal.
* With a common nonzero bit splitting $k$, use $S_i/T_i$. The gain may differ by edge if it stays fixed under reversal. The bit itself supplies the energy unit.

Let $R_i$ denote the chosen reading and $u$ its common unit, respectively $g$ or $k$. Then $E_i-E_o=uR_i$. Requiring a single real $s$ with

$$
R_i=s(\log p_o-\log p_i)\quad\text{for every }i\ne o
$$

is equivalent to $E_i=B-c\log p_i$ for every level. In one direction take $c=us$ and $B=E_o+c\log p_o$. In the other direction take $s=c/u$. Tied probabilities require equal energies. A strictly oriented pair fixes the positive sign of $c$. Absolute energy origin is invisible. The shape is a substantive test only when there are constraints left after fitting the slope.

This is a finite set of population and correlation **expectations**, not an assertion about exact determination with finitely many shots. It tests the same algebraic property as the ideal many-copy criterion in *Inside-Pace*. For the three-level mark, $p_0p_2=p_1^2$ and $p_0>p_1$ reduce the entire test to $E_0+E_2-2E_1=0$. The Lean proof checks this reduction explicitly.

[GapRead.one](GapRead.lean) starts from the project's return law, retains the reconstruction and earlier conditional results, and proves that for a marked positive spectrum and an oriented gap, the common-gain test under the stated balance assumptions is equivalent to the earlier ordering rule on all repeated words. [The proof index](Checks.md) separates the formal algebra from its physical interpretation. The return law supplies neither the required apparatus nor the assertion that the readings will pass.

## 5. What can fool it?

| Control | What happens |
|---|---|
| Memory initially half in each state, $p_L=p_R$ | The participating block is proportional to the identity. Every gap gives zero transfer change and zero correlation. |
| One orientation only | Increasing $v$ and $k$ by the same amount leaves the whole transfer curve and its correlation unchanged. |
| Coupling doubles on reversal | With $v=0,k=1$, a fit using the original gain reports $-1/4$. |
| Unseen diagonal shift on the right state | It adds directly to $v$. A shift of $-1$ can hide a genuine unit residual. Matching shifts in both orientations survive reversal. |
| Different time distributions for the two settings within a run | The two means may represent different states. The balance need not hold for their combination. |
| Reference chosen after fitting energies | A distribution proportional to $\exp(-E_i/c)$ will pass by construction. It cannot serve as independent evidence. |

If every edge has its own unknown gain and splitting, rescaling all three quantities $(v_i,k_i,g_i)$ by an arbitrary positive edge factor preserves the ratios. Rescaling the corresponding waits inversely preserves even the full block dynamics. Without a common unit the inferred shape can fail to be identifiable.

The central physical question is now sharper. What process specifies the reference probabilities **before** the measured energies are used? The experiment tests that choice inside a finite quantum model. It cannot supply the choice, prove that a laboratory is available in every world, or derive quantum dynamics, spacetime or life from boundedness alone.

[Read the conservation obstruction, timing controls and error budget](Apparatus.md) · [Reproduce the results](Checks.md)
