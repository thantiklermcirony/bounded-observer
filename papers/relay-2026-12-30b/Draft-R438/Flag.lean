import Mathlib.Analysis.InnerProductSpace.PiL2

namespace Flag438

open Module
open scoped InnerProductSpace

variable {𝕜 E X : Type*} [RCLike 𝕜] [NormedAddCommGroup E] [InnerProductSpace 𝕜 E]
    [AddCommGroup X] [Module 𝕜 X]

-- Q and R are the quiet and red subspaces. B is the first red amplitude.
-- The same isometry is used at every step, including the launch step.
structure Stored (U : E →ₗᵢ[𝕜] E) (Q R : Submodule 𝕜 E)
    (J : X → E) (B : X →ₗ[𝕜] E) (N : ℕ) : Prop where
  orthogonal : ∀ q ∈ Q, ∀ r ∈ R, ⟪q,r⟫_𝕜 = 0
  launch : ∀ x, J x ∈ Q
  split : ∀ x, U (J x) - B x ∈ Q
  retained : ∀ j < N, ∀ x, U^[j] (B x) ∈ R

variable {U : E →ₗᵢ[𝕜] E} {Q R : Submodule 𝕜 E} {J : X → E}
    {B : X →ₗ[𝕜] E} {N : ℕ}

theorem commonSteps (U : E →ₗᵢ[𝕜] E) (j : ℕ) (x y : E) :
    ⟪U^[j] x, U^[j] y⟫_𝕜 = ⟪x,y⟫_𝕜 := by
  induction j with
  | zero => rfl
  | succ j ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', U.inner_map_map, ih]

-- Two successive retention conditions force the first packet to be orthogonal
-- to a packet of any strictly positive age in the promised window.
theorem firstAgainstLater (h : Stored U Q R J B N) (x y : X)
    (j : ℕ) (hj : j+1 < N) :
    ⟪B x, U^[j+1] (B y)⟫_𝕜 = 0 := by
  have h₀ := h.orthogonal _ (h.launch x) _ (h.retained j (by omega) y)
  have h₁ := h.orthogonal _ (h.split x) _ (h.retained (j+1) hj y)
  rw [inner_sub_left] at h₁
  have hm := sub_eq_zero.mp h₁
  rw [← hm, Function.iterate_succ_apply', U.inner_map_map, h₀]

theorem orderedAges (h : Stored U Q R J B N) (x y : X)
    (i j : ℕ) (hij : i < j) (hj : j < N) :
    ⟪U^[i] (B x), U^[j] (B y)⟫_𝕜 = 0 := by
  let d := j - i - 1
  have index : j = i + (d+1) := by unfold d; omega
  rw [index, Function.iterate_add_apply, commonSteps]
  exact firstAgainstLater h x y d (by omega)

theorem distinctAges (h : Stored U Q R J B N) (x y : LinearMap.range B)
    (i j : Fin N) (hne : i ≠ j) :
    ⟪U^[i.val] (x : E), U^[j.val] (y : E)⟫_𝕜 = 0 := by
  obtain ⟨x, u, rfl⟩ := x
  obtain ⟨y, v, rfl⟩ := y
  rcases lt_or_gt_of_ne hne with hij | hji
  · exact orderedAges h u v _ _ hij j.isLt
  · exact inner_eq_zero_symm.mp (orderedAges h v u _ _ hji i.isLt)

theorem packetInRed (h : Stored U Q R J B N) (i : Fin N) (x : LinearMap.range B) :
    U^[i.val] (x : E) ∈ R := by
  obtain ⟨x, u, rfl⟩ := x
  exact h.retained i.val i.isLt u

-- Every orthonormal family in the range yields N orthogonal copies inside R.
theorem ageFamily (h : Stored U Q R J B N) {ι : Type*}
    (e : ι → LinearMap.range B) (he : Orthonormal 𝕜 e) :
    Orthonormal 𝕜 (fun p : Fin N × ι =>
      (⟨U^[p.1.val] (e p.2 : E), packetInRed h p.1 (e p.2)⟩ : R)) := by
  classical
  rw [orthonormal_iff_ite]
  rintro ⟨i,a⟩ ⟨j,b⟩
  change ⟪U^[i.val] (e a : E), U^[j.val] (e b : E)⟫_𝕜 =
    if (i,a) = (j,b) then 1 else 0
  by_cases hij : i = j
  · subst j
    rw [commonSteps]
    simp only [Prod.mk.injEq, true_and, eq_self]
    exact orthonormal_iff_ite.mp he a b
  · rw [ite_eq_right (show (i,a) ≠ (j,b) from fun eq => hij (congrArg Prod.fst eq))]
    exact distinctAges h (e a) (e b) i j hij

theorem redDimension [FiniteDimensional 𝕜 E] (h : Stored U Q R J B N) :
    N * finrank 𝕜 (LinearMap.range B) ≤ finrank 𝕜 R := by
  let e := stdOrthonormalBasis 𝕜 (LinearMap.range B)
  have bound := (ageFamily h e e.orthonormal).linearIndependent.fintype_card_le_finrank
  simpa only [Fintype.card_prod, Fintype.card_fin] using bound

theorem beyondCapacity [FiniteDimensional 𝕜 E] (h : Stored U Q R J B N)
    (tooLong : finrank 𝕜 R < N) : B = 0 := by
  apply LinearMap.ext
  intro x
  change B x = 0
  by_contra hx
  let v : LinearMap.range B := ⟨B x, x, rfl⟩
  have hv : v ≠ 0 := fun eq => hx (congrArg Subtype.val eq)
  let _ : Nontrivial (LinearMap.range B) := ⟨v, 0, hv⟩
  have hd : 1 ≤ finrank 𝕜 (LinearMap.range B) := finrank_pos
  have hn := le_trans (Nat.mul_le_mul_left N hd) (redDimension h)
  rw [Nat.mul_one] at hn
  exact (not_le_of_gt tooLong) hn

end Flag438

#print axioms Flag438.commonSteps
#print axioms Flag438.firstAgainstLater
#print axioms Flag438.orderedAges
#print axioms Flag438.distinctAges
#print axioms Flag438.packetInRed
#print axioms Flag438.ageFamily
#print axioms Flag438.redDimension
#print axioms Flag438.beyondCapacity
