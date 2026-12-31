# The price of reading a repair at an unknown time

**Daniel John Murray · Bounded Observer R542 · Finite autonomous clock**

[Static repair bound](Modes.md) · [24 Hamiltonians](autonomous.py) · [Transcript](autonomous.txt)

The matched triangle can keep the old list with probability $(3+2\sqrt2)/9$ after repairing its count. If an observer arrives at an unknown time and looks for a ready flag, can a fixed Hamiltonian supply this same guarantee? The answer depends on the spread of its interaction energies.

## Conditions

Use the matched R541 triangle in [Relation](Relation.md) with energy unit $\lambda$. Fix the evidence. Use a finite work store, initially in a pure energy-zero blank with nonnegative energies. The device evolves under $H=H_0+V$, where $H_0$ is the free counter plus store and $[V,H_0]=0$. The price $B$ is the largest minus smallest eigenvalue of $V$, **including** shifts common within individual free energy blocks.

The ready projector $R$ is the good offset times a work flag commuting with work energy. It excludes the blank. Let $n\ge2$. For every wrong launch, readiness must be certain at times $\Delta,2\Delta,\ldots,(n-1)\Delta$ with no earlier measurement. These are counterfactual reads on fresh runs. A ready flag certifies a corrected count. The good blank evolves freely in the construction.

For each definite wrong offset, require the same positive long-time mean readiness $p$ for all three initial energy modes. This is an extra fairness condition, stronger than equal readiness for sharp positions. Use continuous time with average $\lim_{T\to\infty}T^{-1}\int_0^T dt$. Conditional site retention is the average joint probability of readiness and the original site, divided by mean readiness. This score presumes an actual site read at arrival. Individual site measurements need access to the prescribed site basis.

## Sharp bounds

If conditional retention is at least $(3+2\sqrt2)/9$ for every starting site and wrong offset, then

$$
 \boxed{B\ge5\lambda+\frac{2\pi\hbar(n-1)}{n\Delta}},
 \qquad
 \boxed{\dim W\ge1+4(n-1)}.
$$

The same device can attain both. The extra $5\lambda$ pays for overlap of two frequency ranges. A sample taken only at planned ticks can miss that cost.

**Step 1. What equality forces.** Use units of $\lambda$ in the mode labels. Fix one wrong offset. At a ready read, input $-2$ can only reach $-3$ with deposit 1, and $-1$ only $-3$ with deposit 2. Call their work vectors $u(t),v(t)$. Input 3 can reach $2,1,-3$ with deposits $1,2,6$, giving vectors $x(t),y(t),z(t)$. Use the inner product of work-valued functions obtained by time averaging and dividing by $p$. Finite exponentials at different full energies are orthogonal in this inner product. The two low rows each have norm one and $`\|x\|^2+\|y\|^2+\|z\|^2=1`$.

As in [Modes](Modes.md), equal deposits here have equal Fourier shifts. For each site the conditional success $P$ obeys

$$
 9P=3+2\mathrm{Re}(\langle u,x\rangle+\langle v,y\rangle),
$$

```math
 3+2\sqrt2-9P=\sqrt2\left(\|x-u/\sqrt2\|^2+\|y-v/\sqrt2\|^2+\|z\|^2\right).
```

Thus every frequency in $u$ must occur in $x$ with the prescribed amplitude ratio. Free evolution alone can spoil equality even with perfect ticks.

**Step 2. Every occupied launch frequency counts.** Let $\psi$ be the $-2$ launch, $\Pi_E$ a spectral projection of the full Hamiltonian and $U(t)=\exp(-itH/\hbar)$. Because $RU(\Delta)\psi=U(\Delta)\psi$,

```math
 |\langle R\Pi_E\psi,U(\Delta)\psi\rangle|=\|\Pi_E\psi\|^2 .
```

Hence every occupied $E$ contributes to $u$. By step 1 it contributes to the top launch too. Since the free energies are $-2\lambda$ and $3\lambda$, both $E+2\lambda$ and $E-3\lambda$ are eigenvalues of $V$. If the low launch uses a full energy range of width $D$, we have $B\ge5\lambda+D$.

**Step 3. Consecutive ticks require width.** The launch is perpendicular to the ready space. Its first $n-1$ return amplitudes vanish, so the $n$ translates starting at zero are orthonormal. The launch spectral probabilities on phases $E\Delta/\hbar$ modulo $2\pi$ have vanishing moments 1 through $n-1$. Their shortest containing arc has length at least $2\pi(n-1)/n$.

For a proof, if a larger gap than $2\pi/n$ were empty, center it at zero and use

$$
 (\cos t-\cos(\pi/n))
 \left|\sum_{j=0}^{n-2}\sin((j+1)\pi/n)e^{ijt}\right|^2 .
$$

The uniform mean is zero by the sine recurrence with zero endpoints. The degree is $n-1$, so the spectral mean must also vanish. On the proposed support the expression is negative except at the at most $n-2$ zeros of the polynomial in the modulus. At least $n$ distinct phases are required for the orthogonal translates. This is impossible. Consequently $D\ge2\pi\hbar(n-1)/(n\Delta)$. This part is related to spectral width bounds for orthogonal evolution, including [Margolus](https://arxiv.org/abs/2111.00297).

For each low energy the $n-1$ ready translates for each of two wrong offsets are mutually orthogonal. Orthogonality across different offsets at unequal ticks follows by taking the time difference, since all launches are perpendicular to the ready space. Their good counter mode is fixed. The store therefore needs $2(n-1)$ states at each of deposits 1 and 2 plus the blank.

## Construction

For each wrong offset and energy make an orthonormal chain of $n$ states. Start at the blank launch. At stage $\ell=1,\ldots,n-1$ use work labels $|1,b,\ell\rangle$ and $|2,b,\ell\rangle$, where $b$ denotes the offset and the first entry denotes the deposit. Map $-2,-1$ to good $-3$ with their respective labels. Map 3 to an equal positive superposition of good 2 with the first label and good 1 with the second. The chains are orthogonal, each with one free energy $e\lambda$.

On each chain give the full Hamiltonian a common Fourier eigenbasis with eigenvalues

$$
 \lambda/2+\frac{2\pi\hbar}{n\Delta}\left(k-\frac{n-1}{2}\right),
 \quad k=0,\ldots,n-1.
$$

Choose the Fourier sign for a forward step. The interaction subtracts $e\lambda$ on that chain, and is zero on the complement. It commutes with $H_0$ and has exactly the stated width. At each tick the stage advances up to a phase. At every age with nonzero ready probability the normalized retention has the optimal value, since all chains have identical time amplitudes. Mean readiness is $(n-1)/n$. The launch returns after $n\Delta$ up to phase. If blank good states must literally be fixed, add a further common $\lambda/2$ shift to the active chains and cancel the free energy on blank good states. The resulting interaction interval still contains these corrections and has unchanged width.

**Control.** Set $\Delta=2\pi\hbar/\lambda$. Apply only the centered Fourier generator as the interaction, leaving the free launch energies in the full generator. Its width is just $2\pi\hbar(n-1)/(n\Delta)$. Every scheduled tick passes. At an unknown continuous age the separate frequency bands have no overlap, giving $1/3$ retention conditional on readiness. The [matrix checks](autonomous.txt) cover both designs, both orientations and $n=2$ through 7, plus the trigonometric identities through 80.

The device is reversible. No indefinitely stable store, externally free sharp-site read, fundamental law for the interaction or spatially local implementation follows from these bounds.
