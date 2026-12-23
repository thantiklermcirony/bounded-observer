# Can a bounded instrument remember the expansion between two readings?

**R47 · Three crossings, one retained bit**  
[Background](../Sky/Model.md) · [Energy levels and cost](Flux.md) · [Scale ambiguity](Scale.md) · [Error from the pulses](Windows.md) · [What the experiment determines](Resolution.md) · [Small simulation](Simulation.md) · [Exact arithmetic](check.py) · [Output](results.txt) · [Lean algebra](Passage.lean)

An energy difference can be too small to pick out of a direct reading of the universe. A different option is to let a phase accumulate between two physical alternatives and read it when the alternatives have equal energy again. In this example both the instrument and its pulses contribute to the expansion generator. The final record is the population of a separate bit.

The question here is about the **history of the expansion**, a different target from the concealed unit load in the [single-history limit](../Meter/README.md). The change of target is essential. The apparatus is designed, uses a chosen background and couples to volume. It does not solve the origin of a local physical observer.

## 1. Three energy levels suffice in the chosen class

In [the quantum model](../Sky/Model.md) take $s=18$, $P=10^{90}$, a baseline relative load of one and the unperturbed background state at $y=2$. Time runs forward to $y=1$, where $y=a_0/a$. A relative rotor with integer momentum $N$ contributes $N^2/s$ to the squared generator. Equivalently its proper energy is
$$
 \frac{N^2}{24sKV}=k y^3,\qquad
 k=\frac{N^2\sqrt C}{2sP}.
$$
An added isotropic radiation level of comoving energy $k$ contributes $k y$ by the [radiation assumption](../Sky/Distance.md). Take three mutually orthogonal states, named $B,C,A$ in their order of use. The coefficient $C$ under a radical always denotes the fitted density parameter.

| State | Additional rotors carrying momentum $N$ | Comoving radiation energy | Total added energy divided by $k y$, with $t=y^2$ |
|---|---:|---:|---:|
| $B$ | 2 | $k$ | $1+2t$ |
| $C$ | 0 | $9k$ | $9$ |
| $A$ | 3 | 0 | $3t$ |

The large additional momenta are outside the original binary register. They enter through the added energy operator, separately from the baseline sector where the packet estimate is used. Their cost is counted once. The radiation levels and coherent transitions between these composite states are inputs. If radiation is quantized on a particular torus, availability of the exact required energies must be checked. [Three electric modes](Flux.md) provide the required discrete energies when a separate gauge-sector coupling is chosen. Free evolution cannot switch between them.

Two distinct lines in $t$ cannot meet twice. Thus for a nonzero phase between paths that separate and reunite at equal energies, **at least three distinct lines** are required if transitions occur only at intersections of fixed affine lines. Three attain the bound. This count excludes scheduled changes of the line definitions, off-resonant pulses and branches that are indistinguishable in energy throughout.

1. At $y=2$ the $B,C$ energies are equal. Split $B$ into $(B+C)/\sqrt2$.
2. At $y=\sqrt3$ the $C,A$ energies are equal. Exchange them, leaving $B$ alone.
3. At $y=1$ the $B,A$ energies are equal. Recombine with the same real Hadamard convention.
4. Flip a blank tag if the result is $A$. In the absence of further mixing, its occupation then commutes with all later generators and is retained.

The equality statements are exact at the nominal events. Finite windows cover nearby volumes where the energies differ. At no time does equality by itself effect the operation. The [window calculation](Windows.md) puts explicit positive operators for all four gates inside the same square root as the field. One can regard the pulses as part of a prescribed law depending on the global volume. They require a physical coupling and a volume scale. Locality, conservation of possible extra charges, and an independent mechanism for these controls remain open.

## 2. The phase recorded by the tag

In the comparison evolution a proper energy $m$ contributes $`m/H_*`$ to the generator in $\alpha=\log(a/a_0)$. Since $d\alpha=-dy/y$, the second path accumulates an excess phase magnitude

```math
 \Phi=k I,\qquad
 I=\int_1^2\frac{\min(y^2-1,\,8-2y^2)}{\sqrt{A_0+C y^3}}\,dy .
```

