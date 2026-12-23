# How much of a fluctuating geometry must the observer remember?

**R75 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [R74 phase meter](../../R74/Meter/README.md) · [Directed quantum wires](../../R74/Wire/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Noise.lean) · [Compiler](Lean-log.txt)

Two clocks can wander together and still agree on a difference. A more difficult case is a large error in the difference itself. Here the source can send a short advance record of part of that error. We call this record the **pilot**. It is created before the measurement and is independent of the unknown signal.

**In the experiment below, seven incoming qubits suffice.** A precise worst-case calibration test also requires all seven if the only other input is the raw contrast. With no pilot even two signals separated by four times the allowed error can have equal-prior error at least $127/256$. The old meter, with unchanged phase gain, reads through the disturbance with the pilot. It changes a conjugate observable of the geometry in return.

This is a finite model of quantum scale fluctuations. We impose an extra positive source rule and a particular coupling. The computation does not quantize the Einstein equations or derive this disturbance from the autonomous timing device.

## 1. The measurement and the two kinds of information

Use the [R74 meter](../../R74/Meter/README.md) on the incoming vertices $R,L$ of the read diamond. The desired signed log-scale contrast is $G=F_R-F_L=\sigma_R-\sigma_L$. In Record the read normalization is $s=1$. In Bridge it is the first write step $s=d=h/a\le1/64$. The comparison tolerance in either case is $5\cdot10^{-7}s$. The two registers introduced here change the local contrast to

$$
G_{\rm raw}=G+\phi_R-\phi_L .
$$

The detector receives the positive redshift references, normalized by their sum, and optionally a pilot. It has no independent read port for an unshifted $F$, the excess source label, its stored charge or the first angular word. Giving it another way of learning the disturbance changes the information bound below.

We distinguish two physical records.

* A record identifying a **source shift** can help the observer correct it. It can remain in the final output.
* A record identifying **which meter occupation** sensed the field can destroy the interference that converts phase to a reading. Where that record goes matters. Section 6 gives a criterion for undoing it.

## 2. A finite fluctuating source compatible with both routes

Use $D=168000$ positions on each of two cyclic registers, indexed by integers $-84000,\ldots,83999$. Each fits in 18 qubits. On this basis put $\phi=\Delta x$ for index $x$, with spacing $\Delta=s/400000000$. All occupied positions and their one-step translations stay clear of the seam.

Put the two excess potentials on the single row of $L,R$ and set them to zero at all other vertices. For the two edge layers entering and leaving this row, add to the old edge cost on $X\to Y$ the term

$$
b+\phi_Y-\phi_X,\qquad b=84000\Delta=0.00021s .
$$

Every such term is nonnegative on the entire cyclic alphabet. Elsewhere the extra cost is zero. If $o(t)$ is the cumulative uniform increment, with $o=0,b,2b$ before, on and after the row, use $F'=F+o+\phi$. Around every diamond the potential differences telescope to the same value on both routes. They also cancel around the spatial period. On a path through a disturbed vertex the extra incoming and outgoing prices are $b+\phi$ and $b-\phi$. The path total is $2b$ regardless of the position. These are operator identities on the diagonal allowed configurations. They do not require replacing a source by its expectation.

The two layers cost an **additional** $2b$ in longitudinal scale along a path. This keeps the R74 edge allocations for the meter and timing device intact. In Bridge this extra per-edge budget scales as $h$ on two layers, exceeding the old $h^3$ base for fine enough grids. The common accumulated change still tends to zero. This price law implements the two constraints on each branch. A Hamiltonian producing these prices from the stress of an isolated apparatus has not been supplied.

### The state

Let $M=32768$, $j=0,\ldots,127$, $Z_j=800j-50800$, and
$$
v_n=\frac13\sin\left(\frac{(n+9)\pi}{18}\right),\qquad -8\le n\le8.
$$

The prepared state, independent of $G$, is

```math
|\Psi\rangle=
\frac{1}{\sqrt{128(2M+1)}}
\sum_{j=0}^{127}\sum_{m=-M}^M\sum_{n=-8}^8
v_n\,|m\rangle_L|m+Z_j+n\rangle_R|j\rangle_P .
```

