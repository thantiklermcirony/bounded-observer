# How the traveler can calibrate without a supplied map

**R561 · Conditional construction · Hand argument and matrix checks**

[Code](internal.py) · [Output](internal.txt)

Give a traveler access to the twenty distinct return channels of the five-door model. During calibration the traveler can choose and replay a channel by a stable token. No token names its two doors. During travel the traveler gets one use of the current channel, without the token. The goal is a record of signed movement at the scale where one step is small.

The result below identifies the directed incidence table up to renaming, and builds a traveling phase record without specifying the matrix basis or requiring a controlled version of an unknown gate. **The calibration access, common signal frame, segmentation into returns, probe hardware, fresh states and coherent memory are resources.** The earlier final-operator model did not provide them. In particular a token for replay is already a kind of persistent memory.

## 1. A directed dictionary from cancellations

Suppress arbitrary scalar phases in $D_{ij}=V_i V_j^\dagger$ for $i\ne j$. Write $V_i=\exp(i\epsilon Y_i)$ for traceless Hermitian $Y_i$, $Y_5=0$. Assume a generic fixed quadruple for small $\epsilon$. The four matrices are linearly independent and each triangle has noncommuting differences. Both properties hold almost surely under the full-density limit of R560. Quantitative constants can deteriorate near exceptional configurations.

For a unitary $P$ the identity test uses the Bell vector $\Omega=q^{-1/2}\sum_m|m\rangle|\bar m\rangle$. Its survival probability after $P$ acts on the first system is $`|\mathrm{tr}\,P/q|^2`$. It equals one exactly for a scalar matrix. This uses a dual reference that transforms with the conjugate basis. A common change of basis leaves the Bell state invariant.

First identify inverses by composing every pair and testing for scalar identity. Then, for any two distinct tokens $a,b$, form the following comparisons, where membership always means equality up to phase.

| Test | What it reveals |
|---|---|
| $D_a^{-1}D_b$ belongs to the dictionary | Same first index |
| $D_aD_b^{-1}$ belongs to the dictionary | Same second index |

Test membership by appending candidate inverses and testing for identity. To see why the first row works, put $a=(i,j),b=(k,l)$. The product is $V_jV_i^\dagger V_kV_l^\dagger$. When $i=k$ it is exactly $D_{jl}$. The linear term can match a listed difference only if $i=k$ or $j=l$, by independence of the four directions. If $j=l$, the unique possible match $D_{ki}$ leaves the residual

$$
 V_jV_i^\dagger V_kV_j^\dagger V_iV_k^\dagger
 = I-\epsilon^2[Y_j-Y_i,Y_k-Y_i]+O(\epsilon^3).
$$

The displayed commutator is traceless and nonzero. Thus the residual is not scalar for sufficiently small $\epsilon$. Inverting the input tokens proves the second row. For commuting doors the two rows become indistinguishable. First-order comparisons alone cannot orient this dictionary.

Each first-index class has four tokens. The destination class of a token is the first-index class of its inverse. This reconstructs incidence without a supplied geometry. The order of composition and the sign convention must be fixed internally. The five names can be arbitrary. If a reproducible convention across identically equipped readers is useful, rank the classes by the sums of their four identity deficits. Their leading coefficients are $\sum_{j\ne i}\mathrm{tr}((Y_i-Y_j)^2)/q$, generically distinct since ties are proper polynomial conditions. A symmetric configuration can defeat that ranking.

**Calibration cost.** Incorrect candidates with a first-order mismatch have identity deficit of order $\epsilon^2$. A wrong orientation can have deficit of order $\epsilon^4$. In the ideal noiseless model independent Bell trials can eliminate false candidates until only the known true count survives. This halts almost surely, with worst expected cost $O(\epsilon^{-4})$ for a fixed generic tuple at fixed $q$ and twenty tokens. One may use coherent replay instead. For residual $P$ with deficit $d>0$, at least one pair of eigenvalues has chord length at least $\sqrt{2d}$. Choosing a uniform power from 1 through $N\ge 2\sqrt{2/d}$ makes the mean Bell rejection probability at least $1/q^2$, by the geometric sum on that ordered pair and its reverse. Thus a known lower gap of order $\epsilon^4$ allows $O(\epsilon^{-2})$ calls per constant-confidence test. Neither estimate is uniform over nearly commuting configurations. Noise would require an explicit tolerance and error budget.

## 2. Probes from the channels themselves

Choose one recovered class as base, relabel it 5, and use the four tokens $D_{a5}$ for $a=1,\ldots,4$. After relabeling, write $H_a=Y_a-Y_5$ in the original generator chart and $H_5=0$. These four differences remain independent. No matrix elements of $H_a$ have to be known to prepare the probes.

