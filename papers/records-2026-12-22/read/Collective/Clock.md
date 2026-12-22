[All studies](../../ORDER.md) · [Original source](../../collection/Collective/Clock.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A finite reader that learns which way a phase turns

[Signal identities in Lean](../../collection/Collective/Signal.lean) · [Exact counts](../../collection/Collective/learn.txt) · [Clock and expansion](../../collection/Collective/history.txt) · [Related charge classification](../Reference/Classification.md)

A reader sees a mark on a six-position dial. Its target is the reading of a second dial with an unknown zero. In one possible world the target turns with the first dial. In the other it turns the opposite way. The first dial alone has exactly the same statistics in both worlds.

In the example below five noisy training records give **93.82%** accuracy on a fresh target. Seven would give **96.62%** if the instrument had enough time. When its energy contributes to the assumed cosmic expansion, the seven-record version has at most **22.24%** probability of both reaching the final comparison state and being correct at a chosen instant. Its forecast can still be available earlier. The distinction between making a prediction and completing the check matters.

These are calculated properties of a designed experiment. All units and expansion parameters are illustrative. The two candidate laws, the gauge group choices and the kind of noise are supplied.

## 1. Which question can the reader learn?

Write $G_n=S(U(n)\times U(2))$ for $n=3$ or $2$. The blocks are $U,V$. Use four representations

```math
 A=\begin{cases}\bar U&n=3\\ U&n=2,\end{cases}
 \qquad B=\bar V,\qquad C=\bar A\otimes\bar B,\qquad D=\det V .
```

The bar denotes the conjugate representation. They occur in the respective [net spectra](../Reference/Classification.md). For example, in the equal-block witness with $t=\det V$, the odd part contains $t^{-1}(U\otimes\Lambda^2V)=U$ and $t^{-1}V\simeq\bar V$. The even part contains $t(U\otimes V)\simeq\bar U\otimes V$ and $t$. The experiment uses their electric character sectors. It assumes the ability to select these sectors without deriving a laboratory source of particles.

All phase labels below are integers modulo six. Set $z=\exp(2\pi i x/6)$. The source draws a fresh uniform $x$ each trial. The equal-block model also draws an independent uniform bit $s$. The entries for $U,V$ in this table multiply the corresponding identity matrices.

| Model | $U$ | $V$ | $a$ on $A$ | $b$ on $B$ | $c$ on $C$ |
|---|---|---|---|---|---|
| $3+2$ | $z^{-2}$ | $z^3$ | $2x$ | $-3x$ | $x$ |
| $2+2$ | $z$ | $(-1)^s/z$ | $x$ | $x+3s$ | $-2x+3s$ |

These give central elements since $\det U\det V=1$. We use a finite subgroup, even though the centre has a continuous part. The target instrument adds a fixed offset $d$, chosen uniformly from the six positions once per run. The two models have equal prior probabilities and the model stays fixed throughout a run.

**Earlier calibration test.** If the reader receives $a,b$ separately, then $a+b+c=0$ in both worlds. A clean target $y=c+d$ gives $d=a+b+y$. Three records tolerate one arbitrary bad residual by taking the majority. A new target can then be forecast as $d-a'-b'$ even if the model changes. With the offset known, the best single-input success rates from $a$ and $b$ are respectively $1/2,1/3$ in the first model and $1/2,1/2$ in the second. They follow by counting equally likely source settings at each reading. Having both inputs solves the target relation by design. This version only learns the zero.

**Compressed test.** Give the fit access to just

```math
 u=a+3b,\qquad
 c=\sigma u,\qquad
 \sigma=\begin{cases}-1&3+2\\+1&2+2.\end{cases}
```

In the first model $u=-x$. In the second $u=4x+3s=c$. Both give uniform $u$. In particular the sign is hidden even from an arbitrarily long unlabelled input stream. The choice of compression deliberately makes the laws distinguishable from *paired* records. It also removes information that would make the full-input calibration easier.

For example, two clean readings $(u,y)=(1,1),(2,0)$ require the minus sign and $d=2$. At a fresh $u=4$ the forecast is $4$. A single pair could have been fit by either sign.

## 2. How a phase becomes a record

Use independent labelled banks of six loops, one bank per register. For a nontrivial irreducible representation $R$, write $|j\rangle_R$ for the state with character $\chi_R$ on loop $j$ and constant wavefunction on the other five. With normalized Haar measure these six class functions are orthonormal. The character has unit norm and zero mean. Conjugating each loop independently leaves every state unchanged. With identical electric coefficients each state in the register has the same energy. See [Yang–Mills theory on a circle, p. 9](https://arxiv.org/pdf/hep-th/9705102#page=9) for the character spectrum.

One trial starts with the following pair and independent target, with $\zeta=\exp(2\pi i/6)$,
$$
 \frac1{\sqrt6}\sum_{j=0}^5 |j\rangle_A|3j\bmod6\rangle_B ,
 \qquad
 \frac1{\sqrt6}\sum_{j=0}^5 |j\rangle_C .
$$
The source translates loop $k$ by $h^k$ for the *same* central element $h$ across all three registers in that trial. Use the pullback convention $\chi_R(g)\mapsto\chi_R(h^kg)$. The pair acquires $\zeta^{ju}$ and the target acquires $\zeta^{jc}$. Subtracting $3j$ from the $B$ label clears $B$ coherently. The Fourier gate with entries $\zeta^{-kj}/\sqrt6$ now returns $u$ on $A$. No separate $b$ reading survives. The target Fourier gate followed by addition of $d$ returns $y$ in the clean case.

This is an imposed central translation of a prepared electric excitation. It does not resolve an arbitrary dynamical holonomy. The six paths are separate degenerate loops. Winding one electric state six times need not be degenerate. A quantum source may control the translations on orthogonal settings retained outside the learner. Tracing out the settings gives the stated mixture. Their generation, the common drive, phase conventions, isolation, alignment and the work of preparing each bank are assumptions. A change of gauge at a vertex gives no signal.

## 3. Learning with faulty labels

Take an odd positive number $r$ of independent training trials conditional on the same $\sigma,d$. Each training target gets an independent half-turn error $3e_i$ with $\Pr(e_i=1)=1/5$. The fresh target is clean. A phase ramp $\zeta^{3je_i}$ in the prepared training target models this fault. The error flags are inaccessible.

$$
 y_i=\sigma u_i+d+3e_i,\qquad d_i^+=y_i-u_i,\qquad d_i^-=y_i+u_i .
$$

Test each column for a constant residue modulo three. Choose the valid sign, preferring plus on a tie. The true sign always passes. In the chosen column take the majority **modulo six** as the offset. The column has at most two distinct values separated by three, so a unique majority exists. Forecast $`\hat\sigma u_*+\hat d`$ before decoding the fresh target.

The wrong sign passes exactly when all $u_i$ are equal modulo three. Its probability is $3^{1-r}$. On this event the two sign hypotheses have equal prior and likelihood after translating the uniform offset. Choosing the wrong sign then matches the fresh prediction only when the new residue agrees with the common training residue, with probability $1/3$. An incorrect noise majority moves the answer by three and can never cancel a sign error, which changes the answer by an even residue. The independent factors give
$$
 V_r=5^{-r}\sum_{j=0}^{(r-1)/2}{r\choose j}4^{r-j},\qquad
 P_r=V_r(1-3^{-r}).
$$
Here $V_r$ is also the accuracy of the earlier full-input calibration with these faults. With plus preferred the conditional accuracies are $V_r$ for the rival and $V_r(1-2\cdot3^{-r})$ for the ordinary model. The equal-prior average is $P_r$. Fitting the sign itself succeeds with probability $1-3^{1-r}/2$. Without training the unknown zero makes a clean target uniform given $`u_*`$.

**A different error test.** For a scheduled set of five inputs $0,1,2,3,4$, compare received target words against all 12 affine candidates. Two candidates with opposite signs can agree only on one residue class modulo three, at most two positions. Different offsets with the same sign agree nowhere. Minimum Hamming distance is three, so nearest-word decoding repairs one arbitrary changed target. [The enumeration](../../collection/Collective/learn.txt) checks all $12\cdot5\cdot5=300$ cases. This guarantee needs the balanced inputs and the separate decoder. It does not apply to arbitrary iid inputs, damaged clocks or general quantum errors.

## 4. A consequence beyond predicting the training channel

Use an electric Hamiltonian with positive coefficients for both simple-factor Casimirs and the connected central generator squared. Let $X,Y$ be the two defining-representation contributions including their coefficients, and $\gamma$ the central coefficient. Normalize the central parameter by continuing $z$ around the full circle in the source table, keeping $s=0$. The disconnected sign has no infinitesimal generator. The charges $(q_A,q_B,q_C,q_D)$ are $(2,-3,1,6)$ or $(1,1,-2,-2)$. In particular a phase invisible on the sampled subgroup can carry electric energy.
$$
 E_A=X+\gamma q_A^2,\quad E_B=Y+\gamma q_B^2,\quad
 E_C=X+Y+\gamma q_C^2,\quad E_D=\gamma q_D^2.
$$
The learned sign predicts a separate dimensionless spectral contrast

```math
 \frac{E_C-E_A-E_B}{E_D}=
 \begin{cases}
 -1/3 & \hat\sigma=-1,\\
 +1/2 & \hat\sigma=+1 .
 \end{cases}
```

These are predictions under the two stipulated Hamiltonian families. They follow from the true model when the inferred sign is correct and are independent of the positive coefficients. An independent energy measurement could check them. No energy meter is implemented here. Access to the individual energies during learning would leak the answer.

For equal total loads in the timing comparison use the following settings, in dimensionless units.

| Model | $X=Y$ | $\gamma$ | $E_A$ | $E_B$ | $E_C$ | $E_D$ |
|---|---:|---:|---:|---:|---:|---:|
| $3+2$ | $47/72$ | $1/36$ | $55/72$ | $65/72$ | $4/3$ | 1 |
| $2+2$ | $3/8$ | $1/4$ | $5/8$ | $5/8$ | $7/4$ | 1 |

In either case $E_A+E_B+E_C=3$. These matched settings are a design choice. Every blank register also contains one excitation.

## 5. A clock carrying out the computation

Each link carries one supplied collective unitary. The first $4r$ links perform four operations per old trial, in order.

1. Clear the correlated $B$ path by modular subtraction.
2. Fourier-decode $A$.
3. Fourier-decode $C$ and add the fixed instrument offset from its private $D$ register.
4. Add the two candidate residuals to the cleared $B$ and a blank $D$ register.

For the fresh trial, clear $B$ and decode $A$ on two links. The next link computes the sign into the cleared fresh $B$ and the fitted offset into a blank $D$. One more adds the forecast to a different blank $D$. After 24 identity links the final link decodes the fresh $C$ and adds the same private offset. The final forecast and target can be compared on readout. The target is prepared earlier but remains isolated from the fit. The fit has access only to old residuals. There are $r+1$ triples, $r+3$ registers of type $D$ including the private offset, and $L=4r+5+24$ links.

Writing a function by modular **addition** to a separate destination leaves all inputs available for the inverse operation. A total reversible extension can choose arbitrary deterministic outputs for malformed residual tables. The gates act within gauge-invariant degenerate energy sectors and can be extended by the identity on the orthogonal complement. They commute with the electric Hamiltonian. One collective lookup for the entire fit is a strong resource assumption whose microscopic cost is unmodelled.

Let $G_j$ carry link $j$ forward. In conformal time the clock generator is
$$
 K_{\rm clock}=\frac{\omega L}{2}I+
 \frac{\omega}{2}\sum_{j=0}^{L-1}\sqrt{(j+1)(L-j)}
 \left(|j+1\rangle\langle j|\otimes G_j+
 |j\rangle\langle j+1|\otimes G_j^\dagger\right),\qquad
 \omega=\frac4{L+1}.
$$
The peak hopping magnitude is one. Conjugation by the successive gate products at each site removes the gates from the path Hamiltonian. Backward motion undoes the computation, as in [Feynman's cursor construction](https://www.cs.princeton.edu/courses/archive/fall05/frs119/papers/feynman85_optics_letters.pdf). The resulting chain is a spin $L/2$ rotating about $x$ with the minimum eigenvalue shifted to zero. See [Christandl et al., Eqs. 13–15](https://arxiv.org/pdf/quant-ph/0309131#page=3).

Starting at site zero, the site law is binomial with parameters $L$ and $q=\sin^2(\omega\eta/2)$. The first complete transfer is at $`\eta_*=\pi/\omega`$. The forecast precedes the target at sites $L-25,\ldots,L-1$. For $r=5$ at $\eta=25.74242$, the probability of this window is $0.99992768$. This is a single-time probability. Measuring the clock then can disturb its later motion. The final pointer is reversible and will unwind if evolution continues.

## 6. When added records compete with the time left

Postulate a semiclassical expanding FLRW background with scale factor $a_{\rm sc}$ initially one. Every included term in the physical Hamiltonian scales as $K/a_{\rm sc}$, including the clock. The evolution parameter is $d\eta=dt/a_{\rm sc}$. The mean comoving energy is
$$
 R=3(r+1)+(r+3)+\omega L/2+R_{\rm extra}.
$$
The last clock term is its initial diagonal expectation. The positive shift has been counted because an additive energy contributes to gravity in this model. Its normalization is supplied. Smear the energy over a fixed comoving volume $V_0$. Then $\rho=R/(V_0 a_{\rm sc}^4)$ and $p=-\partial(R/a_{\rm sc})/\partial(V_0a_{\rm sc}^3)=\rho/3$ at fixed $R$. This scaling and homogeneous stress are assumptions about the apparatus. Gauge invariance alone does not enforce them.

With $\mathcal B=8\pi G/(3V_0)$ and $\lambda=\Lambda/3$, the Friedmann equation gives, for $x=1/a_{\rm sc}$ on the eternally expanding branch,

```math
 \eta_\infty=\int_0^1\frac{dx}{\sqrt{\lambda-kx^2+\mathcal B R x^4}},
 \qquad
 P_{\rm end}^{\rm sup}
 =\sin^{2L}\left(\tfrac12\min\{\omega\eta_\infty,\pi\}\right).
```

See [PDG, Big-Bang Cosmology, Eqs. 22.8–10](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-bbang-cosmology.pdf#page=2). At fixed other inputs the integral decreases with added $R$. In a flat radiation-only universe it diverges. The limit in the table comes from positive $\lambda$ and the chosen initial conditions.

For $k=0,\ \lambda=10^{-5},\ \mathcal B=0.01,\ R_{\rm extra}=0$ the clock law is independent of the labels. At a chosen readout time, a trial counts as successful only if the clock is at the last site and the forecast matches the fresh target.

| Training records | $R$ | First transfer | Remaining time | Accuracy given completion | Supremum of joint success |
|---:|---:|---:|---:|---:|---:|
| 1 | 11.9412 | 26.7035 | 53.1936 | 0.533333 | 0.533333 |
| 3 | 19.9524 | 32.9867 | 47.0933 | 0.862815 | 0.862815 |
| 5 | 27.9600 | 39.2699 | 43.4500 | 0.938203 | 0.938203 |
| 7 | 35.9655 | 45.5531 | 40.9076 | 0.966214 | 0.222394 |
| 9 | 43.9697 | 51.8363 | 38.9811 | 0.980369 | 0.0000393 |

If the horizon precedes transfer the supremum is approached only at infinite proper time. It is neither an eventual detection probability nor the result of continuously monitoring the clock. At seven records the forecast window still has probability $0.999878$ at $\eta=31.11448$. The target comparison is the costly part of this timing test. The 24 idle links, apparatus design and end-site criterion materially affect the optimum.

Two effects contribute. More gates increase transfer time at fixed peak hopping. More energy reduces remaining conformal time. Holding the five-record circuit fixed while adding 30 units of uncoupled comoving radiation lowers joint success from $0.93820$ to $0.50760$. The best odd count among 1 through 31 in [the parameter sweep](../../collection/Collective/history.txt) changes from 13 at $\lambda=10^{-6}$ to one at $10^{-4}$. No universal optimal memory size follows.

## 7. Reproduction and limits

Run `python learn.py` with Python 3.9 or newer. [The independent program](../../collection/Collective/learn.py) decodes the phase ramps, enumerates iid training histories through their exact multinomial weights for both signs and every offset, scores every clean fresh setting and checks all 300 single-label faults in the scheduled test. It uses rational arithmetic for the counts, energies and clock window. Fourier transforms and the expansion integral use floating point. [Results](../../collection/Collective/learn.txt) include a Simpson step-refinement check.

Run `python history.py` with NumPy and SciPy for an [independent calculation](../../collection/Collective/history.py) of the gate-free clock matrix exponential, analytic binomial law, expansion by quadrature and differential equation, curvature changes and extra loads. [The Lean file](../../collection/Collective/Signal.lean) checks selected phase, calibration, identification and energy identities. It does not formalize the clock, noise statistics or gravitational model.

The construction supplies the phase source, two candidate laws, carrier banks, collective gates, insulated registers and clock preparation. It averages the stress and neglects its fluctuations. It supplies no local fabrication, protection against general quantum errors, reset cycle, autonomous persistent detector or microscopic derivation of gravity. Its result is narrower. Two individually ambiguous types of matter can jointly support a trainable forecast, and the energy spectrum of that same apparatus can enter the time available to check it.