The label $P$ is the pilot. All pairs of vertex labels identify their triple uniquely since adjacent $Z_j$ are 800 steps apart. This is a normalized pure state since $\sum v_n^2=1$. It can be prepared by a finite basis injection from the three index registers into the displayed labels. Any scratch copies of $m,n$ must be cleared for the conjugate calculation. The two position registers and the pilot need 43 qubits of logical capacity. This count excludes duplicated wire headers, the existing meters and preparation hardware.

The left marginal has standard deviation $\Delta\sqrt{M(M+1)/3}>4.72\cdot10^{-5}s$. The right marginal is broader. The raw difference has standard deviation at least $\Delta\sqrt{\sum_j Z_j^2/128}>7.38\cdot10^{-5}s$. Even the differential fluctuations are over 140 times the comparison tolerance. The common label $m$ cancels without observation.

The limiting case of a purely common perturbation is useful on its own. If $\phi_R=\phi_L$ on the entire occupied subspace, the comparison gate there factors as the undisturbed meter times the identity on the common scale, even with an external purification of the scale. No pilot is needed. A common shift of the two vertices is physically visible on other edges of the two layers.

### A causal placement

Use the [two-copy wire convention](../../R74/Wire/README.md). For Record the read meeting is at cell center $(17,0)$. Prepare the two index packets and pilot at $(15,0)$ or deliver them there from an earlier common past. Send them to $(16,-1)$ and $(16,1)$ with the pilot travelling on the right. There the top vertex is $L$ or $R$. Encode its excess label into the two corresponding outgoing headers. One copy of each arrives at $(17,0)$ together with the pilot. The other copies take the outer paths. The read gate acts only on arrived controls. For a different grid translate these relative offsets.

After this meeting the two copies of each side label can rejoin at $(18,\pm1)$, where each pair describes the common bottom of its next diamond. Reverse the copying on the matched subspace, moving one logical excess register into an available outgoing neutral slot. Recompute or clear all temporary versions of the shifted header from the retained original fields and excess label. The two logical registers can meet at $(19,0)$ for a later momentum test. No independent coherent port for either side is returned to the past. A remaining external copy would alter this latter test.

## 3. What seven qubits buy

Take the raw frequency ratio $r_R/r_L=\exp(G_{\rm raw})$. Before normalizing, multiply the right reference by the positive factor $\exp(-\Delta Z_j)$ controlled by the pilot. The new normalized difference is
$$
w(G+\Delta n),\qquad w(y)=2\tanh(y/2).
$$
Indeed the pilot removes the coarse shift and the common label cancels. This modifies a reference response before the phase gate. The meter never has to calculate $G$ from a stored launch word. A pilot carrying only $j$ leaves a true quantum uncertainty of 17 relative positions.

Since $|w'|\le1$, the signal displacement is at most $8\Delta=2\cdot10^{-8}s$, leaving $4\cdot10^{-9}s$ in the existing upstream allowance. With the R74 intrinsic bin tolerance $4.75\cdot10^{-7}$ in normalized units and its cubic bias below $10^{-9}$, the total stays within $5\cdot10^{-7}$. The coupling and Fourier read are diagonal in the control labels before recombining the meter. Retaining orthogonal configurations makes their output probabilities a convex combination of the conditional probabilities even for the coherent state above. This is a statement about the readout distribution. It does not replace the state by a mixture when computing momentum.

More generally let $z$ be any supplied correction to the log ratio. For a diagonal read with a fresh meter, let $\eta$ be the total probability on configurations with $|\phi_R-\phi_L-z|>2\cdot10^{-8}s$. If the conditional failure bound on the other configurations is $p$, the unconditional failure is at most $\eta+(1-\eta)p$. This follows by adding the two orthogonal contributions. The necessary premise is a bound on the actual conditional configurations, including their relation to the signal. Small unconditional mean shift alone does not provide it.

For clarity, R74 uses period $P_0$, harmonic span $N$, Fourier register size $J$ and preparation parameter $m_0$ as follows.

