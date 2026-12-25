[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R140/Signs/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Can two receivers recover a sign after the pump is lost?

**Daniel John Murray · Bounded Observer R140 · Finite quantum source and readout**

[Calculation](../../../../papers/signal-2026-12-25/Inside-R140/Signs/check.py) · [Numerical and exact checks](../../../../papers/signal-2026-12-25/Inside-R140/Signs/check.txt)

Two packets leave in opposite arms. Their number statistics are identical for either sign of the interaction. The pump stays behind, carrying a record of how many pairs it produced. What could the two receivers learn?

**In one explicit three-quantum preparation, the receivers can recover the sign with certainty.** They never receive the remaining pump. One receiver must send the other a classical message. Three possible messages suffice and two cannot suffice under the one-way rules below. The final answer is one bit. If the initial source and its reference are independently prepared, even a perfect phase standard can fail.

This is an existence result inside a finite Hamiltonian model. The example requires coherent preparation across source occupations, matched reference modes, exact mode delivery and calibrated local controls. No experiment is reported.

## 1. The best readout for mixed pairs

Use equal priors for $s=\pm1$. In the pair basis $|k\rangle=|k\rangle_A|k\rangle_B$, suppose the two states are $\rho$ and $\Pi\rho\Pi$, with $\Pi|k\rangle=(-1)^k|k\rangle$. Count all inaccessible tags in forming the reduced state. Allow a reference, with any correlations independent of the sign operation. Group the accessible state for $s=+1$ by total conserved charge $t$. Effects must preserve these sectors. Within one sector write its unnormalized diagonal block, ordered by even and odd $k$, as

```math
R_t=\begin{pmatrix} A_t&C_t\\ C_t^\dagger&B_t\end{pmatrix}.
```

The maximum probability of the correct sign, counting every trial, is

```math
\boxed{P=\tfrac12+\sum_t\|C_t\|_1 .}
```

The norm sums singular values. Indeed, changing the sign reverses precisely the off-diagonal blocks. The difference of the two states restricted to sector $t$ has eigenvalues plus and minus twice the singular values of $C_t$, with additional zeros allowed. Projecting on its positive part maximizes the probability advantage by diagonalization. This assumes arbitrary conserving control inside each sector and a blank invariant output bit. No absolute phase measurement is used.

In particular $`\|C_t\|_1\le\sqrt{\mathrm{tr}\, A_t\mathrm{tr}\, B_t}`$ by factoring the positive block as a Gram matrix and applying Cauchy–Schwarz to the two row factors. Perfect reading requires equal parity weights **in every occupied sector**. For a pure conditional block equality in the norm bound is automatic. For a general mixture equal weights alone do not suffice. Mixing a fraction $\epsilon$ of fully number-dephased trials into the same preparation multiplies $2P-1$ by $1-\epsilon$.

### An independent finite reference

Take one reference step equal to the full pair energy, including matching changes of any other charges. For reference matrix $\sigma$, entries of $C_t$ are $\rho_{eo}\sigma_{t-e,t-o}$ for even $e$ and odd $o$, with unavailable indices set to zero. A number diagonal pair state cannot be rescued by an independent reference. At fixed reference populations $r_j$, a pure aligned reference with amplitudes $\sqrt{r_j}$ attains the optimum. Indeed a mixed reference can be purified by adding charge-zero tags to its levels. Granting access to those tags yields the same occupied basis as the pure case and can only improve the readout.

Set $C=\rho_{\rm even,odd}$, $E=\mathrm{diag}(r_{t-e})$ and $O=\mathrm{diag}(r_{t-o})$. The sector contribution $`\|\sqrt E C\sqrt O\|_1`$ is concave in all populations. Specifically,

```math
2\|\sqrt E C\sqrt O\|_1
=\inf_{X>0}\big[\mathrm{tr}(XE)+\mathrm{tr}(X^{-1}C O C^\dagger)\big].
```

For $E>0$ put $Y=\sqrt E X\sqrt E$ and $Z=\sqrt E C O C^\dagger\sqrt E$. The excess over $`2\mathrm{tr}\,\sqrt Z`$ is the squared Frobenius norm of $\sqrt Y-Y^{-1/2}\sqrt Z$. Approach $Y=\sqrt Z$ by regularization. For singular $E$ apply the inequality for each fixed $X$ by continuity, and approach the opposite bound with $E+\delta I$. The infimum of linear functions is concave. Thus at a differentiable interior population vector, the largest component of the gradient of $P-1/2$ bounds its optimum above, by homogeneity and the tangent inequality. The script reports this check in floating arithmetic.

## 2. A pump with actual depletion

Start the two daughter modes in vacuum. In a rotating frame take the resonant trilinear interaction

```math
H_s=i\hbar g s(a^\dagger b^\dagger p-a b p^\dagger),\qquad
\omega_p=\omega_a+\omega_b,\qquad t=g\,t_{\rm lab}.
```

Here $p$ annihilates a pump excitation. The interaction commutes with the free energy and separately conserves the pump number plus each daughter number. The resonant mode model has experimental precedents including [a trilinear simulation with trapped ions](https://arxiv.org/abs/1805.11193). That experiment supplies no evidence for the preparation and decoder studied here.

Starting with $n$ pump excitations gives amplitudes $s^k u_{nk}(t)$ for $k$ pairs and $n-k$ pump excitations. They are fixed by the ladder factors of the three oscillators,

```math
u_n(t)=\exp(tG_n)e_0,\qquad
(G_n)_{k+1,k}=(k+1)\sqrt{n-k}=-(G_n)_{k,k+1},
```

with all other entries zero. Only $n=0,1,2,3$ are used. With an independent initial pump $\tau$ and that pump discarded after conversion, the pair density for sign plus is

$$
\rho_{ij}=\sum_m\tau_{m+i,m+j}u_{m+i,i}u_{m+j,j} .
$$

Thus an initial pump number eigenstate gives a fair guess at every time for this experiment. Perfectly calibrated external detectors still cannot interfere alternatives whose remaining pump occupations are distinct. Losing either daughter completely also removes all off-diagonal pair entries.

## 3. A different preparation that survives a lost pump

Add one reference mode matching each daughter, delivered to the corresponding receiver. Before conversion prepare

```math
\sum_{n=0}^N\sqrt{p_n}\,|n\rangle_p|N-n\rangle_{r_A}|N-n\rangle_{r_B}.
```

The entire preparation has fixed free energy $N\hbar\omega_p$. The two conserved numbers, now including their respective reference modes, are exactly $N$. The marginal pump is number diagonal. The useful resource here is the coherent joint preparation and a known relative phase between its preparation and the unknown coupling. Changing both phase conventions together cannot be detected.

Let $m$ be the remaining pump occupation and $L=N-m$. In both arms the total local occupation is $L$. Each receiver therefore knows the block without access to the pump. Write $|k;L\rangle=|k\rangle_{\rm daughter}|L-k\rangle_{\rm reference}$. After the pump is traced out, the accessible state is a mixture of the following unnormalized vectors in orthogonal blocks,

```math
|\psi_{s,m}\rangle=\sum_{k=0}^{N-m}s^k v_{mk}|k;L\rangle_A|k;L\rangle_B,\qquad
v_{mk}=\sqrt{p_{m+k}}\,u_{m+k,k}(t).
```

Put $e_m=\sum_{k\ {\rm even}}|v_{mk}|^2$ and $o_m=\sum_{k\ {\rm odd}}|v_{mk}|^2$. Section 1 gives $P=1/2+\sum_m\sqrt{e_m o_m}$. Hence the exact error is

$$
1-P=\tfrac12\sum_m(\sqrt{e_m}-\sqrt{o_m})^2 .
$$

The pump may remember a block. It must reveal no bias between even and odd pair counts within that block for perfect recovery.

### A triangular test, with a certified example

Let $q_{nk}=u_{nk}^2$. If $p_N>0$, the highest remaining pump block forces $q_{N0}=0$. Choose a root of $u_{N0}(t)$ and temporarily set $w_N=1$. If the smaller $q_{m0}$ are positive, each lower block fixes exactly one weight,

$$
w_m=\frac{\sum_{n=m+1}^N(-1)^{n-m+1}w_n q_{n,n-m}}{q_{m0}},\qquad
p_m=w_m\Big/\sum_n w_n .
$$

Nonnegative weights are necessary and sufficient at this root. At $N=3$ the script proves that a suitable root lies in $[14.29540710,14.29540712]$ and that every required weight is strictly positive. The normalized populations are approximately $(0.31865,0.46589,0.18135,0.03411)$. **Use the root and recursion for the exact construction.** Rounded settings need not achieve equality.

**Three is the minimum budget for a perfect read with a nonzero chance of pump energy left over in this preparation family.** At $N=1$ perfection requires $\cos t=0$, so every initially present pump quantum converts. At $N=2$ exponentiating the three-site chain gives $`u_{20}=(2+\cos(\sqrt6\,t))/3`$. Its squared magnitude is at least $1/9$. The highest block alone therefore forces $1-P\ge p_2/18$. Setting $p_2=0$ reduces the active chain to the one-quantum case. At $N=0$ there is no signal.

| Remaining pump $m$ | Even weight | Odd weight |
|---:|---:|---:|
| 0 | 0.46360209 | 0.46360209 |
| 1 | 0.01186262 | 0.01186262 |
| 2 | 0.02453529 | 0.02453529 |
| 3 | 0 | 0 |

The initial mean pump number is 0.93091. The residual mean is 0.12187 and the mean pair count is 0.80904. The reference modes account for the rest of the three-quantum preparation. The reduced state is genuinely mixed, and every occupied block is accepted.

**Certificate.** The norm of $G_n$ is at most 6 by the row and column sums. A Taylor polynomial of degree 350 has norm error at most $90^{351}/351!<10^{-50}$ up to time 15, using the integral remainder and orthogonality of the exponential. Scaling component $k$ by the product of the preceding ladder factors makes all generator entries integers. The script evaluates the polynomial at the two rational endpoints by integer arithmetic. Their initial components have opposite signs. The bound $`|q'_{nk}|\le12`$ and outward rational rounding then enclose every probability over the bracket. Interval substitution through the recursion certifies positivity. The trigonometric replay and numerical optimizations are separate floating checks.

## 4. The precise message cost for separated receivers

Each receiver may mix its own modes at fixed local total charge. Alice can send one classical symbol to Bob, who must determine the sign without a return message or additional shared entanglement. Both know $L$ locally. No joint gate between the two arms is needed.

**General decoder.** In dimension $d=L+1$ Alice measures the Fourier basis on her local $|k;L\rangle$. Given her result, Bob undoes the corresponding diagonal phases. His state then has the original coefficient matrix in the single index $k$. This works even for a mixed block supported on $|k;L\rangle_A|k;L\rangle_B$, by applying the rule to each matrix unit. The Fourier outcome has probability $1/d$ for either sign. Bob performs the optimal sector test of Section 1. For background on local discrimination of orthogonal pure states see [Walgate and colleagues](https://arxiv.org/abs/quant-ph/0007098).

**Why exactly three messages suffice here.** For one pure block put $D=\mathrm{diag}((-1)^k |v_{mk}|^2)$. For an Alice effect $E$ the two possible Bob supports are generated by $\mathrm{diag}(s^k v_{mk})$ applied to the conjugate of the range of $E$. Perfect distinction requires and suffices that every matrix element of $D$ between vectors in that range vanish. This follows by taking pairwise inner products.

* In the three-dimensional block $m=1$, all coefficients are nonzero. Two entries of $D$ are positive and one is negative. A subspace obeying the condition has dimension at most one, since its projection onto the negative coordinate must be injective. At least three effects are needed to sum to the identity. The Fourier test uses three.
* In the four-dimensional block $m=0$, pair each positive entry $a$ with one negative entry $-b$. In each pair form orthonormal vectors $f=(\sqrt b,\sqrt a)/\sqrt{a+b}$ and $g=(\sqrt a,-\sqrt b)/\sqrt{a+b}$. Combine both $f$ vectors into one rank-two projector. They obey the condition by disjoint support and zero expectation. The two $g$ expectations are opposite because $`\mathrm{tr}\, D=0`$. Their normalized sum and difference give the other two rank-one projectors.
* The two-dimensional block needs only two Fourier outcomes. The last block has probability zero.

Thus **three classical symbols in the worst case are necessary and sufficient**, despite a binary answer. This counts Alice's one-way alphabet. It excludes timing side channels. The result does not price the control devices, source preparation or erasure of files. The source has been discarded and exact recycling is not established.

## 5. Two stress tests

**Remove the initial correlations.** Give the pump the *pure* amplitudes $\sqrt{p_n}$ at the same populations and time, with a separate aligned reference. These are different resource budgets. The optimized receiver probabilities are about 0.83141 with two reference levels, 0.92146 with four, and 0.95376 with sixteen. Even an unrestricted joint measurement on the daughters gives only 0.95546 by the trace norm of their parity block. Retaining the original **diagonal** pump marginal alone gives exactly 0.5. The relative preparation matters more here than adding independent reference levels.

**Keep the receiver fixed and miss the interaction time.** Under a dimensionless time error $\delta$, the full pure state changes in norm by at most $|\delta|\sqrt{\sum n p_n}$, by integrating the evolution and using $`\|G_ne_0\|^2=n`$. A wrong-answer effect annihilates the exact pure preparation after evolution, so its probability is at most $\delta^2\sum n p_n$. At $|\delta|=0.1$ the original reader still succeeds with probability at least 0.99069 in the ideal model. This bound leaves out loss, detuning of mode frequencies and preparation error.

Run **python check.py** under Python 3. The numerical checks include orthogonality of the three-message decoder and comparison with independent references. Implementing those sector operations and transporting both reference modes coherently remain physical requirements.
