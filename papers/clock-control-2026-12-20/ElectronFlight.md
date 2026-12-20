# How much can five electron flight times decide?

[Free motion theorem](EnergyTransport.md) · [Reproduction](EnergyTransport.py) · [Numerical report](EnergyTransport.txt)

This is a retrospective check of one familiar consequence of the proposed rest condition. The records give no three-carrier test and no independent measurement of the centre of energy.

## 1. What was measured

William Bertozzi measured electron bursts over 8.4 m. The first two numeric columns below transcribe accelerator settings and Table I of [the 1964 paper](https://doi.org/10.1119/1.1970770), pp. 552–554, also available in [this scan](https://armelmartin.mon-site-a-moi.fr/doc/cours/adoc_bertozzi_article.pdf#page=6). The text following Fig. 2 gives an absolute timing error below 0.7 ns and discusses sensitivity to changes of about 0.3 ns. We use 0.7 ns as a separate interval per reading. These are neither standard deviations nor a model of the shared calibration. The final two columns are calculated here.

| Run | Setting in MeV | Observed ns | Fixed inputs, ns | Example with two free parameters, ns |
| --- | ---: | ---: | ---: | ---: |
| a | 0.5 | 32.3 | 32.4726 | 32.9090 |
| b | 1.0 | 30.8 | 29.7737 | 30.2288 |
| c | 1.5 | 29.2 | 28.9703 | 29.4347 |
| d | 4.5 | 28.4 | 28.1931 | 28.6700 |
| e | 15 | 28.0 | 28.1053 | 28.5841 |

The accelerator beyond injection was off for a–c. Run d gained energy over about its first metre. In e the energy rose along much of the path. On p. 555 the paper reports separate calorimetric checks at the settings of c and d, about 1.6 and 4.8 MeV with roughly ten per cent error. Run b has no such direct energy check in this table. Do not assign that ten per cent as an independent uncertainty to every setting.

## 2. Direct and fitted comparisons

On the measured axis write $E^2=m^2+C^2p^2$ with rest **energy** $m$, kinetic energy $T=E-m$, flight length $L$ and $A=L/C$ in ns. Differentiating gives

$$
 t(T)=A f_T(m),\quad f_T(m)=\frac{T+m}{\sqrt{T(T+2m)}} .
$$

For a segment over which energy increases uniformly with distance between $x$ and $y$, replace the factor by $[g(y)-g(x)]/(y-x)$ with $g(T)=\sqrt{T(T+2m)}$. Weight segments by length. For illustration take the first metre of d and e to run from 1.5 to 4.5 MeV, then d coasts and e rises uniformly to 15 MeV. This is one explicit profile, with no claim to have recovered the exact acceleration history.

For the fixed column use [the SI value of light speed](https://www.bipm.org/en/si-base-units/metre) and [the NIST electron rest energy](https://physics.nist.gov/cgi-bin/cuu/Value?mec2mev%7Csearch_for=atomnuc) of 0.51099895069 MeV. At exact nominal settings, length and calibration, b misses by **1.02633 ns**, still outside the timing interval allowing another 0.05 ns of tabulation rounding. This contradicts a timing-only account with all those inputs fixed. It cannot distinguish energy calibration, flight-path or timing systematics from a different propagation rule. It is no discovery of a failure of relativity.

For the example column choose $m=0.5$ MeV and $A=28.5$ ns after looking at the table. Each miss is below 0.61 ns. This illustrates the freedom of the model family. It gives no reason to change the measured values of the physical constants.

## 3. How well could any member of the family do?

**[P]** Keep only the three unaccelerated times, exact nominal energies, and allow any positive $A,m$. The smallest possible maximum absolute timing miss lies between **0.45193 and 0.45194 ns**.

For lower energy $a$ than $b$, $f_a/f_b$ increases strictly with $m$ because $\partial_m\log f_T=m/[(T+m)(T+2m)]$. Label the observed times $x,y,z$ in order of increasing settings $a,b,c$. At an error budget $s$, both inequalities must hold,

$$
 f_a/f_b\le (x+s)/(y-s),\qquad f_b/f_c\ge(y-s)/(z+s).
$$

Set $`m_*=0.44898029007`$ MeV. At the lower endpoint both inequalities are violated there. Smaller masses violate the second, larger masses the first. At the upper endpoint that mass and $A=28.85440883$ ns work. The [script](EnergyTransport.py) checks all inequalities by squaring positive rational quantities.

If e never exceeds its nominal final energy, its time must be at least the constant-energy 15 MeV time. In the second inequality replace c by e and z by 28 ns. The same lower-bound proof now gives a required miss above **0.56469 ns** for the five-run problem, even without knowing the acceleration profile. The upper certificate at 0.56470 ns in the script fits just the three idealized endpoint times a,b,e. It makes no claim about an accelerating trajectory. The explicit example above supplies a feasible five-run illustration under its chosen profiles.

**Conclusion.** A few flight times can constrain the shape while leaving the calibration underdetermined. A direct falsifier of the triple assumption would require independently prepared translation labels and calibrated energies including the energy zero, or measured energy currents. These historical data have neither set of readings.
