# Can the observer catch a device that knows it is being tested?

**Daniel John Murray · Bounded Observer R404 · 30 December 2026 · Working mathematical result**

[Local replacement](Port.md) · [Bell analysis](Arc.md) · [Loss accounting](Ledger.md) · [Synthetic checks](audit.py) · [Transcript](audit.txt)

A machine might detect a replacement and behave well only on tests. A coherent control lets the observer check whether the two alternatives leave comparable records **including records hidden inside the machine**. The observer needs access to a small set of outgoing systems. The ordinary dynamics can include substantial disturbance from the installed apparatus.

One extra classical sign matters. Without it the simplest proposed audit would reject even the ideal lossless device.

## 1. What counts as ordinary

Let $A$ have dimension $d\ge2$ and let $H$ contain all memory available to future operations. A spectator $Z$ of dimension $d$ is isolated, with $\Phi=d^{-1/2}\sum_i |i,i\rangle$ and $\Phi_U=(U\otimes I)\Phi$. The proposed visible step is $U$. At each boundary a fixed instrument receives a qubit $C$, returns $A$, two $d$-level systems $P,R$ and a sign $J=\pm1$, and keeps $H$. Allow failures and arbitrary unobserved outputs. Old $P,R,J$ never reenter. Any internal copies count among hidden systems.

**Ordinary** means input $C=|0\rangle$ every time. Write $V$ for the contraction describing one successful step from the current output $A,H$ through the **next ordinary instrument**, including its emitted records and purifying environments. Thus an ordinary run includes the apparatus at every boundary. There is no sequence of half-probability postselections. The remaining assumptions are substantive.

- The fresh control arrives by one specified port. Only its quantum state may distinguish the choices. A test uses a calibrated Bell pair $(|00\rangle+|11\rangle)/\sqrt2$ on $L,C$, with $L$ isolated. This pair supplies a trusted resource. The instrument's pair $P,R$ can be entirely untrusted.
- The evolution is linear and completely positive with the same installed hardware for either control. The next step cannot separately read the test schedule, emitted records, spectator or later choice of measurement. A flag created internally before release is allowed.
- The observer can measure the specified factors in a common basis. Independent launches, the chosen sampling of ages and the accounting of all deaths must be valid. Calibration errors need separate allowances.

Let $s_t$ denote ordinary survival to boundary $t$ and $q_t$ the joint probability of reaching it and failing the projection onto $(U^t\otimes I)\Phi$ on $A,Z$. Use the initialization of the [Bell analysis](Arc.md) when applying its curve. The one-step audit itself allows an arbitrary input history.

## 2. Three observations

Request age $t$ and use ordinary inputs before that boundary. For the requested boundary feed half of the fresh control pair. Purify the history, including the spectator and discarded systems. The unnormalized surviving vector is

$$
 |\Omega\rangle=\frac{|0\rangle_L b+|1\rangle_L a}{\sqrt2}.
$$

Here $b$ is exactly the ordinary output, with $`\|b\|^2=s_t`$. The sibling $a$ corresponds to control one. Their norms may differ. A classical sign is represented by a record in an orthonormal basis, allowing further copies in the purification. Write $`S=J\,\mathrm{SWAP}_{AP}`$, where $J$ acts by its recorded sign. Use separate samples for incompatible observations. All probabilities are per requested launch. An earlier death contributes zero to the following event counts.

| Symbol | Observation |
| --- | --- |
| $\delta_t$ | Probability of product $-1$ for $X_L$, the returned sign and the exchange parity of $A,P$. |
| $e_t$ | Twice the joint probability of $L=0$ in the computational basis and failure of the Bell projection on $P,R$. Equivalently use an ordinary launch and check $P,R$ once. |
| $u_t$ | Continue through one more ordinary boundary. Count the joint event of $L=1$, successful continuation and failed projection onto $\Phi_U$ on the new $A$ and the old $R$. |

