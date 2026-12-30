# A finite detector with no separate clock readout

**Daniel John Murray · Bounded Observer R434 · 30 December 2026 · Written construction for review**

[Guide](README.md) · [Detector inequality](Gate.md) · [Local test](Local.md) · [Rate table](Menu.md) · [Explicit matrix check](selector.py) · [Results](selector.txt)

Can the observer remove both the numerical timestamp and the two reference readings? **Yes over a specified finite inspection window**, if known terms can be added to the free Hamiltonian. A fixed, finite instrument can report one bit using a single time-independent generator during a trial. All added terms act on at most two qubits for a pair proposal. The detector can still be blind outside its window. An arbitrary late visit is a different demand.

## 1. Resources and conclusion

Use the [local model](Local.md) of $n$ active qubits, static $H$ including an arbitrary finite spectator and proposed $K$ made from fields and pairs. This time add the full **known** counterterm $-K$ to the active system. Put $D=H-K$. We assume the unknown and hidden terms are unaffected by adding the controls. No conditional gate on $H$ and no inversion of its evolution are required.

Take a set of $M$ positive rates $g_j\le g_{\max}$ with
$$
 \frac1M\sum_{j=1}^M \sin^4(2g_j t)\ge\gamma>0
$$
throughout the specified window. The [verified table](Menu.md) has $M=32$, $g_{\max}=2/\tau$, and permits $\gamma=1/16$ throughout $\tau\le t\le65535\tau$. Here $\tau$ is a time unit. No probability distribution on that window is required.

For the apparatus below let $p(t)$ be its sole red probability. Use the free prediction error $\mathcal E(T)$ from [Gate](Gate.md), and let $\kappa$ bound the spectral diameter of $K$. Write $C(u)^2=(2+u)^2+u^2$. For every positive integer $m$,

```math
 \boxed{\quad
 \gamma\,\mathcal E(T)^2\le
 24 n(m+\kappa |T|)^2 C(2g_{\max}|T|/m)^2\,p(t).
 \quad} \tag{1}
```

This holds simultaneously for **any externally chosen inspection time in the window**, independent of the internal sector of the preparation. A small red probability therefore limits free motion errors even when hidden frequencies are unbounded across the family of devices. In the exact ideal model, zero red probability at one such inspection is equivalent to $H-K$ being spectator only. Zero red **observations** have a statistical interpretation below.

## 2. A single static generator

Use one pair of auxiliary qubits for every label $\ell=(j,P,s)$ with $P$ one of $3n$ singleton Paulis and $s=\pm1$. Write $N_{\ell,+}$ and $N_{\ell,-}$ for the excited-state projectors of that pair. There are $6nM$ pairs. During the trial use
$$
 G=H-K+\sum_{\ell=(j,P,s)}
 g_j (N_{\ell,+}-N_{\ell,-})(P-sI).
$$
The first product in each summand couples one auxiliary qubit to one active spin. The offset uses just an auxiliary field. No term acts on two auxiliary pairs. The hardware size of this direct layout is $12nM$ auxiliary qubits. Only the single-excitation subspace is used. This is an upper bound, with no minimality claim.

In that subspace use $|\ell,+\rangle,|\ell,-\rangle$ for a single excitation on the two members of pair $\ell$. Their symmetric and antisymmetric superpositions are $|\ell,x\pm\rangle$. The launch density is the equal mixture over labels of
$$
 |\ell,x+\rangle\langle\ell,x+|\otimes
 \frac{I+sP}{d},
$$
where $d$ includes the active and hidden dimensions. Only the selected spin is polarized. The rest are maximally mixed. One may prepare this density directly or use the mixture. No label needs to be remembered outside. The marginal on the tested system is normalized identity, but **the correlations at launch matter**. Select the fixed red projection
$$
 E=\sum_\ell|\ell,x-\rangle\langle\ell,x-|\otimes I .
$$
Within the promised subspace this can be determined by checking each pair for the antisymmetric state. There is a single excitation, so at most one such event occurs. The readout does not have to report which pair fired.