The kernel is positive in the interior and vanishes at the endpoints. If the two path factors are $u$ and $v$ of unit magnitude, the recombination amplitudes are $(u+v)/2$ and $(u-v)/2$. The ideal tag probability is $\sin^2(\Phi/2)$. A common phase cancels. A known additional relative phase at the start would change the fringe and an uncontrolled one can erase it.

For $N=17393\cdot10^{42}$ the [rational enclosure](results.txt) gives

```math
 20.23828047<I<20.23828069,\qquad 0<\Phi-\pi<2\cdot10^{-6}.
```

**This is a tuned near-inversion.** The first setting was chosen using the background. With the four finite pulses of width $10^{-10}$ in log scale, the [joint vector error](Windows.md) is below $9.6\cdot10^{-6}$. The norm projected onto the wrong tag is at most this plus $|\Phi-\pi|/2$. Squaring gives an exact-model error probability below $1.13\cdot10^{-10}$. The tag statistic is conditional on the idealized input and couplings. The bound does not include an external instrument's systematic error.

## 3. Controls and a way to try to break it

**Half momentum.** Keep the four controls fixed and use $N/2$ and the corresponding radiation energies divided by four. Every crossing is at the same volume. The phase is now $\Phi/4$. The predicted tag probability is
$$
 \frac{2-\sqrt2}{4}=0.1464466094\ldots
 \quad\text{to within } 0.000010 .
$$
The bound follows from pure-state trace distance and the derivative of $\sin^2(\Phi/8)$ with respect to $\Phi$, of magnitude at most $1/8$. The pulse estimate still holds, since the diagonal energy only decreased. This is a linked prediction for a yet-to-be-constructed device. Holding the radiation levels fixed while changing $N$ would be a different test.

**Which path.** Dephase the $B,C$ alternatives immediately after the first window without selecting an outcome. The reference paths each give a fair tag, so the reference probability becomes one half. One may insert the same dephasing into both evolutions in the window estimate by retaining a path label coherently and tracing it out at the end. For this comparison place the ideal marking immediately after the first split. The omitted diagonal evolution commutes with that marking, hence the same error budget applies. If fixed final populations alone were responsible for the fringe, this loss would be unexplained.

**Pulse width.** Shortening a pulse indefinitely at fixed background is unsafe. The [six-dimensional comparison](Simulation.md) demonstrates a regime where two calculations of the background agree and the linearized drive still gives the wrong answer. The parameter controlling the cost is the relative contribution of the peak pulse to the squared generator. This is why the finite-window bound is part of the result.

**What a failure would mean.** Independently check timing, coherence, the pulse action, energies and background before attributing a mismatch to the generator. Many histories with the same weighted integral give the same ideal result. A [family of crossings](Resolution.md) determines a continuous inverse expansion in the limit of arbitrarily fine coherent measurements with controlled error. A finite collection leaves every single point free absent further constraints. This also explains why the close background fit does not settle the [instantaneous slope](../Sky/README.md).

## 4. Reproducing the enclosure

In [check.py](check.py), put $`g=1/H_*`$, $b=\min(y^2-1,8-2y^2)$. On $[1,2]$ use $g<1/0.033$, $|g'|\le1.5g/y$ and $|g''|\le9.75g/y^2$ by differentiation. The piecewise polynomial $b$ has bounds $2,8,4$ on its value and first two derivatives off the corner. Thus $bg$ is Lipschitz with constant 334 and its smooth pieces have second derivative bounded by 1500. For a uniform mesh $h=1/65536$ the trapezoid error on all smooth cells is at most $1500h^2/12$. The cell containing the corner contributes at most $334h^2$. All samples are enclosed by integer square roots after scaling by $10^{13}$. The code encloses $\pi$ by alternating sums for $16\arctan(1/5)-4\arctan(1/239)$. The [Lean file](Passage.lean) proves the finite line and amplitude algebra, scale identities and a final inequality. It does not formalize the operator or integration estimates.

The corresponding ideal phase can also be calculated by any theory that supplies the same proper-energy curves and expansion schedule. No physical observation of the device has been reported.
