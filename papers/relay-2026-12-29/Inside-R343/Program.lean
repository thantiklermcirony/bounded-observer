import Mathlib.Tactic.NormNum
import Mathlib.Analysis.InnerProductSpace.TensorProduct
import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional

/-!
R343. When can the phase source be returned exactly?

The processor is one linear isometry on actual tensor product spaces.
All displayed outputs are assumed to be products. A change of launch,
a correlated output and a fresh external controller are different models.
-/

namespace Program343
noncomputable section

open scoped InnerProductSpace TensorProduct
open Module

variable {H K P Q : Type*}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    [NormedAddCommGroup K] [InnerProductSpace ℂ K]
    [NormedAddCommGroup P] [InnerProductSpace ℂ P]
    [NormedAddCommGroup Q] [InnerProductSpace ℂ Q]
    {x y : H} {u v : K} {p r : P} {q s : Q}
    {T : (H ⊗[ℂ] P) →ₗᵢ[ℂ] (K ⊗[ℂ] Q)}

/-- The constraint on two product inputs and outputs of one processor. -/
theorem overlap (left : T (x ⊗ₜ[ℂ] p) = u ⊗ₜ[ℂ] q)
    (right : T (y ⊗ₜ[ℂ] r) = v ⊗ₜ[ℂ] s) :
    ⟪x,y⟫_ℂ * ⟪p,r⟫_ℂ = ⟪u,v⟫_ℂ * ⟪q,s⟫_ℂ := by
  rw [← TensorProduct.inner_tmul, ← T.inner_map_map, left, right,
    TensorProduct.inner_tmul]

/-- A source returned exactly in product preserves the other overlap
whenever the two source states are not orthogonal. -/
theorem cancel {S : (H ⊗[ℂ] P) →ₗᵢ[ℂ] (K ⊗[ℂ] P)}
    (left : S (x ⊗ₜ[ℂ] p) = u ⊗ₜ[ℂ] p)
    (right : S (y ⊗ₜ[ℂ] r) = v ⊗ₜ[ℂ] r)
    (common : ⟪p,r⟫_ℂ ≠ 0) : ⟪x,y⟫_ℂ = ⟪u,v⟫_ℂ :=
  mul_right_cancel₀ common (overlap left right)

/-- With one fixed launch, the source supplies the entire input overlap. -/
theorem fixed (launch : ‖x‖ = 1)
    (left : T (x ⊗ₜ[ℂ] p) = u ⊗ₜ[ℂ] q)
    (right : T (x ⊗ₜ[ℂ] r) = v ⊗ₜ[ℂ] s) :
    ⟪p,r⟫_ℂ = ⟪u,v⟫_ℂ * ⟪q,s⟫_ℂ := by
  simpa [inner_self_eq_norm_sq_to_K, launch] using overlap left right

/-- Allow the source to change. Any product remainder of unit norm
still bounds the distinguishability of the two delivered pure states. -/
theorem delivered (launch : ‖x‖ = 1)
    (left : T (x ⊗ₜ[ℂ] p) = u ⊗ₜ[ℂ] q)
    (right : T (x ⊗ₜ[ℂ] r) = v ⊗ₜ[ℂ] s)
    (hq : ‖q‖ = 1) (hs : ‖s‖ = 1) :
    ‖⟪p,r⟫_ℂ‖ ≤ ‖⟪u,v⟫_ℂ‖ := by
  have bound := norm_inner_le_norm (𝕜 := ℂ) q s
  rw [hq,hs,one_mul] at bound
  rw [fixed launch left right,norm_mul]
  exact mul_le_of_le_one_right (norm_nonneg _) bound

/-- Even if the remainder changes basis or phase, keeping its overlap
magnitude prevents a nonorthogonal source from issuing different rays. -/
theorem ray (launch : ‖x‖ = 1)
    (left : T (x ⊗ₜ[ℂ] p) = u ⊗ₜ[ℂ] q)
    (right : T (x ⊗ₜ[ℂ] r) = v ⊗ₜ[ℂ] s)
    (kept : ‖⟪q,s⟫_ℂ‖ = ‖⟪p,r⟫_ℂ‖)
    (hu : ‖u‖ = 1) (hv : ‖v‖ = 1) :
    ⟪p,r⟫_ℂ = 0 ∨ ∃ c : ℂ, ‖c‖ = 1 ∧ v = c • u := by
  by_cases h : ⟪p,r⟫_ℂ = 0
  · exact Or.inl h
  right
  have eq := congrArg norm (fixed launch left right)
  rw [norm_mul,kept] at eq
  have one : ‖⟪u,v⟫_ℂ‖ = 1 :=
    mul_right_cancel₀ (norm_ne_zero_iff.mpr h) (eq.symm.trans (one_mul _).symm)
  have au : u ≠ 0 := norm_ne_zero_iff.mp (by rw [hu]; exact one_ne_zero)
  have av : v ≠ 0 := norm_ne_zero_iff.mp (by rw [hv]; exact one_ne_zero)
  obtain ⟨c,_,hc⟩ := (norm_inner_eq_norm_iff (𝕜 := ℂ) au av).mp
    (by rw [one, hu, hv, one_mul])
  rw [hc, norm_smul, hu, mul_one] at hv
  exact ⟨c,hv,hc⟩

