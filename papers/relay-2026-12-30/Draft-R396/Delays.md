# Which structure can an observer infer without knowing the starting state?

**Daniel John Murray · Bounded Observer R396 · Reconstruction with an unknown state**

[Remove the full-support assumption](Reachable.md) · [Reading guide](README.md) · [Pair argument](Fringes.md) · [Dimension rule](Controls.md) · [Timing errors](RandomTimes.md) · [Simulations](delays.py) · [Log](delays.txt) · [Recurrences in Lean](Delays.lean)

Suppose you can ask a device a yes-or-no question, wait, and ask it again. You can combine two controls. You do not know how large the device is, how many parts it has, or how mixed or correlated its initial state is. Can you tell whether the two controls act on one quantum bit or separately?

Under the conditions below, **yes, for the parts of the controls that actually change the answers**. The difference between starting every observation immediately and choosing the time of the first question is crucial. Delaying the first read lets the observer measure inner products between different moments of the same motion. In a faithful state an exact linear dependence of these records is an operator identity.

## 1. The experiment

Use the finite complex matrix model of [Fringes](Fringes.md), with a common drift $D$, static sums of Hermitian generators and binary Lüders measurements. Keep the zero-delay repeatability check. Replace the maximally mixed preparation by any **unknown faithful density matrix** $\rho$. In ordinary language every nonzero subspace must have positive weight. No quantitative lower bound is needed for exact statements. The same state must be launched across the different delays for any one correlation table. A different faithful state may be used for a different table. The generator starts at time zero and stays on through both reads.

For each row of the [timing table](Fringes.md), write $F(t)$ for its listed target. Retain the two intervals $u=\pi/8,\sqrt3\pi/8$. Use a fresh launch for each required pair of times. Require

```math
 \mathbb E[\text{sign at }iu\ \text{times sign at }ju]=F((j-i)u)
 \qquad (0\le i<j\le l)
```

where $l$ is one for constant rows, two for single-frequency rows and three for links. No measurement is made before $iu$. There are respectively one, three or six correlations per interval. Keep both signs on single controls and both orders on pairs. Retain the zero-time and half-period three-read tests from Fringes, allowing arbitrary faithful states for them too. Measurements on separate launches never require simultaneous readout of noncommuting questions.

**Result.** These data are equivalent to conditions 1–3 and the question parities of the theorem in [Fringes](Fringes.md). For a matching of $n$ linked pairs this means
$$
 \mathcal H\simeq(\mathbb C^2)^{\otimes n}\otimes\mathcal L,\qquad
 B_{2j-1}=X_j,\quad B_{2j}=Z_j,\quad
 A_a=B_a+C_a .
$$
Both $D$ and every $C_a$ act only on the last factor and commute with the questions. The assignment of a graph, time scale, repeatable preparations, control addition and instrument remain inputs. No prior division into sites, calibration of the strengths, energy cutoff or minimum-cost rule is required. The inferred bits are algebraic degrees of freedom. Spatially localized particles are a further physical claim.

## 2. Extracting a recurrence

Let $\mathcal U(L)=e^{\mathrm i u H}L e^{-\mathrm i u H}$, so $Q_i=\mathcal U^i Q$. In the Heisenberg description, the first read with projector $P_\pm=(I\pm Q_i)/2$ inserts
$$
 P_+ Q_j P_+-P_- Q_j P_-=(Q_i Q_j+Q_j Q_i)/2.
$$
Thus the measured table is the **real Gram matrix** of the vectors $Q_i\sqrt\rho$ in Hilbert–Schmidt space. The diagonal is one. In particular any polynomial $P(z)=\sum p_i z^i$ with real coefficients through degree $l$ satisfies

```math
 \|P(\mathcal U)Q\sqrt\rho\|_{\rm HS}^2
 =\sum_{i,j}p_i p_j F(|i-j|u), \tag{1}
```

where the operator polynomial acts on $Q$ before right multiplication. This argument makes no assumption that $\rho$ commutes with $H$.

Use the following choices.

| Target $F(t)$ | Polynomial $P(z)$ |
|---|---|
| $1$ | $z-1$ |
| $\cos(\omega t)$, $\omega=2$ | $z^2-2z\cos(\omega u)+1$ |
| $(1+\cos(\omega t))/2$, $\omega=2\sqrt2$ | $(z-1)(z^2-2z\cos(\omega u)+1)$ |

For the constant target the right side is $P(1)^2$. For the cosine it is $|P(e^{\mathrm i\omega u})|^2$. For the mixture take their average. Each vanishes exactly. Faithfulness removes $\sqrt\rho$, giving $P(\mathcal U)Q=0$. In an eigenbasis of $H$ the supported entries of $Q$ can therefore only have phase differences that are roots of $P$. Intersecting the two sets of roots as in section 2 of Fringes leaves only differences zero, $\pm2$, or $`\{0,\pm2\sqrt2\}`$ as appropriate. These are precisely the support statements used for the acceleration and half-period identities. The proof of those identities does not require the relative weights of the two linked frequencies.

