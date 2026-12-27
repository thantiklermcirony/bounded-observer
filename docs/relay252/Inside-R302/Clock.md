[Reading edition](../README.md) · [R302 overview](../R302.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R302/Clock.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R302/index.html)

# Thirteen launches with a reversal

Daniel John Murray · Bounded Observer · R302 · 27 December 2026 UTC

[Guide](README.md) · [Forward comparison](Forward.md) · [General echo](Echo.md) · [Exact arithmetic](../../../papers/relay-2026-12-28/Inside-R302/turn.py) · [Output](../../../papers/relay-2026-12-28/Inside-R302/turn.txt) · [Lean](../../../papers/relay-2026-12-28/Inside-R302/Record.lean)

A long wait can be an extremely poor measurement. Here are two finite devices with the same eight mean outputs from a uniform initial body. In the first, the probability of silence is constant on every body state. The second can pass 141 successive tests of the first-flash time law exactly. One type of experiment on these devices requires more than $1.74\times10^{89}$ independent launches in the worst case. With a different physical capability, 13 suffice. They have very different costs per launch.

## 1. Two genuine alternatives

Take a unitary $U$ on 1,012 states with 252-dimensional no-light input and output projections $P$ and $Q_0$. The no-light effect on the input is $E=P U^\dagger Q_0 U P$ restricted to the range of $P$. We compare

* **Constant silence.** $E=\alpha I$ with $\alpha=63/253$. Use vacuum columns whose no-light block is $\sqrt{\alpha} I$. For the remaining rows use $\sqrt{1-\alpha}$ times 252 columns of the normalized Fourier matrix on 760 rows. They are orthonormal after including the no-light block. Thus every sector of rank $r_j$ has mean $r_j/1012$. From any state the conditional probability of another silent tick is always $\alpha$ when a fresh empty light input is supplied. First-flash times are geometric.
* **Optimal silence from R301.** Give each of the seven nonempty patterns its minimum variation at the same means, then minimize variation in silence. Its effect has eigenvalues $a=64/253$ with multiplicity 64 and $b=2945/11891$ with multiplicity 188. [Sharpness](Sharp.md) constructs this device by assigning the entire deficit to the silence group. [Forward](Forward.md) chooses the residual rotation of that block so that its first-flash probabilities are extraordinarily close to the first device's. All the following tests work for **any** such rotation.

Both sets of columns admit unitary completion keeping all eight sector means from every uniform input sector. They are different devices from an unrestricted class. They need no microscopically specified geometry.

## 2. A single final reading

Prepare any state in $P$. Do not measure the light between steps. Apply the following four operations 230 times. Then measure membership of $P$ exactly once. A return to $P$ is called a flag.

1. Apply $U$.
2. Give the complement of $Q_0$ a minus sign, preserving all amplitudes.
3. Apply $U^\dagger$.
4. Give the complement of $P$ a minus sign.

The step is $W=(2P-I)(2Q-I)$ where $Q=U^\dagger Q_0 U$. A launch costs 230 forward applications, 230 inverse applications, 460 selective phase operations and a final binary readout. The fields must remain coherent. There is no repeated projection, empty replacement or measurement of a first arrival in this experiment.

Write $C=P W P=2PQP-P$. Since $P(W+W^{-1})=2C$, multiplying on the right by $W^{t+1}P$ gives

$$
 P W^{t+2} P=2C(P W^{t+1} P)-P W^t P.
$$

On an eigenvector of $E$ with eigenvalue $x$ the compressed amplitude therefore starts at $1,2x-1$ and obeys the cosine recurrence. Its return probability after $t$ repetitions is

$$
 h_t(x)=\cos^2(t\arccos(2x-1)).
$$

