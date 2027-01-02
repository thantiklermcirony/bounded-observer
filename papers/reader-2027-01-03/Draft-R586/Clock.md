# One always-on qubit can read parity through the end of a chain

**Bounded Observer R586 · Autonomous finite models and written proofs**  
[Five visits](../Draft-R585/Five.md) · [Contact](../Draft-R585/Contact.md) · [Clock construction](../Draft-R585/Autonomy.md) · [Calculation](clock.py) · [Transcript](clock.txt)

The five-pulse experiment needs someone to apply the pulses. **The same final parity question can be answered to arbitrary accuracy by a single qubit left coupled to the end.** Its coupling is constant. The qubit starts in a known state independent of the specimen. There are no resets, feedback commands, changes of Hamiltonian or intermediate observations.

For the five-mode chain the largest possible probability gap between the preparations is 0.375. A coupling of $\pi/40$ gives a gap of at least **0.374600078 at every time from 49.75 through 50.25 ticks**. One fixed readout suffices. Even for an arbitrary specimen, the probability assigned to odd parity differs from the ideal one by at most 0.002670417 on this interval. At 50 ticks the total contact action is exactly that of the ideal five pulses.

For this particular question the simpler controller saves a programmed clock at the price of waiting. It produces one answer. It need never form a sequence of five individual outcomes. Its continuous access does not count as one visit, and it need not reproduce the state change of a sequence of measurements. Section 5 gives a separate controller with five programmed gate locations for the original pointer sequence.

## 1. A fixed readout and an action bound

Use the [chain](../Draft-R585/Chain.md) with five one-particle energies $1+2\pi j/5$, $j=0,\ldots,4$. The first spin has equal weight on all eigenmodes. In that eigenbasis choose phases so its one-particle projection is $P=ee^\dagger/5$ with $e=(1,1,1,1,1)^T$. Write $A$ for the one-particle Hamiltonian, $H$ for the associated number-conserving many-body Hamiltonian and $\Pi=(-1)^N$ for total parity. Use $\hbar=1$. The [preparations](../Draft-R585/Five.md) are $G=e^{-0.01 H}/\mathrm{tr}(e^{-0.01 H})$ and $L=G-\alpha\Pi$ with $\alpha=3/128$. Their trace distance is $`C_*=16\alpha=3/8`$.

Add a degenerate qubit initially in $|+\rangle$ and take

$$
 K=H\otimes I+J Z_1\otimes Z,\qquad Z_1=I-2c_1^\dagger c_1 .
$$

The only addition is a two-spin term of norm $J>0$. The joint evolution conserves total chain occupation and the total energy $K$. The bare chain energy $H$ can change. The initial product state need not commute with $K$. Read $Y$ on the pointer, labeling $-1$ odd. Write $C=\Pr_L(-1)-\Pr_G(-1)$.

For an upper bound, allow a real integrable scalar envelope $j(t)$ in place of $J$, with signed integral $a$ and absolute integral $S$. Define $U_\pm$ as the one-particle evolutions under $A\mp2j(t)P$, and $W=U_-^\dagger U_+$. For any specimen $\rho$, twice the pointer's upper off-diagonal entry is

```math
 e^{-2ia}\mathrm{tr}(\rho\,\Gamma(W)).
```