Let $K\epsilon=t$ be small but fixed to leading order as $\epsilon\to0$. Prepare a Bell pair, pass one system through $D_{a5}$ a total of $K$ times and apply the invariant phase gate $I+(i-1)|\Omega\rangle\langle\Omega|$ to the pair. For $B=D_{a5}^K$, the resulting reduced state is exactly

```math
 \rho_a=F F^\dagger/q,\qquad F=B+(i-1)(\mathrm{tr}\,B/q)I .
```

A phase on $B$ multiplies $F$ by the same phase and drops out of $\rho_a$. Simultaneous basis change conjugates all the states together. Since $B=I+it H_a+O(t^2+t\epsilon)$ up to phase,

$$
 \rho_a=q^{-1}(I+2t H_a+O(t^2+t\epsilon)).
$$

Use $\rho_0=I/q$ from an untouched Bell pair. The matrix $M_{ab}=\mathrm{tr}(\rho_a H_b)$ has leading term $`2t\,\mathrm{tr}(H_aH_b)/q`$. The Gram matrix is positive definite by independence, hence $M$ is invertible for sufficiently small fixed $t$ and $\epsilon$. The choice of $K$ uses a scale estimate or a search over trial powers with an empirical conditioning test. Hardware on the conjugate copy and a phase gate on the Bell ray are premises.

## 3. An internal accumulation rule

Carry a coherent control with arms $0,\ldots,4$. For each actual step supply an independent fresh bank of the five probes. On arm $a$, swap probe $a$ into port zero, apply the incoming channel once to port zero and undo the swap. Arm zero leaves its own probe there. Discard the bank. The coherence of arm $a\ne0$ against zero is multiplied by

```math
 c_a(D)=\mathrm{tr}(\rho_a D)\,\overline{\mathrm{tr}(\rho_0 D)}.
```

Indeed the two branches act on different factors of a product state before tracing them out. A global phase of this single use cancels. No switch between applying and bypassing an unknown channel occurs. The traveler can measure real and imaginary parts of the final coherences over repeated preparations.

All these multipliers are scalar. They commute **exactly**, even for noncommuting input channels. Thus a permutation of the same list of returns leaves their product unchanged. Different lists with equal signed tally need only agree approximately. For $D=D_{ij}$,

$$
 \arg c_a(D)=\epsilon(M_{ai}-M_{aj})+O(\epsilon^2),\qquad
 |c_a(D)|=1-O(\epsilon^2),\qquad M_{a5}=0 .
$$

Calibrate the matrix $S_{ab}=\arg c_a(D_{b5})$ by routing replayed base tokens. Then $S=\epsilon M+O(\epsilon^2)$. On a journey of $R$ returns with signed tally $n$ relative to 5, the unwrapped phase vector is $S n+O(R\epsilon^2)$ and the lost contrast is $O(R\epsilon^2)$. For $\epsilon R$ bounded and a phase window excluding wrapping, $\epsilon S^{-1}$ recovers **scaled** displacement $\epsilon n$ to error $O(R\epsilon^2)$ from exact phase averages. One can instead use $S^{-1}$ to report raw coordinates with error $O(R\epsilon)$. The latter bound does not promise exact integer recovery.

The error of measuring phases has to be added. If $S$ has error $o(\epsilon)$ and the final phases have error $o(1)$, then the scaled estimate still converges for fixed nonsingular limiting response. Calibrating small phases to this precision can require many repetitions. Independent routed calibration runs of length proportional to $1/\epsilon$ can amplify a slope to finite size within a chosen phase window. A finite-shot final readout requires repeated journeys or parallel access to the same signals. A single memory state alone does not provide its own ensemble averages.

**Resource boundary.** For each return the construction prepares four probe states by $K$ replays each and one reference. A journey of order $1/\epsilon$ therefore uses order $1/\epsilon^2$ calibration-channel calls to supply the banks at fixed $t$. They may be stocked before departure at a storage cost. A repeating gate sequence, a source of clean probes or reset mechanism, and coherence of the control are extra physical requirements. No complete preparation of those resources from the equilibrium law is claimed. If the only available data are the final unitary or one unrepeatable sequence with no prepared bank, this protocol is unavailable.

## 4. Check and failure control

Run python -B internal.py with NumPy. The simulator shuffles all twenty returns for a three-state system. It infers incidence, compares with held-back indices, transforms the signal basis by a common unitary, changes each token phase, and reconstructs the response. Reducing $\epsilon$ by 32 at fixed scaled length decreases the scaled position error from 0.00092808 to 0.00002947. Reversing the sequence preserves the accumulated coherence within rounding error. The commuting control is rejected. These calculations assume exact matrix probabilities and make no claim about shot noise or equilibrium mixing.
