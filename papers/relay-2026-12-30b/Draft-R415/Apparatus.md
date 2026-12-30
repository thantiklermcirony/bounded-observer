# One generator for the source, sign, reading and record

**Daniel John Murray · Bounded Observer R415 · 30 December 2026 · Construction for review**

[Study guide](README.md) · [What the source costs](Source.md) · [Readiness bound](Visit.md) · [Simulation](apparatus.py) · [Transcript](apparatus.txt)

Can the device in [R414](../Draft-R414/Direction.md) run inside a finite quantum world, including the preparation of the comparison and a record that another internal register can carry? Yes, under specific conditions. We construct a machine in which the only difference between the two trials at launch is one ordinary binary switch. Nothing changes the generator after launch. All the phase-sensitive output survives conditional on the clock reading ready. The protocol can also run backwards and undo both copies.

## 1. The four instructions

The path $P$ and label $s=\pm1$ have zero bare energy. The two reference systems $R$ each have bare levels $0,1,2$. A battery has five levels $0,\ldots,4$ with two distinct states per energy. Two blank record registers each have four degenerate states. All gates are real orthogonal and conserve the sum $H_0$ of bare energies. Only the shell at energy four is needed. For one label the path, reference and battery have $2\cdot 9\cdot 2=36$ states in that shell, since the reference energy fixes the battery energy.

1. **Prepare the joint source.** Use $\Omega_+$ of [Source, equation (1)](Source.md), with the two-reference example there. In each reference energy sector $E$ write its real spectral decomposition as $\sum_{a=1}^2 \lambda_{Ea}|u_{Ea}\rangle\langle u_{Ea}|$ including the path. There are exactly two positive eigenvalues per sector. The conditional path signs are orthogonal and each conditional reference sector is pure. Prepare

```math
 |\Psi\rangle=\sum_{E,a}\sqrt{\lambda_{Ea}}\,|u_{Ea}\rangle|4-E,a\rangle_{\rm bat}
```

from the real blank $|0,00,4,1\rangle$. Reflection perpendicular to the normalized difference of these unit vectors does it, with the identity if they coincide. Tracing out the battery gives $\Omega_+$. Ten environment directions are necessary for a pure purification of this exact rank-ten density and suffice here. A device designed just to print the final statistics need not prepare this state.

2. **Apply the sign.** According to the fixed label, do nothing or apply $Z$ to the path only. The result on $P,R$ is $\Omega_s$. No later instruction reads the label. The preparation is the same in either case. Independence of the choice and the restriction on where it can act are supplied.

3. **Write.** Use $B=Y\otimes J$ of [Source, section 3](Source.md). Its three projections are $(B^2+B)/2,(B^2-B)/2,I-B^2$, real and block diagonal in reference energy. Add respectively 1, 2, 3 modulo four to the first blank. The digit 3 records a zero score, distinct from the blank 0. This is an isometry on the blank inputs extended to an orthogonal gate by the modular shifts.

4. **Copy the digit.** Add the first digit into the second blank modulo four. The two digit readings agree. Reading them gives one sample with a duplicate, never two independent samples. No arbitrary quantum state is copied.

For both records the distribution over the blank, plus, minus and zero digits is
$$
 \left(0,\ \frac16+s\frac{\sqrt2}{9},\ \frac16-s\frac{\sqrt2}{9},\ \frac23\right).
$$
Indeed $\langle B^2\rangle=1/3$ and $`\langle B\rangle=s\,2\sqrt2/9`$. With a fair guess at the zero digit the success probability is $1/2+\sqrt2/9$. The number $2\sqrt2/9$ is **contrast**, not success probability. A test of independently supplied path and reference states is a different source experiment. The final two gates can also process those inputs as a separate detector.

## 2. Remove the external switching

Use $n=4+r$ bare-degenerate clock positions, starting at zero, with $r\ge1$ ready positions $4,\ldots,n-1$. Use the four gates $O_j$ above, followed by identities. On other shells extend by energy-preserving gates, for instance the identity. Write $V_0=I,\ V_j=O_j V_{j-1}$. Include both labels as blocks of the same operators. For any real symmetric tridiagonal clock matrix $T$ put
$$
 W=\sum_j |j\rangle\langle j|\otimes V_j,\qquad
 H=I\otimes H_0+W(T\otimes I)W^\dagger .
