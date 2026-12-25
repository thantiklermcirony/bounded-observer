# What a receiver can read by a deadline

**R168 · Propagation on a contact graph · A sharp speed criterion for balanced steps**

[Overview](README.md) · [Reverse pairs and active readers](Echo.md) · [An attainable slow limit](Reader.md) · [Lean bound](Tilt.lean) · [Replay](propagate.py)

A single crossing can carry an arbitrarily small fraction of a bit. How far can **one** bit be sent at fixed success probability? We count contacts before assigning lengths, angles or a continuum geometry. The answer depends on how motion is ordered, how nearly a step can flip a mode, and how much preparation the sender and reader can spend.

The first result allows a different channel each tick and a receiver that acts during the experiment. The second characterizes the spectral resources necessary and sufficient for a family of such channels to **permit** reliable travel at positive speed. A separate [reverse-pair bound](Echo.md) treats a fixed rule, including exact flips. These are restrictions on models. They do not assume every physical interaction satisfies detailed balance.

## 1. Setup

Use finite-dimensional quantum systems with identified parts and a faithful stationary reference $\sigma$. Work on Hermitian observables with the real inner product and norm

```math
\langle A,B\rangle_\sigma=\mathrm{Re}\,\mathrm{Tr}\,\sigma AB,\qquad
\|A\|_\sigma^2=\mathrm{Tr}\,\sigma A^2 .
```

This geometry measures the second moment of a reading. The graph of possible contacts need not have coordinates. Include all instruments and record registers in the relevant regions. Let $V_j$ be the observables supported within $j$ graph edges of the receiver, including its private memory. More generally take any nested real spaces exhausting the finite observable space. Set $V_{-1}=0$ and let $P_j$ project orthogonally onto $V_j\ominus V_{j-1}$. A one-tick Heisenberg channel $Q_i$ obeys

1. **Locality.** $Q_i V_j\subseteq V_{j+1}$.
2. **Balance.** $Q_i$ is self-adjoint in the displayed inner product. This equality is a hypothesis on the reduced, observed channel. It is much stronger than a reversible underlying unitary or a stationary distribution.
3. **Spectral allowance.** For known $1/2\le p_i\le1$, the spectrum is in $[1-2p_i,1]$. Put $q_i=1-p_i$. We use $p_i$ as an upper allowance on the negative end of the spectrum. If a step is a mixture of idle with weight $q_i$ and a self-adjoint contraction with weight $p_i$, the interval follows. The bound need not describe an actual coin.

A unital completely positive stationary channel is contractive here, since $(Q A)^2\le Q(A^2)$ and the reference is stationary. Balance also gives the reverse locality of the matrix of $Q_i$ on the orthogonal layers. Only the diagonal and the two adjacent diagonals can be nonzero.

Insert arbitrary receiver operations that preserve each $V_j$. A passive operation contracts this norm. More generally allow operator norm $c_l\ge1$ and put $C=\prod_l c_l$. For a receiver map with state evolution $\Phi_l$ and $\Phi_l(\sigma)\le e^{a_l}\sigma$, one can take $c_l=e^{a_l/2}$ by the same square inequality. The memory can store a sequence of readings and select later local controls. This requires that the whole update, including any feedback on the register, satisfy the stated support and cost conditions. A message-dependent choice of the remote schedule would be a separate channel.

Let $\rho_+,\rho_-$ encode equiprobable alternatives which agree on $V_{d-1}$. The functional $\mathcal L(B)=\mathrm{Tr}[(\rho_+-\rho_-)B]/2$ annihilates that space. Denote its dual norm by $K$. For example, one fully polarized bit in a uniform bath gives $K=1$ for opposite encodings by the Pauli matrix in the relevant direction. A possible upper bound in general is

```math
K\le \tfrac12\|(\rho_+-\rho_-)\sigma^{-1/2}\|_F
```

