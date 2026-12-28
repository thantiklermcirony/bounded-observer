import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional

/-!
R342. How much space does a fixed, perfectly timed process require?

The terminal subspace is dark at each integer step before N and is
certain at N. The same linear isometry advances the entire system at each
step, including its controller. Dimension refers to the entire space.
-/

namespace Clock342
noncomputable section

open scoped InnerProductSpace
open Module

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    {V : H ≃ₗᵢ[ℂ] H} {F : Submodule ℂ H} {N : ℕ}

/-- Shift both times by the same number of steps. -/
theorem shift (V : H ≃ₗᵢ[ℂ] H) (x y : H) (a b t : ℕ) :
    ⟪(V^(t+a)) x,(V^(t+b)) y⟫_ℂ = ⟪(V^a) x,(V^b) y⟫_ℂ := by
  rw [pow_add, pow_add]
  exact (V^t).inner_map_map ((V^a) x) ((V^b) y)

/-- The later state can be advanced to the terminal sector, while
the earlier one, even from another launch, must still be outside. -/
theorem separated {x y : H} {a b : ℕ}
    (dark : ∀ t < N, (V^t) x ∈ Fᗮ) (hit : (V^N) y ∈ F)
    (lt : a < b) (le : b ≤ N) :
    ⟪(V^a) x,(V^b) y⟫_ℂ = 0 := by
  rw [← shift V x y a b (N-b), Nat.sub_add_cancel le]
  exact Submodule.inner_left_of_mem_orthogonal hit (dark (N-b+a) (by omega))

theorem zero_return {x : H} {j : ℕ}
    (dark : ∀ t < N, (V^t) x ∈ Fᗮ) (hit : (V^N) x ∈ F)
    (pos : 1 ≤ j) (le : j ≤ N) :
    ⟪x,(V^j) x⟫_ℂ = 0 := by
  simpa using separated (a := 0) dark hit pos le

variable [FiniteDimensional ℂ H]

/-- Several mutually orthogonal launches can share the same terminal
space and clock. Each consumes a fresh direction at each earlier step. -/
theorem many {I : Type*} [Fintype I] (x : I → H)
    (nz : ∀ i, x i ≠ 0)
    (apart : Pairwise fun i j => ⟪x i,x j⟫_ℂ = 0)
    (dark : ∀ i, ∀ t < N, (V^t) (x i) ∈ Fᗮ)
    (hit : ∀ i, (V^N) (x i) ∈ F) :
    N * Fintype.card I + finrank ℂ F ≤ finrank ℂ H := by
  let v : Fin N × I → Fᗮ :=
    fun p => ⟨(V^(p.1.val)) (x p.2), dark p.2 p.1.val p.1.isLt⟩
  have hv : ∀ p, v p ≠ 0 := by
    intro p h
    have z : (V^(p.1.val)) (x p.2) = 0 := congrArg Subtype.val h
    exact nz p.2 ((V^(p.1.val)).injective (z.trans (map_zero _).symm))
  have ho : Pairwise fun i j => ⟪v i,v j⟫_ℂ = 0 := by
    intro i j ne
    change ⟪(V^i.1.val) (x i.2),(V^j.1.val) (x j.2)⟫_ℂ = 0
    rcases lt_trichotomy i.1.val j.1.val with lt | eq | gt
    · exact separated (dark i.2) (hit j.2) lt j.1.isLt.le
    · rw [eq, LinearIsometryEquiv.inner_map_map]
      exact apart (fun h => ne (Prod.ext (Fin.ext eq) h))
    · rw [inner_eq_zero_symm]
      exact separated (dark j.2) (hit i.2) gt i.1.isLt.le
  have h := (linearIndependent_of_ne_zero_of_inner_eq_zero hv ho).fintype_card_le_finrank
  rw [Fintype.card_prod, Fintype.card_fin] at h
  rw [← F.finrank_add_finrank_orthogonal, add_comm]
  exact Nat.add_le_add_left h _

/-- One nonzero launch and its prescribed terminal time. -/
theorem single {x : H} (nz : x ≠ 0)
    (dark : ∀ t < N, (V^t) x ∈ Fᗮ) (hit : (V^N) x ∈ F) :
    N + finrank ℂ F ≤ finrank ℂ H := by
  simpa using many (fun _ : Unit => x) (fun _ => nz)
    (fun _ _ ne => (ne (Subsingleton.elim _ _)).elim)
    (fun _ => dark) (fun _ => hit)

/-- Two independent possible answer vectors in F. Only one launch
is assumed to be dark before N. -/
theorem two_answers {x : H} (nz : x ≠ 0)
    (dark : ∀ t < N, (V^t) x ∈ Fᗮ) (hit : (V^N) x ∈ F)
    {a : Fin 2 → F} (answers : LinearIndependent ℂ a) :
    N + 2 ≤ finrank ℂ H := by
  have h := answers.fintype_card_le_finrank
  rw [Fintype.card_fin] at h
  exact (Nat.add_le_add_left h N).trans (single nz dark hit)

/-- For r actual orthogonal launches with a common unitary and the same
certain finishing time, the terminal layer requires r directions too. -/
theorem simultaneous {I : Type*} [Fintype I] (x : I → H)
    (nz : ∀ i, x i ≠ 0)
    (apart : Pairwise fun i j => ⟪x i,x j⟫_ℂ = 0)
    (dark : ∀ i, ∀ t < N, (V^t) (x i) ∈ Fᗮ)
    (hit : ∀ i, (V^N) (x i) ∈ F) :
    (N+1) * Fintype.card I ≤ finrank ℂ H := by
  let w : I → F := fun i => ⟨(V^N) (x i), hit i⟩
  have hw : ∀ i, w i ≠ 0 := by
    intro i h
    have z : (V^N) (x i) = 0 := congrArg Subtype.val h
    exact nz i ((V^N).injective (z.trans (map_zero _).symm))
  have ho : Pairwise fun i j => ⟪w i,w j⟫_ℂ = 0 := by
    intro i j h
    change ⟪(V^N) (x i),(V^N) (x j)⟫_ℂ = 0
    rw [LinearIsometryEquiv.inner_map_map]
    exact apart h
  have h := (linearIndependent_of_ne_zero_of_inner_eq_zero hw ho).fintype_card_le_finrank
  rw [Nat.succ_mul]
  exact (Nat.add_le_add_left h _).trans (many x nz apart dark hit)

end

#print axioms shift
#print axioms separated
#print axioms zero_return
#print axioms many
#print axioms single
#print axioms two_answers
#print axioms simultaneous

end Clock342