The [formal file](Delays.lean) covers the vector recurrence step. If every measured correlation differs from its target by at most $\epsilon$, (1) with the measured entries bounds the norm on the left by $\sqrt\epsilon\sum_i|p_i|$. The formal inequalities sharpen the squared residual bounds to $10\epsilon$ for singles and $44\epsilon$ for links using the exact unit diagonals. Removing the state at finite precision costs a factor $\kappa^{-1/2}$ in normalized trace if $\rho\ge\kappa I/d$. An arbitrarily weakly occupied sector precludes a uniform bound by this route. Even with perfect preparation, nearly equal phases need not imply nearby generator eigenvalues.

## 3. What the extra read measures

When $Q(2t)=Q$, put $W=Q_b(t)$ and $Q=Q_a(0)$. The intermediate measurement replaces the final sign by $(Q+WQW)/2$ in the Heisenberg description. The product of the first and final signs has mean

```math
 g=\tfrac12(1+\mathrm{Re}\,\mathrm{Tr}\,\rho QWQW)
  =\tfrac14\|\{Q,W\}\sqrt\rho\|_{\rm HS}^2,\qquad
 1-g=\tfrac14\|[Q,W]\sqrt\rho\|_{\rm HS}^2 .
```

The return condition holds both at zero time and at the full period on a link by the preceding proof. In either case an endpoint of this interval of correlations determines an exact operator parity. At zero time it gives the question parities required in Fringes.

At $`t=t_*`$ on a link, conjugate into the midpoint frame. There $W$ becomes $Q_b$, the outer sign becomes $`L=Q_a(-t_*)=Q_a(t_*)`$, and the state becomes $`\rho_*=e^{-\mathrm iHt_*}\rho e^{\mathrm iHt_*}`$. The squared norm of the component of $L$ with parity opposite to the initial one is

```math
 |g-\delta_{ab}|=\tfrac14\|[B_b,B_a]\sqrt{\rho_*}\|_{\rm HS}^2. \tag{2}
```

Indeed this component is $-[B_b,B_a]Q_a/2$ by the decomposition in Fringes. Its squared modulus is $[B_b,B_a]^\dagger[B_b,B_a]/4$, since the bracket is odd under $Q_a$. The complementary component comes from $C_b$. Faithfulness and a complete change give exactly the same commutation and anticommutation conditions as before. The single and separate rows are already settled by the spectral supports.

Conversely the algebra forces the required symmetrized correlations as **scalar operators**. For a single visible sign the cosine follows by conjugating a sign it reverses. A separate control commutes with both. On a link write $M=B_a+B_b$ and $N=Q_a M Q_a=B_b-B_a$. They anticommute and square to $2I$. The Hermitian part of $e^{\mathrm itN}e^{-\mathrm itM}$ is $`\cos^2(\sqrt2\,t)I`$ by expansion. Shifting the start time only conjugates this scalar. The parity conditions give the required midpoint outcomes in every state. This proves the equivalence.

## 4. Two practical variants

**A single mean.** Predeclare the graph and initial question parities. Every correlation has a fixed target $c$. Perform the same trial twice on independent launches and return $(Y_1-c)(Y_2-c)$, using products $Y_i$ of the first and last signs. Its mean is $(\mathbb E Y-c)^2$. Choose each required trial with positive probability. Zero overall mean is then equivalent to the whole exact table, including the intermediate reads. The random variable itself can be negative. This reduction saves a reporting channel, while still requiring access to the entire list of experiments and independence across copies.

**Random continuous delays.** Use the [random clock](RandomTimes.md) with two independent times $s,t$ uniform on $[0,T]$, $T=2\pi/\omega$. Ask the same question at the earlier and later times after starting the device at zero. Weight the product of the answers as before by the sum of cosines at their difference. Let $V(t)=Q(t)\sqrt\rho$. The mean loss is

```math
 1-\sum_{k\in J}\left\|\int_0^T e^{-\mathrm ik\omega t}V(t)\,\frac{dt}{T}\right\|_{\rm HS}^2 .
```

This is exactly the squared residual after orthogonal projection onto the allowed time harmonics, since $`\|V(t)\|_{\rm HS}=1`$ and the kernel is real for symmetric $J$. Zero forces a finite Fourier expansion for $V$ throughout the interval by continuity. Right multiplication by $\rho^{-1/2}$ gives one for $Q(t)$. Each nonzero matrix element in an eigenbasis of $H$ is a single exponential, so its frequency must belong to $\omega J$ by linear independence. The same algebra follows. For $\rho\ge\kappa I/d$ the measured loss bounds the tracial loss from above after division by $\kappa$, by projecting $Q(t)$ first and comparing squared residuals. This requires independent continuous time choices and a common initial state, and carries the same physical clock limitation as the earlier test.

## 5. What has actually been learned?

Choosing the first read is a physical resource. It lets an observer infer an operator relation without having to prepare a particular equilibrium. It still presupposes a device that can be prepared again, a reliable clock, a way of asking reproducible questions and a specific model of what happens during the read. An observer who must generate these capabilities from within the same system faces a further problem. No observation of a laboratory device or claim of a universal physical law is made here.
