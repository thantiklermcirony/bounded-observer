# Opposite energy responses behind the same clock readings

**Daniel John Murray · The Bounded Observer · R322 · Mathematical construction for review**

[Guide](README.md) · [Try the clock](index.html) · [Hamiltonian](Reserve.md) · [Formal algebra](Hidden.lean) · [Replay](alias.py) · [Results](alias.txt)

Two models with identical energies in every homogeneous configuration can have opposite responses to a spatial variation. In the family below their **complete time evolution at a specified clock interval** also agrees, including the phase. No sequence of interventions confined to those ticks can decide which model is present. Either of two small changes in the experimental rules allows perfect discrimination with one ideal trial. One of them leaves the clock untouched.

The underlying ambiguity of recovering a continuous generator from its sampled exponential is known as [system aliasing](https://arxiv.org/abs/1605.06973). Here we exhibit it inside a passive, number-conserving example with a fixed energy calibration. We give a condition under which it cannot hide a difference of ground energies. The spatial source in this example is prescribed. The sign refers to a response of the model's energy, not the sign of gravity in nature.

## 1. What the observer can do

Use the [16-state bond](Reserve.md) with unit lapse and no mixed contact term. Three fermionic orbitals $a,b,r$ are accompanied by an independent two-level variable of energy 2 when occupied. Use the same occupation basis for both models. Compare coupling $\beta_A=0$ with $\beta_B=3/\sqrt2$. When the two ends have the same squeeze $q$, the Hamiltonians coincide for any $q$, with common ground energy $-\sqrt{1+2q^2}$. With opposite squeezes $-q,q$ the one-particle matrix and spectator are

```math
 h_\beta=\begin{pmatrix}-1&0&\beta q\\0&1&0\\\beta q&0&2\end{pmatrix},
 \qquad H_\beta=c^\dagger h_\beta c+2n_s.
```

Reversing the ends changes the sign of the coupling. The comparison uses exactly the same subtraction in both models, the mean of the two endpoint homogeneous ground energies. The measured time evolution uses $H_\beta$ itself.

Fix an integer $m\ge2$ and put
$$
 n=2m^2-1,\qquad q=2m/n,\qquad T=2\pi n/3.
$$
The parameter $n$ is odd. The controls may set either endpoint to either sign of this one amplitude. All these configurations are held for a whole tick, or an integer number of ticks. An experiment starts from a common preparation. Between ticks arbitrary **common** controls, joint measurements, memory updates and choices of the next signs are permitted. They may use the entire 16-state space and an auxiliary system. There is no direct energy meter, continuous coupling to a probe while a tick runs, free preparation of the unknown perturbed ground state or reading of a switching bill. Those would supply additional experiments. The mathematical example specifies the clock and these access rules externally.

## 2. Exact equality of the operations

On a bond with opposite signs, the additional coupling has square
$$
 v^2=(\beta_B q)^2=\frac{9(n+1)}{n^2}
 =\frac3n(3+\frac3n).
$$
The two eigenvalues on the $a,r$ plane in model B are $-1-3/n$ and $2+3/n$. In model A they are $-1,2$. There is exactly one negative orbital in each model and the full ground state is unique. The companion is empty in that state. Because $\sqrt{1+2q^2}=1+2/n$, the calibrated energies per changed bond are
$$
 E_A^{\rm cal}=+2/n,\qquad E_B^{\rm cal}=-1/n.
$$

Yet the two unitaries agree at $T$. The difference 3 between the two original orbitals times $T$ is $2\pi n$. Each additional eigenvalue shift times $T$ is $\pm2\pi$. Both one-particle propagators on the plane are the same scalar $e^{iT}$ times the identity, independently of the eigenvectors. The remaining orbital and companion are identical. Taking exterior powers gives equality on every particle-number sector and on the entire 16-state space. Equal-sign endpoints have identical Hamiltonians from the start. Independent bonds therefore agree on **every binary spatial arrangement**. Their total calibrated ground energies are the displayed values multiplied by the number of changed bonds.

The equality includes phase, so even coherent control of the choice of sign configuration leaves the controlled tick operators identical. Induction on successive interventions gives identical output states and record probabilities for all allowed protocols. For equal priors the best possible classification probability is $1/2$, regardless of the amount of memory or the number of complete ticks. This is an explicit case of zero operational distance.

## 3. Two experiments that separate the models exactly

Use one known opposite-sign bond. Prepare a single particle in the superposition $`\sqrt p\,|a\rangle+\sqrt{1-p}\,|b\rangle`$ with the companion empty. After the chosen interval project onto the known output that A would give. A always passes. The following choices make B fail with probability one. The comparison only needs an internal orbital phase, with no superposition of different particle numbers.

**Half a tick at the original amplitude.** Put $p=(n+2)/(2(n+1))$. The probability that $a$ lies in the lower eigenvector of the coupled plane is $(n+1)/(n+2)$ by diagonalizing the two-by-two matrix. Relative to the uncoupled $a$ phase, the lower and upper eigenvectors now acquire factors $-1,+1$ since $n$ is odd. The relative return amplitude on $a$ is $-n/(n+2)$. The spectator $b$ contributes one. The two output states therefore have overlap
$$
 (1-p)-p n/(n+2)=0.
$$

Even a population-only measurement has some power. Starting in $a$, the probability of finding $r$ after half a tick is zero in A and $4(n+1)/(n+2)^2$ in B. This vanishes as $n$ grows while the coherent discrimination remains exact in the ideal model.

**One whole tick with a smaller squeeze.** Keep the same models, the same detector basis and the same time $T$. Use $p=1/2$ and the new magnitude

```math
 q'=\sqrt{\frac{2n+1}{2n^2}}<q .
```

Now $v'^2=(3/(2n))(3+3/(2n))$. The two shifts are $\pm3/(2n)$ and give phases $-1$ relative to A after a tick. Both propagators are scalar on $a,r$, with opposite signs. The spectator $b$ is unchanged. The two equally weighted output states are orthogonal. The common homogeneous magnitude is now $1+1/n$, so the calibrated energies are still opposite, $+1/n$ and $-1/(2n)$.

At $m=2$ the original squeeze is $4/7$, the new one is $\sqrt{15/98}$ and the tick is $14\pi/3$. No extra spatial sites or extra evolution time were used in the second experiment. It requires a new calibrated amplitude and coherent control. An incoherent population measurement at this whole tick misses the relative sign again.

## 4. The boundary of the result

For two Hamiltonians let $g_i$ be normalized ground vectors, $E_i$ ground energies and $U_i(T)$ their full time evolutions. A single matrix element gives

```math
 \boxed{\|U_1(T)-U_2(T)\|\ge
 2|\sin(T(E_1-E_2)/2)|\,|\langle g_1,g_2\rangle|.}
```

Evaluate between $g_1$ on the left and $g_2$ on the right. The two eigenphases factor out. This operator bound uses a common phase convention. A physically observable global phase requires a reference, or an unchanged spectator as in the example. A sole unreferenced channel cannot measure an arbitrary additive constant of energy.

If full unitaries coincide and the two ground vectors overlap, then the energy difference must be an integer multiple of $2\pi/T$. If its magnitude is strictly less than one such interval it must vanish. In particular, for finite systems with the same nondegenerate flat ground state and energy, continuous Hamiltonians, and one **fixed** tick, equality of the full unitaries for all sufficiently small deformations forces the ground energies to agree there. The ground projections remain close to the common flat projection by the positive gap, and the energies are continuous. This argument does not require every excited phase to be resolved.

The example saturates the first wrap exactly. Taking $m$ large makes both amplitudes arbitrarily small, but the tick grows with $m$. In fact $q^2T$ tends to $4\pi/3$. The original protocol at fixed $m$ tests a discrete amplitude set. It would be incorrect to conclude that a fixed observer is blind on an open interval of small strains. If complete gates agree at **two** times of irrational ratio, they agree on the dense additive subgroup generated by those times, using products and inverses. Continuity then gives the same generator in finite dimension. This is an exact identifiability result without a uniform error guarantee for noisy samples.

**Timing error.** Near a full original tick the norm difference on the active plane is at most $|v||\delta t|$, by integrating the difference of two unitary evolutions for the extra time. This extends to the full block because the interaction $v(c_a^\dagger c_r+c_r^\dagger c_a)$ has norm $|v|$. A finite error repeated many times need not stay hidden. For the coherent tests the one-particle norm of either Hamiltonian is at most $17/7$. If just the evolution time errs by $|\delta t|\le0.04$ while the calibrated final projection is held fixed, the probability of an incorrect decision is bounded by $`(17\,\delta t/7)^2<0.01`$. This follows by bounding the change in the output vector and projecting onto the error subspace. Preparation noise, errors in the coupling, timing of controls and errors in the final projector require separate bounds.

**Work.** The common flat input $a$ is a ground state in A. On switching on model B's opposite-sign deformation at the original amplitude, that same input lies $3/n$ above its new ground energy. No reversible free switch into that unknown ground state was assumed. Supplying a physical switch with its own energy meter can defeat the equality of the restricted experiments. A model of the switch is a crucial next test for an observer living inside this system.

## 5. Reproducibility and scope

The [calculation](alias.py) checks energy and phase identities, diagonalizes the full blocks and tests complete gates, both coherent experiments, population transfer and offsets in time. The [formal statements](Hidden.lean) include the characteristic factors, calibrated signs, full-tick exponential identities, overlap bound, absence of a phase wrap under a strict bound, and cancellation of the coherent overlap. The link to many-body evolution and the operational argument are proofs on paper.

The two couplings were chosen to test identifiability. This model has no propagating gravitational field. It isolates the difference between knowing a reversible update over one clock interval and determining a physical Hamiltonian from that update. Even complete knowledge of the first can leave the second open under a stated restriction on interventions.