| Example | $s$ | $P_0$ | $N$ | $J$ | $m_0$ | Joint failure below |
|---|---:|---:|---:|---:|---:|---:|
| Record | 1 | 0.0005 | 8192 | 65536 | 168 | $2\cdot10^{-18}$ |
| Bridge | $d$ | 1/16 | 860160 | 8388608 | 20941 | $8\cdot10^{-16}$ |

The [replay](check.py) evaluates the same probability inequalities after the pilot correction. They include both original angular reads under the launch assumptions of [Record](../../R73/Record/README.md) or the sufficiently fine grids in [Bridge](../../R73/Bridge/README.md). They assume ideal pilot delivery, coherent control and the stated remaining error budget. One fixed apparatus works across all the shifts for each specified experiment. R74's requirement of increasing gain as the Bridge grid is refined still applies.

**Timing matters.** Merely subtracting a fixed occupation phase after sensing an additive shift $z$ would require $w(G+z)-w(G)$ to be constant on the signal interval. With $x=\tanh(G/2)$ and $a=\tanh(z/2)$ the half-difference is $a(1-x^2)/(1+ax)$. Its value at zero is $a$. For nonzero $a,x$ it can equal that value only at $x=-a$. A fixed late phase correction fails on any open interval for $z\ne0$. This observation allows other strategies, including a later nonlinear computation from a sufficiently precise unwrapped record.


## 4. A sharp memory requirement

The comparison channel can be tested separately over the signed calibration interval $|G|\le s/6000$. This interval fits both periods. The challenge is to estimate $G$, with no external phase or source query and the same tolerance as above. The physical launches need not produce every value in this test.

### No pilot and a random disturbance

Compare $G=0$ with $G=800\Delta$ at equal priors. The uniform coarse shift is independent of the hypothesis. The distributions of $G_{\rm raw}$ have 127 of their 128 equal-weight components in common, including the same fine residual distribution. The remaining clusters are disjoint. The raw total variation distance is exactly $1/128$. The ideal raw reader can decide correctly on the unique end clusters and must guess on the common part. Any processing using only this diagonal input has average error at least
$$
\frac{1-1/128}{2}=\frac{127}{256}.
$$

The two signals are $2\cdot10^{-6}s$ apart. This is an exact loss of distinguishability on this channel, even for a reader of unbounded phase gain. The bound would not apply to an apparatus that can separately interrogate the original excess labels.

### A worst-case calibration for pilots of any dimension

Require success on each allowed coarse shift. For branch $j$ set the unknown input to $G_j=-\Delta Z_j$. All 128 inputs fit the calibration interval. Their good output sets are disjoint, yet they all present the same raw signal $\Delta n$ for each fixed $n$. This is a worst-case test. The preceding random-shift test does not rely on such a choice.

Let $d_P$ be the dimension of all accessible extra information about $j$, including any pre-shared assistance correlated with the disturbance. Common blank workspace is free in this count. On the common raw input the decoder induces effects $E_j$ on this side space, $\sum E_j\le I$, for the disjoint success sets. One can condition on $n$ and average with its common distribution. For pilot states $\rho_j$,

```math
\sum_j \Pr(\text{correct}\mid j)=\sum_j\mathrm{tr}(E_j\rho_j)
\le \sum_j\mathrm{tr}\, E_j\le d_P .
```

Thus worst-case error below $1/128$ forces $d_P\ge128$. It is the incoming capacity that matters. Adding a large blank memory after the information has been lost cannot raise this bound. At $d_P=128$ perfect pilot identification forces the pure states of an orthogonal basis. Indeed disjoint perfect outcomes require mutually orthogonal supports, each of dimension at least one.

For $1\le d_P\le128$ the bound on this ambiguity challenge is sharp. Encode
$$
|p_j\rangle=\frac{1}{\sqrt{d_P}}\sum_{k=0}^{d_P-1}e^{2\pi i jk/128}|k\rangle .
$$
The operators $(d_P/128)|p_j\rangle\langle p_j|$ sum to identity by Fourier orthogonality. Each correct identification probability is $d_P/128$. A decoder on the challenge can return $G_j$ immediately. In the larger experiment it can use the identified shift to correct the arriving reference. With the full seven qubits the pilot can instead act as a reversible control as in section 3.

