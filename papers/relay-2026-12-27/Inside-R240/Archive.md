# Seven bits for sixteen questions

**Daniel John Murray · The Bounded Observer · R240 · A common experiment for gravity, signalling and memory**

[Guide](README.md) · [Einstein solution](Gravity.md) · [Finite-error memory](Memory.md) · [Test every word](archive.py)

## 1 · The question is asked late

A left sender and a right sender each send $n$ complete turns of their respective angular fields. The direction of each turn is an independent sign. After both lists are finished, a receiver is told which left turn and which right turn to compare. It must say whether those two agreed. The question is chosen independently of the signs. No external archive of past readings is available.

With four turns from each side there are sixteen questions. A single question named **before** the experiment needs one stored bit. To be ready for all sixteen after it ends requires exactly **seven bits of distinguishable storage**. We give a local construction using the same gravitating clock and signals as [Gravity](Gravity.md). Its memory is idealized, with degenerate internal levels. The geometric cost of the crossing is explicit.

## 2 · The combined bound

Take matched monotone full turns, kinetic radii $f_+,f_->0$ calibrated in advance, and the square-root model of [Selection](Selection.md). Let $A$ denote transverse area in material units. Define the mixed change in four corner areas $\mathcal D=A_{11}-A_{10}-A_{01}+A_{00}$ and the spacetime area $\mathcal E$ of the longitudinal rectangle traversed by both lists. The product of total variations is

$$
 L_+ L_- = 4\pi^2 f_+ f_- n^2.
$$

Let $v$ be a lower bound on the active axial speed in the locally balanced frame, $0\le v<1$, and put $r=(1-v^2)/(1+v^2)$. The measured squared speed there is $(T-S)/(T+S)$ with $S$ the balanced intensity. Thus $S\le rT$. Use $`S\,d\mu=|\psi_+'|\,|\psi_-'|\,du\,dv_{\rm null}`$ in null coordinates and $\mathcal D=\int(T+a\cosh P)d\mu$. It follows that

```math
 T\mathcal E\ \ge\ \frac{4\pi^2 f_+ f_-}{r}\,n^2,\qquad
 \mathcal D\ \ge\ \frac{4\pi^2 f_+ f_-}{r}\left(1+\frac aT\right)n^2 .
```

The bounds are strict at $v=0$ because the threshold itself is excluded. Smooth turns separated by open pauses also give strict inequalities. The large-area construction in Gravity approaches these infima for fixed $n$ by dividing each train into nearly constant-speed subintervals, smoothing short gaps and keeping a strict load margin before the limit. Clocks and apparatus in this limit require arbitrarily fine control. These are lower bounds for the **specified two-train protocol**. Different coding schemes could assign different physical lengths to the same bits.

If the memory has $B$ classical bits or a Hilbert space of dimension $2^B$, the number of independently addressable pairs in this square menu obeys

```math
 n^2\le\min\left\{\frac{(B+1)^2}{4},\
 \frac{r\,T\mathcal E}{4\pi^2 f_+ f_-},\
 \frac{r\,\mathcal D}{4\pi^2 f_+ f_-(1+a/T)}\right\}.
```

The first term arises from retained information. The others arise from transporting the signals without losing local hyperbolicity. Raising the required minimum propagation speed spends more area. Asking just one question early changes the memory requirement even when exactly the same waves and geometry are kept.

## 3 · Necessity, including a quantum reader

Write $N=2n$, $m_i=(-1)^{b_i}$ and list the left and right signs in one vector. The complete table of answers has entries $m_i m_{n+j}$. The first row and the first column determine everything because multiplying three corners of any rectangle gives the fourth. One can set $m_1=1$ and reconstruct every other sign. The sole ambiguity is reversing all signs together. Each table occurs for exactly two words. There are $2^{N-1}$ tables.