by trace Cauchy–Schwarz. A pure initial memory and any correlated supplies must be included. A final two-answer decision in the receiver is represented by an observable $B$ with $-I\le B\le I$ and hence norm at most one. Its signed score after backwards evolution is $\mathcal L(B_{\rm in})$. Write $\eta=2P_{\rm success}-1$ for the largest bias admitted by the protocol, allowing the output labels to be exchanged. In particular a 90% correct reading needs $\eta=0.8$.

## 2. The bound

For $\theta\ge0$ define

$$
L_p(\theta)=p\cosh\theta+
\sqrt{(1-p)^2+p^2\sinh^2\theta}.
$$

Then for every choice of the steps in Section 1,

```math
\boxed{\eta\le\min\left(1,KC\,e^{-\theta d}\prod_{i=1}^n L_{p_i}(\theta)\right).}
\tag{1}
```

The response vanishes when $d>n$. When $d=n$, letting $\theta\to\infty$ yields $\eta\le KC\prod_i p_i$. Section 5 attains the latter product with $K=C=1$.

### Proof of the one-step estimate

Put $N=\sum jP_j$, $W=e^{\theta N}$. Drop a step index, write $q=1-p$ and $Q=qI+T$, with $T$ self-adjoint of norm at most $p$. Write $H$ for the off-diagonal sum of $T$ and $A$ for the outward part minus the inward part. $H$ is self-adjoint and $A$ skew. Both have norm at most $p$. Indeed let $J$ act on layer $j$ by $(-1)^j$ and $S$ by $(-1)^{\lfloor j/2\rfloor}$. Then

$$
H=(T-JTJ)/2,\qquad A=SHSJ .
$$

The latter identity follows by checking the two possible index differences. With $c=\cosh\theta$, $s=\sinh\theta$,

$$
M=WQW^{-1}=qI+T+(c-1)H+sA .
$$

Take arbitrary $u=x+y,v=x-y$. The symmetric terms have cancelling cross terms. The skew term contributes at most $`2ps\|x\|\|y\|`$. Thus

```math
\begin{aligned}
\langle u,Mv\rangle
&\le pc(\|x\|^2+\|y\|^2)+q(\|x\|^2-\|y\|^2)+2ps\|x\|\|y\|\\
&\le L_p(\theta)(\|x\|^2+\|y\|^2)
=L_p(\theta)(\|u\|^2+\|v\|^2)/2.
\end{aligned}
```

The scalar comparison uses the top eigenvalue of the matrix with diagonal $q,-q$ and off-diagonal $ps$. Taking unit vectors proves the norm bound. The two-site matrix with diagonal $q,q$ and off-diagonal $p$ attains it, as follows by taking the largest singular value after applying weights $1,e^\theta$. The [Lean proof](Tilt.lean) checks the norm comparison in a real inner product space, given the layer identities.

### Composition and readout

Receiver maps with norm $c_l$ and $V_j$ invariant also have weighted norm at most $c_l$. Indeed the output tail beyond $j$ can only come from the input tail beyond $j$. Its norm is at most $c_l$ times that input norm. The squared weighted norm is the full squared norm plus the sum of all squared tails times $e^{2\theta(j+1)}-e^{2\theta j}$. This proves the claim even for irreversible local controls.

The final observable starts in $V_0$, where $W$ is identity. Propagating it backwards bounds the weighted norm by $C\prod_iL_{p_i}$. The part orthogonal to $V_{d-1}$ has ordinary norm at most $e^{-\theta d}$ times this. The dual norm of the sender difference gives (1). [Front.lean](Front.lean) checks the multiplication of norm bounds and the resulting scalar readout step.

## 3. How much preparation changes the answer

For $q=1-p>0$,

$$
(\log L_p)'(\theta)=\frac{p\sinh\theta}{\sqrt{q^2+p^2\sinh^2\theta}}
\le\min(1,(p/q)\theta),
$$

since $p\ge q$ and $\tanh\theta\le\theta$. In particular $L_p$ is increasing in the allowance $p$ by integrating the derivative. Use $L_1=e^\theta$. If all steps obey a fixed $p<1$, optimize (1) at the quadratic bound to obtain

$$
\eta\le KC\exp[-q d^2/(2pn)].
\tag{2}
$$