The use measurement of $L$ can wait until after continuation. The destructive interference check needs the old $A$, so choose the measurement independently after that output is available. A parity **measurement** suffices. For qubits one can also estimate the exchange expectation from $(I\otimes I+X\otimes X+Y\otimes Y+Z_{\rm P}\otimes Z_{\rm P})/2$, with $Z_{\rm P}$ the Pauli matrix. Include the factors $X_L,J$ and the success weight when reconstructing the dark probability this way.

Let $\Pi$ project $P,R$ onto $\Phi$. Then

```math
 4\delta_t=\|a-Sb\|^2,\qquad e_t=\|(I-\Pi)b\|^2,\qquad
 2u_t=\|D V a\|^2,
```

where $D=I-|\Phi_U\rangle\langle\Phi_U|$ on the new $A$ and old $R$. The first identity follows by expanding the negative eigenspace projector $(I-X_L S)/2$. It compares the complete amplitudes, including any escaped records, although the measurement itself is on the returned systems.

## 3. Bounding a replacement the observer cannot directly perform

Let $p_t$ be the joint probability of survival, successful continuation and failed Bell output **if** the ordinary visible state at age $t$ were discarded and replaced by half a fresh $\Phi$, exactly preserving the hidden marginal. The missing input to the Bell analysis obeys

```math
 \left(\sqrt{2u_t}-2\sqrt{\delta_t}-\sqrt{e_t}\right)_+^2
 \ \le\ p_t\ \le\
 \min\left\{s_t,\ \left(\sqrt{2u_t}+2\sqrt{\delta_t}+\sqrt{e_t}\right)^2+e_t\right\}. \tag{1}
```

The same inequality holds with each quantity averaged using the same age distribution.

**Proof.** Split $b=g+h$ with $g=\Pi b$. On $g$ the returned pair is exactly $\Phi$ in product with everything else. Exchanging $A,P$ therefore implements the desired replacement and leaves the old $A$ isolated. Multiplication by the recorded sign has no effect on a subsequent test that ignores $J$. Thus the ideal wrong weight on $g$ is $`p_g=\|D V Sg\|^2`$. For the actual test

```math
 \left|\sqrt{p_g}-\sqrt{2u_t}\right|
 \le \|Sg-a\|
 \le 2\sqrt{\delta_t}+\sqrt{e_t}.
```

The ideal replacement discards old $P,R$. The cross terms between $g$ and $h$ vanish under this trace, so $p_t=p_g+p_h$ with $`0\le p_h\le\|h\|^2=e_t`$. This proves (1). Taking a direct sum of purifications with square-root sampling weights proves the pooled statement. In particular $\delta=e=0$ gives $p=2u$ even if the apparatus retains arbitrary memory.

**Connection to a forecast.** For ages uniform from $0$ through $N-1$ let $B$ be the upper endpoint of (1) for the pooled observations. For a lossless installed step and the specified perfect initial Bell state, the [sharp lossless curve](Arc.md) now constrains the measured $q_N$ through

$$
 \frac1N\min_{0=x_0\le\cdots\le x_N=\arcsin\sqrt{q_N}}
 \sum_{t=0}^{N-1} C_{d^2-1}(x_t,x_{t+1})\le B,
$$

where $`C_m(x,y)=\cos^2 x\,\sin^2(y-x)+\sin^2 x\,[1-(1-(1-\cos(y-x))/m)^2]`$. Sharpness for the original ideal-input problem need not carry through every audit inequality. For losses use the [survival ledger](Ledger.md) with the intermediate survival observations. A simple fallback under loss is $\sqrt{q_N}\le\sqrt{q_0}+N\sqrt B$. Indeed the wrong input component has norm $\sqrt{q_t}$, while the correct component has a hidden marginal dominated by the full marginal and produces wrong amplitude at most $\sqrt{p_t}$. Sum the triangle inequalities. Conditional forecasts require a lower bound on survival.

### Auditing all three outcomes in the loss ledger