All sign choices have identical geometry, timing and final local incident fields. The two lists may be made from disjoint smooth derivative supports within each channel. Sign reversal on each support preserves both squared derivatives everywhere, the only signal data in the gravitational equations. At the decision event the angular values agree modulo full turns and the local derivatives can vanish for an open time interval. The observer may use the stored record and the question, without access to remote signal remnants.

Any two tables disagree on a question. A deterministic exact answer requires distinct memory states. In quantum mechanics the effect giving probability one on one state and zero on another has the two supports in its orthogonal one and zero eigenspaces. Every pair of distinct tables therefore needs orthogonal supports. The dimension is at least $2^{N-1}$. With a uniform word and error at most $\epsilon<1/2$ for each query, the first row and the rest of the first column are $N-1$ independent uniform bits. The random access argument in [Memory](Memory.md) gives $B\ge(1-H_2(\epsilon))(N-1)$, with $H_2$ binary entropy. An unrestricted continuous classical state with infinite precision does not have a finite bit bound unless distinguishability is specified.

## 4 · One local construction meets the memory bound

Let $\mathcal H$ have basis indexed by the even binary masks $z$ of length $N$, dimension $d=2^{N-1}$. Prepare the uniform vector. The commuting generators $G_i$ have eigenvalue $z_i-1/2$ at mask $z$. During the turn belonging to index $i$ the local connection is $`G_i\,d\theta_{s(i)}/4`$. Clock windows distinguish turns within each channel. At a fully received turn this gives the unitary $\exp[-i(\pi/2)m_iG_i]$.

At the station at the end, the components are

$$
 Z_z=d^{-1/2}\exp\left[-\frac{i\pi}{2}\sum_i m_i(z_i-1/2)\right].
$$

Apart from an overall phase and a fixed mask-dependent phase independent of the word, this is $d^{-1/2}(-1)^{b\cdot z}$. Summing the overlap over even masks gives zero unless the difference of the two words is zero or the all-ones vector. For instance if the difference has unequal entries at two indices, pairing masks by toggling just those two entries reverses every summand. This proves sufficiency without assigning a separate bit to each question.

A local read can use commuting binary effects in this basis of record states. More explicitly, for indices $i,j$ conjugate the permutation $z\mapsto z\oplus e_i\oplus e_j$ by the fixed diagonal mask phase. Its ideal eigenvalue on the written state is $m_i m_j$. This requires access to the corresponding internal operation. It does not require rereading a distant field.

### The clock windows are physical assumptions

Use reflection-symmetric absolute trains and clock data in the diamond of Gravity. The central worldline $u=v$ is fixed by symmetry. Its clock $Y$ increases strictly. Choose turn intervals separated by pauses and choose smooth selectors $w_i(Y)$ equal to one on the assigned interval and zero on the other turns of that channel. Both senders may be active simultaneously. The calibrated reading schedule is independent of the words since their clock histories are identical. Extra pauses permit a finite error in the assigned readings.

For each fixed number of turns the small-diamond construction in Gravity can be used by reducing the radii to respect the peak and integrated bounds. For fixed radii and a growing number of turns use the enlarged preparation of that paper, with an equal-envelope symmetric example for equal radii. The separate area inequalities do not require the station at the center. The required clock precision, internal dimension, number of switches, and the cost of preparing or resetting a register are not free conclusions of the field equations.

### The apparatus and the geometry

For completeness the local apparatus can use a vector density $j$, a potential $`\phi=\sqrt{2e}\,Y`$, $e>0$, and the internal amplitude $Z$. Replace the unit free clock term of Gravity by the first-order density

```math
 j^a\left[\partial_a\phi+
 \tfrac i2(Z^\dagger\partial_a Z-\partial_a Z^\dagger Z)
 -Z^\dagger\mathcal A_a Z\right]-e\,g_{ab}j^aj^b/\sqrt{-g},
 \qquad
 \mathcal A=\tfrac14\sum_i G_i w_i(Y)d\theta_{s(i)} .
```

