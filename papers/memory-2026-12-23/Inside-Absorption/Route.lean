import Mathlib

noncomputable section
open Module
open scoped InnerProductSpace
namespace Route

variable {V M : Type*} [NormedAddCommGroup V] [InnerProductSpace ℂ V]
    [NormedAddCommGroup M] [InnerProductSpace ℂ M]

/-- T is the all-middle branch divided by its predicted amplitude.
The norm test ranges over all inputs, including phase superpositions. -/
theorem record (T : V →ₗ[ℂ] M) :
    (∀ x, ‖T x‖^2 = ‖x‖^2) ↔ (∀ x y, ⟪T x,T y⟫_ℂ = ⟪x,y⟫_ℂ) := by
  rw [← LinearMap.norm_map_iff_inner_map_map T]
  constructor
  · intro h x
    nlinarith [h x,norm_nonneg (T x),norm_nonneg x]
  · intro h x
    rw [h]

theorem minimum [FiniteDimensional ℂ M] (T : V →ₗ[ℂ] M)
    (h : ∀ x, x ≠ 0 → 0 < ‖T x‖^2) :
    finrank ℂ V ≤ finrank ℂ M := by
  apply LinearMap.finrank_le_finrank_of_injective (f:=T)
  intro x y e
  by_contra bad
  have a := h (x-y) (sub_ne_zero.mpr bad)
  simp [map_sub,e] at a

theorem blind [FiniteDimensional ℂ M] (T : V →ₗ[ℂ] M)
    (dim : finrank ℂ M < finrank ℂ V) :
    ∃ x, x ≠ 0 ∧ T x = 0 := by
  by_contra! no
  exact (not_le.mpr dim) (minimum T fun x nx => pow_pos (norm_pos_iff.mpr (no x nx)) 2)

theorem tolerance [FiniteDimensional ℂ M] (T : V →ₗ[ℂ] M)
    {e : ℝ} (lt : e < 1)
    (law : ∀ x, |‖T x‖^2 - ‖x‖^2| ≤ e * ‖x‖^2) :
    finrank ℂ V ≤ finrank ℂ M := by
  apply minimum T
  intro x ne
  have po : 0 < ‖x‖^2 := pow_pos (norm_pos_iff.mpr ne) 2
  nlinarith [(abs_le.mp (law x)).1]

abbrev Routes (n : ℕ) := ↥((Finset.univ : Finset (Fin n)).offDiag)

theorem size (n : ℕ) : Fintype.card (Routes n) = n * (n-1) := by
  rw [Fintype.card_coe, Finset.offDiag_card]
  simp [Nat.mul_sub]

theorem price {n : ℕ} [FiniteDimensional ℂ M]
    (T : EuclideanSpace ℂ (Routes n) →ₗ[ℂ] M)
    (law : ∀ x, ‖T x‖^2 = ‖x‖^2) :
    n*(n-1) ≤ finrank ℂ M ∧ ∀ x y, ⟪T x,T y⟫_ℂ = ⟪x,y⟫_ℂ := by
  refine ⟨?_,(record T).mp law⟩
  have d := minimum T (fun x h => by rw [law]; exact pow_pos (norm_pos_iff.mpr h) 2)
  simpa only [finrank_euclideanSpace,size] using d

theorem attain (n : ℕ) :
    ∃ T : EuclideanSpace ℂ (Routes n) →ₗ[ℂ] EuclideanSpace ℂ (Routes n),
    (∀ x, ‖T x‖^2 = ‖x‖^2) ∧ finrank ℂ (EuclideanSpace ℂ (Routes n)) = n*(n-1) := by
  exact ⟨LinearMap.id,fun _ => rfl,by rw [finrank_euclideanSpace,size]⟩

end Route

#print axioms Route.record
#print axioms Route.minimum
#print axioms Route.blind
#print axioms Route.tolerance
#print axioms Route.size
#print axioms Route.price
#print axioms Route.attain