## 5. The geometry receives a momentum kick

Let $X_R,X_L$ translate the corresponding cyclic position by one. They are logical translations, including the matched header copies when present. Their eigenphases are the discrete conjugate momenta. Define a positive momentum price
$$
T_i=\kappa\left(I-\frac{X_i+X_i^\dagger}{2}\right),\qquad \kappa>0 .
$$

This bounded periodic dispersion is a choice. The price has spectrum in $[0,2\kappa]$. It is a diagnostic, or it can be assigned **after** the coherent read when the two copies have rejoined. A later operation can use the momentum basis to allocate $T_i$ to a carrier and $2\kappa I-T_i$ to its complementary occupation inside an added fixed $2\kappa$ per register. Reserve the same total on every corresponding edge of that layer. The extra common cost then changes only the uniform scale offset. This does not impose simultaneous sharp values of the noncommuting potential and momentum prices. Neither $\kappa$ nor its relation to the phase gain follows from this construction.

### The least possible initial price

A sharp support condition on relative position already has a momentum cost. Fix $j$ and the left position. The right coordinate lies in a path of length 17. The real part of its translation compressed to this path has off-diagonal entries $1/2$ on adjacent sites. Its positive eigenvector is $v_n$ with eigenvalue $c=\cos(\pi/18)$. The boundary values $v_{\pm9}=0$ give the endpoint equations.

For completeness, a symmetric matrix $A$ with nonnegative entries and $Av=cv$ for strictly positive $v$ has $x^\top A x\le c\sum_i x_i^2$. Sum the inequality
$$
2x_ix_j\le x_i^2v_j/v_i+x_j^2v_i/v_j
$$
with weights $A_{ij}/2$. Complex amplitudes or additional tags can only reduce the real cross terms relative to their norms. This is the [formal path bound](Noise.lean). Apply it separately to every fixed left coordinate and pilot label. Thus $\langle T_R\rangle\ge\kappa(1-c)$. Our prepared profile attains it. The same argument with the other coordinate fixed gives the left bound. Directly summing overlaps in the state gives

$$
\frac{\langle T_R\rangle}{\kappa}=1-c=0.01519224\ldots,\qquad
\frac{\langle T_L\rangle}{\kappa}=1-\frac{2M}{2M+1}c=0.01520727\ldots .
$$

The small left excess is the finite end of the common packet. For a relative support of $2k+1$ consecutive positions the sharp one-coordinate minimum is $\kappa[1-\cos(\pi/(2k+2))]$ when there is no seam crossing. The fractional cost reaches one at exact relative position.

### The read interaction

Use the positive complementary occupations of [Meter](../../R74/Meter/README.md). With price allocation $C$, gain $\chi$, $E_\ell=C\ell/N$ and $\chi Cs=2\pi N/P_0$, their summed phase action is
$$
\chi C+K_\ell w(y),\qquad
K_\ell=\chi(E_\ell-C/2),\quad
sK_\ell=2\pi(\ell-N/2)/P_0,\qquad
y=G+\phi_R-\phi_L-\Delta Z_j .
$$

The constant is retained. The signed term is a decomposition of a positive action. At occupation $\ell$ the unitary $U$ multiplies the wavefunction by $\exp[-i(\chi C+K_\ell w(y))]$. Therefore, on the occupied support,
$$
U^\dagger X_R U |l,r,j,\ell\rangle
=e^{iK_\ell[w(y+\Delta)-w(y)]}X_R|l,r,j,\ell\rangle .
$$

For $X_L$ use $-\Delta$. The product $X_LX_R$ is preserved there because the common translation leaves $y$ unchanged. The separate conjugate momenta respond in opposite directions in the small-step limit. The exact statements are finite differences. In particular a vanishing signed mean kick would not establish a vanishing momentum price.

