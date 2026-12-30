# How many independent signs can one reference supply?

**Daniel John Murray · Bounded Observer R415 · 30 December 2026 · Written argument for review**

[Study guide](README.md) · [Single use in R414](../Draft-R414/Direction.md) · [Calculation](reuse.py) · [Transcript](reuse.txt)

A reference that gives the right answer 80% of the time can get **an entire string** of sharp signs right 80% of the time, for any finite length. In that protocol the other 20% of strings have every sign reversed. An observer who treats the records as independent would seriously overstate the strength of the evidence.

Requiring independent errors changes the design. Even the best reference with that single-use score can sustain 80% accuracy on just two independent readings. A pure reference or a noisy two-level reference with the same score already falls short on the second. The exact distinctions follow below.

## 1. What is supplied

Fix a basis, with entrywise conjugation denoted by a bar. Each path qubit is energy degenerate. A sharp signal carries the state

```math
 |s\rangle_Y=(|0\rangle+i s|1\rangle)/\sqrt2,\qquad s\in\{+1,-1\}.
```

For a word $s$ of length $n$, write $|s\rangle_Y$ for the product of these states. The reference has a real symmetric Hamiltonian $H$ and a stationary density matrix $\tau$. For record probabilities a general independent preparation $\sigma$ also works with $\tau=\sum_E P_E\sigma P_E$, since every allowed effect commutes with total energy. Define

```math
 C=\tfrac12\|\tau-\bar\tau\|_1 .
```

These effects must be real in the specified basis. The restriction applies to the complete measurement, including timing and control. The preparation is a product of signals and reference. There is no additional orientation resource. Finite real ancillas and real energy-preserving gates are allowed provided the induced effects on signals and reference still commute with their total Hamiltonian and remain real. Stationary real ancillas suffice. A coherent energy ladder can change the contract, as in [Detuning](Detuning.md). Their size, initialization and scheduling cost are separate implementation questions.

The observer records a guess $g$ for the labelled input $s$. Write $d=gs$ for componentwise multiplication, so a minus sign in $d$ is an error. We seek a prescribed distribution $p_d$ of errors **conditional on every input**. In particular, independent reliabilities mean that this conditional law factors with fixed probabilities. Unconditional independence of the displayed guesses for uniform random inputs is a much weaker check.

## 2. Exact many-record law

Let $q_d=p_{-d}$, reversing every sign. A desired law is attainable exactly when there are positive operators $B_d$ on the reference satisfying
$$
 \sum_d B_d=I,\qquad [B_d,H]=0,\qquad
 \mathrm{Tr}(B_d\tau)=p_d,\quad \mathrm{Tr}(B_d\bar\tau)=q_d. \tag{1}
$$
The $B_d$ may be complex. They are mathematical blocks of the real meter.

**Necessity.** Take the diagonal block of each effect for guess $d$ at input $|+\cdots+\rangle_Y$. The opposite input gives the conjugate block by reality. Its error pattern is $-d$. This proves (1).

**Sufficiency.** Replace $B_d$ by $(B_d+\bar B_{-d})/2$ so that $\bar B_d=B_{-d}$. Then

```math
 E_g=\sum_s |s\rangle_Y\langle s|_Y\otimes B_{gs}
```

are real positive effects commuting with energy and summing to identity. They give exactly the requested law. For a score depending only on the error pattern and averaged over uniform inputs, imposing such a common law costs nothing. Flip any subset of input signs with real Pauli $Z$ gates, undo those flips on the guesses and average uniformly over subsets.

**Sequential implementation.** The real isometry
$$
 V=\sum_d |d\rangle_Y\otimes |d\rangle_Y\otimes\sqrt{B_d}
$$
commutes with energy in the sense of intertwining the input and output generators. Conjugation just permutes terms. The first two registers have zero energy. Because $V^\dagger V=I$, real orthonormal completion within each energy sector realizes it with blank registers and a real orthogonal gate. Discarding the second register and old reference leaves a bank of qubits in $`\sum_d p_d|d\rangle_Y\langle d|_Y`$. For each arrival measure the real parity $Y\otimes Y$ of that path and its assigned qubit. This produces $g_i=s_i d_i$. The construction can run before the values of the signs are known. It gives no record of the hidden $d_i$ to the observer.

## 3. Three exact thresholds from the same single-use score

Define three numbers from $p$ and $q$,
$$
 D=\tfrac12\sum_d|p_d-q_d|,\qquad
 F=\sum_d\sqrt{p_dq_d},\qquad
 L=\max_{p_d+q_d>0}\frac{|p_d-q_d|}{p_d+q_d}.
$$

| Preparation at given contrast $C$ | Exact condition for a prescribed pattern law |
|---|---|
| There exists a stationary reference | $D\le C$ |
| A given pure stationary reference | $\sqrt{1-F^2}\le C$ |
| Every stationary reference, meter adapted to it | $L\le C$ |

The first threshold is realized for every permitted law by the same three-level preparation. The last is determined by a single noisy two-level preparation. Both use a degenerate doublet. The existence row allows choosing the spectrum. If all energies are simple then $C=0$.

