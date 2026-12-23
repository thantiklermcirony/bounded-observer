# Which equilibrium can the observer reach?

**Local mathematical audit of R42 and R43** · 23 December 2026 · Conditional finite quantum result

The two devices in [R42](../../R42/Shared-law.pdf) agree in every fresh free-wait experiment. [R43](../../R43/Constant-probe.pdf) separates them with opposite fields and a timed measurement. Here **one static field and one visible polarization** distinguish them at equilibrium. A second distinction matters just as much. A bath touching only visible sites cannot change the probabilities of the hidden sectors. Assuming global Gibbs preparation can reverse the prediction.

| Hidden operations | Global Gibbs polarization | Fixed sector weights | R43 probability of two flips |
|---|---:|---:|---:|
| Separate sites, commuting | 0.957878 | 0.597723 | 0 |
| Shared site, anticommuting | 0.783634 | 0.783634 | 1 |
| Equal mixture of these blocks | 0.885996 | 0.690678 | 1/2 |

These are predictions at inverse temperature $\beta=40$ and field $g=0.1$ in R43 units. The observable is $m=-\langle X_1\rangle$. Each column describes a separate preparation. Measuring an expectation requires repetitions. No hardware data were used.

## What it settles

* For any positive field and inverse temperature, the shared-site value separates the two equilibrium prescriptions under R42's tracial mean constraint. At fixed sector probabilities the polarization lies below that value, and global Gibbs lies above it. Equality on either side forces anticommutation. Commuting operations give the other extreme.
* **One measurement constrains a different experiment.** With fixed weights, $m=0.597723\pm0.01$ implies an R43 double-flip probability below 0.086. At global equilibrium $m=0.783634\pm0.01$ implies a probability above 0.947. These bounds allow arbitrary intermediate hidden angles. The error budget concerns polarization only. The model, mean, field, and temperature are treated as exact.
* The difference in thermodynamic free energy between the two preparations equals a relative entropy divided by $\beta$. Its leading weak-field coefficient determines the R43 probability. This gives the negentropy question from the 22 December note a particular physical reference and a separate dynamical test.
* An exact equilibrium response curve around zero field determines the full signed central spectrum with its weights. R43's repeated double-flip records alone can lose the sign. Two examples agreeing at every record length have fixed-weight polarizations 0.667793 and 0.740040.

The [derivation](Proof.md) states the assumptions, the conservation argument, sharp bounds and the reconstruction. An observation on the opposite side excludes the proposed equilibrium prescription **if** the rest of the calibration is sound. Failure to reach equilibrium, additional couplings, changed priors or field errors also deserve testing.

## Which preparation is attainable?

The [reservoir proof](Reservoir.md) derives the fixed-weight answer from a specific thermal Markov generator with visible contacts. Adding complete hidden contacts at arbitrarily small positive rates produces global Gibbs in the infinite-time limit. The limits of zero hidden coupling and infinite waiting time can therefore disagree. Run `python -B reservoir.py` for the [six matrix tests](reservoir.txt).

## Replay

Run `python -B check.py` in this directory with NumPy. The [standalone check](check.py) uses direct full-Hamiltonian diagonalization for both Gibbs preparations and separate coherent R43 evolution, compares 96 randomly rotated examples with the scalar formulas, checks the small-field slopes and tests 100 extremal inversions. [Recorded output](results.txt) used Python 3.12 and NumPy 2.3.5. Numerical checks support the written proof. There is no Lean formalization here.

## Remaining physical input

Finite tensor factors, the R43 interaction, an independently known field and the initial sector law are inputs. The static calculation assumes equilibrium within each sector. The reservoir model derives the limiting observable using positive thermal rates and specified contacts. A generic visible bath need not thermalize every sector. The choice of contacts, their rates and the actual waiting time remain open. The calculation identifies an observable difference between proposed dynamics without choosing the universal dynamics or a microscopic basis.
