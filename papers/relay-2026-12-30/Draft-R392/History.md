# Calibration from one continuing history

**Daniel John Murray · Bounded Observer · R392 · Written proof**

[The condition in R391](../Draft-R391/Rigidity.md) · [Entropy account](Price.md) · [Worked trajectories](history.py) · [Outputs](history.txt)

One of the hardest assumptions in the earlier measurement argument was a state that every individual question restores on average, even inside the hardware. Here is a way to obtain such a state from an entire life of the experiment. It can depend on which history occurred.

## 1. Statement

There is one finite persistent system, including the hidden parts of the instrument. Its initial density matrix is arbitrary. At each step choose a command independently with the same probabilities $p_s$. Each command has positive probability and the menu is finite or countable. A command is either a fixed binary quantum instrument or free evolution for a specified duration under one fixed Hamiltonian. Include waits dense on a nontrivial interval if continuous tomography is desired. The outcome record is isolated after writing. There is no incoming information from future choices, old tapes or a second persistent system. The menu itself is supplied.

Each reading can use an independent blank answer bit and fresh auxiliaries as in [Price](Price.md). Standalone waits are unitary. Include hidden resources that can carry information forward in the finite carrier. Require two properties.

1. The **long-run ensemble error of immediate repeats vanishes** for each probe. Equivalently the Cesàro mean of the probability of different answers on that adjacent identical pair, with commands specified, goes to zero. Exact repeatability suffices. If repeat errors vanish in frequency almost surely, the ensemble hypothesis follows by bounded convergence. A single finite tape alone does not certify this premise.
2. The upper limit of the **mean auxiliary entropy increase per command** is at most zero. In particular a finite total allowance for extra entropy export suffices. The announced labels have their own accounting. Fresh charge stores, blank labels beyond the announced answer and clocks that can take up information cannot be hidden outside this account.

Then with probability one the empirical probabilities of every finite command and answer string, conditioned on its chosen commands, converge to those computed from **one common state** $\rho_\infty$ on the carrier. Every individual unread command preserves $\rho_\infty$. Its support is invariant under every branch. Restricted there it is faithful. The hypotheses require neither mixing to a unique equilibrium nor a common calibration state in advance.

Consequently the exact motion and compatibility tests in [R391](../Draft-R391/Rigidity.md) can be applied to the limiting frequencies. If they pass including the rank condition, a Pauli algebra and its visible action are forced on that recurrent support. Every finite history on the limiting state then has the visible probabilities. A part of the system that only appears in a transient is outside this conclusion.