/-- Pairwise distinguishable output rays cost as many source directions
as there are settings when all source overlap magnitudes are preserved. -/
theorem count [FiniteDimensional ℂ P] {I : Type*} [Fintype I]
    (a : I → P) (b : I → Q) (w : I → K)
    (nz : ∀ i, a i ≠ 0) (launch : ‖x‖ = 1)
    (run : ∀ i, T (x ⊗ₜ[ℂ] a i) = w i ⊗ₜ[ℂ] b i)
    (kept : ∀ i j, ‖⟪b i,b j⟫_ℂ‖ = ‖⟪a i,a j⟫_ℂ‖)
    (apart : Pairwise fun i j => ‖⟪w i,w j⟫_ℂ‖ < 1) :
    Fintype.card I ≤ finrank ℂ P := by
  have ho : Pairwise fun i j => ⟪a i,a j⟫_ℂ = 0 := by
    intro i j h
    have eq := congrArg norm (fixed launch (run i) (run j))
    rw [norm_mul,kept i j] at eq
    by_contra ne
    exact (apart h).ne (mul_right_cancel₀ (norm_ne_zero_iff.mpr ne)
      (eq.symm.trans (one_mul _).symm))
  exact (linearIndependent_of_ne_zero_of_inner_eq_zero nz ho).fintype_card_le_finrank

/-- If two programs both implement a unitary exactly on arbitrary data,
with fixed output programs independent of the data, then either they are
orthogonal or they implement the same operation up to a scalar phase.
The witness x avoids an assumption on the dimension of the data space. -/
theorem gates (U V : H ≃ₗᵢ[ℂ] K) (unit : ‖x‖ = 1)
    (first : ∀ a, T (a ⊗ₜ[ℂ] p) = U a ⊗ₜ[ℂ] q)
    (second : ∀ a, T (a ⊗ₜ[ℂ] r) = V a ⊗ₜ[ℂ] s) :
    ⟪p,r⟫_ℂ = 0 ∨ ∃ c : ℂ, ‖c‖ = 1 ∧ ∀ a, V a = c • U a := by
  by_cases h : ⟪p,r⟫_ℂ = 0
  · exact Or.inl h
  right
  have nq : ⟪q,s⟫_ℂ ≠ 0 := by
    intro e
    exact h ((fixed unit (first x) (second x)).trans (by rw [e,mul_zero]))
  let c := ⟪p,r⟫_ℂ / ⟪q,s⟫_ℂ
  have act (a : H) : V a = c • U a := by
    apply ext_inner_left ℂ
    intro b
    obtain ⟨t,rfl⟩ := U.surjective b
    rw [inner_smul_right,U.inner_map_map,mul_comm c]
    apply mul_right_cancel₀ nq
    rw [mul_assoc, show c * ⟪q,s⟫_ℂ = ⟪p,r⟫_ℂ from div_mul_cancel₀ _ nq]
    exact (overlap (first t) (second a)).symm
  have normEq := congrArg norm (act x)
  rw [V.norm_map,norm_smul,U.norm_map,unit,mul_one] at normEq
  exact ⟨c,normEq.symm,act⟩

