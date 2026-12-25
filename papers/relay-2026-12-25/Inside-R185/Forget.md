# Can an unused preparation label change the prediction?

**Daniel John Murray · Bounded Observer · R185 · A selection theorem**

[Guide](README.md) · [Two prescriptions](Main.md) · [Explicit matter](Return.md) · [Numerical certificate](certificate.py) · [Transcript](certificate.txt)

An observer can see the state of an apparatus while missing the notebook that says how it was prepared. Does the timing law require access to that notebook?

This question takes us one step upstream of assuming a linear quantum generator. We keep ordinary finite quantum states and measurement probabilities. We derive the form of free evolution on a calibrated energy basis from consistency of forgetting, reversibility and the availability of sufficiently rich clock comparisons. The result exposes how a mean-source prescription can escape the conclusion.

## 1. Physical hypotheses

For a free interval between two specified volume readings assume the following.

1. The operational state at the first reading is a density operator on a finite-dimensional space. Ordinary mixing of preparations uses their probabilities. Born probabilities and an informationally complete set of final measurements are available in principle.
2. A classical label registers which preparation occurred. Discarding a dynamically inert label before or after evolution gives identical statistics. The volume crossing is reached with certainty, or with equal independently guaranteed sampling for every component. There is no state-dependent selection of trials.
3. Free evolution between the readings is reversible on the whole state space, varies continuously from the identity and preserves the populations in a specified orthonormal basis for every input. Evolution composes on successive intervals.

The first assumption says what the observer can treat as a complete state. The second is an operational requirement on what it means for the label to be irrelevant. Neither follows just from finite memory. A source that responds to individual preparation records could require a richer state than the reduced density operator. An apparatus measuring different energy components with different arrival chances also needs the unnormalized probabilities retained.

## 2. From forgetting to phases

**Theorem.** On every such interval there is a diagonal unitary $U$, unique up to a common phase, with output $U\rho U^\dagger$.

Let $\Phi$ be the operational map. Discarding a binary preparation label gives
$$
 \Phi(t\rho+(1-t)\sigma)=t\Phi(\rho)+(1-t)\Phi(\sigma),\quad 0\le t\le1.
$$
This is equality of matrices because all tested probabilities agree. Hence the map is affine. It has a unique affine extension to trace-one Hermitian matrices since states contain a relative open ball about the maximally mixed state. Equivalently, any affine dependence between states splits into two equal convex combinations by moving negative coefficients to the other side and normalizing.

For each pair of labels $i,j$ the two-dimensional face of states supported on just that pair maps onto itself. Indeed populations are fixed and positivity makes every row of zero diagonal vanish. Given the two populations $p,1-p$ the coherence fills the disk $|z|\le\sqrt{p(1-p)}$. Each basis projector is fixed, and so is each diagonal mixture. On this disk the affine map is therefore a real linear map fixing zero. It carries the disk onto itself by reversibility, so it is orthogonal. Reflection is impossible on a continuous path of such maps starting at the identity. Thus the coherence is multiplied by a unit complex number $c_{ij}$, the same at every interior population by the affine extension.

The diagonal projectors and the two real coherence directions on each pair span the trace-one affine space. Hence on a general state every entry changes by the corresponding factor, with $c_{ii}=1$ and $c_{ji}=\overline{c_{ij}}$. Positivity on the equal superposition of any three labels gives
$$
 0\le 2\mathrm{Re}(c_{ij}c_{jk}c_{ki})-2 .
$$
Each product has modulus one, so it equals one. Fixing a reference label 0 gives $c_{ij}=c_{i0}\overline{c_{j0}}$. These phases on the diagonal of $U$ prove the theorem. In dimension two the same conclusion requires no triple. The ratios leave only the common phase undetermined.

This proof is a restricted case of the structure of reversible quantum state maps. Its purpose here is to exhibit the places where pairs, triples and ignored labels enter the physics. If reversibility is dropped a dephasing channel already satisfies the other properties. If basis populations are left free, a generic unitary need not have this diagonal form.

## 3. What makes the law a function of energy?

Assume the pair phase can be differentiated on short scale intervals, using the continuous lift through zero. Set $`c_{ij}=1-i\,d_a(i,j)\,da/\hbar+o(da)`$. Triple consistency implies
$$
 d_a(i,k)=d_a(i,j)+d_a(j,k).