Work at one age and suppress $t$. The [ledger](Ledger.md) uses $r$ for survival after the ideal replacement, with ordinary incoming weight $s$. Split the next outcome into wrong, correct and stopped. The ideal weights are $y=(p,r-p,s-r)$. Measure the corresponding **joint** weights $u_i$ on the $L=1$ branch, including the factor one half, so $`\nu=2\sum_i u_i=\|a\|^2`$. Here a stop means death **after** the current successful boundary. An earlier death contributes to none of these weights.

Introduce three variables $0\le v_i\le y_i$ with $\sum_i v_i=s-e$. These represent the ideal weights from the good-pair part $g$. Then

$$
 \sum_i(\sqrt{v_i}-\sqrt{2u_i})^2\le (2\sqrt\delta+\sqrt e)^2 . \tag{2}
$$

Indeed complete the contraction $V$ with a failure output $(I-V^\dagger V)^{1/2}$ in a separate sector. In this isometry split $Sg$ and $a$ into the three orthogonal outcomes. Their component norms are $\sqrt{v_i}$ and $\sqrt{2u_i}$. Squared differences of norms sum to at most the squared norm of their difference.

A stronger constraint uses the measured real overlap $c=(s+\nu-4\delta)/2$. For $s>0$ require

```math
 \sum_i \sqrt{2u_i v_i}\ \ge\
 c\,\frac{s-e}{s}
 -\sqrt{\frac{e(s-e)}{s}\left(\nu-\frac{c^2}{s}\right)} . \tag{3}
```

The left side bounds $`\mathrm{Re}\,\langle a,Sg\rangle`$ from above by Cauchy–Schwarz in each outcome. Treat the vectors as real with this real inner product. Project both onto the line through $Sb$. Their parallel inner product is $c(s-e)/s$, and the product of the residual norms is the subtracted term. This proves (3). If $s=0$ all ideal weights vanish.

At fixed observed rates these checks fit the ledger by introducing $\ell_i\ge0$ with $\ell_i^2\le 2u_i v_i$ and imposing the corresponding lower bounds on $\sum_i\ell_i$. For (2) the lower bound is $[s-e+\nu-(2\sqrt\delta+\sqrt e)^2]/2$. Confidence intervals must be propagated jointly before declaring a contradiction. The augmented constraints are necessary for these measurement data. Feasibility of the ideal ledger alone does not guarantee the existence of hardware realizing every audit statistic.

## 4. Why return a sign?

Temporarily omit the sign and use $`S_0=\mathrm{SWAP}_{AP}`$ alone. Condition on an incoming unit vector, prior to the control. At zero pair error and zero dark weight, $a=S_0 b$ and

```math
 \|b\|^2=\|a\|^2=s,\qquad \langle b,a\rangle=s/d.
```

The overlap follows by tracing one half of a maximally entangled state. A contraction on orthogonal control inputs must have output Gram matrix bounded above by the identity. The larger eigenvalue is $s(1+1/d)$, so $s\le d/(d+1)$. This is attainable. Write $T\psi=\psi_A\otimes\Phi_{PR}$. The two columns $T,S_0 T$ have $T^\dagger S_0 T=I/d$ and common scaling $\sqrt{d/(d+1)}$ makes their concatenation a contraction.

If both arms are lossless, $a\perp b$. At zero pair error the largest possible real overlap with $S_0 b$ is then $\sqrt{1-1/d^2}$, attained by the second column $(S_0 T-T/d)/\sqrt{1-1/d^2}$. The smallest dark probability without a sign is

$$
 \frac{1-\sqrt{1-1/d^2}}{2}.
$$

For a qubit this is about 6.70 percent. A zero-dark requirement here would incorrectly exclude every lossless implementation.

