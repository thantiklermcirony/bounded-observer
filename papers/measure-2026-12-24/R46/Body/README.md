# A material reader that uses a prediction

**R46 · Conditional controller model**  
[Finite clock proof](Clock.md) · [Free detector](../Recovery/README.md) · [Geometry](../Gravity/Geometry.md) · [Code](forecast.py) · [Lean algebra](../Learner.lean)

A phase stored in a free rotor cannot drive a physically separate register by itself. What happens if a device has a definite interaction that can read this phase? This device anticipates a subsequent signal, corrects a deliberately damaged prediction and records the discrepancy. The construction explicitly pays for an internal timer and requires an additional interaction law.

## 1. What the device senses

Use the [homogeneous reduction](../Gravity/Geometry.md) with $s=8$ pairs, $\Omega=\sqrt{1536K/\kappa}$ and time $z=2\Omega\Delta\alpha$ where $\alpha$ is log scale. Three source momenta are twice the vector in the table. The squared norm of the listed vector is $k$ (labelled k² in the early numerical transcripts). One sensor rotor has magnitude 1 or 31 and a spare sign $S$. Four more signs encode a memory $R$, a discrepancy flag $D$, a fault selector $f$ and a repair selector $b$, with respective magnitudes $1,2,3,7$. The last two are conserved settings.

The four fixed squares sum to 63. Adding 1 or 961 gives 64 or 1024. Including the doubled signal and dividing by four therefore gives $k+16$ and $k+256$. The phase bit $M$ has basis the normalized sum and difference of the two sensor magnitudes for each fixed sign. In these units the free generator $h$ has the indicated eigenvalues, with $h^2=(k+136)I-120X_M$.

| Class $x$ | Prior within class | Vector | $k$ | Low, high | Difference |
|---:|---:|---|---:|---|---:|
| 0 | 2/5 | 0, 0, 0 | 0 | 4, 16 | 12 |
| 0 | 3/5 | 4, 5, 8 | 105 | 11, 19 | 8 |
| 1 | 7/8 | 2, 2, 5 | 33 | 7, 17 | 10 |
| 1 | 1/8 | 2, 10, 13 | 273 | 17, 23 | 6 |

For $T=\pi/2$ the free evolution acts as $X_M^x$ up to a source-dependent scalar phase. No control reads $x$ or $k$. The mean and second moment of $h$ are 13 and 199 for each initial class, with variance 30. Third moments are 3289 and 3367.

## 2. Ideal reversible program

Initialize $M,R,D,S$ at zero. Use the same source for three waits. An arrow $A\to B$ means add bit $A$ to bit $B$ modulo two. At time $T$ execute these gates in order.

1. $M\to R$ copies the phase label.
2. $R\to M$ resets the sensor on the code states.
3. Flip $R$ if $f=1$. Otherwise flip the spare sign $S$ as a control.
4. $R\to M$ prepares the predicted phase.

At $2T$ apply $M\to R$ if $b=1$, followed by $M\to D$, $D\to M$, $R\to M$. The final interval checks the corrected prediction. In the table $e=f(1-b)$.

| Stage | $M$ | $R$ | $D$ |
|---|---|---|---|
| After one wait | $x$ | 0 | 0 |
| After first group of gates | $x\oplus f$ | $x\oplus f$ | 0 |
| After second wait | $f$ | $x\oplus f$ | 0 |
| After second group | $x\oplus e$ | $x\oplus e$ | $f$ |
| After third wait | $e$ | $x\oplus e$ | $f$ |

Changing just $R$ before the prediction gate keeps the full free-energy distribution and the source fixed while reversing the next residual. The correction uses this residual and preserves it in $D$ for reversibility. For a changing signal, disagreement can mean the world changed. A device that assumes stationarity would then misinterpret the evidence.

## 3. When all gates and the clock count

The [finite clock](Clock.md) compiles this sequence into one time-independent positive generator. $L$ is the clock cutoff, $R_c$ the occupied initial half-width and $w$ each packet width. Take the worst repaired and sham results and the **best** disabled result among the four loads at $3T$. The sham directs the pulse to the unused sign.

