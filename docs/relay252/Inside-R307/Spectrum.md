[Reading edition](../README.md) · [R307 overview](../R307.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R307/Spectrum.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R307/index.html)

# A sharp answer to the 90% question under a fixed spectrum

Daniel John Murray · R307 · 27 December 2026 UTC · [Guide](README.md) · [Matrix check](../../../papers/relay-2026-12-28/Inside-R307/spectrum.py) · [Log](../../../papers/relay-2026-12-28/Inside-R307/spectrum.txt)

For a pure state on held H (dimension h), new D (dimension d) and rest E, let the marginal of E have positive eigenvalues λ₁ ≥ ⋯ ≥ λᵣ. Feasibility requires r ≤ hd. Put h=qd+s with 0≤s<d, and pad the eigenvalue list by zeros. For the *raw squared Bell overlap* after arbitrary decoding of H,

**F ≤ λ₁+⋯+λ_q + (s/d) λ_(q+1).**

This is exact as a maximum over states with that rest spectrum and all decoders. It is only an upper bound for a specified state. It does not apply to normalized mutual information as if that were Bell overlap.

Proof. Dilate the decoder to an isometry H → D'J where D' has dimension d. Its image has projection P of rank h. In the Schmidt decomposition against E the orthonormal left vectors u_i all lie in D ⊗ range P. Write B for the Bell projector on D D' tensored with identity on J. Then F = Σ λ_i b_i where b_i = ⟨u_i,Bu_i⟩ lies between zero and one. Their sum is ≤ Tr[B(I_D ⊗ P)] = h/d since the Bell marginal is I/d. Fill the largest weights first.

Sharpness. In D'J take q full d-slot groups labelled by separate j, and optionally s slots for one more j. For the largest q eigenvalues use Bell vectors tensored with the successive group labels. In the last partial group use the normalized sum of the s matching pairs. Its squared overlap is s/d. Pad the Schmidt family as needed by orthonormal vectors in the orthogonal complement inside D ⊗ range P. Those remaining vectors give zero overlap since the full trace budget is used up. If r≤q use only r full groups. Invert the isometry on its range to define the input. No requirement to keep D maximally mixed or any prescribed charge in this construction.

For flat rest rank r, the best possible is min(1,h/(dr)). Thus the least h for 90% is ceil(0.9dr) for d ≥ 2. For d = 1 feasibility alone requires h ≥ r. With a qubit and flat r=2^k, whole-qubit storage requires k+1 qubits, one more than the rest in this best-case question. A randomly stirred specified state is a different question. Full rank without any flatness assumption allows h=d and ≥.9 even with four positive weights (.91,.03,.03,.03) for d=2. It can also allow h<dim E with arbitrarily high fidelity if the remaining weights are sufficiently small and r≤hd.

For nonflat rest one can also use F² ≤ (h/d) Tr(ρ_E²) by Cauchy and b_i²≤b_i. A 90% claim forces h ≥ .81 d/Tr(ρ_E²). This can be checked without reconstructing the full rest spectrum.


Compare the [specified states](Witness.md) and [random states](Typical.md). A flat rest with a favorable encoding, a fully specified state and a distribution over states answer three different questions.