Let $\pi_\ell$ be the probabilities of the prepared meter occupations. With ideal pilot correction and no extra hardware error the exact change, averaged over all meter outcomes, is
$$
\frac{\Delta\langle T_R\rangle}{\kappa}=
\sum_{n=-8}^{7}v_n v_{n+1}
\sum_\ell\pi_\ell[1-\cos(K_\ell d_n)],\qquad
d_n=w(G+\Delta(n+1))-w(G+\Delta n).
$$

This follows by pairing neighboring right amplitudes with the same $m,j,\ell$. The left change is $2M/(2M+1)$ times this expression by reversing the adjacent pair and shifting $m$ by one. Local Fourier recombination of the meter does not alter these unconditioned expectations. These results require the logical phase of the excess labels to survive, with no additional copies left behind.

### Accuracy forces a positive change

A lower bound follows without evaluating a million amplitudes. Use the guaranteed intrinsic phase calibration with $\epsilon=4.75\cdot10^{-7}$ and comparison failure $\delta$ ($10^{-18}$ or $10^{-15}$). The two normalized response values in this calibration differ by $u>2\epsilon$ and their good bins are disjoint. The event probability difference is at least $1-2\delta$. For the pure conditional meter states put $k_\ell=sK_\ell$. The squared trace distance is
$$
1-\left|\sum_\ell\pi_\ell e^{iu k_\ell}\right|^2
=\sum_{\ell,m}\pi_\ell\pi_m[1-\cos(u(k_\ell-k_m))]
\le u^2\mathrm{Var}(k_\ell).
$$

This distance bounds every event difference by diagonalizing the difference of the two projectors on their span. Letting $u$ decrease to $2\epsilon$ proves
$$
\sum_\ell\pi_\ell k_\ell^2\ge\mathrm{Var}(k_\ell)
\ge [(1-2\delta)/(2\epsilon)]^2 .
$$

The calibration applies to the meter as a function of the normalized phase input. The two calibration points need not come from individual launches. On the actual signal interval $|y|<0.001$, $w'(y)=1-\tanh^2(y/2)>0.999999$. Also $|K_\ell d_n|\le(\pi N/P_0)(\Delta/s)<0.13$ throughout. Thus $0.499z^2\le1-\cos z\le z^2/2$ for each phase increment, using the fourth-order Taylor bound. With $\sum v_nv_{n+1}=c$ this gives the strict bounds below.

| Example | Lower increase in $\langle T_R\rangle/\kappa$ | Upper increase | Numerical example at $G=0$ |
|---|---:|---:|---:|
| Record | $3.40\cdot10^{-6}$ | 0.00816 | 0.000169256 |
| Bridge | $3.40\cdot10^{-6}$ | 0.00576 | 0.000142618 |

The last column uses the actual coefficient distribution from R74 and floating-point arithmetic. The Bridge diagnostic uses $s=1/64$ as a calibration example. The rigorous inequalities hold for the stated ranges without a grid-specific convergence claim. A later conditional operation can change the momentum again. These are costs directly after this specified read interaction.


## 6. Which information can a local eraser remove?

Consider an additional tag, independent of the unknown signal. After its interaction with a pilot label $j$ and occupation $\ell$ let its pure state be $|\Omega_{j\ell}\rangle_{AE}$. Include any purifying systems in $E$. Here $A$ comprises all side degrees of freedom available at the relevant meeting. The remaining $E$ may be far away or simply arrive too late. The intended sensing phase is separate from these tags.

**Exact recovery and erasure criterion.** Suppose the target operation must work coherently on every superposition of the indicated occupations. It must retain the occupation, identify $j$ perfectly and remove every supplementary tag dependence on $\ell$ by acting on the occupation and $A$ alone. In equations the required controlled isometry has the form

