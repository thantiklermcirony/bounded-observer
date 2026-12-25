# How little disturbance can hide a forbidden split?

[Main study](README.md) · [Verification](Checks.md) · [Checks](mover.py) · [Transcript](mover.txt)

**R149 · Moving target example · Written derivation [D]**

In the four-line example of R148 a parent of energy $E$ and momentum $-3E/4$ becomes daughters of energies $7E/8,E/8$ and signed ratios $-3/2,3/2$. The daughter momentum sum is $-9E/8$. The missing momentum is $q=3E/8$. Can a finite-mass target take it while looking almost unchanged, even to a reader allowed any measurement on the target?

**Yes, if the momentum range grows in units of the kick.** A closed Hamiltonian below converts $N$ inputs simultaneously. With $K$ populated target momenta the optimal order of the target disturbance in this construction is $N/K$ for $N/K\to0$. At fixed resolution budget $K$, reducing every energy alone cannot defeat the lower bound. Units have target mass and $\hbar$ equal to one.

## A free target and one time-independent interaction

Use a ring of circumference $L=4\pi/q$. Momentum spacing is $h=q/2$. The parent has momentum $-2q$ and the daughter momenta are $-7q/2,q/2$, all allowed. Each of $N$ distinguishable channels retains just two configurations, parent $|0\rangle$ and pair $|1\rangle$. Both have the same free energy $E=8q/3$. They can represent sharp modes of the dispersions in R148. All channels start in $|0\rangle$, independently of the target. Define

```math
H_0=P^2/2+NE,\qquad
V=g\sum_{i=1}^{N}\left(S_q\,|1\rangle_i\langle0|+S_q^\dagger\,|0\rangle_i\langle1|\right),\qquad
H=H_0+V ,
```

where $S_q=e^{iqX}$ raises target momentum by $q$. Each summand without $g$ is a self-adjoint involution. Thus $V$ is bounded by $Ng$ in norm and $H$ is self-adjoint on the free domain, bounded below by $N(E-g)$. It exactly conserves total momentum $P-2Nq-q\sum_i |1\rangle_i\langle1|$ and total energy $H$. No coupling is switched. Free energy $H_0$ is **not** separately conserved. This distinction is essential.

In a block starting at target momentum $p$, each bit string with $n$ pairs carries target momentum $p+nq$. In this basis the matrix is

$$
(p^2/2+NE)I+g\sum_i X_i+\mathrm{diag}\left(npq+n^2q^2/2\right)
$$

with $X_i$ the bit flip. Take odd $K\ge3$ and initial target amplitudes

$$
c_j=\sqrt{2/(K+1)}\sin(\pi(j+1)/(K+1)),\qquad
p_j=(j-(K-1)/2)h,\quad j=0,\dots,K-1.
$$

The diagonal detuning is bounded by $B=Nq^2((K-1)/4+N/2)$. Omitting it flips all bits at $T=\pi/(2g)$ with phase $(-i)^N$. Integrating the difference of the two propagators in each block bounds the state vector error by $TB$. This also holds on a superposition because total momentum blocks are orthogonal. The probability of failing to convert all channels is at most $(TB)^2$.

## What the target can reveal

The ideal target is $S_{Nq}e^{-iTP^2/2}\psi$ up to a common phase. Commuting the translation through free evolution costs at most $TB$ in vector norm, by the same detuning bound. The discrete sine has adjacent overlap $\cos(\pi/(K+1))$ by the sine addition identity with zero endpoints. Thus $`\|(S_h-I)\psi\|\le\pi/(K+1)`$. Telescoping $2N$ steps gives

$$
D\left(\rho_{\rm target}(T),\rho_{\rm free}(T)\right)
\le 2TB+\frac{2\pi N}{K+1}.
$$

Here $D$ is half the trace norm of the difference. The vector estimate actually compares the entire state to a product of the freely evolved target and all desired pairs. Trace distance between pure states is at most their vector distance and cannot increase when the radiation is discarded. This compares final states under two hypotheses with the same elapsed time. It does not compare the radiation record with a run in which no split occurred.

There is also a **lower bound**. For any preparation on these $K$ consecutive target momenta and failure probability $\epsilon$, the mean target impulse is at least $(1-\epsilon)Nq$. Both final target momentum distributions, with and without the interaction, fit in an interval of width $(K-1)q/2+Nq$. The difference of expectations of a variable in an interval cannot exceed its width times total variation, by rescaling to $[0,1]$. Measuring momentum therefore gives

$$
D\left(\rho_{\rm target}(T),\rho_{\rm free}(T)\right)
\ge\frac{2(1-\epsilon)N}{K-1+2N}.
$$

For $q=K^{-3}$ and $g=q/K$, the upper bound is $O(N/K)$ for $N\le K$ and the lower bound has this same order at high success. Even $N$ growing like $\sqrt K$ is compatible with vanishing target disturbance and nearly perfect conversion of the whole group. The relative interaction norm $Ng/(NE)=3/(8K)$ vanishes. The free kinetic energy change in each configuration is bounded by $B$, and $B/(NE)$ tends to zero. Meanwhile the missing momentum per unit daughter energy stays at $3/8$.

**Price paid.** The ring grows as $K^3$, the comparison time as $K^4$ and the target needs coherence over $K$ modes. Its initial momentum spread in absolute units shrinks. It can still be concentrated on a vanishing fraction of the ring. For position measured from the centre in $[-L/2,L/2]$, $|e^{ihX}-1|\ge4|X|/L$. Hence the root mean square position is at most $L\pi/(4(K+1))$ initially. Under free evolution the same bound holds with $\pi/(K+1)$ replaced by $\pi/(K+1)+Tq^2 K/8$, from the phase difference of neighbouring modes. The actual position probabilities differ from the free ones by at most the trace distance above. No bound of fixed absolute apparatus size is claimed.

## Check with exactly conserved free energy

For one channel there is an independent construction with $[H_0,V]=0$ if the ratio can tend to 7. Keep $q=K^{-3}$ and the same $p_j$, but use the finer momentum grid $q^2/8$ and a uniform **mixture** of those $K$ momenta. Put $\Delta_j=p_j q+q^2/2$ and adjust the daughter energies to

$$
E_{l,j}=7E/8-\Delta_j/2,\qquad E_{u,j}=E/8-\Delta_j/2 .
$$

Their momenta are $-7q/2+3\Delta_j/4$ and $q/2-3\Delta_j/4$. These are grid points and sum to the original daughter momentum. The energy change of the waves is exactly minus the target kinetic energy change. Positivity holds for every odd $K\ge3$. For each $j$ couple only the parent with target momentum $p_j$ to its corresponding pair with target momentum $p_j+q$, using a real matrix element $g$ and its adjoint. The blocks are disjoint and resonant. They swap at $T=\pi/(2g)$ and conserve both free energy and total momentum exactly. The measured ratio $(7E-4\Delta_j)/(E-4\Delta_j)$ tends uniformly to 7 since $\max_j|\Delta_j|/E=O(K^{-2})$. The target marginal has moved two bins, so its exact trace distance from the free mixture is $2/K$.

The second construction deliberately sacrifices localization and allows precise daughter energies to reveal the initial target momentum. Neither model conceals a kick from a reader given an independent accurate record of the initial momentum and a sufficiently accurate final measurement. Both use selected modes and an ideal comparison time. They give no local interaction density, complete apparatus with an internal timing readout or pair of moving observers. They isolate why small final disturbance or small energy exchange alone cannot certify the momentum balance needed by R148.
