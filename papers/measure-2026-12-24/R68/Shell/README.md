# An energy-conserving contact and the question it cannot answer

**R68 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Original pointer](../Record/README.md) · [Geometry](../Meeting/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Shell.lean) · [Compiler](Lean-log.txt)

**Challenge.** In the earlier contact the outgoing momentum pays for the mean change in internal energy. Can a unitary perform a comparably accurate decision and preserve both carriers' rest-energy distributions exactly?

Yes, if the contact is allowed to use the spectral structure of the actual free Hamiltonians. We give an explicit operator with two bounded energy stores on each carrier. A short impossibility theorem explains the price. The completed experiment can work even with zero flight time. It distinguishes the Hamiltonians through the calibrated apparatus. It cannot establish that the record measured an interval spent travelling.

## 1. What exact conservation removes

Let $V_K(\tau_A,\tau_B)$ be the free proper-time evolution, including all stores carried on the trip. Let $D_K$ be a readout unitary commuting with both free energies in the spectral sense, and $P_k$ a stable output projector, so $P_k V_K=V_K P_k$. Then for any launch output $\psi_K$

```math
 \|P_k D_K V_K\psi_K\|^2=\|P_k D_K\psi_K\|^2 .
```

This concerns the probabilities given the encounter. Whether an encounter occurs still depends on the geometry. Conservation of the **sum** of two energies alone would imply invariance under a common time shift. The stronger separate commutations remove both proper times.

Suppose in addition the launch output and the readout map are common across all three laws in one identified state space. The answer distribution is the same for every law, and at least one error is at least $2/3$. More quantitatively let $x$ be a normalized common input, $U$ a candidate common readout, and let each actual correct-output amplitude norm be at least $\sqrt{1-p}$. Some $`\|P_k Ux\|\le1/\sqrt3`$. At least one of the three actual final vectors must differ from $V_K Ux$ by norm at least
$$
 \sqrt{1-p}-1/\sqrt3.
$$
For $p=7.53\times10^{-8}$ this exceeds $0.4226$. The difference can reside in a prepared state, a law-dependent contact, or a failure of commutation. Accuracy alone does not identify its origin.

## 2. An explicit completion on every energy sector

Use [the three-label code](../Record/README.md). For each carrier and each of launch and read, add a fresh energy store with Hilbert space $L^2([0,\mu/4],db)$ and Hamiltonian $B=b$. Its real input $h_0$ is the normalized first Dirichlet sine on $[\mu/16,3\mu/16]$ extended by zero. Its mean energy is $\mu/8$ and $`\|h_0'\|=8\pi/\mu`$. Use $h_\lambda(b)=e^{i\lambda b}h_0(b)$ with $\lambda=0$ for the launch stores and $\lambda=0.68L$ for the read stores on both carriers. This fixed reference is independent of $K$. Subtract $\mu/4$ from each previous bare mass to keep the same total means. Both bare masses remain positive. Two degenerate flags track failure, one for each contact.

Let $U$ be the intended finite code operation, either the launch unitary or the Fourier copy. During each contact include only that contact's stores in the following construction. Other stores are spectators. First extend the energy coordinates to $\mathbb R$ for the calculation. For the spectral value $e$ of the local clock Hamiltonian $H_i$, translate its store by $e$, using $T_e h(b)=h(b-e)$. The tensor product $W$ of these controlled translations obeys $W^\dagger B_i W=H_i+B_i$. Thus $\widetilde U=W^\dagger U W$ conserves each local $H_i+B_i$. In components a transition $e\to f$ pays the store shift $e-f$.

Project to the physical store bands with $\Pi$ and take $C=\Pi\widetilde U\Pi$ restricted to their range. This contraction still commutes with the energy projectors. On the physical space with a flag use

```math
 D_K=\begin{pmatrix}
 C&-(I-CC^\dagger)^{1/2}\\
 (I-C^\dagger C)^{1/2}&C^\dagger
 \end{pmatrix}.
```

The diagonal blocks of $D_K^\dagger D_K$ are the identity. The off-diagonal terms vanish because $C$ intertwines continuous functions of $C^\dagger C$ and $CC^\dagger$, first for powers and then by uniform polynomial approximation. The same holds for $D_KD_K^\dagger$. The failure sector retains any rejected amplitude and the entire unitary preserves both energy distributions. All blocks preserve total vector charge on the code. Keep the launch flag untouched at readout. Count either failure as an error.