The pointwise evolution $ij^a\partial_a Z=j^a\mathcal A_a Z$ preserves the conjugate relation $`Z_{\bar z}=Z_z^*`$, where $\bar z$ is the complement of $z$. Even $N$ ensures that the complement stays in the index set. In a real orthonormal basis this is ordinary rotation. Every generator expectation vanishes by complement pairing and $Z^\dagger dZ=0$ by pairing and unit norm. These facts hold even where selectors are mistimed or overlap elsewhere. Thus all extra first variations with respect to $Y,\theta_s,j$ vanish on this solution. The current $j/\sqrt{-g}=\nabla Y/\sqrt{2e}$ then solves the current and potential equations and yields precisely the clock stress already counted. The commuting pair observables are real on this real subspace. Indeed the relative fixed mask phase for a two-bit toggle is real and unchanged by complement. A specified query can therefore be copied into an initially blank output using a real rotation conditioned on its two eigenspaces, with the same zero-expectation property in the real basis. The query control and blank output are supplied separately from the retained memory.

This is a classical fluid solution with a finite unitary internal transport. The exact storage bound in qubits interprets a station's register with the ordinary quantum measurement rule. The continuum fluid has not been quantized. A frequency bound on the signal fields does not imply that an arbitrary microscopic realization of the register is stable.

## 5 · Errors in a late answer

Let the rotation angle for turn $i$ differ from its ideal signed value by $\delta_i$. For $N\ge4$ the two mask entries in a query are uniform and independent when averaged over even masks. The toggle calculation then gives a contrast $m_i m_j\cos\delta_i\cos\delta_j$. For this fixed read rule

$$
 P_{\rm wrong}(i,j)=\frac{1-\cos\delta_i\cos\delta_j}{2}.
$$

Every phase error outside the selected pair cancels exactly. For $N=2$ the only masks are $00,11$, so the contrast factor is $\cos(\delta_1+\delta_2)$. These formulas describe calibrated coherent write errors. Unknown mixing of levels, decoherence and misidentifying which turn to read are other noise models.

[Exhaustive check](archive.txt) tests every word and pair up through two lists of five, then propagates overlapping signals through the local interaction. The maximum tested case has 1,024 words, 512 distinguishable ideal states and 25 possible questions. A common 5% gain error there gives about 0.31% error on a given pair even though identifying the entire table fails about 1.53% of the time.

The central distinction is operational. A memory sized for the question already selected can discard information that an equally bounded observer facing a late choice must physically keep. In this protocol the fields and their geometry do not reveal which of those two observers will be able to answer.

## 6 · Put the cost of the retained memory back into the same geometry

The area bound above does not directly charge for storage. A separate null focusing measurement can do so once the gravitating memory spectrum is specified. Here we use the same finite shell as [Memory](Memory.md) inside the **present** two-train solution. Do not import the elapsed-time formula for the other geometry.

Give each station $m\ge2$ oscillator modes at exactly $q$ total excitations. A shell has dimension $\binom{m+q-1}{q}$ and all states in it carry the same assumed energy coefficient $`e=e_*+\kappa q`$, with both constants positive. Let $q_{\min}$ be the least integer for which that dimension is at least $2^{2n-1}$. Use the register above on a subspace, with generators zero on the unused levels. Charge the whole uniform material this coefficient. No cross-station memory sharing is allowed.

Define a scalar tick variable $\vartheta=\phi/(2e)=Y/\sqrt{2e}$. Along each material worldline $d\vartheta/d\tau$ is its proper number density because $d\phi=2eJ^\flat$. This calibration is important. Holding the canonical scalar $Y$ fixed instead changes the physical number current when $e$ changes. The geometry could then hide the preparation cost.

On a fixed longitudinal null side with an affine parameter $\lambda$, let $R=\sqrt A$, and set

```math
 I_+=\int R\,d\lambda,\qquad I_-=\int\frac{d\lambda}{R},\qquad
 \mathcal B=2(R'_{\rm in}-R'_{\rm out}).
```

