# Can a finite observer recover the hyperbolic law?

**Daniel John Murray · Bounded Observer programme · R66 · Research in progress**  
[Try the ninth reading](Demo/index.html) · [Finite proof](Return/Nine.md) · [Continuum theorem](Return/README.md) · [Reproduction and scope](Checks.md) · [Previous edition](../R65/README.md)

Eight perfectly consistent readings can put an observer in a bind. Every comparison made two steps apart predicts one answer for the next reading. Every comparison made three steps apart predicts another. The entire history fits both. Their forecasts, **5.5 and 4**, cannot both survive.

This edition asks when multiple descriptions of one record must agree. It also asks whether a physical observer can gather the record in the first place.

## Start with the records

For positive readings $x_i$ taken at equal intervals, compare the average of two outside readings to the central one. Call that ratio $D_j(i)$ when each outside reading is $j$ steps away. A constant overall gain cancels.

**Nine readings are sufficient and eight can fail** for the following test. Require $D_2=c$ and $D_3=d$ at every center where each fits. The nine readings must then obey
$$
 x_{i-1}+x_{i+1}=2a x_i,\qquad
 a=\frac{d}{2c-1},\qquad c=2a^2-1,\qquad d=4a^3-3a .
$$
For $c>1$, every fitting grid comparison is hyperbolic. Its bounded step parameter obeys the [one-axis UHL](../R61/UHL.md) operation $u\oplus v=(u+v)/(1+uv)$. For $c=1$ the readings are affine. For $c<1$ a trigonometric rule is possible. The sign is an input from the comparisons. Boundedness alone has selected none of the three.

- [The ninth reading](Return/Nine.md) gives the exact cutoff, an increasing eight-point counterexample and a test for noisy bands. [Lean](Return/Return.lean) checks the main finite implication and obstruction.
- [From speeds to curvature](Return/README.md) constructs the comparison from two conserved angular currents and a field-distance clock. If the positive continuous profile gives stationary ratios at **all** centers for two incommensurate spacings, with the first ratio above one, the profile is a sum of opposite exponentials on a sufficiently long interval. Lean checks the whole-line implication. The interval extension and geometry are written.
- [Hidden ripples](Demo/index.html) show why a finite grid is different. A smooth rival can agree with every grid reading and have the opposite curvature at the origin. Even a second, irrationally related spacing can give arbitrarily close approximate agreement. A quantitative inference about local curvature requires further control of unresolved variation.

## Now put the reader inside

The [previous edition](../R65/Coupled/Threshold.md) allowed one quantum memory to interact with the shape of an entire volume. Here we distinguish the effects of localization, preparation, direct field access and which system controls the clock. These constructions answer different questions.

| Starting point | What the calculation gives | What it assumes |
|---|---|---|
| [Local Einstein constraints](Constraint/README.md) | Nonuniform initial data and a smooth experiment in which compensating impulses cancel momentum flux. In its homogeneous core, two angular speeds reveal a kinetic coefficient. | A matched interaction and classical access to the speeds. The [normalized comparison](Return/README.md) tolerates unequal constant impulses. |
| [One receiver](Causal/README.md) | Only operations in the past causal cone can contribute. Localization can change the order of the signal in a winding experiment. | A local implementation, a deadline and a bound on sensitivity or energy. |
| [One finite array](Patch/README.md) | Traveling messages and a coherent preparation return a three-way answer to a single site by the deadline. The ideal error is below $7.024\times10^{-6}$ in the specified trial. | A classical metric sourced by ensemble mean stress, a continuum material, local quantum registers, ideal gates, clocks and messages. [Parameter bounds](Patch/Bounds.md) are explicit. |
| [Same array, different preparation](Array/README.md) | For the same calibrated phase and three equally likely laws, any product preparation succeeds with probability below $0.333455$ even with a joint measurement. The coherent protocol exceeds $0.99999297$. | $512^3$ sites with one shape exposure per site. Neither gate timing nor another field is an auxiliary readout. |
| [Passive scalar readout](Medium/README.md) | A direct velocity measurement sees a third-order signal in the launch strength $\epsilon$. The earlier shape response starts at fourth order. | A new measurement of the scalar and a reference momentum. |
| [Active quantum control](Medium/Control.md) | A compensated scalar excursion can succeed asymptotically in volume $(2\pi)^3\epsilon^{-3}$. The earlier shape-only criterion $\mathcal V\epsilon^8\to\infty$ still holds under its original restrictions. | The spatially averaged quantum model, a coherent global control, a specific momentum coupling and a reference band of waves. |

**Do not combine the success probabilities across these rows.** The local array reads shape. It does not read the nine angular comparisons. The quantum excursion is global. The finite array uses a mean stress source that omits branch-dependent gravitational responses. In particular, the coherent state with the best readout also produces large fluctuations in the internal pressure. The [previous calculation](../R65/Coupled/README.md) explains why an extra physical record can defeat a proposed interference measurement.

## What would materially change the conclusion?

Attempt a local instrument with the same field dynamics for the preparation, nine clock readings, comparison and final quantum record. Price the gain drift and the measurement disturbance in those dynamics. For a small spacing $h$, the signal in $D_h-1$ is of order $h^2$ in the constant-curvature examples. A relative gain drift of that same order can fake the signal. A useful instrument has to beat that scale, or prove that it cannot, while its own stresses and any escaped records remain in the calculation.

The curvature in this edition belongs to the **space of field values**. This does not measure the spatial curvature of the universe. The examples take physical laws, clocks, states and selectable couplings as inputs. No data from nature have selected the hyperbolic branch. The [checks](Checks.md) distinguish verified implications, written analyses and simulations.

---

[Reading order](../README.md) · [Run the original checks](../CHECKS.md) · [Complete replay archive](../../Bounded-Observer-R77.zip)

This reading copy has short links. The replay archive preserves the nested paths and original checksums.