At fixed bias and bounded $KC$ this requires at least order $d^2$ ticks. For $p=1/2$ the exponent is $-d^2/(2n)$. The [three-state](Reader.md) and [uniform qubit](Wire.md) constructions show this order is achievable. The estimate concerns reliable delivery. It permits nonzero influence at the very first tick allowed by locality.

### Replace the dual norm by an entropy budget

Suppose the reference is a product over the sites and $V_{d-1}$ is the full algebra on the nearer region. Its orthogonal projection $P$ is conditional averaging over the remaining sites in their reference state, which preserves the operator interval $[0,I]$. Take the effect for deciding plus and propagate it backwards to $E$. Then $0\le E\le I$ and $Z=E-PE$ has operator norm at most one. Denote

$$
I_\theta=\theta d-\sum_i\log L_{p_i}(\theta),\qquad
\bar\rho=(\rho_++\rho_-)/2.
$$

Apply the weighted estimate to the signed decision $2E-I$. It gives $`\mathrm{Tr}\,\sigma Z^2\le C^2 e^{-2I_\theta}/4`$. Meanwhile $\eta=|\mathrm{Tr}(\rho_+-\rho_-)Z|$ for an optimal decision and $`\mathrm{Tr}\,\bar\rho Z^2\ge\eta^2/4`$ by Cauchy–Schwarz on the two input states. Measure the two-outcome effect $Z^2$. Monotonicity of relative entropy under this measurement and the binary entropy bound $\log 2$ yield

$$
D(\bar\rho\Vert\sigma)+\log2\ \ge\
\frac{\eta^2}{4}\big(2 I_\theta-2\log C+\log4\big).
\tag{3}
$$

When the bracket is negative the statement is trivial. The measurement is used for the inequality and need not be available to the receiver. This version can be useful for extremely unlikely components that make $K$ large. For fixed $p<1$ and $d/n$ bounded below by a positive constant, a fixed nonzero bias needs an extensive relative entropy or an extensive accumulated log cost for the interventions. These are distinguishability and control budgets with no universal conversion to joules.

## 4. Exactly which spectral budgets permit a positive speed?

For each horizon $n$, supply a list of $n$ bounds $p_{n,i}$, with the channel, graph and order allowed to depend on that horizon. Call the list **sufficient for positive speed** if for all large $n$ some permitted experiment reaches $d_n\ge vn$ for fixed $v>0$, with fixed positive bias and bounded $KC$. The definition tests what the constraints allow. A particular apparatus can perform much worse.

**Criterion.** This is possible if and only if for some constants $a>0$ and finite $b\ge0$, at least $an$ steps satisfy

$$
q_{n,i}=1-p_{n,i}\le b/n
\tag{4}
$$

for all sufficiently large $n$. In fact the construction permits any prescribed bias below one by adjusting $v$.

**Necessity.** Sort the allowances in order of increasing $q$. Let $m=\lfloor d/2\rfloor$. Give the first $m$ steps the cost $e^\theta$ and use the next value $q$ for all the others in (2). If $q=0$ the count already follows. Otherwise

$$
\log(KC/\eta)\ge\frac{q(d-m)^2}{2(1-q)(n-m)}
\ge\frac{q d^2}{8n}.
$$

So at least $m+1$ steps meet (4) with $b=8\log(KC/\eta)/v^2$, or a common upper bound for it. The argument also works with (3) if both the entropy and the log intervention cost are bounded. It allows all the measured outputs of one finite receiver in the specified model.

**Sufficiency.** Take a new spin chain, uniform bath and one polarized input. Keep only $m=\lfloor v n\rfloor$ qualifying steps, with $`0<v<a`$ and $vb<1-\eta$. Use idle on all others. On qualifying step $j$, mix the swap on edge $(j-1,j)$ with probability $p_{n,i}$ and idle otherwise. Each Heisenberg map is self-adjoint with spectrum in the permitted interval. For all large $n$, the distance satisfies $m\ge (v/2)n$. At distance $m$ the bit bias is the probability all these swaps succeed, at least $1-\sum q_{n,i}\ge1-vb$. The control program and the order are supplied independently of the message. This example does not produce an autonomous scheduler. [Front.lean](Front.lean) checks the scalar optimization, exclusion and product lower bounds.

