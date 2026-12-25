# What if we can prepare only one initial state?

**R151 · Consequence and data quality check · Exploratory**

[Main paper](README.md) · [Proofs](Mirror.lean) · [Calculation](spectra.py) · [Transcript](spectra.txt)

Four reflections compare two different initial states. A laboratory with only one reproducible starting state can still test a consequence using pulses of different strengths.

## 1. A straight line in directly exchanged quantities

Use $X=E-LP$, $Y=E-RP$, and $g=R-L$. The incident and reflected momentum magnitudes $p,q>0$ shift these coordinates by $gp,-gq$. At the initial state put $x=X-A$, $y=Y-B$. Keeping the mirror on the same shell gives

$$
(x+gp)(y-gq)=xy,\qquad \frac{p}{q}=\frac{x}{y}+\frac{g}{y}p .
$$

Hence two pulse strengths predict the third. Conversely if $p/q=\alpha+\beta p$ with $\alpha,\beta>0$ for a set of pulses from this same state, put $x=g\alpha/\beta$ and $y=g/\beta$. This produces a shell through the initial state and every resulting state. [Mirror.singleStart and Mirror.responseLine](Mirror.lean) check the two algebraic directions. The experiment does not force unobserved states to continue on that shell.

With $R=-L=1$, the body initially at the bottom of the centred shell and photons exactly reversed, $x=y=m$. The observed consequence is

$$
\frac{1}{q}-\frac{1}{p}=\frac{2}{m}.
$$

This is the usual backscatter formula, with light speed set to one. Incoming and outgoing photon energies are then the respective momentum magnitudes. Interpreting $m$ as a rest energy also needs a choice of energy zero. A common multiplicative miscalibration of the two energy scales changes the inferred $m$, while preserving constancy across rows. Offsets, different detector responses or angular spread can spoil the comparison.

## 2. A check on published readings

We transcribed the three **measured** columns from Table 1 of [S. R. Prutchi and D. Prutchi's experiment note, page 8](https://www.diyphysics.com/wp-content/uploads/2012/01/Compton-Scattering-Experiment-by-Prutchi.pdf#page=8), also available [from UC Davis](https://122.physics.ucdavis.edu/course/cosmology/sites/default/files/files/Gamma%20Spec/Compton%20Scattering%20Experiment.pdf#page=8). The authors identify these as visual estimates with a two-point calibration. These are spectral features from an educational demonstration, with no per-row uncertainty model. We did not use their predictions to generate measurements.

Treat the reported photopeak $p$, backscatter feature $q$ and Compton edge $z$ as three estimates for the ideal limit. **They are separate spectral features. They are not a coincident photon and electron from one recorded event.** In particular an edge from a different line would not have to complement a given backscatter feature. We test whether a simple pairing by printed row is defensible.

| Row | $2pq/(p-q)$ in keV | $p-q-z$ in keV |
|---|---:|---:|
| Cesium | 514.41 | +5 |
| Cobalt, first | 509.29 | −8 |
| Cobalt, second | 500.65 | +92 |
| Sodium | 513.57 | 0 |
| Barium | 514.50 | −17 |

Both cobalt rows list the same returned energy and the same edge despite distinct incoming energies. Keep both. The second row alone requires at least $92/3$ keV movement of some entry for energy closure if all three are allowed equal absolute tolerance. No change in the mirror law can fix that accounting residual at zero tolerance.

## 3. How much movement would a joint fit need?

Let each included energy move independently by at most $h$ keV. Seek the smallest $h$ allowing a common positive value $b=1/q-1/p$ in every row. This is a deterministic sensitivity calculation. It permits more freedom than a shared calibration curve. No probability is assigned to any allowed change.

| Rows | Input and return only | Also require $p=q+z$ |
|---|---:|---:|
| All five | 1.9380 keV | 30.6667 keV |
| Omit second cobalt row | 0.7086 keV | 6.9865 keV |
| Omit both cobalt rows | 0.0903 keV | 6.9865 keV |

The exclusions are post hoc sensitivity checks. The primary result uses all the data. Without the edge, each interval for $b$ follows by monotonicity. With the edge, put $p=q+z$ so $b=z/[q(q+z)]$. It decreases in $q$ and increases in $z$. On the rectangle for $q,z$ cut by the interval for their sum, maximize $q$ and minimize $z$ together for the lower bound. Reverse both for the upper bound. The endpoints are feasible whenever the intersection is nonempty. Every intermediate value is attainable by continuity. Intersect the five intervals and bisect the movement tolerance. The [script](spectra.py) uses rational arithmetic through the bisection and rounds only the reported results.

These figures show why **a convincing fit to two readings need not validate the proposed assignment of a third**. The exercise supplies no test of the four-state product, no rejection of ordinary Compton scattering and no independent evidence for the Bounded Observer programme. A stronger study needs independently calibrated trial labels, incident and returned energies, a separately identified recoil, an angular acceptance model, uncertainties and a count of all missing returns. A published data product constructed using the proposed energy law itself cannot independently establish that law.
