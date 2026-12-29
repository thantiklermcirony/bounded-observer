# How much of the hidden arrow of time can one record certify?

**R377 · A bridge from causal prediction to microscopic path probabilities · Written proof for review**

[Classical score proof](Classical.md) · [Mean path bound](Thermo.md) · [Finite algebra](Arrow.lean) · [Numerical checks](path.py) · [One-record calculator](score.py)

A forecaster sees symbols and guesses the next one. Can this put odds on the direction of a microscopic movie that the forecaster never sees? In a specified stationary jump model, yes. The target is the **actual path log likelihood ratio**, not a long-run average, a model-free measure of heat or a judgement about the forecaster.

## 1. The claim

Use the finite classical setup of [Thermo.md](Thermo.md). Hidden states are even under reversal. Each physical channel has a reversed channel, possibly of zero rate. Counted edges reverse to counted edges, with the known label involution $\theta$. Unmarked edges reverse to unmarked edges. Use a constant protocol, a positive stationary law $\pi$ and eventual detection from each state. **No label balance, equilibrium, mixing or ergodicity is required for the actual process.**

Take a typical counted event as the first one. Observe $n+1$ successive counted events and the intervening intervals. Denote the *resolved* path density by $V$ and its physical reversal evaluated on the same path by $V^\dagger$. Include the first and last marked jumps and the $n$ complete waits. For $V>0$ put $\Lambda=\log(V/V^\dagger)$, with $+\infty$ for zero reverse density. Use natural logs. This random variable can be negative. With physical local detailed balance and appropriate channel resolution it represents the trajectory entropy production in units of $k_B$ for this block, including the stationary boundary term.

A predeclared policy may learn from this block as it runs. At each counted event $j$ it predicts the next mark with probabilities $a_j$. Use only the block so far and independent randomness. The policy cannot change the dynamics. Do not import a path-correlated training record from before the block. Define

```math
 S_n=\sum_{j=1}^n\left[1_{\{i_{j+1}\ne\theta i_j\}}-
          \|a_j-e_{i_{j+1}}\|^2\right].
```

For a fixed $`0<t<1`$ take $\psi(t)=t^2/[2(1-t)]$, including with unrecorded motion. Then
$$
 \boxed{\quad \mathbb E_V e^{tS_n-n\psi(t)-\Lambda/2}\le1 .\quad}
$$
Consequently, with probability at least $1-\alpha$,
$$
 \Lambda\ge 2[t S_n-n\psi(t)-\log(1/\alpha)]. \tag{1}
$$
This is unconditional coverage over whole runs under the given process. It is not a posterior probability conditional on the visible string. The observed score may supply only a negative lower bound. Clipping it to zero would invalidate the statement.

## 2. Proof by a reversible comparison process

For each channel $e:x\to y$ with rate $w_e(x)$ and reverse $\bar e$, let
$$
 w_e^\dagger(x)=\pi_y w_{\bar e}(y)/\pi_x,\qquad
 w_e^0(x)=\tfrac12(w_e(x)+w_e^\dagger(x)).
$$
Stationarity makes all three total exit intensities equal at every state, counting self events too. All three use the same stationary law and mean counted rate $b$. The reference process $0$ has detailed balance after pairing channels and preserves all original positive-rate edges, so a counted event still occurs eventually.

Along the same oriented block the path densities $V,V^\dagger,V^0$ have common factors $\pi_{x_0}/b$ and identical holding factors, multiplied by the corresponding products of jump rates. For $V^\dagger$ the stationary ratios telescope to the required reversed endpoint. Rate by rate the arithmetic mean dominates the geometric mean. Therefore
$$
 \sqrt{V V^\dagger}\le V^0.
$$
This compares actual densities, including unmarked jumps. It does not require the record itself to show a time arrow. Sum over jump counts and channels and integrate over their holding times. With the same independent forecast coins on all paths,
$$
 \mathbb E_V e^{tS_n-\Lambda/2}\le\mathbb E_0 e^{tS_n}.
$$
Evaluate the same causal policy in both forward-oriented integrals. Extend it arbitrarily but causally to any histories unique to the reference.

In the reference process the unmarked generator preserves $\pi$ and the stationary inflow of mark $i$ at $x$ equals the outflow of $\theta i$ there. Thus in [the classical proof](Classical.md), the conditional law of the *reversed current label* given the post-state and physical future equals $f(x)$. Replace $Y_j$ by $\theta Y_j$ wherever it denotes the current label in the score decomposition, leaving the actual next label unchanged. The width estimates, reverse conditioning, resolvent bound and sharper event-only estimate are unchanged. For the sharper moment bound with unmarked motion we need the additional step below. Then Markov’s inequality proves (1).

### Why unrecorded motion does not weaken this comparison

The direct proof above gives the smaller tilt range $t\le1/6$ and the larger cost $8t^2$ when it retains the original hidden state immediately after each jump. **We can use the sharper form for every reference process here.** Only the comparison dynamics need this extra argument.