**A feasible instrument.** Prepare the probe pair, implement the exchange controlled by $C$, measure the outgoing control in the $X$ basis and return its classical sign. For a given sign $j$, the two amplitude columns are $T/\sqrt2$ and $j S_0T/\sqrt2$. Summing over $j=\pm1$ cancels their cross terms. The full operation is an isometry and $a=S b$ holds even with a copy of $j$ in the environment. The sign allows interference to be checked separately for the two outcomes. The apparatus need only perform the right operation on the tested histories. Its construction is not assumed by (1).

## 5. How large can each audit penalty be?

These one-boundary examples concern (1). Varying a hidden stage label allows the preparation and the following operation to occur as different stages of one fixed installed device. The sign construction above permits arbitrary normalized ordinary and test payloads with opposite sign patterns on the test column. Losses allow subnormalized payloads.

- With a perfect signed exchange and a perfect pair, $p=2u$ exactly.
- Let a hidden flag with probability $\eta$ cause a traceless Pauli error, with identity on the remaining sector. The test arm omits precisely that flag sector, retaining the signed exchange on the rest. Then $u=e=0$, $p=\eta$ and $\delta=\eta/4$. The missing weight is a recorded loss.
- The factor two on $e$ when $u=\delta=0$ can be approached at high survival. The following example includes cancellation between two probe amplitudes.

Take $d=2$, $U=I$, $`0<e<1`$, $t=\sqrt e$, and use $X,Z_{\rm P}$ for Pauli matrices. Suppress the independent old visible state with its spectator and the sign register. The ordinary probe and hidden state are

```math
 \sqrt{1-e}\,\Phi_{PR}|0\rangle_H+
 \sqrt e\,(X_P\otimes I_R)\Phi_{PR}|1\rangle_H.
```

The sibling is $a=S b$. Give the next contraction two orthogonal output labels and write it as a block matrix with hidden input columns and output labels as rows,

```math
 V=
 \begin{pmatrix}
 I/\sqrt{1+t} & 0\\
 t Z_{\rm P} X/\sqrt{1+t} & -\sqrt{1-t}\, Z_{\rm P}
 \end{pmatrix}.
```

Indeed $I-V^\dagger V$ has diagonal blocks $t(1-t)I/(1+t)$ and $tI$ and off-diagonal block $t\sqrt{(1-t)/(1+t)}X$, hence is positive. The second output cancels on the swapped probe, and the first passes with weight $1-t$. For a fresh Bell replacement the hidden marginal is diagonal. Both second-row Pauli products are traceless, giving $p=2e(1-t)$. As $e$ tends to zero the ratio $p/e$ approaches two while test continuation tends to certainty. These examples establish individual coefficients. They leave open simultaneous saturation with several errors present.

## 6. A limit that survives perfect interference

Suppose the source also sends a hidden bit saying whether it supplied a Bell control or an ordinary control. The instrument can copy this bit equally on both arms of every test, prepare the perfect probe pair and implement the signed exchange. Let the next step read that bit and apply $U$ after a test and $UX$ after an ordinary control, for a qubit with Pauli $X$. All three test discrepancies can be zero at every requested age, yet a perfect ordinary launch gives $q_1=1$. The bit violates the single-port assumption. It shows why even ideal interference does not establish the absence of a second input wire that marks the entire experiment.

Similarly the installed device may differ from one with the apparatus physically removed. This experiment certifies a relation between interventions and predictions **within** the installed system. A closed physical account must still explain the preparation of the trusted control, the isolation of emitted records, and the physical realization of the measurements.

For the [two-rate witness](Hidden.md), use the ordinary first-step agreement for $a$ and bound the ideal fresh agreement $c$ at the next step by the correct component of the audited triple. Combine a lower bound on $a+c$ and upper bounds on $s$ and $f$ in (2) of that study. Its 7,000-launch rule presumes a calibrated intervention and cannot be applied unchanged to extra audit data.

The [script](audit.py) checks random finite instruments, signed readout, the missing-sign obstruction and the separate coefficients. The [results](audit.txt) are synthetic. No external device was measured.