| $L,R_c,w$ | Largest memory error after repair | Smallest error with repair disabled | Largest sham memory error | Largest full-label error after repair |
|---|---:|---:|---:|---:|
| 255, 112, 0.12 | 1.201425% | 91.494852% | 1.120380% | 4.649254% |
| 1023, 450, 0.048 | 0.206075% | 98.701684% | 0.155408% | 0.652571% |

[Small simulation](finite.txt) · [Large simulation](larger.txt) · [Small sham](sham.txt) · [Large sham](sham-large.txt) · [Independent checks](check.txt)

The first two transcripts retain the original fault-off comparison, which omits pulse 3 and slightly changes the energy. Full-label success in the disabled case means successfully producing the deliberately wrong prediction. The sham files supply the matched control.

Let $F_j$ be the finite compression of the indicator of slot $j$ (numbered 1 to 8), $\lambda=4\pi/w$, $a=\langle F_3\rangle$ and $c=\langle F_3^2\rangle$ on the initial clock vector $\chi$. For either class, either repair setting and both the fault and its sham, the new generator $G$ has
$$
 \mu=L+13+\lambda a/2,\qquad
 \mathrm{Var}(G)=30+\langle p^2\rangle+\lambda^2(c/2-a^2/4).
$$
All controlled gate potentials $I-U$ annihilate the blank. The third pulse alone gives $\lambda F_3\chi/2$ times the blank minus the flipped state. This is orthogonal to the off-diagonal term of $h$ on $M$. The real part of $\langle p\chi,F_3\chi\rangle$ vanishes by complex conjugation in the angle representation since $\chi$ is real there. Expanding gives both formulas. Dropping pulse 3 drops both $\lambda$ corrections. The omitted mean terms were about $1.93\times10^{-7}$ and $3.62\times10^{-9}$. The sham calculation uses the two equally weighted $X_S$ eigenspaces. Every other operation is independent of $S$.

**The third moment detects the controls.** At fixed $k$, put $\nu=(\sqrt{k+16}-\sqrt{k+256})/2$. Subtracting disabled from enabled changes $\langle G^3\rangle$ by $\lambda\nu^2\langle F_5\rangle/2$. Subtracting sham from fault changes it by
$$
 \frac{\lambda^3}{8}\langle F_3\chi,(F_2+F_4+F_8)F_3\chi\rangle.
$$
Evaluate the quadratic form of $G$ on $G$ applied to the blank. The $M$ component has amplitude $\nu\chi$ and alone activates slot 5. The component with a flipped $R$ alone activates slots 2, 4 and 8, whereas the spare sign cannot. The other slots give equal contributions. A nonzero trigonometric polynomial cannot vanish on an open interval, so each compressed window is strictly positive on the finite band. Both differences are strictly positive. The [independent dense calculation](check.py) checks these formulas.

The inferred mean density ratio at fixed volume to the original free device is $`(\mu^2+\mathrm{Var}\,G)/199`$. This is about **369.46** and **5527.18** in the two calculations. These are costs of this design. The [alternative square-root construction](../UnderRoot/README.md) asks how far the added law can be reduced.

## 4. What is still supplied

The clock potential mixes momenta. It is added to the reduced generator **outside** the square root. Restoring units, $\mathcal E=2\Omega G$. If the squared constraint is used to infer density, $\langle\rho\rangle=(2\Omega)^2\langle G^2\rangle/(24KV^2)$ at volume $V$. Squaring introduces cross terms including $2(L+p)h$ and the anticommutator of $h$ with the clock potential. These depend on the source even though the gates do not inspect it. A local field action and consistent spatial stress for these terms remain to be derived.

This programmed detector in homogeneous variables assumes an ordered clock state, calibrated interactions, blank registers and access to a final reading. Neither self-assembly nor an origin of experience follows. Its stationary binary question is separate from the interaction-learning result in [Calibration](../Calibration/README.md).