$$
The link from position $j-1$ to $j$ is $T_{j,j-1}O_j$, and the reverse link applies its inverse. Thus the binary switch appears in a single link. This is a circuit Hamiltonian of the standard history-state type, see [Bausch and Crosson, Lemma 2](https://arxiv.org/pdf/1609.08571#page=5) and [R409's context](https://github.com/thantiklermcirony/bounded-observer/blob/813471b14a834754a7b7d99a76dc447299d975b3/papers/relay-2026-12-30/Draft-R409/Context.md). Interactions on a link can involve several work systems. Geometric locality has not been derived.

The real symmetric $H$ commutes with the bare energy. For a work launch $x$ at bare energy four,

```math
 e^{-itH}|0,x\rangle=e^{-4it}\sum_j (e^{-itT})_{j0}|j,V_jx\rangle . \tag{1}
```

Conjugate the exponential by $W$ to verify this. All ready positions have exactly the same work state. For the blank launch of section 1 the unconditioned probability for any ready digit is therefore the probability of readiness times its value in section 1, for every time and every independent distribution of visits. Keep the unready count. An experiment that silently excludes outcomes depending on the sign or digit is outside this argument. There is no need to assign the direction of time to the terminal test. Here the outcome frequencies are even in time and the relative orientation was supplied in the joint preparation. [Context](Context.md) shows why a real Hamiltonian alone would not guarantee this property.

The history map intertwines the scalar clock action with the coupled action on states. [Clock.lean](Clock.lean) checks that identity, all natural powers, eigenvectors and the conditional-weight step. The finite-dimensional passage to the exponential follows by the power series. See the [Lean transcript](Clock-log.txt). The preparation, Born probabilities and energy argument are written mathematics.

## 3. How long is the record available?

For a transparent example choose zero diagonal and $T_{j+1,j}=\sqrt{(j+1)(n-1-j)}/2$. This is the engineered spin chain used in [perfect transfer](https://arxiv.org/abs/quant-ph/0309131). It is the restriction of the sum of $n-1$ independent $X/2$ operators to the permutation-symmetric subspace. Counting flips between normalized strings of weights $j$ and $j+1$ gives the stated matrix element. Evolving the all-zero string gives a binomial position distribution with $n-1$ trials and parameter $\sin^2(t/2)$. At $t=\pi$ the machine is certainly ready. In the absence of intervening measurements or loss of coherence, at $2\pi$ it has returned to launch up to phase. With $r=4$ readiness at $\pi/2$ is one half. With $r=8$ it is $0.88671875$.

In these units the clock bandwidth is $n-1$, and the initial standard deviation of total energy is $\sqrt{n-1}/2$ from the first hop. A slower overall rate can reduce this cost. A finite time-independent unitary machine launched outside the ready subspace cannot be certainly ready on an open interval. That probability is real analytic, and equality on an interval would imply equality even at launch. For unpredictable visits [Visit](Visit.md) gives the sharp long-time limit. For predictive value in both directions see [Record](Record.md).

## 4. What is still supplied

There is a stationary version. Let $v$ be a normalized eigenvector of $T$ with eigenvalue $\lambda$. The state $W(|v\rangle\otimes x)$ has energy $4+\lambda$ and encodes the same conditional history at every occupied clock position. The top spin eigenvector has positive amplitudes proportional to $\sqrt{\binom{n-1}{j}}$. In that description the history is supplied already correlated. It does not explain the preparation of a blank register, a fresh sign or a direction of time from equilibrium.

Reading the clock commutes with the bare energy. It generally fails to commute with the **full** interacting Hamiltonian. The two readable digits are internal correlations. Inspection at an arbitrary instant, interventions, repeated use and reset require their own contracts. Equation (1) gives reversible generation from one specified boundary state. It supplies no account of why nature realizes this clock, why the initial state was available, or why a record should be felt. A single compatible generator is an existence result. [The return test](Record.md) asks how much of a generator can instead be forced by the observable record.
