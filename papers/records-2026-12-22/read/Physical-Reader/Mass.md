[All studies](../../ORDER.md) · [Original source](../../collection/Physical-Reader/Mass.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Different matter, identical records

**Bounded Observer · Selection test · 21 December 2026**  
[Guide](README.md) · [Collector](Receiver.md) · [Packet states](Packets.md) · [Calculation](../../collection/Physical-Reader/massline.py) · [Results](../../collection/Physical-Reader/massline.txt) · [Selected checks](../../collection/Physical-Reader/ReadMass.lean)

**Can the ability to make these records select what the reader must be made of?** In this class of prescribed local quantum field measurements, a continuous range of different masses implements exactly the same two-output probability law for every incoming signal state. The fields whose mass changes are the very ones carrying the readings. A second kind of observation can distinguish them.

## 1. Keep the question fixed

Fix the laboratory radius $R$, both target smearings, observation time 3, gain $B=216\pi$ and output radius $1/4$ of [Receiver](Receiver.md). Vary the common probe mass in dimensionless units,
$$
 1/2\le m\le 2/3 .
$$
In ordinary units this is a change of $m_{\rm phys}cR/\hbar$ at fixed $R$. Allow the two prescribed switch functions and the incoming probe state to be designed for each mass. No signal-dependent tuning is permitted.

The free retarded tail bound holds uniformly since its Bessel argument stays below 2. Thus $v_0\ge B(1/2)^2/(16\pi)=27/8$. The advanced operator norm bound increases with mass by its nonnegative power series, so the upper bound 1.23 remains valid. Reuse the inverse proof with pointwise 1-norm ball $G=0.275$ and $L=2(1.23)(0.83)$. Then

```math
 \frac{0.73}{27/8-LG}<0.260,\quad
 \frac{0.73L}{(27/8-LG)^2}<0.189,\quad
 \frac{G}{\sqrt2\,m}<0.389 .
```

Every mass in the interval therefore admits the smooth local inverse and the classical energy margin. It gives the same two signal observables $X_j$, each with an additive probe contribution $N_j$. Their commutators are $iC$ and $-iC$, respectively, independent of mass.

## 2. Match the entire probability distribution

Use the [centred Gaussian probe preparation](Packets.md) for each mass. It has finite free energy, noise variances $C/2$ and zero symmetrized covariance. Keep the probes independent of the signal. For every $q\in\mathbb R^2$,

```math
 \boxed{\mathbb E\,e^{i q\cdot M}
 =\left\langle e^{i q\cdot X}\right\rangle_{\rm signal}
 \exp\!\left[-C(q_1^2+q_2^2)/4\right].}
```

The left side is the ordinary characteristic function of two commuting readouts. On the right use one Weyl exponential of a real linear combination of signal operators. Splitting it into two signal exponentials without the commutator phase would change the result. Signal and probe terms commute, giving the factorization. The Gaussian factor is determined by the probe covariance. Characteristic functions determine probability laws.

This also holds for non-Gaussian signal inputs. Any fixed processing of just these two values, including comparing, copying, storing or reporting their signs, inherits the equality of laws. Repetition on independent fresh trials cannot tell the masses apart. With fixed $h,B$ the [phase-write energy](Write.md) is the same as well. The input preparations, switch functions, transient stress, free output evolution and full backaction need not agree. This argument concerns record probabilities. It does not identify the complete measurement instrument or its action on the remaining field.

## 3. Measure what the two recorded numbers left out

On fresh repetitions leave the free receiver undisturbed after collection. For either probe let $Y_h(t)=-B\int h(x)\langle\chi(t,x)\rangle d^3x$. The free field equation implies $Y_h''-Y_{\Delta h}+m^2Y_h=0$. Instead of differentiating noisy data, choose a twice differentiable pulse $\zeta$ with compact support in the free interval and integral one. Use three weighted averages
$$
 D=\int\zeta Y_h,\qquad S=\int\zeta Y_{\Delta h},\qquad T=\int\zeta''Y_h .
$$
No pointwise field derivatives are needed. The derivatives are on known weights. Integration by parts gives $m^2=(S-T)/D$ whenever $D\ne0$. This test uses extra spacetime information. One needs access to the outgoing probe, and calibrated times, positions, signs of the weights and mean estimates across runs. With an unknown source or a different dispersion law the quotient need not be constant across windows.

[The replay](../../collection/Physical-Reader/massline.txt) retains the same classical superposition for the mean signal and zero probe means. It reconstructs the free output by propagating the sources, and evaluates the Laplacian of the smooth radial test analytically. The pulse is proportional to $(1-((t-3)/0.2)^2)^4$ on $|t-3|\le0.2$ and zero outside. The quotient is computed without supplying the mass to the estimator. The simulator of course uses the mass to generate the waves.

| Probe mass | Largest sampled switch | Mean at reading 1 | Mean at reading 2 | Squared mass recovered from each |
|---|---:|---:|---:|---:|
| $1/2$ | 0.121855 | 0.956181470 | 0.562443596 | 0.250000 |
| $7/12$ | 0.100015 | 0.956181470 | 0.562443596 | 0.340278 |
| $2/3$ | 0.087551 | 0.956181470 | 0.562443596 | 0.444444 |

The probe noise variance is 0.03778984 per channel on this grid. The first test with 480 radial steps per unit missed the later mass estimate by about $4.6\times10^{-6}$, beyond the chosen $2\times10^{-6}$ refinement tolerance. Increasing to 720 and 1440 steps reduced the change to about $1.64\times10^{-8}$. This tests numerical consistency of the wave equation used to generate the data. It supplies no independent observation.

**Error requirement.** In the examples $D>0.55$. If each of $D$ and the combined numerator $S-T$ is known to absolute error 0.01, the quotient error is at most $(1+4/9)0.01/0.54<0.027$. The smallest separation among the three squared masses is $13/144>2(0.027)$. These three choices remain distinguishable under the stated errors. The [formal checks](../../collection/Physical-Reader/ReadMass.lean) cover the inversion and separation algebra. Achieving the assumed errors with physical sampling is an additional problem. A continuum of masses cannot be resolved exactly at finite precision.

## 4. What this rules out

The inference from these successful, repeatable readings to a unique mass fails, even with local collection inside a common causal geometry. We held the incoming question and the recorded evidence fixed. We allowed redesign of the measuring apparatus, exactly the freedom at issue in a claim about *existence* of an observer. Calibration over all amplitudes uses external controls. [Autonomous calibration](Calibration.md) introduces a further obstruction. This is neither a pair of complete self-consistent universes nor a theorem that no stronger physical requirement could select the observed spectrum.

A more demanding selection test would fix a closed energy supply and controller Hamiltonian, require a stated accuracy over a bounded family, include the extra propagation measurements, and count the information the apparatus must keep about its own construction. If continuously different masses still pass all of those requirements, the remaining freedom must be explained elsewhere.