$$
|\ell\rangle|\Omega_{j\ell}\rangle_{AE}
\longmapsto
|\ell\rangle|j\rangle_{\rm out}|\Lambda_j\rangle_{A'E},
$$

with a common $\Lambda_j$ across occupations. Such an operation exists with local blank workspace **if and only if** both conditions hold.

1. At each fixed $\ell$ the accessible reduced states for distinct $j$ have mutually orthogonal supports.
2. At each fixed $j$ the hidden reduced density operator $\rho_E^j$ is identical for all $\ell$.

The first is necessary for deterministic local identification even if the occupation is supplied. The second follows since no local unitary changes a distant marginal. To prove sufficiency, diagonalize the common hidden state separately for each $j$. On its positive support write

```math
|\Omega_{j\ell}\rangle=\sum_{t=1}^{r_j}\sqrt{\lambda_{jt}}\,
|a_{jt}^{(\ell)}\rangle_A |e_{jt}\rangle_E,\qquad
r_j=\mathrm{rank}\,\rho_E^j .
```

The coefficients and hidden basis are independent of $\ell$. For fixed $\ell$, projecting onto each $e_{jt}$ and normalizing produces an orthonormal family over $t$. The first condition makes these families orthogonal across $j$. An isometry controlled by $\ell$ sends each accessible basis element to a fixed slot $|j,t\rangle$, completing bases on unused subspaces. This gives exactly the required operation, including phases on superpositions.

It follows that the necessary incoming dimension is at least

```math
\boxed{\dim A\ \ge\ \sum_j\mathrm{rank}\,\rho_E^j}.
```

For an engineered family with these hidden marginals the bound is attained by using the displayed slots. Extra local blanks can hold the output but cannot reduce the number of distinct occupied input slots. The dimension bound alone is insufficient for arbitrary supplied tags, since either criterion can fail.

**Examples.** A clean seven-qubit pilot has $r_j=1$. For a rank-two example use

```math
\sqrt{1/4}\,|j,\ell\bmod 2\rangle_A|0\rangle_E+
\sqrt{3/4}\,|j,1\oplus(\ell\bmod2)\rangle_A|1\rangle_E .
```

The hidden density operator is unchanged. A local controlled bit flip restores a common tag. All 256 accessible slots are necessary and sufficient for these 128 shifts. This is an eight-qubit example.

If a distant tag instead keeps perfectly orthogonal copies of $\ell$, tracing it out deletes every off-diagonal occupation term. The sensed phases then cancel from the entire accessible density matrix. No local processing of those data can recover a phase signal without another query. A tag identifying only $j$ can stay outside without this effect, because the phase read works conditionally at fixed $j$. Such a tag can still obstruct later interference between different $j$ values.

For a quantitative intermediate case consider two occupations with pure, inaccessible record vectors $e_0,e_1$ and equal amplitudes. The two opposite relative phases give accessible density matrices with common diagonal $1/2$ and opposite off-diagonal entries of magnitude $|\langle e_0,e_1\rangle|/2$. Their trace distance is exactly $|\langle e_0,e_1\rangle|$. The minimum equal-prior error is $(1-|\langle e_0,e_1\rangle|)/2$, attained by measuring in the eigenbasis of the difference.

The eraser theorem applies to extra tags with known couplings. It cannot remove the physical momentum kick by presuming access to the unknown signal. If the tag supplies the calibration itself it must arrive before the normalization in section 3. Supplementary occupation copies can be uncomputed later if they return coherently before interference. The relevant split between accessible and hidden systems is fixed by that causal deadline.

## 7. Reproduction and scope

Run **python check.py** with NumPy and python-flint. The [transcript](results.txt) includes exact discrete counts and rational checks, 192-bit Arb enclosures, and separate numerical diagnostics of the actual Fourier coefficients, pilots and tags. The occupation distribution used in the last column of section 5 is obtained by sampling the centered trigonometric polynomial at more points than its degree span and transforming back to coefficients.

Run **lean -j4 -DwarningAsError=true Noise.lean** in the project Mathlib environment. The [23 declarations](Lean-log.txt) include route and price identities, the pilot residual, finite trace counting, the weighted path bound, variance and cost inequalities and the count of orthogonal Schmidt slots. The quantum channel argument, causal placement, Schmidt construction and derivation of the recoil formula are written proofs.

The experiment trades precision of separate positions for a sharp **conditional** difference, a finite arriving memory and a conjugate cost. Independent broad errors without a pilot need not satisfy the result. The price layers, duplicated configuration encoding, available neutral capacity, chosen cyclic momentum dispersion and calibrated meter coupling are assumptions. No empirical measurement here establishes the source law or a universal dynamics for the metric.
