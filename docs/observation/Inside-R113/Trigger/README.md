[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R113/Trigger/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A clock can hide the interaction it measures

[R113](../README.md) · [Instrument](../Material/README.md) · [Interval code](../../../../papers/observation-2026-12-24/Inside-R113/Trigger/model.py) · [Bounds](../../../../papers/observation-2026-12-24/Inside-R113/Trigger/results.txt) · [Recovery](../Decode/README.md) · [Interactive](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R113/index.html)

## 1. From outside readings to permanent local records

In [R112](../../Inside-R112/Meter/README.md) the input data were two log stretches at externally specified proper times. Here the records are two **phase durations** generated within the expanding material. They respond to the same family of matter interactions and expansion rates. The data, stress and proof of identifiability all change.

Keep the paired field action, windings, launch spectrum and initial scales in [Equations](../../Inside-R112/Equations/README.md). Replace dust by the [clock material](../Material/README.md). The unknowns are the dimensionless matter coupling $\eta\in[0,12]$, a launch offset $|\xi|\le0.00005$, and the active fraction $\lambda\in[0,1]$. At the initial slice set
$$
 H_c=1/12+\xi,\qquad P=\sqrt{217/9000+\tfrac43(607/1920+1/12)\xi}.
$$
All other initial conditions agree. At launch the total material energy per coordinate volume is $\mu=0.001$ for every fraction. This choice keeps the Hamiltonian constraint. The scalar model and classical gravity are inputs.

Take one medium with conserved total number, fixed homogeneous composition and a common velocity. Active registers sense total number density relative to its known launch value. Thus their local variable is $s=\log(V/6)$ with $V=abc$. No measurement of the unknown fraction is supplied. Set

```math
 w_1=1/20,\qquad w_2=23/200,\qquad w_3=1/40,\qquad
 f_j(s)=(1-s/w_j)_+^2 .
```

With $B=1/4096$ define
$$
 u=\mu[1+B\lambda(f_1+f_2-2)],\qquad
 r=u/V,\qquad p=-u'/V .
$$
Here the prime on $u$ is differentiation in $s$. Pressure is positive during recording when active material is present. In each spatial Einstein equation replace the dust source by $\kappa(r-p)/2$. This matters even when the pressure is small. The density-dependent rates and the pressure come from the same Hamiltonian. The fluid model assumes a common medium and excludes relative drift.

Since $\dot s=\theta>0$, the completed durations are

```math
 J_j=\int_0^{w_j} \frac{f_j(s)}{\theta(s)}\,ds .
```

The definition extends continuously to the unloaded limit. At $\lambda=0$ it describes a calculation using a clock with no corresponding active material. The physical examples below include **strictly positive** fractions on both sides.

One element in the two-clock configuration stores $J_1,J_2$. In the split configuration replace $f_1$ by $f_3/4$ and $f_1-f_3/4$, retaining $f_2$. The three phase durations in the decoder's order are
$$
 A=J_3/4,\qquad B_1=J_1-J_3/4,\qquad C_2=J_2 .
$$
These rates are nonnegative and sum to the original total. For equal symmetric occupations the mean internal energy and its density derivative are identical functions of $s$ before and after splitting, with the same total rest offset. Consequently the **whole mean gravitational history** is unchanged. Fluctuations can differ. The split is chosen in the preparation, before observing the unknown law. It cannot recover missing information from a pair of already frozen clocks.

## 2. Two readings really can agree exactly

The [directed calculation](../../../../papers/observation-2026-12-24/Inside-R113/Decode/probe.txt) supplies this bracket. The table rounds the records after subtracting common baselines only for ease of comparison. Below $X=10^{12}(J_1-0.034810888)$ and $Y=10^{12}(J_2-0.08094212)$.

| Active fraction | Coupling | Initial rate shift | $X$ | $Y$ |
|---:|---:|---:|---:|---:|
| 1 | 0.035 | 0 | −182.08 | 9585.71 |
| 1 | 0.040 | 0 | −238.27 | 8461.07 |
| 1/2 | 0 | $-5.30\cdot10^{-8}$ | −134.60 | 9102.37 |
| 1/2 | 0 | $-5.10\cdot10^{-8}$ | −277.61 | 8773.41 |

The last digits in the table are truncated to the lower directed endpoints. The underlying enclosures have width at most 0.01 in these units.

**Theorem.** There is a full-load universe with a coupling strictly between 0.035 and 0.040 and a half-load universe with zero coupling in the indicated rate interval that have exactly the same two phase durations. The separated third integral differs by more than $7\cdot10^{-10}$.

*Proof.* Let $(f(x),g(x))$ be the full-load first and second durations as the coupling $x$ varies. Let $(p(y),q(y))$ denote the half-load durations as the rate shift $y$ varies. All slopes have the signs given in section 3. Throughout the second interval $q(y)$ is strictly between the endpoint values of $g$. Thus there is one matching $x(y)$. The bounds $|g'|\ge2\cdot10^{-7}$ and $|q'|<1/5$ make $x(y)$ Lipschitz with constant at most $10^6$ by the mean value theorem. At the left endpoint $p$ exceeds every $f$ in its interval. At the right it falls below every $f$. Apply continuity to $f(x(y))-p(y)$ to match the first duration as well. All inequalities at the endpoints are strict. The [Lean statement](../../../../papers/observation-2026-12-24/Inside-R113/Bridge.lean) proves the continuous intersection step with explicit hypotheses.

The same monotone endpoint comparison for $J_3$ gives the stated gap. Its directly encoded quarter differs by more than $1.75\cdot10^{-10}$. Two absolute errors of $6.25\cdot10^{-12}$ cannot remove that difference. $\square$

For the original two registers the entire final quantum state, up to a global phase, depends on these two numbers alone if preparation is fixed. Thus the ambiguity survives **every** joint measurement of these two registers and repetitions under identical conditions. It need not survive observing other matter, independently counting active elements or measuring the intervening geometry.

**A second bracket.** For a pressure-blind comparison the first four triples in [the raw check](../../../../papers/observation-2026-12-24/Inside-R113/Trigger/results.txt) supply the corresponding inequalities for $\eta\in(0.07,0.08)$ at full load against $\eta=0$, $\lambda=0$, $\xi\in(-1.06,-1.02)\cdot10^{-7}$. The proof is identical. This limiting case tests a mistaken forward calculation. The first example avoids relying on the limiting case to make a physical argument.

## 3. What three ideal readings determine

For convenient arithmetic let $x=(\eta,10^6\xi,\lambda)$ and $Z=-10^6(J_1,J_2,J_3)$. The [computed enclosures](../../../../papers/observation-2026-12-24/Inside-R113/Trigger/results.txt) imply this entrywise box for $\partial Z/\partial x$ on the entire rectangle.

| | Coupling | Rate in millionths | Active fraction |
|---|---:|---:|---:|
| 1 | $[.0109,.0123]$ | $[.0714,.0716]$ | $[-.008275,-.008267]$ |
| 2 | $[.20,.30]$ | $[.164,.165]$ | $[-.03416,-.03411]$ |
| 3 | $[.00072,.00076]$ | $[.0357,.0358]$ | $[-.002254,-.002251]$ |

The scaled signs reflect that increasing the interaction or initial expansion shortens the duration on this launch. Transferring more of the rest budget into active elements lengthens it. These signs are verified on this family only.

**Theorem.** With the fraction known and positive the first two exact records identify the coupling and initial expansion. With all three inputs unknown, three exact records identify all three. The result holds globally throughout the stated domain.

*Proof.* For any pair $x,y$ in the box, integration of the Jacobian on their segment gives $Z(x)-Z(y)=M(x-y)$ with $M$ inside the same entrywise intervals. For two variables use the upper left block. The [rational computation](../../../../papers/observation-2026-12-24/Inside-R113/Decode/solve.py) verifies for the matrices $Q$ in [Decode](../Decode/README.md) that $`\|I-QM\|<0.24`$ in the two-dimensional maximum norm and $<0.32$ in the three-dimensional maximum norm with scale factors $(1,1,10)$. If the records coincide, then $x-y=(I-QM)(x-y)$, forcing $x=y$. The proof allows each entry to range independently. It needs no common intermediate point. $\square$

These are exact durations in an ideal model. A finite quantum state need not allow two very close parameter values to be perfectly distinguished. The [finite guarantee](../Decode/README.md) addresses this distinction.

## 4. How the enclosures were obtained

The [equations](../../Inside-R112/Equations/README.md) give a smooth first-order ODE on each side of every trigger. Divide all proper-time derivatives by $\theta$ to advance in $s$. Store $a^{-2},b^{-2},V^{-1},H_a,H_b,H_c,F,(1+D_{\rm w})P$, seven mode positions and velocities, $s$, proper time, and three duration integrals. Here $D_{\rm w}=\eta W/a^2$ involves the spatial wave energy $W$. The material fraction affects the gravitational terms. It also changes the geometry and thus the clock rates along the solution. All that dependence is differentiated.

At each threshold the switching rate and its first derivative vanish. The algorithm uses the smooth polynomial extension of the active side up to the exact boundary and the next piece thereafter. It takes 10, 10 and 26 steps of $1/400$ on the three successive spans, ending at $s=0.025,0.05,0.115$. Threshold times are not inputs. The routine checks expansion, positive denominators and the time windows $(.05,.06)$, $(.10,.11)$ and $(.24,.26)$ as well as the Hamiltonian constraint enclosure at the events.

[model.py](../../../../papers/observation-2026-12-24/Inside-R113/Trigger/model.py) uses truncated Taylor series in a parameter, each coefficient itself a directed jet in $s$. For a reciprocal the coefficient of degree $j>0$ is $-x_0^{-1}\sum_{k=1}^j x_k y_{j-k}$, where $y=1/x$. At launch the square-root coefficients are found by equating powers in $P^2$. For zero, first and third orders the output includes the value, ordinary derivative and third derivative divided by six as applicable. Parameter derivatives exist across the fixed boundaries by composition of the smooth solution maps on the three pieces.

The interval primitives and first-exit Taylor step come from the [included R112 source](../../../../papers/observation-2026-12-24/Inside-R113/Source/Inside-R112/Meter/cert.py). Arithmetic uses integer multiples of $2^{-112}$, rounded outwards. An enclosing tube is accepted only if adding the starting box to the full range of increments from time zero to the step endpoint maps strictly inside it. Smoothness gives continuation inside the tube. Order-nine Taylor evaluation uses normalized derivatives at the start through degree eight and encloses the ninth on the whole tube. The table nodes use order ten. The half-load test uses order eleven. The independent [proper-time calculation](../Replay/README.md) uses direct scale factors and locates the stopping events separately.

The slope calculation covers each closed coupling slab $[0,4],[4,8],[8,12]$ with the full rate and load intervals. The third derivatives for table interpolation use the same coupling and rate cover at full load. The scripts check endpoint brackets, signs, interpolation bounds and all 39 table entries. They rely on the supplied software, including the interval implementation. Lean verifies separate implications of these bounds.