Here $\Gamma$ acts by exterior powers on occupation sectors. This follows by evolving the two pointer arms separately, including the constant part of $Z_1$. In a mode basis diagonalizing $W$, each occupied mode contributes its eigenvalue. Summing with parity signs gives $\mathrm{tr}(\Pi\Gamma(W))=\det(I-W)$, a special case of the [Fock-space trace formula](https://arxiv.org/abs/cond-mat/0209642). Thus the pointer trace distance is

```math
 D=C_*\,2^{-5}|\det(I-W)|=C_*\prod_{k=1}^5\sin(|\phi_k|/2)
```

for principal eigenphases $\phi_k$ of $W$. In fact $|C|=D$. Indeed $\det W=e^{4ia}$ by the evolution equation, so $e^{-2ia}\det(I-W)$ is purely imaginary by conjugation. The diagonal pointer probabilities are unchanged. The sign for the advertised windows is established below.

**For every such envelope**

```math
 \boxed{D\ \le\ C_*\sin^5\!\left(\min\{2S/5,\pi/2\}\right).}
```

To prove it, write $\dot W=i B W$ with $B=4j(t)U_-^\dagger P U_-$. Then $`\sum_k|\phi_k|\le\int\mathrm{tr}|B|\,dt=4S`$. One direct verification uses $f_r(\phi)=\arccos(r\cos\phi)$ for $`0<r<1`$. In an instantaneous eigenbasis the derivative of the sum of these five functions is $`\sum_k f'_r(\phi_k)B_{kk}`$. This follows by expanding $\arccos$ in powers of $r(W+W^\dagger)/2$ and differentiating the trace cyclically. The series and its derivative converge uniformly for fixed $r<1$, so crossings cause no problem. Since $`|f'_r|\le1`$, integrate from $W(0)=I$ and send $r$ to one. Concavity and monotonicity of $\log\sin x$ on $(0,\pi/2]$ now give the claim, with any zero factor handled directly.

The bound concerns a fixed pointer axis and scalar coupling. It does not optimize over all possible memories or noncommuting contact operators. The [fixed-visit optimum](../Draft-R585/Contact.md) at equal actions and orthogonal times has exactly this value. Section 3 proves that static couplings approach it for every action up to the threshold. Thus $5\pi/4$ is the sharp action threshold for approaching the full gap within this class. A constraint on action allows long durations.

## 2. What a small one-particle error guarantees

Choose an integer $m\ge1$ and set

```math
 T=5m,\qquad J=\pi/(4m),\qquad
 F(s)=\|I+W(s)\|_{\rm F},\qquad
 \eta=F(T)+4Jw
```

where $`\|\cdot\|_{\rm F}`$ is the Frobenius norm and $w\ge0$ is the desired half-width. Since $`\|\dot W\|_{\rm F}=4J`$ by rank one, $F(s)\le\eta$ throughout $|s-T|\le w$. If $\eta<1$, put $x=\eta^2/4$. Then at every such time

```math
 \boxed{C\ge C_*\sqrt{1-x},\qquad
 \sup_\rho\left|\Pr_\rho(-1)-\mathrm{tr}\left(\rho\frac{I-\Pi}2\right)\right|
 \le\frac{5x}{4(1-x)}.}
```

**Proof.** Write the eigenvalues of $W$ as $-e^{i\delta_k}$ with principal deviations $\delta_k$. Then $\sum_k\sin^2(\delta_k/2)=F(s)^2/4\le x$. Each $|\delta_k|<\pi/3$. The determinant gives $\sum_k\delta_k=4J(s-T)$ modulo $2\pi$. Since $5\pi/3+1<2\pi$, the equality holds as written. For an occupation subset $R$ in this eigenbasis the twice-coherence is therefore

$$
 -i(-1)^{|R|}\exp(i h_R),\qquad
 h_R=\frac12\sum_k (2\mathbf1_{k\in R}-1)\delta_k .
$$

The probability of misreporting its parity is $\sin^2(h_R/2)$. By Cauchy-Schwarz and $\arcsin z\le z/\sqrt{1-z^2}$ for $0\le z<1$,

$$
 |h_R|\le\sum_k|\delta_k|/2\le\sqrt{5x/(1-x)} .
$$

The effect is diagonal in this basis, so the error bound extends to every state, including superpositions. For $G-L=\alpha\Pi$ one averages $\cos h_R$ over all 32 subsets to get $`C/C_*=\prod_k\cos(\delta_k/2)>0`$. Squaring the product and using $\prod_k(1-x_k)\ge1-\sum_k x_k$ for $0\le x_k\le1$ gives the first bound.

| $m$ | Inspection time in ticks | Lower bound on $C$ | Upper bound on parity probability error |
|---:|---:|---:|---:|
| 3 | 15 | 0.373921746 | 0.007219479 |
| 5 | 25 | 0.374858070 | 0.000946734 |
| 10 | 50 | 0.374991069 | 0.000059538 |
| 10 | 49.75 to 50.25 | 0.374600078 | 0.002670417 |
| 20 | 99 to 101 | 0.373790036 | 0.008105633 |

These are interval bounds with the same inspection time or common timing law for both preparations. The second bound holds separately under either preparation. If their inspection times could instead differ within the window, subtract twice that error from $`C_*`$ for a conservative gap.

### How the finite bounds are checked

The [script](clock.py) uses Python integers in NumPy object arrays and rational arithmetic for the bounds. Remove the common energy shift and let $D_0=\mathrm{diag}(-2,-1,0,1,2)$. At $T$, one arm is $U=\exp[-i\pi(4mD_0+ee^T)/2]$. The other is $R\overline U R$, where $R$ reverses the five coordinates. Unitary invariance gives $`F(T)=\|U+R\overline U R\|_{\rm F}`$.

The program brackets $\pi$ to $10^{-20}$ using alternating series and $\pi=16\arctan(1/5)-4\arctan(1/239)$, which follows from the tangent addition rule. It replaces a complex matrix by its real action on real and imaginary parts. Divide the exponent by 512. For $m\le20$ its norm is bounded by $(8m+5)\pi/1024<1$. For this skew-symmetric generator the degree-20 exponential remainder is at most $1/21!$ by the integral remainder and unitarity. Including the error in $\pi$ and entrywise rounding down to multiples of $10^{-20}$, the initial operator error is below $10^{-18}$. A ten-by-ten rounding costs at most $10^{-19}$ in operator norm. Squaring with error $b$ costs at most $(2+b)b+10^{-19}$. Induction gives $3^k10^{-18}$ after $k\le9$ squarings, below $10^{-13}$ at the end. Two arms and the change to Frobenius norm cost at most $`2\sqrt5\,10^{-13}<5\cdot10^{-13}`$. The code adds this allowance and rounds square roots outwards.

The [transcript](clock.txt) separately checks the determinant by evolving all 64 dimensions of the chain and qubit, including $G$ and $L$ directly. That part uses floating point. The certificate establishes model bounds conditional on this written analysis and correct arithmetic. No physical calibration, device samples or formal verification of the operator arguments is claimed.

## 3. Why the loss falls as the fourth power

At weak coupling the end spends equal integrated time on every mode. Both pointer arms acquire a common second-order correction after their opposite mean phases are removed. The first difference comes at cubic order per period. After many periods the remaining phase error is quadratic in the coupling, and the probability loss is quadratic in this error.

Here is a quantitative statement. Take $T=5m$ and any fixed action $`0<S\le5\pi/4`$, so $g=2J=2S/(5m)$. In the one-particle interaction picture, over one period $t=5u$ with $0\le u\le1$, the generator of each arm in the differential equation is $\pm i g(I+B(u))$, where

$$
 D(u)=\exp(2\pi i uD_0),\qquad B_0=ee^T-I,\qquad B(u)=D(u) B_0 D(u)^\dagger .
$$

The interaction repeats every period. Remove $e^{\pm i g}$ from each one-period propagator and call the remainder $V_\pm$. The integral of $B$ is zero and $`\|B(u)\|=4`$. The time-ordered series gives $V_\pm=I+O(g^2)$. All even powers agree between the arms. Telescoping the difference of the $`m`$th powers gives

```math
 \|W(T)-e^{2img}I\|_{\rm F}
 =\|V_+^m-V_-^m\|_{\rm F}
 \le 2\sqrt5\,m(\sinh(4g)-4g)=O(m^{-2}) .
```

Indeed the $`k`$th ordered integral has operator norm at most $4^k/k!$. This proves convergence to the action bound since $2mg=4S/5$. At threshold the scalar is $-1$ and Section 2 gives $O(m^{-4})$ loss, even for the worst input parity error at the center. Any fixed inspection half-width also works asymptotically, with the weaker $O(m^{-2})$ guarantee from Section 2.

**Sharp coefficient at threshold.** Write $Q_{ab}=1/(2\pi i(a-b))$ for $a\ne b$, with zero diagonal. Put $`F_0(u)=\int_0^u B(v)\,dv=D(u)QD(u)^\dagger-Q`$ and $`E=\int_0^1 F_0(u)B(u)F_0(u)\,du`$. The third ordered integral of $B$ is $-E$, since integrating the earliest and latest factors at fixed middle time yields $F_0$ and $-F_0$. Consequently

$$
 V_+-V_-=2i g^3 E+O(g^5),\qquad
 V_+^m-V_-^m=2i m g^3 E+O(m^{-3}).
$$

For the second statement, each multiplier in the telescoping sum differs from identity by $O(mg^2)$ uniformly. With $g=\pi/(2m)$ the product of cosines in Section 2 gives $`1-C/C_*=F(T)^2/8+O(F(T)^4)`$. Hence

```math
 \boxed{\lim_{m\to\infty}m^4(1-C/C_*)=
 \frac{\pi^6}{128}\|E\|_{\rm F}^2=
 \frac{128375}{5308416}\pi^2\ \simeq\ 0.238680 .}
```

To verify the rational factor, let $\mathcal D$ retain only diagonal entries. Averaging conjugation by $D(u)$ gives $\mathcal D$, so

$$
 E=\mathcal D(QB_0Q)-\mathcal D(QB_0)Q-Q\mathcal D(B_0Q).
$$

The [calculation](clock.py) evaluates $4\pi^2 E$ with fractions. The coefficient concerns the stated family at its exact center. It is not a universal rate for all control schemes.

## 4. Why exact saturation fails for this constant interaction

Suppose some finite $J>0$ and time $s>0$ gave $`D=C_*`$. Every determinant factor in Section 1 must be maximal, hence $W=-I$ and $U_+=-U_-$. Both unitaries would then commute with both generators $A\mp2JP$, and thus with $A$ and $P$. A diagonal matrix in the nondegenerate energy basis commuting with $ee^T$ must be scalar. So each arm would be scalar.

Put $g=2J$. Since $\det W=e^{2igs}=-1$, the number $q=2gs/\pi$ is an odd integer. Let $M=s(A+gP)/(2\pi)$. Scalar evolution says all differences of its eigenvalues are integers. Thus $5M-\mathrm{tr}(M)I$ has integer eigenvalues. Yet

$$
 5M-\mathrm{tr}(M)I=sD_0+(q/4)B_0 .
$$

The trace of the cube is $60(q/4)^3=15q^3/16$, which cannot be an integer. Indeed $\mathrm{tr}(D_0^3)=0$, $B_0$ has zero diagonal, $B_0^2$ has constant diagonal, and $B_0$ has eigenvalues $4,-1,-1,-1,-1$. These facts remove all mixed terms under the trace and give the stated cubic value. This contradiction excludes exact saturation **at even a single instant** for this static sensor on this chain. It leaves other controllers open.

## 5. If the five gates themselves are required

A different closed model can approximate the original coherent schedule. This version has five gate locations. Its physical evolution includes superposed arrival times and reverse hops, so a trajectory need not execute exactly five forward transitions.

Use the [finite path clock](../Draft-R585/Autonomy.md) with $\Omega=\pi/6$, $\ell$ links and initial position zero. Use the same pointer as before. On links $k_j=\lceil\ell\sin^2(\Omega j/2)\rceil$, $j=1,\ldots,5$, put $G_0=\exp(-i\pi Z_1\otimes Z/4)$ and elsewhere identity. Take $\ell$ large enough that the links are distinct. With these link unitaries $G_x'$ use the single time-independent Hamiltonian

$$
 K_{\rm path}=I\otimes H\otimes I+
 \sum_{x=1}^{\ell}\frac{\Omega}{2}\sqrt{x(\ell+1-x)}
 \left(|x\rangle\langle x-1|\otimes G_x'+\mathrm{adjoint}\right).
$$

Each programmed hop can act on two clock sites, the first spin and the pointer. An overall energy offset is immaterial. In the ideal comparison the five gates occur at ticks 1 through 5. The occupied modes sampled at these times are orthogonal, so the product of their $Z$ operators is $\Pi$. The relative pointer evolution on the chain is $(-i)^5\Pi=-i\Pi$, giving the correct $Y$ result with certainty on every parity eigenstate.

Here is an error bound that accounts for device back action. Set $W_x=G_x'\cdots G_1'$ with $W_0=I$. Conjugating by the block unitary with these diagonal blocks undresses every hop and changes the drift to $W_x^\dagger(H\otimes I)W_x$ at site $x$. Across each programmed link this drift jumps by an operator of norm

```math
 \beta=\|G_0^\dagger(H\otimes I)G_0-H\otimes I\|
 =\sqrt2\, b_1=4\pi/5 .
```

Only the first exchange link changes. In each pointer sector its hopping coefficient $b_1=2\sqrt2\pi/5$ gains phase $i$ or $-i$, proving the equality. Compare against a free clock and a data drift making these same five jumps at deterministic times $j$. In this frame the difference of the generators is a sum of drift jumps times the differences between clock position projections $\mathbf1_{x\ge k_j}$ and time indicators $\mathbf1_{t\ge j}$.

As proved in the [clock crossing estimate](../Draft-R585/Autonomy.md), the free comparison position has law $\mathrm{Bin}(\ell,\sin^2(\Omega t/2))$. Up to tick 6 each wrong-side probability is bounded by $\exp[-\ell(\Omega(t-j)/2)^2]$. This follows by realizing the free clock as the symmetric spin rotation of $\ell$ qubits and applying the binomial exponential tail bound. Duhamel's formula applied to the comparison state bounds the vector error by the integral of $\beta$ times the **square roots** of these probabilities summed over the five gates. The exact evolution propagating the error is unitary. No binomial law for the physical clock is assumed. The five Gaussian integrals up to tick 6 are bounded in total by

$$
 A_0=\frac{10\beta}{\Omega}\sqrt{2\pi/\ell}=\sqrt{4608\pi/\ell}.
$$

Between 5.5 and 6.5 ticks every wrong-side probability is at most $d=\exp[-\ell(\pi/24)^2]$ by reflection around tick 6. Extending the comparison to 6.5 costs at most $5\beta\sqrt d/2$. Undoing the frame on the comparison state applies the correct gate product at all positions at or beyond the last gate. Only the remaining free-clock weight can give a wrong result, of amplitude at most $\sqrt d$. By the triangle inequality on the wrong pointer component, throughout that window

```math
 p_{\rm wrong}\le\epsilon=\left[A_0+(1+2\pi)\sqrt d\right]^2,\qquad
 C\ge C_*(1-2\epsilon).
```

The probability bound holds in either parity sector. Since the model preserves chain parity, the effect has no matrix elements between sectors. Averaging over orthonormal bases of the sectors gives the contrast bound. All unfinished and reversed branches count. No clock position is selected at inspection.

At $\ell=10{,}000{,}000$ the [arithmetic](clock.txt) gives $\epsilon\le0.001447646$ and $C\ge0.373914265$. This sufficient size is costly. The largest hopping coefficient is bounded by $\Omega(\ell+1)/4$, about 1.31 million. These strengths and memory are finite for the specified controller and grow in this family as the target error shrinks. The static one-qubit sensor instead reduces its coupling as the waiting time grows.

## 6. Scope

Both devices form a correlation between the specimen and a physical pointer using a fixed Hamiltonian. The programs contain no information about which preparation was supplied. The specified chain, spectral weights, coupling, prepared pointer, common start and a final inspection window remain resources. The result concerns the probabilities stored in a pointer during that window. It supplies neither a permanently latched record nor an observer that chooses its own inspection time, and it does not reconstruct the full five-outcome instrument. A finite time-independent system has pointer expectations that are finite sums of exponentials. An exactly constant expectation on an open interval would already have had that value at the start. Approximate retention over a specified interval is the operational claim here.

Run the [script](clock.py) with Python 3.11 and NumPy, assertions enabled. The supplied [output](clock.txt) is a deterministic model check. The large-clock estimate is analytic. The script does not simulate ten million links.
