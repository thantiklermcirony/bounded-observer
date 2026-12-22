[All studies](../../ORDER.md) · [Original source](../../collection/Measurement/Inside.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What can a world measure against itself?

**Daniel John Murray’s Bounded Observer programme · 22 December 2026 · Research draft**

[Start here](README.md) · [Finite reconstruction proof](../../collection/Measurement/Sharing.lean) · [Test on a connected range](../../collection/Measurement/inside.txt) · [Clock prediction](Response.md) · [Reproduce](Checks.md)

## Begin with the result a finished theory would owe us

Put the laboratory, its reference and its notebook inside the proposed world. A measurement ought to have the same meaning when the reference is described in the calculation. This condition is reciprocal. A proposed physical law has to support the observer that uses it. The observations tell us which differences between laws are accessible to that observer. We leave the underlying substrate open.

Here is one case where we can work backwards all the way **at the level of equilibrium probabilities**. A system exchanges charge with a second finite copy of itself. The copy pays for every unit the system gains. A sequence of yes-or-no comparisons fixes a table of relative free energies. A second sequence at twice the size fixes a response involving energy and pressure. That is precisely the combination needed by a proposed gravitational clock, subject to a physical matching condition.

Three different statements must be distinguished.

1. **Exact.** We can characterize all probability tables that give the same answers to these questions, and reconstruct the accessible information.
2. **Tested in a model.** We estimate the answers from simulations of a specified spin field and compare with separately calculated candidate energy levels.
3. **Still required.** A theory of a world with observers must produce the two systems, their preparation, exchange, readout and memory under its own dynamics. These calculations use an external simulator. They leave that physical implementation open.

## 1. Give the measuring instrument a finite share

Assume two distinguishable copies of a finite system at one inverse temperature $\beta$, with fixed total charge $2q$. Take the weak-contact equilibrium limit in which the charge weights factor, and write $Z_i>0$ for a single system's partition sum at charge $i$. This is a canonical thermal assumption. An isolated pair at fixed total energy generally needs an additional sum over energy sharing. No rate of equilibration is assumed.

At a fixed $q$, compare the split $(q,q)$ with the two ways of transferring $j$ units. Restrict the question to these three possibilities. The odds of **one specified ordering** against the equal split and the probability of **either unequal ordering**, respectively, are

$$
 R_j(q)=\frac{Z_{q-j}Z_{q+j}}{Z_q^2},\qquad
 p_j(q)=\frac{2R_j(q)}{1+2R_j(q)}.
$$

These remain unchanged under $Z_i\mapsto e^{a+bi}Z_i$. The additive constant and the energy per unit supplied by a common tilt disappear. The copies can be finite and the charge bounded. Conditional selection matters. The probability for $j=2$ omits $j=1$ and all larger transfers. It is not the frequency of an arbitrary unequal split.

For the simulation we recover the same odds using $P_h(q-j)P_h(q+j)/P_h(q)^2$ in one tilted ensemble. Neither the value of $h$ nor the mass calibration is used by this estimator. The tilts still affect how precisely it can be estimated. These are reconstructed equilibrium probabilities. We have not watched two rings exchange particles.

## 2. The complete ambiguity and the way to remove it

Let $f_q=\log Z_q$ and $r_q=\log R_1(q)$. Each answer gives a discrete curvature

$$
 r_q=f_{q-1}-2f_q+f_{q+1}.
$$

If two tables agree at every interior center of a connected integer interval, the difference of their successive slopes is zero. Hence their log weights differ by exactly $a+bq$ on that interval. Conversely such a change cancels from every comparison. This is also the entire ambiguity for any collection of identical independent copies restricted to a fixed total charge. An affine change multiplies the weight of every allowed partition by the same constant, and two copies already suffice to prove necessity when the comparisons at each total are available.

In the spin model charge reversal gives $Z_{-1}=Z_1$ in zero field, so $r_0=2(f_1-f_0)$. For $1\le n\le N$, the full reconstruction is

$$
 \boxed{f_n-f_0=\frac n2 r_0+\sum_{q=1}^{n-1}(n-q)r_q .}
$$

Thus reflection and comparisons centered at $0,\ldots,N-1$ determine all relative weights through $N$. They leave the absolute normalization unknown. The result is a finite difference identity under the stated conditions, with a [machine-checked proof](../../collection/Measurement/Sharing.lean). No infinite sequence of measurements or assumption about the geometry of space is required. Each center uses a different prepared total. For a general table a single pair at one total need not supply all these comparisons.

**Can the whole preparation have just one total?** Yes in the equilibrium model. Take four identical copies at total zero. For every interior $q$ compare $(q-1,q+1,-q,-q)$ with $(q,q,-q,-q)$. The last two weights cancel exactly. With reflection there is an even shorter route. A single pair at total zero gives $Z_q^2/Z_0^2$ from the odds of $(q,-q)$ against $(0,0)$. This is logically sufficient and statistically expensive. The simulation below uses separate tilted runs to make the local comparisons accessible. It does not sample one closed four-copy experiment.

Two important failures follow immediately.

* Without reflection or an equivalent calibration a term proportional to charge is unobservable. Even with reflection, adding the same energy to all sectors leaves these measurements invariant. Treating that missing absolute energy as zero in gravity would introduce an extra assumption.
* If a required interior comparison is missing, a change in slope there can escape detection. Three well-separated charge centers alone cannot reconstruct the intervening law.

## 3. What finite precision costs

The dimensionless centered cost $B_n=\beta(\mathcal F_{n+1}-\mathcal F_{n-1})/2$ has a simpler formula,

$$
 B_n=-\frac{r_0}{2}-\sum_{q=1}^{n-1}r_q-\frac{r_n}{2}.
$$

A uniform absolute error $\epsilon$ in each log odds permits up to $n^2\epsilon/2$ error in the relative log weight, $n\epsilon$ in the cost and $2n\epsilon$ in the difference of costs between two sizes. These deterministic bounds are sharp for coherent errors of the appropriate signs. Precision matters even when identifiability is perfect. The smaller of the two outcomes can become rare, so the cost of collecting the necessary records is a separate issue. For example, at $q=0$ a large gap suppresses transfers of both signs.

## 4. Test the reconstruction from beginning to end

The original three centers did not span an interval. We therefore made **204 new runs** at $F=2.0$ with six separately seeded streams for every center from 0 to 16, first on $63\times32$ and then on $126\times64$. The tilt schedule used rough level estimates and previous runs for efficiency. Reconstruction reads only the three neighboring counts at each center. It uses no tilt, mass, scattering amplitude or energy input. At zero we kept 520,000 closures per stream, and elsewhere 100,000. We evaluated the sum above and separately rebuilt the full sequence by recurrence, checking agreement.

An independent route uses [the original probability ratio](Measurement.md), including its known tilt, in runs outside this interval sample. We compare the results in thermal units before using any length or mass ruler.

One of the original six larger-ring runs at zero saw no positive transfer. The log odds for that run are undefined. We kept the data and used six new streams of 6.4 million retained closures each at each origin, replacing both origin groups in the reconstruction. The smallest new side count on the larger ring was 3,497. Successive closures are correlated.

| Method | $B_{16}$ at 63 | $B_{16}$ at 126 | Difference |
|---|---:|---:|---:|
| Reconstructed from sharing, longer origin runs | 11.709 ± 0.251 | 15.446 ± 0.516 | **3.737 ± 0.694** |
| Direct, separate samples and known tilts | 11.215 ± 0.023 | 15.529 ± 0.043 | **4.314 ± 0.049** |

The first width differs by about two combined sampling errors. The difference of differences is 0.577, within one combined sampling error. In mass units the two responses are 0.921 ± 0.171 and 1.064 ± 0.012. The reconstruction is too noisy to establish close agreement. It used far more samples for less precision.

As a sensitivity check, pool the six histograms at each center before taking logarithms, without adding artificial counts. The pooled change is 4.104 ± 0.650 with the original origins and 3.613 ± 0.476 with the longer ones. A delete-one-stream bias correction gives 3.979 and 3.586 respectively. The pooled errors add the separate center jackknife variances with squared reconstruction weights. Without any origin, the change of the cost at 16 relative to the first unit still follows from centers 1 through 16. It is 0.085 ± 0.661 between the two sizes. The data cannot reliably resolve that smaller contrast.

**Why not just wait for equal and opposite charges?** From the reconstructed table the estimated base-ten log odds of $(16,-16)$ against $(0,0)$ are $-109.7\pm2.7$ on the smaller pair and $-158.8\pm5.0$ on the larger. These are inferred logs, not sightings of rare events. Reflection at zero total makes the answer identifiable in principle. Preparing a chain of smaller comparisons changes the sampling problem radically. Creating those preparations is itself a physical task.

The comparison is between two estimators of the same equilibrium model. Correlations within a stream, bias of logarithms of sampled counts, and equilibration error can matter. For the main reconstruction, quoted uncertainties use six disjoint groups of streams, preserving the run labels across centers. The [raw interval histograms](../../collection/Measurement/interval.txt) and [split checks](../../collection/Measurement/inside.txt) include every run.

## 5. A test at larger charges

At 377 sites with 188 time steps we reconstructed the following binary probabilities from the original single-ring samples. For each candidate we used the lowest-state approximation $Z_q\propto\exp(-\beta E_q)$ in the same odds. The approximation and the continuum energies bring in the temperature and mass calibration. **The observed side of this comparison does not use them.**

| $q$ | Transfer $j$ | Reconstructed $p_j$ | Reference | Modified |
|---:|---:|---:|---:|---:|
| 16 | 1 | 0.527 ± 0.011 | 0.559 | 0.663 |
| 16 | 2 | 0.238 ± 0.041 | 0.243 | 0.651 |
| 60 | 1 | 0.620 ± 0.021 | 0.584 | 0.667 |
| 60 | 2 | 0.385 ± 0.026 | 0.326 | 0.666 |
| 128 | 1 | 0.594 ± 0.021 | 0.594 | 0.667 |
| 128 | 2 | 0.399 ± 0.013 | 0.366 | 0.667 |

The reference is closer in all 36 main comparisons including the other grids and time extents, and 11 of 12 tilt checks. These reuse the earlier histograms. In the offset test at charge 60, tilt 7.025 and transfer 1, the modified estimate is slightly closer. At 60 and transfer 2 the original halves give 0.454 and 0.322. At 16 and transfer 2 the offset estimates are 0.184 and 0.141 against the original 0.238. These shifts preclude claims of precision agreement. See [all results](../../collection/Measurement/pair.txt).

## 6. What has been joined

The observer's allowed comparisons fix the second differences. The field symmetry supplies one missing slope. Thermal mechanics converts a change in those quantities with size into a particular combination of pressure and energy. [The next calculation](Response.md) states the exact integral and checks the implied ordering of two proposed interactions.

One can see both the reach and the limit of an internal description here. A convention for the energy per charge can be fixed by a physical symmetry. The common contribution to all energies remains invisible to the sharing experiment. A candidate for gravity has to account for what that reference leaves out.
