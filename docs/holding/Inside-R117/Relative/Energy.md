[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R117/Relative/Energy.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# The full energy test for restoring an unknown encoded state

[Physical construction and repeatability theorem](README.md) · [Checks](../../../../papers/records-2026-12-25/Inside-R117/Relative/check.py)

An energy-preserving comparison can reveal information about total energy even if its two results leave the **mean** energy unchanged. Exact restoration with a returned clock is sensitive to every energy, including those missed by the mean test. The proof uses a finite time translation instead of just its derivative at zero.

## 1. Model and exact criterion

Work in finite dimensions. Write $Q=\sum_E E\Pi_E$ for the free Hamiltonian of all encoded carriers. Let $W$ be the encoding isometry. A measurement reports a classical flag $b$ and has one known linear operator $K_b$ for each result, with

$$
 [K_b,Q]=0,\qquad F_b=K_b^\dagger K_b,\qquad \sum_b F_b=I.
$$

The coherence between flags has become unavailable. The comparison acts on the carriers alone. The recovery is a channel covariant under simultaneous free time translation of its inputs and outputs. The flag is energy degenerate. The recovery may use a separate finite system $C$ with any Hamiltonian and initial state $\tau$, independent of the carriers. It must return the original encoded state and $\tau$ exactly and independently. Unobserved outputs may be discarded. Stationary auxiliaries and energy-conserving gates are permitted instances of this model. No measurement-dependent supply of new coherence is assumed.

**Criterion.** For exact restoration of every encoded state it is necessary and sufficient that nonnegative numbers $p_b$ exist satisfying

$$
 \boxed{ W^\dagger\Pi_E F_b W=p_b W^\dagger\Pi_E W\quad\text{for all }E,b .}
 \tag{1}
$$

This refines the scalar-compression condition for quantum error correction with a reported flag. The usual recovery criterion without time covariance is related to [Knill and Laflamme](https://arxiv.org/abs/quant-ph/9604034). A direct proof follows.

**Sufficiency.** For $p_b>0$, the maps $\Pi_E K_bW/\sqrt{p_b}$ and $\Pi_E W$ have identical Gram matrices by (1). The linear map identifying corresponding columns is well defined and isometric on their spans, even if the columns are dependent. Extend it to a unitary within the energy eigenspace. Taking the direct sum over $E$ gives $U_b$ commuting with $Q$ and satisfying $U_b K_b W=\sqrt{p_b} W$. Branches with zero probability vanish on the code. The controlled operation restores all coherences with any other system. No clock or coherent reference is needed.

## 2. Necessity via the time orbit

First the flag probabilities are independent of the logical input. Otherwise some $W^\dagger F_b W$ is nonscalar. The sum and difference of two orthogonal eigenvectors with different eigenvalues give an orthogonal normalized pair whose outputs in that same flag have nonzero inner product. They cannot be distinguished perfectly there, even with the same reference appended. Exact unconditional recovery would distinguish the two inputs perfectly. Equivalently, a successful discrimination effect must act as identity on one output support and annihilate the other. This is impossible for overlapping supports. Thus $W^\dagger F_bW=p_b I$.

For a unit encoded vector $\psi$ define

$$
 z(t)=\langle\psi|e^{-itQ}|\psi\rangle,\qquad
 z_b(t)=\langle\psi|F_b e^{-itQ}|\psi\rangle,\qquad
 \sum_b z_b(t)=z(t).
$$

For density matrices use the affinity $`A(\rho,\sigma)=\mathrm{tr}(\sqrt\rho\,\sqrt\sigma)`$. It multiplies under tensor products and cannot decrease under a channel, as shown below. For pure inputs it is the squared overlap. Compare the flagged output with its free time translate, including the reference and its corresponding translate $\tau_t$. Orthogonality of the flag blocks and commutation with $Q$ give affinity

$$
 A(\tau,\tau_t)\sum_{b:p_b>0}\frac{|z_b(t)|^2}{p_b}.
$$

Apply the recovery and discard everything except the carriers and returned reference. Covariance guarantees the translated input to the recovery gives the translated recovered output. This uses no assumption that the time-translated vector remains in the code. Exact return makes the affinity of the two outputs $A(\tau,\tau_t)|z(t)|^2$. The reference factor equals one at zero and stays positive on an interval around zero by continuity. Cancel it there. Monotonicity yields

$$
 0\ge \sum_{b:p_b>0}\frac{|z_b(t)|^2}{p_b}-|z(t)|^2
 =\sum_{b:p_b>0}\frac{|z_b(t)-p_b z(t)|^2}{p_b}\ge0.
 \tag{2}
$$

Hence $z_b(t)=p_b z(t)$ throughout that interval. Each side is a finite sum of distinct energy exponentials. Their coefficients agree by differentiating at zero through one less than the number of energies and using the invertible Vandermonde matrix. Varying the input and polarizing the Hermitian forms proves (1). Neither a pure reference nor a pure dilation of a returned mixed reference was assumed.

## 3. A self-contained affinity argument

For $t>0$ define

$$
 J_t(\rho,\sigma)=\inf_Y\left[
 \frac1t\mathrm{tr}((I-Y)^\dagger\rho(I-Y))
 +\mathrm{tr}(Y^\dagger Y\sigma)
 \right].
$$

Choose eigenbases $u_i,v_j$ of $\rho,\sigma$ with eigenvalues $r_i,s_j$. The minimization separates in the entries $\langle u_i|Y|v_j\rangle$. Completing each square gives

$$
 J_t=\sum_{i,j}\frac{r_i s_j}{r_i+t s_j}|\langle u_i|v_j\rangle|^2
$$

where a zero numerator contributes zero. Integrating $J_t$ against $dt/(\pi\sqrt t)$ gives $A(\rho,\sigma)$ because the scalar integral gives $\sqrt{r_i s_j}$ by substituting $t=(r_i/s_j)x^2$ for positive entries.

For a partial trace over an environment, restricting the original infimum to $Y=Y_{\rm kept}\otimes I_{\rm env}$ gives exactly the infimum on the reduced pair. Restriction can only increase the value. Integrating proves the desired inequality. Affinity is invariant under a common isometric embedding by the spectral definition. Every finite-dimensional channel is an isometry followed by a partial trace, using the column of Kraus operators with their indices written to the environment. This establishes monotonicity including rank-deficient states.

## 4. A signal missed by the mean

Let total energies be $0,1,2$ with a $k$-fold multiplicity at each. Encode the same logical vector in all three with amplitudes $1/2,1/\sqrt2,1/2$. Record whether the total energy is even, keeping the carriers. Each port has probability $1/2$ and the conditional mean energy is 1 in both. The initial variance also equals the average conditional variance. Yet the two conditional characteristic functions are $e^{-it}\cos t$ and $e^{-it}$. The right side of (2) is

$$
 \frac14(1-\cos t)^2 .
$$

The first obstruction occurs at order four in time. Ordinary record recovery without the symmetry restriction is possible. Exact covariant restoration with an exactly returned independent reference is impossible. For an injective monotone effect of total energy the conditional means already separate distinct energies. The stronger orbit test matters for nonmonotone settings and composite carriers.

## 5. Consequences and limits

Any known finite history with a single Kraus operator per reported branch and each step commuting with $Q$ is again a comparison of this form. The result does not require the operators at different steps to commute with one another. If some outputs within a branch are lost, scalar compression of the effect alone can fail to suffice. Consuming an external coherent source, returning it approximately or including it in the encoding changes the problem.