For any input supported in $P$, only the weights in the two eigenspaces enter. Entanglement with an untouched reference does not change the marginal test. The calculation uses the standard product-of-reflections mechanism, related to [Szegedy's spectral analysis](https://arxiv.org/abs/quant-ph/0401053). The timing and the interpretation here concern the specific sector model.

## 3. The numbers

Irrational angles are unnecessary to certify the decision. For $2x-1=p/q$ put $n_0=1$, $n_1=p$, $n_{t+2}=2p n_{t+1}-q^2 n_t$. Then $h_t(x)=n_t^2/q^{2t}$. The [Lean checks](../../../papers/relay-2026-12-28/Inside-R302/Record.lean) use the ring recurrence, its scaled scalar version and integer inequalities at $t=230$. The reduction by spectral decomposition is on paper.

| Input eigenvalue | $p/q$ | Flag probability at 230 |
|---|---|---:|
| $\alpha$ | $-127/253$ | 0.000002597829 |
| $a$ | $-125/253$ | 0.749386684986 |
| $b$ | $-6001/11891$ | 0.432720498345 |

Use a fresh launch for each trial. Choose the variable device if any launch flags.

* **Known uniform input.** Its flag rate is $(64h_{230}(a)+188h_{230}(b))/252=0.513143656857\ldots$. In ten launches the false flag probability is below $0.000026$ and the miss probability below $0.000749$.
* **Unknown inputs.** For any starting state supported in $P$ the second device flags with probability above $0.43272$. In thirteen launches the first device has false flag probability below $0.000034$ and the second has miss probability below $0.000631$. This uses a union bound and a product of conditional no-flag bounds. It still holds when each conditional preparation, given previous outcomes, is arbitrary in $P$.
* **Imperfect control.** If each entire launch changes either conditional flag probability by at most $0.00007$, both errors in the thirteen-launch test remain below $0.001$. This is a demanding budget for the whole sequence. For example, in the absence of other errors an operator norm error at most $0.00007/920$ per unitary operation suffices by telescoping and the pure-state trace distance bound, extended by purification. This sufficient condition is conservative.

The length 230 was chosen using the specified spectra before any experimental run. We do not claim a universal optimum. A third device may match one of these flag rates without having its spectrum. The result is a test between two calibrated families. The timing-only comparison assumes independent uniform starts without their labels and allows no reversal. It does not imply that observing every emitted degree of freedom would be as difficult as recording just the time.

## 4. A less specialized test for any unitary

Even without the two spectra above, [Echo](Echo.md) implies an amplified test of departure from uniform incoming weight in every sector. This benchmark is already mathematically excluded by the eight ranks. A failure to observe the predicted departure would challenge the device or control assumptions.

Start with $P/D$, apply $U$ and perform the sector measurement. Conditional on sector $j$, the state is proportional to $X_j$. Each eigenmode with eigenvalue $x$ has unconditional weight $x/D$. In the output space use the product of reflections about $Q_j$ and $UPU^\dagger$. Its phases on that mode are $\pm\theta$ with $\cos\theta=2x-1$ by the same recurrence or the two-dimensional span of the eigenvector and its projection onto $UP$. The endpoints use one-dimensional subspaces.

Use a separate coherent clock of $M=2048$ values, initialized uniformly. For each clock value $t$ apply the product $t$ times, controlled coherently. This can use $M-1$ controlled repetitions by comparing the clock with successive thresholds. Measure whether the clock lies outside the span of the two reference waves

```math
 v(\pm\theta_0),\qquad v(\theta)_t=e^{it\theta}/\sqrt M,\qquad
 \theta_0=\arccos(2\alpha-1).
```

Each phase component of the system imprints its wave on the clock. Orthogonality of the system phase spaces makes their probabilities add. At $x=\alpha$ the flag probability is zero.

For $x\ge1/4$ the geometric sum gives $|\langle v(\theta),v(\theta_0)\rangle|\le1012/M$. Indeed $|\sin((\theta-\theta_0)/2)|\ge|x-\alpha|\ge1/1012$. The overlap with the other wave is at most $2/M$ since $\sin((\theta+\theta_0)/2)\ge1/2$ over this interval. The same bounds swap for negative phase. The reference Gram matrix has smallest eigenvalue at least $1-2/M$ by $\sin\theta_0\ge1/2$. The squared residual is therefore at least

$$
 1-\frac{(1012/M)^2+(2/M)^2}{1-2/M}>3/4 .
$$

The 32 forced high modes have total weight at least $8/252$. Hence the unconditional flag probability is at least $1/42$ and the probability of no flag over 287 independent ideal runs is below $0.001$.

For an explicit error comparison, assume independent launches with an absolute whole-launch probability error at most $10^{-4}$. With 500 runs and threshold three flags, the binomial upper tail at $10^{-4}$ is below $0.000020$, while the lower tail at $1/42-10^{-4}$ is below $0.000535$. The [script](../../../papers/relay-2026-12-28/Inside-R302/echo.py) checks both with fractions. It also checks a 34-launch option for the R301 spectrum. In that case either silence eigenvalue is separated by at least $1/1012$ from $\alpha$ and both corresponding angles lie between $\pi/2$ and $3\pi/4$, so silence alone supplies weight $\alpha$ with conditional flag probability at least $3/4$. Section 3 bypasses this extra clock for the two-family comparison.

Neither control experiment assumes that an observer outside a gravitational horizon can implement the inverse interaction or preserve the required coherent alternatives. These are resource bounds in a reversible laboratory model.