**Best preparation.** Measurement cannot increase trace distance, so (1) implies $D\le C$. To attain every permitted law use

```math
 \tau=C|+\rangle_Y\langle +|_Y+(1-C)|e\rangle\langle e|
```

where $e$ is a real flag orthogonal to the degenerate doublet. It can have a separate energy. The two possible references have one common component and two perfectly separated oriented components. Set $h_d=(1-C)\min(p_d,q_d)/(1-D)$. This symmetric subdistribution has mass $1-C$ and lies below both $p$ and $q$. In the basis $(|+\rangle_Y,|-\rangle_Y,|e\rangle)$ take $B_d$ diagonal with entries
$$
 (p_d-h_d)/C,\qquad(q_d-h_d)/C,\qquad h_d/(1-C).
$$
An unused branch can be omitted. At $C=1$ take $h=0$, and at $C=0$ simply use $B_d=p_d I$ since $p=q$. A flag that tells the observer when the reference is reliable has operational value. The successful and failed sectors of the [separate clock design](../Draft-R414/Separate.md) supply exactly this distinction after energy pinching.

**Pure preparation.** Write $\tau=|u\rangle\langle u|$ and adjust its global phase so that $\langle u,\bar u\rangle=\sqrt{1-C^2}$. The identity follows by diagonalizing the difference of the two pure projectors. Inserting $\sum B_d=I$ and applying Cauchy–Schwarz term by term gives $\sqrt{1-C^2}\le F$.

Conversely put $w=\sum_d\sqrt{p_d}|d\rangle_Y$, so $\langle w,\bar w\rangle=F$. Choose a qubit $v$ with $\langle v,\bar v\rangle=\sqrt{1-C^2}/F$ when $F>0$. Any real value $x$ in $[0,1]$ is obtained by $v=\sqrt{(1+x)/2}|0\rangle+i\sqrt{(1-x)/2}|1\rangle$. For $F=0$, necessarily $C=1$ and any $v$ works. Send
$$
 u\longmapsto w\otimes v,\qquad \bar u\longmapsto\bar w\otimes\bar v .
$$
The two Gram matrices agree and the map respects conjugation. Equivalently the real and imaginary parts have matching real Gram matrices. This gives a real isometry on their span. Keep a real vector at the original occupied energy as an extra output factor, put the two new registers at zero energy and complete the map inside each sector. Stationarity of the pure input places $u$ in a single energy sector. Parity comparisons with the register $w$ give the required probabilities and leave $v$ independent of the outcomes.

**Guaranteed preparation.** Let $A=\mathrm{sign}(\tau-\bar\tau)$ with zero on its kernel. Then $\bar A=-A$, $`\|A\|\le1`$ and $`\mathrm{Tr}\,A\tau=C`$. If $L\le C$ and $C>0$ use
$$
 B_d=\tfrac12(p_d+q_d)I+\frac{p_d-q_d}{2C}A .
$$
These operators are positive and satisfy (1). For necessity in the worst case, take $\tau=(I+CY)/2$ on a degenerate doublet. For each positive $B_d$ one has $`|p_d-q_d|=C|\mathrm{Tr}\,B_dY|\le C\mathrm{Tr}\,B_d=C(p_d+q_d)`$. This also covers the real case.

## 4. The exact price of independent records

For independent errors of biases $0\le c_i\le1$, the accuracy of record $i$ is $(1+c_i)/2$. Substitution gives

```math
 p_d=2^{-n}\prod_i(1+c_i d_i),\qquad
 F^2=\prod_i(1-c_i^2),\qquad
 L=\tanh\left(\sum_i\mathrm{atanh}\, c_i\right).
```

Endpoints are interpreted by continuity. The last formula follows by maximizing the likelihood ratio $p_d/q_d$ at the all-positive word. At equal bias $c$, put $a=(1+c)/2$, $b=1-a$. Then
$$
 D_n(c)=\sum_{k>n/2}\binom nk(a^k b^{n-k}-b^k a^{n-k}).
$$
The best achievable common bias is the largest $c$ with $D_n(c)\le C$. This majority advantage increases with $c$ by coupling Bernoulli trials with common uniform draws. It cannot decrease with $n$ since one can ignore extra records. For a pure reference and for the guarantee over all references the maxima respectively are
$$
 c_{\rm pure}=\sqrt{1-(1-C^2)^{1/n}},\qquad
 c_{\rm guaranteed}=\tanh(\mathrm{atanh}(C)/n).
$$

For $C=0.6$ the single-use accuracy is 80%. The table gives **bias** per independent record.

| Records | Best preparation | Pure | Guaranteed |
|---:|---:|---:|---:|
| 1 | 0.600000 | 0.600000 | 0.600000 |
| 2 | 0.600000 | 0.447214 | 0.333333 |
| 3 | 0.425719 | 0.371788 | 0.227024 |
| 8 | 0.299813 | 0.232934 | 0.086427 |

In particular $D_2(c)=c$ and $D_3(c)=(3c-c^3)/2$. Three independent readings at the single-use bias would violate the first threshold for every $`0<C<1`$. Even with unequal accuracies, $1-D=\sum_d\min(p_d,q_d)\le F$ implies
$$
 \sum_i c_i^2\le -2\log(1-C),\quad C<1,