Each pair sector is invariant. On it $G$ reduces to $D+g_j Z(P-sI)$, the detector of Gate with $J=P$ and $A=D$. Thus its conditional dynamics implements the whole choice of setting without a sequence of timed operations. In particular, the threshold on the average of the sine powers is used **in the proof**. Reference qubits do not appear in this apparatus.

## 3. Proof of the prediction bound

For each $j$, denote by $p_j(t)$ the probability averaged over $P,s$ conditional on $j$. Let $\rho_j^2$ be the mean of the squared spectral defects of the $3n$ axes at this rate, as in [Local](Local.md). The detector inequality gives
$$
 \rho_j^2\sin^4(2g_jt)\le16p_j(t).
$$
The free motion under the residual $D$ obeys, for all active contractions $X$,

```math
 \|e^{izD}Xe^{-izD}-X\|_2\le
 \sqrt{3n/2}\, C(2g_j|z|)\rho_j .
```

Indeed (3) of Gate applies immediately to each singleton since the same $D$ is used on every setting. The singleton sum in Local transfers the bound to all active contractions. The extra $\kappa$ inside $C_\kappa$ in Local was needed only for a partial counterterm.

Put $K$ back by the interaction-picture and telescoping argument of Local. This gives

```math
 \mathcal E(T)\le \sqrt{3n/2}\,(m+\kappa |T|) C(2g_j |T|/m)\rho_j .
```

All $j$ are bounding the **same** free prediction error. Square, multiply by $\sin^4(2g_jt)$, use the detector inequality, bound $g_j$ by $g_{\max}$ and average. This proves (1). The converse in the zero case follows because a spectator-only $D$ commutes with every axis.

## 4. A finite decision

Choose $T_0,\epsilon,m$ before taking data, with $0<\epsilon<2$. For every bad proposal with $\mathcal E(T)>\epsilon$ at some $|T|\le T_0$, the conditional red probability is at least
$$
 \delta=\frac{\gamma\epsilon^2}{24n(m+\kappa T_0)^2 C(2g_{\max}T_0/m)^2}.
$$
Thus $N$ consecutive red-free trials have probability at most $(1-\delta)^N$. The guarantee requires fresh launches and the stated conditional model at every step. It permits a common unknown inspection time for all trials. A discarded outcome must not silently count as a successful trial. If the real probability differs by at most $\beta<\delta$ from this model, use $\delta-\beta$ in the risk bound. A red can also arise from a control or preparation error.

For one spin, $K=0$, $T_0=\tau/4$, $m=1$, the rounded menu and $\epsilon=0.1$, we have $\delta=1/384000$. At $N=1{,}150{,}360$ ideal trials the false certification risk is below 5%. This is a sufficient count. It is not a measured performance figure.

There is also a formal parallel construction. Take $N$ independent copies of the whole device and its preparation, evolve under the sum of the separate generators for the same unknown duration and inspect the single event that at least one is red. In the correct model it never fires. In a bad model it fires with probability at least $1-(1-\delta)^N$ uniformly in the window. This is one finite static experiment, at the cost of replicated dynamics, spectator preparations and a joint decision. It assumes genuine replicas. It supplies no procedure for copying an unknown quantum state or an unknown Hamiltonian.

## 5. Which clock assumption has disappeared?

A common gain multiplying every detector rate merely changes the argument of the rate table. For example if all programmed rates are multiplied by an unknown $a\in[a_-,a_+]$ with $a_->0$, use $g_{\max}=2a_+/\tau$ and require
$$
 \tau/a_-\le t\le65535\tau/a_+ .
$$
No separate oscillator needs phase matching. Relative errors between settings can still spoil the lower bound on the average. A mismatch between the coupling and its sign offset can spoil the dark outcome. The protocol requires launch correlations, bounds on the implemented terms, an inspection window and a readout. The pair Hamiltonian has no imposed spatial geometry, but it assumes the given qubit factors, control connections and the ability to prepare a single excitation.

Without some restriction on late inspection, a finite closed unitary device can return arbitrarily close to launch. A detector which starts dark can therefore be almost dark on an incorrect model at arbitrarily late times. An invariant readout commuting with the entire device generator has constant probability and by itself cannot signal change from its own blank state. This construction allows a broad finite interval. It leaves the physical supply of launches, visits and resets open.