In the reference process eliminate silent states from the unmarked generator by the Schur complement in [Classical.md](Classical.md). This preserves reversibility of unmarked motion because the stationary flux matrix is symmetric and taking its Schur complement commutes with the row weighting on active states. For clarity write $D$ for the diagonal of positive marked rates in the reduced reference process, $Q$ for the reduced unmarked generator, $\mu=\pi_{\rm active}D/b$, $L=D^{-1}Q$, $B_i=D^{-1}J_i^0$. Then $L$ is self-adjoint for $\mu$ and $`B_i^*=B_{\theta i}`$ for the same inner product. Waiting with all delays integrated out has transition $H=(I-L)^{-1}$ from a post-event state to the next pre-event state. It splits as $H=GG$ with

```math
 G=\frac1{\sqrt{\pi_{\rm circ}}}\int_0^\infty u^{-1/2} e^{-u} e^{uL}\,du ,
```

where $\pi_{\rm circ}$ is the circle constant. This positive mixture of Markov kernels is Markov, self-adjoint and preserves $\mu$. The sum of two independent gamma variables of shape $1/2$ and unit rate is exponential of rate one, proving the product identity. Equivalently the convolution integral uses $\int_0^s [u(s-u)]^{-1/2}du=\pi_{\rm circ}$.

Insert a latent state halfway through this **factorization**, with joint weight $G(x,z)G(z,y)$ from post-state $x$ to next pre-state $y$. The position need not represent half the physical duration. The marked kernels from one latent state to the next are now

```math
 T_i=G B_i G,\qquad T_i^*=T_{\theta i}.
```

They define a stationary discrete process satisfying paired balance. Initialize a virtual latent state with law $\mu$ and apply $G,B_i,G$ successively. The first incoming label and latent state have law $\mu B_iG=\mu T_i$. A final unused half-step after the last mark may be integrated out. To retain actual observations, sample each complete unmarked path and its duration from the original reference conditional law given its post and next pre endpoints, independently of the inserted state conditional on those endpoints. The endpoint law is unchanged because $G^2=H$. A forecast through the current mark uses no part of the new gap. Given the current latent state, the next label law is therefore unchanged by the forecast history. Reverse conditioning uses only latent states and subsequent labels, excluding all timers and forecasts. These are exactly the two conditional statements used in the sharper discrete proof.

Thus the smaller moment cost in Section 1 holds for the symmetrized reference, even if the actual mechanism has strong, irreversible motion between records. Stationarity and paired mark balance alone in the **actual** process do not guarantee this argument for its undiscounted score. The unmarked generator there need not be reversible.

[Arrow.lean](Arrow.lean) checks the product inequality and the finite-sum transport step, including vanishing reverse rates. It does not formalize continuous-time path laws, stationarity or the reference moment bound.

## 3. How to use the result

For a planned threshold $s\in(0,1]$, take $t=1-(1+2s)^{-1/2}$, the maximizer of $ts-\psi(t)$ obtained by differentiation. With probability at least $1-\alpha$, either $`S_n/n<s`$ or
$$
 \Lambda\ge n(\sqrt{1+2s}-1)^2-2\log(1/\alpha).
$$
For example at $n=2000$, $s=1/4$, $\alpha=0.05$, the lower limit is about **95.03 nats**. This is a design calculation. It makes no claim about how often the threshold is reached.

To allow a range of tilts, choose weights $w_j>0$ summing to one in advance. In (1) replace $tS_n-n\psi(t)$ by $\log\sum_j w_j\exp(t_j S_n-n\psi(t_j))$. This follows by linearity. For multiple inspection times assign individual error levels with sum at most $\alpha$, for instance $\alpha/[n(n+1)]$ at every integer. This use of a union bound does not require the backwards part of the proof to be a forward martingale.

## 4. What a single path cannot guarantee

The [mean result](Thermo.md) bounds an expectation. A uniform lower confidence bound on the stationary mean cannot in general be inferred by plugging a single long run into that formula. For example, pick once between a stationary arrow-producing device and a separate reversible one of equal count rate. A typical event selects the first with some weight $w$. On that component the full record law is exactly that of the first device forever, while the ensemble mean production is diluted by $w$. The realized log ratio within the first component is unchanged because the component weight cancels. This explains why (1) has a different target.

An even more severe ambiguity arises if hidden variables can be odd. Given a stationary jump device, take a disjoint copy running its stationary reverse. Give the two copies equal stationary weight. Let physical reversal exchange copies while reversing channels. The doubled mechanism is then reversible with this involution. The visible law is the half mixture of the original and its reversed law. **Whenever the full visible law was already time-symmetric, it is exactly preserved.** For the noisy four-site example in [Thermo.md](Thermo.md) this changes the hidden irreversibility conclusion without changing a single visible statistic. Physical knowledge about reversal is indispensable.

For related work on inference with hidden variables see [Skinner and Dunkel on waiting-time statistics](https://arxiv.org/abs/2105.08681), [bounds using observed transition statistics](https://arxiv.org/abs/2212.01783), and [trajectory-level coarse graining](https://arxiv.org/abs/2309.07665). This proof concerns a different, explicitly scored path comparison. No literature priority or experimental validation is claimed.