/-- Two data tests suffice for programming a relative phase. The unit
input/output vectors at each test do not depend on the setting. The
same outgoing source must serve both tests at a given setting. -/
theorem phase {z w : ℂ} (different : z ≠ w)
    (hx : ‖x‖ = 1) (hy : ‖y‖ = 1) (hu : ‖u‖ = 1) (hv : ‖v‖ = 1)
    (anchor₁ : T (x ⊗ₜ[ℂ] p) = u ⊗ₜ[ℂ] q)
    (anchor₂ : T (x ⊗ₜ[ℂ] r) = u ⊗ₜ[ℂ] s)
    (phase₁ : T (y ⊗ₜ[ℂ] p) = (z • v) ⊗ₜ[ℂ] q)
    (phase₂ : T (y ⊗ₜ[ℂ] r) = (w • v) ⊗ₜ[ℂ] s)
    (hz : ‖z‖ = 1) :
    ⟪p,r⟫_ℂ = 0 := by
  have a := fixed hx anchor₁ anchor₂
  have b := fixed hy phase₁ phase₂
  simp [inner_self_eq_norm_sq_to_K,hu] at a
  rw [← a] at b
  by_contra h
  have e : ⟪z • v,w • v⟫_ℂ = 1 :=
    mul_right_cancel₀ h (b.symm.trans (one_mul _).symm)
  have zm : ⟪z • v,z • v⟫_ℂ = 1 := by
    simp [inner_self_eq_norm_sq_to_K,norm_smul,hz,hv]
  have e' := zm.trans e.symm
  rw [inner_smul_right,inner_smul_right] at e'
  have nz : ⟪z • v,v⟫_ℂ ≠ 0 := by
    intro no
    rw [inner_smul_right,no,mul_zero] at zm
    exact zero_ne_one zm
  exact different (mul_right_cancel₀ nz e')

/-- Count the necessary pure program dimensions for distinct phases. -/
theorem phase_count [FiniteDimensional ℂ P] {I : Type*} [Fintype I]
    (a : I → P) (b : I → Q) (z : I → ℂ)
    (nz : ∀ i, a i ≠ 0) (unit : ∀ i, ‖z i‖ = 1) (diff : Function.Injective z)
    (hx : ‖x‖ = 1) (hy : ‖y‖ = 1) (hu : ‖u‖ = 1) (hv : ‖v‖ = 1)
    (anchor : ∀ i, T (x ⊗ₜ[ℂ] a i) = u ⊗ₜ[ℂ] b i)
    (shift : ∀ i, T (y ⊗ₜ[ℂ] a i) = (z i • v) ⊗ₜ[ℂ] b i) :
    Fintype.card I ≤ finrank ℂ P := by
  have ho : Pairwise fun i j => ⟪a i,a j⟫_ℂ = 0 := by
    intro i j h
    exact phase (diff.ne h) hx hy hu hv (anchor i) (anchor j)
      (shift i) (shift j) (unit i)
  exact (linearIndependent_of_ne_zero_of_inner_eq_zero nz ho).fintype_card_le_finrank

/-- In pure-state norm, two preparation errors add in the Gram overlap.
It suffices that the second actual state and first ideal state have unit norm. -/
theorem gram_error {a b : K} {δ ε : ℝ}
    (hb : ‖b‖ = 1) (hu : ‖u‖ = 1)
    (ha : ‖a-u‖ ≤ δ) (hc : ‖b-v‖ ≤ ε) :
    ‖⟪a,b⟫_ℂ - ⟪u,v⟫_ℂ‖ ≤ δ+ε := by
  calc
    _ = ‖⟪a-u,b⟫_ℂ + ⟪u,b-v⟫_ℂ‖ := by
      rw [inner_sub_left,inner_sub_right,sub_add_sub_cancel]
    _ ≤ ‖⟪a-u,b⟫_ℂ‖ + ‖⟪u,b-v⟫_ℂ‖ := norm_add_le _ _
    _ ≤ ‖a-u‖ * ‖b‖ + ‖u‖ * ‖b-v‖ := add_le_add
      (norm_inner_le_norm _ _) (norm_inner_le_norm _ _)
    _ ≤ _ := by rw [hb,hu,mul_one,one_mul]; exact add_le_add ha hc

/-- Imperfect product delivery on a common launch. -/
theorem fixed_error {δ ε : ℝ}
    (hx : ‖x‖ = 1) (hr : ‖r‖ = 1) (hu : ‖u‖ = 1) (hq : ‖q‖ = 1)
    (left : ‖T (x ⊗ₜ[ℂ] p) - u ⊗ₜ[ℂ] q‖ ≤ δ)
    (right : ‖T (x ⊗ₜ[ℂ] r) - v ⊗ₜ[ℂ] s‖ ≤ ε) :
    ‖⟪p,r⟫_ℂ - ⟪u,v⟫_ℂ * ⟪q,s⟫_ℂ‖ ≤ δ+ε := by
  have e := gram_error (by rw [T.norm_map,TensorProduct.norm_tmul,hx,hr,one_mul])
    (by rw [TensorProduct.norm_tmul,hu,hq,one_mul]) left right
  rw [T.inner_map_map,TensorProduct.inner_tmul,TensorProduct.inner_tmul] at e
  simpa [inner_self_eq_norm_sq_to_K,hx] using e

/-- Distinct pure targets have a cost even with inexact source return. -/
theorem return_error {S : (H ⊗[ℂ] P) →ₗᵢ[ℂ] (K ⊗[ℂ] P)} {δ ε : ℝ}
    (hx : ‖x‖ = 1) (hr : ‖r‖ = 1) (hu : ‖u‖ = 1) (hp : ‖p‖ = 1)
    (left : ‖S (x ⊗ₜ[ℂ] p) - u ⊗ₜ[ℂ] p‖ ≤ δ)
    (right : ‖S (x ⊗ₜ[ℂ] r) - v ⊗ₜ[ℂ] r‖ ≤ ε) :
    (1-‖⟪u,v⟫_ℂ‖) * ‖⟪p,r⟫_ℂ‖ ≤ δ+ε := by
  have b := fixed_error hx hr hu hp left right
  rw [sub_mul,one_mul,← norm_mul]
  exact (le_abs_self _).trans ((abs_norm_sub_norm_le _ _).trans b)

/-- Two coherent input tests, each within ε in joint vector norm. A
controlled relative phase differs from a freely varying global phase.
The output source may change with the setting but must be the same
in the ideal comparison for both inputs of any one setting. -/
theorem phase_error {z w : ℂ} {ε : ℝ}
    (hx : ‖x‖ = 1) (hy : ‖y‖ = 1) (hu : ‖u‖ = 1) (hv : ‖v‖ = 1)
    (hr : ‖r‖ = 1) (hq : ‖q‖ = 1)
    (hz : ‖z‖ = 1) (hw : ‖w‖ = 1)
    (anchor₁ : ‖T (x ⊗ₜ[ℂ] p) - u ⊗ₜ[ℂ] q‖ ≤ ε)
    (anchor₂ : ‖T (x ⊗ₜ[ℂ] r) - u ⊗ₜ[ℂ] s‖ ≤ ε)
    (phase₁ : ‖T (y ⊗ₜ[ℂ] p) - (z • v) ⊗ₜ[ℂ] q‖ ≤ ε)
    (phase₂ : ‖T (y ⊗ₜ[ℂ] r) - (w • v) ⊗ₜ[ℂ] s‖ ≤ ε) :
    ‖z-w‖ * ‖⟪p,r⟫_ℂ‖ ≤ 4 * ε := by
  have a := fixed_error hx hr hu hq anchor₁ anchor₂
  simp [inner_self_eq_norm_sq_to_K,hu] at a
  have b := fixed_error hy hr (show ‖z • v‖ = 1 by rw [norm_smul,hz,hv,one_mul])
    hq phase₁ phase₂
  have align : z * ⟪z • v,w • v⟫_ℂ = w := by
    have eq : ⟪z • v,z • v⟫_ℂ = 1 := by
      simp [inner_self_eq_norm_sq_to_K,norm_smul,hz,hv]
    rw [inner_smul_right] at eq
    rw [inner_smul_right,mul_left_comm,eq,mul_one]
  have a' : ‖w * (⟪p,r⟫_ℂ - ⟪q,s⟫_ℂ)‖ ≤ ε+ε := by
    rw [norm_mul,hw,one_mul]
    exact a
  have b' : ‖z * ⟪p,r⟫_ℂ - w * ⟪q,s⟫_ℂ‖ ≤ ε+ε := by
    have eq : ‖z * (⟪p,r⟫_ℂ - ⟪z • v,w • v⟫_ℂ * ⟪q,s⟫_ℂ)‖ ≤ ε+ε := by
      rw [norm_mul,hz,one_mul]
      exact b
    rw [mul_sub,← mul_assoc,align] at eq
    exact eq
  have e := (norm_sub_le _ _).trans (add_le_add b' a')
  rw [mul_sub,sub_sub_sub_cancel_right,← sub_mul,norm_mul] at e
  simpa [show (4:ℝ) = 2+2 by norm_num, add_mul,two_mul] using e

end

#print axioms overlap
#print axioms cancel
#print axioms fixed
#print axioms delivered
#print axioms ray
#print axioms count
#print axioms gates
#print axioms phase
#print axioms phase_count
#print axioms gram_error
#print axioms fixed_error
#print axioms return_error
#print axioms phase_error

end Program343