The mathematical ingredients include the [pathwise ergodic theorem of Kümmerer and Maassen](https://arxiv.org/abs/quant-ph/0406213). The proof below separates the existence of a history average from the stronger claim that **each** command restores it.

## 2. What a single tape samples

Let $\Lambda_s$ be the unread command, with $\Lambda_{s,a}$ its branches and with one dummy branch for a wait. Let $\Phi=\sum_s p_s\Lambda_s$. Write $\omega_k$ for the normalized state before step $k$, conditioned on the actual recorded past. Then

$$
\mathbb E[\omega_{k+1}\mid\text{past}]=\Phi(\omega_k).
$$

The averages of the bounded matrix martingale differences tend to zero almost surely, by applying the bounded-difference tail inequality coordinate by coordinate and summing the tails. Telescoping shows that any cluster point of the time averages of $\omega_k$ is fixed by $\Phi$.

For any fixed observable of the dual channel, its expectation in $\omega_k$ is a bounded martingale and converges almost surely. A finite basis of these observables separates stationary states. Indeed the differences invisible to them form the range of $I-\Phi$. A fixed vector in that range must vanish, since if $x=y-\Phi y$ is fixed, $n x=y-\Phi^n y$ remains bounded. Powers are bounded by trace norm contraction on Hermitian inputs. Hence all cluster points coincide. Denote the limit by $\rho_\infty$.

For a word of length $\ell$ with specified commands and outcomes, its conditional probability from the past is

```math
\left(\prod_j p_{s_j}\right)
\mathrm{Tr}(\Lambda_{s_\ell,a_\ell}\cdots\Lambda_{s_1,a_1}\,\omega_k).
```

Subtract this from the occurrence indicator. In each residue class of starting positions modulo $\ell$ the resulting bounded differences obey the martingale strong law because successive words do not overlap within that class. Recombine the classes and divide by the command-word frequency, which converges to the positive product above. This proves the frequency claim. Countably many words can be covered simultaneously. Continuity then extends specified finite wait strings from dense durations. There is no uniform finite recovery rate implicit in this step.

## 3. From invariance of a mixture to invariance under every choice

Let $\rho_k=\mathbb E\omega_k$, and let $`\rho_*=\mathbb E\rho_\infty`$ be its Cesàro limit. Averaging preserves stationarity under $\Phi$. For a specified probe the probability of a repeat failure is linear in the incoming state. Thus every such failure probability is zero at $`\rho_*`$. The conditional states for the first answer have orthogonal support, each in a unit-probability eigenspace of the corresponding effect.

At step $k$ put
$$
\chi_k=S(\Phi\rho_k)-\sum_s p_s S(\Lambda_s\rho_k).
$$
This is nonnegative. By the output accounting in [Price](Price.md) and the unitary waits,
$$
0\le\chi_k\le S(\rho_{k+1})-S(\rho_k)+b_k+
 \sum_{s\ \mathrm{probe}}p_s h_2(e_{ks}).
$$
Here $b_k$ is the mean auxiliary entropy increase and $e_{ks}$ the hypothetical repeat error starting from $\rho_k$. The latter is accessible by sampling adjacent equal commands. Entropy of the carrier is bounded, and binary entropy is concave and bounded. By both resource hypotheses the mean of $\chi_k$ tends to zero. The countable case uses the uniform binary entropy bound to truncate the tails.

For a state $\rho$ this information is $\chi(\rho)=\sum_s p_s D(\Lambda_s\rho\Vert\Phi\rho)$. It is convex by joint convexity of relative entropy, and continuous in finite dimension by the entropy expression with bounded tails. Hence $`\chi(\rho_*)=0`$. Every command of positive probability satisfies $`\Lambda_s\rho_*=\rho_*`$. This is stronger than invariance under random mixing. For background on relative entropy see [the monotonicity and convexity results](https://arxiv.org/abs/0906.4755). In the special case with unital unread maps the same conclusion for fixed states also follows from strict concavity of entropy and the nondecrease of entropy under each map.

## 4. Why this holds on the actual history

Almost surely the support of $\rho_\infty$ lies in that of its mean $`\rho_*`$. Apply this first to the projection onto the kernel of $`\rho_*`$ and use positivity. For a realization $\eta=\rho_\infty$, all relative entropies below are therefore finite. Write $\eta_s=\Lambda_s\eta$. Then

```math
D(\eta\Vert\rho_*)+\sum_s p_s D(\eta_s\Vert\eta)
=\sum_s p_s D(\eta_s\Vert\rho_*)
\le D(\eta\Vert\rho_*).
```

The equality follows by expansion and $\sum p_s\eta_s=\eta$. The inequality is data processing under each $\Lambda_s$ since each preserves $`\rho_*`$. Every middle summand vanishes. Thus all commands fix $\eta$.

Each branch maps its support into that same support. Indeed the positive branch outputs sum to $\eta$, and $\eta$ fills its support. The repeat failures at $\eta$ are also zero since the nonnegative probabilities vanish in the ensemble mean. Thus the common faithful state and repeatability used by R391 hold on this reduced system. The support need not reduce every Kraus operator on the original system. Invariance is enough for forward branch probabilities. A wait is unitary, so invariance under the dense waits also reduces their generator.

## 5. A finite correction and a failure

There is a finite expectation bound even without exact repeatability. With $\nu_N=N^{-1}\sum_{k=1}^N\rho_k$, define

$$
\delta_N=\frac{\log d-S(\rho_1)}{N}+\bar b
 +\sum_{s\ \mathrm{probe}}p_s h_2(\bar e_s).
$$

By convexity $\chi(\nu_N)\le\delta_N$. Quantum Pinsker in nats, followed by telescoping $\Phi\nu_N-\nu_N$, gives

```math
\|\Lambda_s\nu_N-\nu_N\|_1\le\sqrt{2\delta_N/p_s}+2/N .
```

Rare choices are expensive to calibrate. This inequality concerns an averaged state. It does not restore low-weight hidden sectors with uniform accuracy. The [finite test](Tail.md) uses different hypotheses to treat a finite individual tape.

A time average can otherwise be misleading. Take the two-copy imitation in [Price](Price.md). Give its two probes equal probability and omit waits. Its stationary state is the mean of the two equal-sign mixtures along the X and Z axes. Each probe replaces it by a different mixture. The random command preserves the mean. **Every immediate repeat is perfect.** In stationarity each unread command nevertheless decreases the carrier entropy by half a bit. This is where the extra resource assumption enters. The [example calculation](history.txt) also includes one device with two persistent sectors. Different tapes from it have genuinely different limiting frequencies despite the same initial ensemble.

The programme still owes an explanation for the supply of independent choices and for the physical control of waits. On an arbitrarily long tape the observer needs a growing record store or an additional erasure budget. The result identifies what one finite carrier can sustain given those resources. It does not derive an observer or these supplies from the comparison law alone.