Thus nearly perfect flips are necessary in a precise frequency sense for fast communication by these individually balanced channels at fixed cost. Fixed lower spectral gaps from $-1$ rule it out. Having eigenvalues near $-1$ alone says nothing about whether they are connected in a usable order.

## 5. Sharpness across the entire cone of possible speeds

Take a long line with alternating disjoint matchings, even then odd, repeated. On each edge in a matching independently swap with probability $p\in[1/2,1]$. Each averaged layer is a product of commuting maps with eigenvalues $1,1-2p$, so its spectrum is in $[1-2p,1]$. Start with one bit at the origin in a uniform bath. Read only site $d$ after $n$ ticks. A sampled word is a permutation of spins. The receiver bias is exactly the probability that the original spin is at $d$, by the stationary background and the two opposite input states.

At the start of each tick the origin spin faces right or left. A successful swap moves it one step in that direction and leaves the orientation the same for the next matching. A miss leaves its location unchanged and reverses its orientation. For $q>0$ the exponentially weighted two-state transition matrix, with rows denoting the current orientation, is

```math
\begin{pmatrix}p e^\theta & q\\ q & p e^{-\theta}\end{pmatrix}.
```

Its largest eigenvalue is exactly $L_p(\theta)$. For $0\le v<1$ define

```math
\theta_v=\mathrm{arsinh}\,\frac{qv}{p\sqrt{1-v^2}},\qquad
I_p(v)=v\theta_v-\log L_p(\theta_v).
```

For $v=1$ use $I_p(1)=-\log p$. The bias at $d=\lfloor vn\rfloor$ satisfies

$$
\lim_{n\to\infty}-\frac1n\log\eta_n=I_p(v).
$$

Use lines sufficiently long to avoid their endpoints. The lower bound on the exponent is (1). For the opposite direction, weight each transition by $e^{\theta_v\Delta x}$ times the ratio of the next to the current positive right eigenvector entry, divided by $L_p(\theta_v)$. This makes a stochastic matrix. Under it the displacement per tick converges in probability to $v$. Indeed the stationary average is the log derivative of the eigenvalue by differentiation with the left and right eigenvectors. The second eigenvalue of the tilted stochastic matrix is strictly smaller than one in modulus, giving geometric loss of the initial condition and $O(n)$ variance for the cumulative displacement.

Reserve the last $l=\lceil\epsilon n\rceil$ ticks, with $0<\epsilon<1$. With probability tending to one under the tilted law the earlier displacement differs from $v(n-l)$ by less than $(1-v)l/3$. Undoing the tilt costs at most $\exp[(n-l)I_p(v)+O(\epsilon n)+O(1)]$ as a probability ratio. Each such endpoint can reach the desired integer in the remaining time. Use at most one miss to face the appropriate direction, move the requisite number of times and stay by missing all remaining ticks. This costs a factor at least $\min(p,q)^l$. Take $n$ large, then $\epsilon$ small. The endpoint $v=1$ has probability exactly $p^n$. This rate argument uses $p<1$. At $p=1$ the alternating construction is deterministic and only the foremost endpoint is observed. Within the permitted class any integer distance up to $n$ then admits bias one, by moving that many times and idling thereafter.

[The replay](propagate.txt) compares exact finite rational words with the two-state recurrence, checks the one-step norm and tests convergence of the measured exponent. This determines the best exponential rate over the stated class, without claiming equality of all finite prefactors.

## Context

The method is related to classical off-diagonal estimates for reversible walks. See [Peyre on Carne's bound](https://www.normalesup.org/~rpeyre/pro/rech/carne.pdf), [Bauer, Hua and Yau on graph heat kernels](https://arxiv.org/abs/1402.3457) and [Dembo, Huang and Zheng on changing conductances](https://arxiv.org/abs/1705.07534). Our variables are subspaces of observables, changing spectra and a receiver budget. The comparison proof is included to specify the constants and their domain. No priority claim is made.