There is no negative physical store energy. The extension is only a way to specify the contraction. Equivalently, at given total energies $b_i+e_i$ compress $U$ to the allowed internal spectral intervals, then complete it with the displayed flag. **This is an ideal spectral interaction.** The formula is uniform in $K$, but its realization depends on the spectral projectors of $H_i(K)$. No local finite-duration Hamiltonian for implementing that operation has yet been supplied.

## 3. Why the reference matters

For a normalized packet $\psi$ and a central energy $c_i$, the unitary translation estimate is

```math
 \|(T_{e}-T_{c_i})h_\lambda
       -(e^{-i\lambda(e-c_i)}-1)T_{c_i} h_\lambda\|
 \le |e-c_i|\,8\pi/\mu .
```

It follows directly by taking out the phase and translating the real envelope. Integrating against the spectral measure, then telescoping over the two stores, replaces $W$ by fixed store translations and the internal rotation $\exp(-i\lambda\sum_i(H_i-c_i))$. The inverse contributes the opposite rotation. The scalar phases cancel. Consequently on these incoming stores the effective operation approximates

```math
 V_K(-\lambda,-\lambda)\,U\,V_K(\lambda,\lambda)
```

with norm error at most $8\pi/\mu$ times the sum of the two input and two output energy deviations $`\|(H_i-c_i)\psi\|`$ for the comparison packets. For the inverse step apply the same estimate to the intended output before translating back. The error controls the full extended vector, including leakage beyond the physical bands.

At launch take the original negative-support packet. At read, conservation permits evaluating the probability at zero actual flight time. Use the forward rotation just described. Each forward packet differs by at most $\epsilon$ from its translated comparison at $0.68L$ by the [record estimate](../Record/README.md). The two-packet error is at most $2\epsilon$. Both translated supports lie strictly beyond the interaction. There $U$ mixes components with the same constant potential and zero connection. For the inverse estimate use this translated comparison after $U$ and undo the free rotation exactly. There is no second packet approximation. The reverse free rotation preserves the pointer statistics.

With $c_i=(k^2+h^2 Q^2)/(2Ih^2)$, each required deviation divided by $\mu$ is bounded by
$$
 s=\frac{2k(3\pi/\sqrt5)+9\pi^2+0.07h^2 Q^2}{2P^2h^2}<1.963\times10^{-9}.
$$
This follows by differentiating the modulated real envelope twice. The estimates apply on incoming and outgoing translated supports at read and on the initial support at launch. Hence the store error per contact is at most $d=32\pi s<1.974\times10^{-7}$.

## 4. Probability including rejected transfers

The launch success vector differs from the ideal unnormalized comparison by at most $d$ and the rejected launch probability is at most $d^2$. At read the squared norm outside the correct pointer **and** allowed energy bands, meaning the complement of their joint success projector, is precisely the wrong or flagged weight. Indeed the compression preserves the allowed component and the flag receives the norm lost to the complement. Apply the triangle inequality to the extended vector, adding the launch success error, read store error, packet error and the completed phase error $\eta=1.24\times10^{-8}$. The latter is a vector norm bound by $|e^{ij\Delta}-1|\le|\Delta|$. Thus
$$
 \boxed{\quad P_{\rm fail}\le d^2+(2d+2\epsilon+\eta)^2<7.53\times10^{-8}.\quad}
$$
Both contacts preserve the complete local total rest-energy distributions, even without conditioning on the flags. The same expectation-sourced classical streams and geometry therefore continue unchanged. Gravitational coupling to the individual energy components remains outside the model.

The [companion test](check.py) also constructs finite energy-sector matrices. Varying the flight time leaves the outcome unchanged. Changing the reference at fixed hardware alters it. The small test illustrates the mechanism independently of the large packet estimate. [Lean](Shell.lean) verifies the invariance logic, lower bounds and scalar accounting. The spectral and continuum analysis is a written proof.

A genuine flight-dependent test now has a precise requirement. Vary the route at fixed preparation and contact hardware. An observed change of the stable pointer distribution would rule out the two separate commutations in this closed description, assuming the same incoming state and no other interactions. An exchange conserving only the total energy can retain a difference of proper times. [The shared-excitation model](../Ages/README.md) and [its orbital propagation](../Flight/README.md) address this possibility.