$$
by $1-C\le F\le\exp(-\sum_i c_i^2/2)$. The logarithm is natural. This bounds independent orientation information. Relative parities remain readable without any reference.

## 5. What is left after a reading?

Here impose a further physical requirement. The instrument has a real energy-preserving dilation with real initial ancillas. The desired stationary residual state $\lambda$ must be the same for every signal word and every nonzero record branch. Write $`C_{\rm left}=\|\lambda-\bar\lambda\|_1/2`$.

**Sharp pure input tradeoff.** For a pure stationary input,
$$
 \sqrt{1-C^2}\ \le\ F\sqrt{1-C_{\rm left}^2}. \tag{2}
$$
To see this, feed the all-positive word with either $u$ or $\bar u$. The second experiment is the conjugate of the all-negative word with $u$. Thus the record laws are $p,q$ and the conditional residual states are $\lambda,\bar\lambda$. Keep all discarded environments in a dilation and expand its two output vectors in the real record basis. The overlap magnitude is at most $\sum_d\sqrt{p_dq_d}$ times the largest conditional overlap magnitude on their common support. Every such overlap is at most $\sqrt{1-C_{\rm left}^2}$ because tracing out the environment cannot increase the trace distance of the two conditional pure vectors. If there is no common support their overlap is zero. The initial overlap gives (2). The isometry in section 3 achieves equality when $F>0$ by retaining $v$. For $F=0$ the perfect input can retain a perfect residual.

For independent errors this gives a simple budget,
$$
 1-C^2\ \le\ (1-C_{\rm left}^2)\prod_i(1-c_i^2).
$$
**Exact return with no record correlations.** For any starting state, pure or mixed, suppose the residual is exactly the original reference in every occupied branch for every input word. Discard the old apparatus, retain the records and run the same protocol on another independent word with fresh real ancillas. After $m$ such rounds the pattern law conditional on the inputs is $p^{\otimes m}$. Its overlap with the opposite law is $F^m$. The best-preparation bound implies $1-C\le F^m$ for every $m$. Thus $C<1$ forces $F=1$ and $p=q$. No sign has a positive marginal bias in that case, although exact relative parities are possible.

For a pure input even demanding its unconditional pure marginal back for every word is enough, since a mixture can equal a pure state only when every occupied branch gives that state. For a mixed reference an unchanged average can conceal correlations with the records.

## 6. What repeated use actually achieves

For the sharp signals, take a single hidden reversal of the entire word. Let $p$ place $(1+C)/2$ at the all-positive pattern and $(1-C)/2$ at the all-negative pattern. Then $L=C$, so every reference supports it. The signed observable $A$ of section 3 supplies the common choice. Equivalently the construction of section 2 stores that choice in several correlated qubits. A noisy doublet $(I+CY)/2$ can be used directly in successive $Y\otimes Y$ comparisons. Its $Y$ probabilities are undisturbed when the records are ignored. For each sharp input the first comparison selects an eigenstate, which is retained throughout that run.

The chance of getting every sign right is $(1+C)/2$, already optimal since all-correct implies correct on the first sign. For a uniform word the other input paths average to maximally mixed real states, so R414 bounds that first accuracy by $(1+C)/2$. Every pairwise parity is correct. The variance of the fraction correct stays at $(1-C^2)/4$ regardless of word length.

**Noisy paths.** For independent uniform signs encoded as $(I+s_i\alpha_iY)/2$ with known $0\le\alpha_i\le1$, let $a=\prod_i[(1+\alpha_i)/2]$ and $b=\prod_i[(1-\alpha_i)/2]$. The best probability of recovering the entire word is
$$
 \boxed{P_{\rm all}=\big((1+C)a+(1-C)b\big)/2 .}
$$
The inputs are classical mixtures of sharp words. By the sign symmetrization in section 2 the meter on those sharp words may be taken to have an error law $p$. Define $\ell_d=2^{-n}\prod_i(1+d_i\alpha_i)$. The probability of success is $\sum_d p_d\ell_d$. Each $\ell_d$ lies in $[b,a]$, and $\ell_d\ell_{-d}=ab$ gives $\ell_d+\ell_{-d}\le a+b$. Splitting $p$ into the symmetric common part $\min(p,q)$ of mass $1-D$ and its remainder gives an upper bound $(1-D)(a+b)/2+Da$. Now $D\le C$, and the common reversal attains the bound. It simultaneously gives each optimum marginal bias $\alpha_i C$ by R414. The covariance of two distinct error indicators is $\alpha_i\alpha_j(1-C^2)/4$.

**Operational check.** In a controlled test with known sharp signs, compare the whole-word error count with the binomial prediction at the measured marginal accuracy. Under the shared reversal the count is always zero or $n$. A calibrating device that supplies the known signs is part of the test apparatus and must remain inaccessible to the meter. This is a prediction of the specified protocol. Other admissible meters can distribute their errors differently. The [checks](reuse.py) are synthetic matrix calculations, with no hardware data or claim of physical closure.
