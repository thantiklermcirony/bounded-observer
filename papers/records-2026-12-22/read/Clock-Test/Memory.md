[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Test/Memory.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much clock does one bit require?

**Daniel John Murray’s Bounded Observer programme · 22 December 2026 · Local research draft**

[Overview](README.md) · [Try changing the reader](../../collection/Clock-Test/index.html) · [Spin calculation](Field.md) · [Records and verification](Checks.md)

## Question and answer

Imagine a physical law has two possible completions. They assign the same energy to every stationary level in a model. Every charge comparison in the [earlier test](../Measurement/README.md) gives the same answer. Let the geometry evolve. The histories now differ. Could a part of that world tell which happened, using only its clock?

There are three different answers in the model below.

* **An ideal record.** With unlimited accuracy the calculated phase histories can be separated. Their means differ by about 0.00002273 radians at a specified area.
* **A single finite clock.** With the stated energy and momentum spread, even the best single measurement of just that clock at this event gives at most **50.022%** correct at equal prior probabilities.
* **A larger apparatus.** A prepared relative clock coupled to a binary memory gives **92.96%** average correct in a collective model with 550,000 copies of the matter cell. The same apparatus with a broader trigger gives **63.07%**.

These are conditional theoretical probabilities. The model supplies the preparation, trigger and memory interaction explicitly. No physical clock has been built. The numerical count of copies depends on all the stated choices.

## 1. Count the apparatus

Use the [two-site spin field and geometry](Field.md) at charge 2, initial thermal length 3, angular cutoff 8, initial length 2, area 1 and $K=0.65$. Let $V=L\mathcal A$ denote volume per cell. In the collective version there are $N$ identical matter sectors and one common geometry. Multiply the gravitational action and the matter stress integrals by $N$. Couple one spatially uniform clock to the common volume $NV$. Local matter coupling continues to use the area **per cell**. This added extensivity assumption keeps densities fixed. It supplies a coherent resource and gives no mechanism for building such an apparatus locally.

Set $\kappa=4K$. For the free clock with momentum $P$,

```math
 H_c=\frac{P^2}{2\kappa NV},\qquad
 \mu=\langle P\rangle,\qquad
 \eta=\frac{\mathrm{Var}\,P}{\mu^2},\qquad
 w=\frac{\mu}{\kappa NV}.
```

Here $w$ is the mean phase speed, or equivalently the coefficient defining the integrated phase parameter $`\chi=\int w\,d\tau`$. A periodic angle need not have a globally defined mean. The probability calculation uses the unitary evolution, with no globally defined angle operator.

The density and both pressures equal $\kappa w^2(1+\eta)/2$. They enter the Einstein equations during the calculation. Use $\eta=0.01$ and initially $w=0.16/\sqrt{1+\eta}$. This keeps the initial energy **per cell** at 0.06656 including the momentum spread. Choose the initial transverse rate $h=w$. The constraint then gives $H_{\rm exp}/w=E/(4KVw^2)+\eta/2$ with $E$ the matter energy per cell. Relative to the perfectly sharp momentum calculation this changes the geometry. [The evolution](../../collection/Clock-Test/register.py) uses increasing log area $y$ as its independent variable and integrates the mean phase along the way. The clock is not read to stop the evolution.

**One cell uses an unwrapped coordinate.** This is an optimistic allowance of arbitrary real momenta. A single $2\pi$ rotor at that size cannot have both nominal moments. Its integer momentum would obey $P(P-1)\ge0$, requiring variance at least $\mu(1-\mu)=0.14250$ when $\mu=0.82787$, whereas the stipulated variance is 0.00685. The collective periodic construction in §3 uses actual integer momenta and recomputes its mean speed. The two protocols therefore do not describe the same device simply resized.

At the common event $y=0.12$ the calculated phases for the nominal budget are 0.05865542531 and 0.05867815340. Write their absolute separation as $\delta$. The values come from distinct evolutions of the coupled equations. The normalization of the clock, the chosen volume, and the chosen initial state matter.

## 2. A single-read bound

**Scope.** Identical initial clock states under both hypotheses. Equal priors. One terminal observation of the clock, possibly with an initially correlated inert reference, at the same area. No measurement of the matter, longitudinal length, metric history or extra time standard. Geometry is classical and responds to mean stress. A sequence of observations with feedback or a different instrument defines a different problem.

The two free propagators commute. Their relative unitary is $\exp[-i\delta P^2/(2\mu)]$ up to reversing the sign. For an initial pure clock the overlap is the expectation of this unitary. For a mixed clock purify it and allow access to the purification. Discarding information cannot improve the optimum. With $a$ a lower bound on the modulus of that overlap, the [binary quantum discrimination formula](https://arxiv.org/pdf/2504.00747#page=3) gives

$$
 p_{\rm correct}\le \frac{1+\sqrt{1-a^2}}2 .
$$

The elementary inequality $|e^{iz}-1|\le |z|$ gives the first bound $`a\ge[1-\delta\mu(1+\eta)/2]_+`$, where brackets mean the positive part. It yields 50.218% at one cell. The [first calculation](../../collection/Clock-Test/register.txt) retains this weaker check.

**Use the measured momentum spread as well.** Write $P=\mu+R$, $\langle R\rangle=0$, $\langle R^2\rangle=\sigma^2=\eta\mu^2$. Drop the global phase. Removing the quadratic remainder $\delta R^2/(2\mu)$ changes the complex overlap by at most $\delta\sigma^2/(2\mu)$. With $u=\delta\sigma$ in $[0,\pi/2]$, the remaining real part is bounded below by $\cos u$. Therefore

```math
 \boxed{a\ \ge\ [\cos u-\tfrac12\sqrt{\eta}\,u]_+ .}
```

To prove the cosine step, for $`0<u\le\pi/2`$ use
$$
 \cos z\ \ge\ \cos u + \frac{\sin u}{2u}(u^2-z^2).
$$
On $0\le z\le\pi$ the difference has derivative $z(\sin u/u-\sin z/z)$, negative before $u$ and positive after it, because $\sin z/z$ decreases there. Indeed $\sin z-z\cos z$ has derivative $z\sin z\ge0$ and vanishes at zero. Beyond $\pi$ the right side keeps decreasing from a value at most $-1$. Evenness covers negative $z$. Taking the expectation at $z=\delta R$ cancels the quadratic correction exactly. Zero variance follows separately. This argument needs no Gaussian assumption.

Since $\mu=N\kappa V_0w_0$, the bound is a resource test. At the nominal cutoff-8 gap, a 90% success rate needs $a\le0.6$. The root of $\cos u-0.05u=0.6$ implies **at least 463,240 cells** on the central numerical inputs. At cutoff 9 the corresponding number is 463,158. Report this as roughly 463,000. The count is necessary for this specific ideal terminal comparison at fixed density, and it is not a universal minimum for an observer. In particular, a finite-duration memory interacting across a range of areas is a separate protocol.

## 3. A definite bit, with no external time switch

Split the collective inertia equally between two periodic rotors. Use opposite integer momenta $(P/2,-P/2)$, so total angular momentum is zero, the conjugate coordinate is half the angle difference and the effective kinetic energy is precisely $H_c$ above. In the two-dimensional subspace use $P=11k,9k$ with even $k=45532$. Start in an equal coherent superposition. Then $\mu=10k$ and $\sigma=k$. With $N=550000$ the integer choice slightly changes the initial speed to 0.15920280. The evolution is rerun at that speed. The energy per cell is 0.06655736.

Write $X,Y,Z$ for the Pauli operators in the two momentum branches. Up to the common phase the clock evolves by $\exp(-ik\chi Z)$. Thus an ideal comparison at the common event has optimal success $(1+|\sin(k\delta)|)/2$. It is close to the bound in this range without claiming exact optimality for arbitrary states. The relative phase, including the orientation of the readout, is part of the preparation.

Choose the reference phase $c$ as the midpoint predicted at the lower angular cutoff 7, then keep that setting for both hypotheses at cutoffs 8 and 9. Define $B=-\sin(2kc)X+\cos(2kc)Y$. Its free expectation is $\sin(2k(\chi-c))$. A qubit memory starts in the positive $Z$ state and has zero free Hamiltonian. Couple the pair and memory through

```math
 H_{\rm int}=g(y) B\otimes Y_{\rm memory},\qquad
 g(y)=\frac{\pi}{4\,t_0\,b}\cos^2\!\left(\frac{\pi(y-y_0)}{2b}\right)
 \quad (|y-y_0|\le b).
```

Outside that interval set $g=0$. The center is $y_0=0.12$. The calibration $t_0=16.2900905$ is the average of the two predicted $d\tau/dy$ values at the center at cutoff 7. The pulse depends on geometry. It needs no instruction from an outside clock during evolution. For a negligible phase change during the pulse, its integral is approximately $\pi/4$ and the memory's final mean $X$ equals the incoming mean $B$. [The actual calculation](../../collection/Clock-Test/bit.py) evolves the full four-amplitude state through the finite pulse with the phase and lapse from each geometry. Positive $X$ records the later phase. After the pulse this memory observable is conserved.

**Stress during writing.** The interaction mixes the two relative momentum states and conserves total rotor momentum. In the branch subspace the free clock Hamiltonian is a scalar plus a multiple of $Z$. The expectations of $Z\otimes I,X\otimes Y,Y\otimes Y$ are initially zero. Their commutators with both Hamiltonian terms close on these three operators, so all three means remain zero. Consequently the clock mean energy retains its free value. Both the interaction mean and the stress contribution proportional to $g'(y)\langle B\otimes Y\rangle$ vanish. This is why one can solve the same mean geometry first and integrate the pulse on it. It does **not** mean building the interaction is free. At half-width $10^{-6}$ the peak coefficient is about 48,213 in model units. The rms interaction energy at the peak equals that scale. Fluctuations of its metric derivative can be much larger. Mean classical gravity ignores them.

## 4. Reliability and failure

| Trigger center error in log area | Half-width | Correct under first law | Correct under second law | Equal-prior mean |
|---:|---:|---:|---:|---:|
| 0 | 0.000001 | 94.00% | 91.91% | **92.96%** |
| −0.000001 | 0.000001 | 94.99% | 90.69% | 92.84% |
| +0.000001 | 0.000001 | 92.93% | 93.06% | 92.99% |
| −0.000010 | 0.000001 | 99.91% | 76.54% | 88.22% |
| +0.000010 | 0.000001 | 79.94% | 99.49% | 89.72% |
| 0 | 0.000010 | 92.39% | 93.56% | 92.97% |
| 0 | 0.000100 | 62.41% | 63.73% | **63.07%** |

The centered narrow result at cutoff 9 is 92.96% as well. Omitting the pulse gives 50%. Reversing the measurement orientation exchanges correct and incorrect records. [All rows](../../collection/Clock-Test/bit.txt)

A separate [unwrapped Gaussian clock check](../../collection/Clock-Test/register.txt) illustrates the role of preparation. At one million cells the chosen focused state gives 96.73% for a threshold measurement. With the same momentum distribution but no focusing phase, the same measurement gives 50.08%. Those estimates assume a real coordinate, a particular initial phase correlation and a direct terminal readout. They do not describe the periodic two-component memory above.

## 5. Why this matters and where it fails

A difference in the equations can be perfectly real in the model yet effectively invisible to a part of that model. Whether it can be learned depends on available coherent resources, preparation, precision and the measurement channel. The [formal proof](../../collection/Clock-Test/Tangent.lean) verifies the cosine step and its finite weighted version. The bound, the constructed bit and the broad-trigger failure quantify three separate parts of that statement.

The collective preparation, opposite momenta, common geometry, sharp area control, two-state interaction, calibration and final interpretation are supplied. The model uses one global coupling and classical mean gravity. It has no derivation of local preparation, protection from decoherence, the equipment that senses area, the controller's energy, or a bound on metric fluctuations. A persistent qubit correlation need not be an autonomous observer. A physical reader still has to use that record to predict a later event and learn whether to trust it.