$$
This gives a potential on a **fixed apparatus**. To identify one universal function, require also that a pair's rate is the same when embedded in any allowed comparison containing the same two total energies, that equal energies have zero difference and that each pair can be compared in a triple with the same reference energy throughout the interval. Then, with $`m_*`$ a reference energy in that connected interval, $`h_a(m)=d_a(m,m_*)`$ gives $d_a(m,n)=h_a(m)-h_a(n)$. The integral of the calibrated weak-gap rate in [Main §2](Main.md) now gives

```math
 d_a(m,n)=2\sqrt{a/\alpha}\,(\sqrt m-\sqrt n).
```

Together with concatenation, this selects the reduced branch in the free commuting model. No linear map on pure amplitudes was needed as a separate dynamical premise.

Embedding the **same total energies** is weaker than saying a spectator of energy $s$ is irrelevant when it changes both totals by $s$. The latter forces $h_a(m+s)-h_a(n+s)=h_a(m)-h_a(n)$ for all available translations. If all sufficiently small real shifts are available whenever the arguments stay in the interval, this makes the continuous potential affine. The increments are then locally additive in the shift, so continuity makes them linear, and chaining gives the result on the interval. One nonzero shift alone would allow a periodic correction. Equation (1) of Main conflicts with that stronger requirement. An energy-carrying spectator is a source in the assumed constraint.

There is a short stability test. If one can form an ordered chain from $n$ to $m$ with mesh at most $\delta$ and all small pair rates differ from the predicted integrated gaps by at most $\epsilon$ times the gap length, exact composition bounds the total error by $\epsilon|m-n|$ independently of the number of pieces. A fixed absolute tolerance per pair instead accumulates. Pairwise agreement in disconnected energy ranges says nothing about the missing comparisons.

## 4. An explicit failure of forgetting

Use the free two-register model of [Return](Return.md) on $1\le a\le2$. Fix the second bit at zero. On the first bit compare two hidden ensembles. One uses the two basis states with equal probability. The other uses the orthogonal pair
$$
 \psi_+=\sqrt{3/4}|0\rangle+\sqrt{1/4}|1\rangle,\qquad
 \psi_-=\sqrt{1/4}|0\rangle-\sqrt{3/4}|1\rangle
$$
with equal probability. Both prepare exactly $I/2$ on the bit, with the same sharp launch energy and expanding momentum.

In the mean-source calculation applied to each pure preparation, the state with population $p$ at one acquires relative phase $-L_p$ with

```math
 L_p=\lambda\int_1^2 \frac{d(a)}{2\sqrt{q_0(a)+p\,d(a)}}\,da .
```

Here $q_0,d,\lambda$ are those in Return. Populations are constant. The first ensemble keeps zero coherence. The second has a final trace distance from $I/2$ of
$$
 \frac{\sqrt3}{4}\left|\sin\left(\frac{L_{1/4}-L_{3/4}}2\right)\right|>0.30 .
$$
The bound follows from the [certified phase intervals](certificate.txt). A single calibrated Pauli $Y$ measurement suffices to see a difference in expectation greater than 0.58 in magnitude. The reduced linear rule instead gives zero difference for every measurement.

**What could retain the label?** At launch, $d(1)=0$ but $d'(1)=-1$. For population $p$ the difference from the basis-zero mean energy is $`gp\,d(a)/a`$. Differentiating at fixed populations with respect to the physical volume gives a difference of mean pressures

```math
 P_p(1)-P_0(1)=-\left.\frac{1}{3Va^2}\frac{d}{da}\left(\frac{gp\,d(a)}{a}\right)\right|_{a=1}=\frac{gp}{3V}.
```

The ensemble averages of that pressure coincide. A classical source tracking the individual pure preparations would see different distributions of pressure. A genuine acceleration or pressure record of this kind would defeat the premise of operational equivalence. In ordinary density-matrix quantum mechanics a single measurement of the pressure operator is governed by the same mixed state for both recipes. Its outcome is not an oracle for the mean pressure of a hidden pure state.

This is an inconsistency **if** both recipes are required to describe the same state and the mean equation is applied separately to every retained label. Applying the mean equation only to the unconditional matrix gives a different prescription. A theory with additional classical source records can deny that forgetting them preserves all relevant data. Neither possibility is excluded by boundedness. This calculation does not propose a signalling protocol. It identifies a point at which a choice about the state of the observer and the physical relevance of its record changes a quantitative prediction.

For the established relation between mixing, signalling assumptions and linear quantum dynamics see [Simon, Bužek and Gisin](https://arxiv.org/abs/quant-ph/0102125). Our proof starts directly with the stipulated operational equivalence of discarded labels and adds population preservation and reversible free evolution. The physical issue in this model is whether the gravitational source respects that equivalence.