A prime here denotes an affine derivative. The null focusing equation in Gravity gives

$$
 \mathcal B=\int\left[\tfrac12R(P')^2+2eR(\vartheta')^2+
                      (\psi_s')^2/R\right]d\lambda .
$$

Apply Cauchy–Schwarz to all three terms, using the full variation of the passing train rather than its final value. A receiver that can answer the late menu obeys

```math
 \boxed{\displaystyle
 \mathcal B\ge
 \frac{(\Delta P)^2/2+2(e_*+\kappa q_{\min})(\Delta\vartheta)^2}{I_-}
 +\frac{(2\pi f_s n)^2}{I_+}.}
```

The equation is homogeneous under affine rescaling. The clock difference is between two points on the specified null side. This requires a material calibration across the side or equivalent access to the clock field. It is not the proper duration on the central timelike station. The inequality involves only the existing dynamical metric and stress. One should not keep the background fixed while silently adding an energy term a second time.

For $n=4$ and $m=4$, the 128-state archive needs $q_{\min}=8$ since the neighboring shell dimensions are 120 and 165. One early question can use $q=1$. For two modes the archive needs $q_{\min}=127$. Define the measurable residual budget for $\Delta\vartheta\ne0$,

```math
 e_{\max}=\frac{I_-\,[\mathcal B-(2\pi f_s n)^2/I_+]-(\Delta P)^2/2}
                  {2(\Delta\vartheta)^2}.
```

If $`e_{\max}<e_*+\kappa q_{\min}`$ the specified register, waveform, clock and geometry cannot all coexist under this preparation. Passing the inequality is only a necessary test. The shell spectrum, coefficient law and availability of the required internal rotations are additional assumptions. Nothing fixes an energy per bit independently of these assumptions.

### One experiment with both preparations

Take the small diamond in Gravity, four turns in each direction, $f_s=10^{-5}$, $m=4$, $`e_*=0.5`$, $\kappa=0.01$, initial shape slope $0.08$, and the same incoming tick slope $0.2$. For turn $j=0,1,2,3$ use its quintic ramp over $[(8+4j)/128,(11+4j)/128]$. The two initial scalar clock slopes $0.2\sqrt{2e}$ lie between 0.20 and 0.22, so the existence proof applies to both. The integral of squared signal slope on each side is $4(2\pi f_s)^2(10/7)(128/3)<10^{-6}$. Peak loads satisfy the threshold by the same diamond bounds. The central tick lies between $0.4s-0.095s^2$ and $0.4s$ at $u=v=s$. These bounds leave a nonempty common selector gap between every consecutive pair of turns, even at the last transition where $s=20/128$ at the next start. The registers can be initialized on the same earlier spacelike arc as in Gravity.

There is an analytical exclusion before simulation. Along the incoming side $\Omega=0$, so $I_+=1/4$, $I_-\le1/4$ and the focusing budget equals the drop in $A_u$. For the early preparation $e=0.51$ the axis equation and $A\le1.0375$ give $\mathcal B\le1.0375(0.08^2/2+0.2^2\cdot1.02)/4+10^{-6}$. With $\Delta\vartheta=0.05$ and $\Delta P=0.02$ even discarding the positive signal subtraction yields $e_{\max}<0.531$. The seven-bit preparation needs $0.58$ and cannot be hidden in those readings.

[The coupled replay](cost.py) changes the material and solves the geometry again. It gives the following [values at the finest grid](cost.txt).

| Readiness | Coefficient required | Inferred upper limit | Measured focusing in model units |
|---|---|---|---|
| One known pair | 0.510 | 0.51009253 | 0.01120212 |
| Any of sixteen pairs | 0.580 | 0.58009925 | 0.01262700 |

The change is caused by the **physical preparation before transmission**. Asking a question later does not change the past. A fully prepared station asked only one question would retain the second geometry. The cost test distinguishes expenditures under a model, and cannot infer a person's intentions or subjective state.
