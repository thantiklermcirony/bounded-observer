import Mathlib

/-! R378. A run of successes between gaps. Realification of an
operator factorization. The factorization itself is an input. -/
namespace Bridge378
open scoped InnerProductSpace
noncomputable section

variable {E F : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [NormedAddCommGroup F] [InnerProductSpace ℝ F]
  [FiniteDimensional ℝ E] [FiniteDimensional ℝ F]

def Split (S T : E →ₗ[ℝ] F) : Prop := ∀ x, ‖S x‖^2 + ‖T x‖^2 = ‖x‖^2

def Gap (H : E →ₗ[ℝ] E) (d : ℝ) : Prop :=
  0 ≤ d ∧ ∀ z, ‖H z‖^2 ≤ (1-d) * ⟪z,H z⟫_ℝ + d*‖z‖^2

variable {S T : E →ₗ[ℝ] F} {H : E →ₗ[ℝ] E} {d : ℝ}

theorem back (hs : Split S T) (y : F) : ‖LinearMap.adjoint S y‖^2 ≤ ‖y‖^2 := by
  have hn := sq_nonneg ‖y - S (LinearMap.adjoint S y)‖
  rw [norm_sub_sq_real, ← LinearMap.adjoint_inner_left, real_inner_self_eq_norm_sq] at hn
  linarith only [hn, hs (LinearMap.adjoint S y), sq_nonneg ‖T (LinearMap.adjoint S y)‖]

omit [FiniteDimensional ℝ E] in
theorem squared_distance (c : ℝ) (x z : E) :
    2*c * ⟪x,z⟫_ℝ - ‖z‖^2 ≤ c^2 * ‖x‖^2 := by
  have hn := sq_nonneg ‖c • x - z‖
  rw [norm_sub_sq_real, norm_smul, Real.norm_eq_abs, mul_pow, sq_abs, real_inner_smul_left] at hn
  linarith only [hn]

theorem gap_step (hs : Split S T) (hg : Gap H d) (y : F) :
    ‖T (H (LinearMap.adjoint S y))‖ ≤ (1+d)/2 * ‖y‖ := by
  let z := LinearMap.adjoint S y
  have h := hg.2 z
  have he : ⟪z,H z⟫_ℝ = ⟪y,S (H z)⟫_ℝ := LinearMap.adjoint_inner_left _ _ _
  rw [he] at h
  have hd := mul_le_mul_of_nonneg_left (back hs y) hg.1
  have hsq := squared_distance ((1-d)/2) y (S (H z))
  have h0 := hg.1
  refine le_of_sq_le_sq ?_ (by positivity)
  change ‖T (H z)‖^2 ≤ _
  change d*‖z‖^2 ≤ _ at hd
  linarith only [hs (H z), h, hd, hsq]

def walk (S T : E →ₗ[ℝ] F) (g : List ((E →ₗ[ℝ] E) × ℝ)) (y : F) : F :=
  g.foldr (fun h w => T (h.1 (LinearMap.adjoint S w))) y

def toll (g : List ((E →ₗ[ℝ] E) × ℝ)) : ℝ :=
  (g.map fun h => (1+h.2)/2).prod

omit [FiniteDimensional ℝ E] in
theorem toll_nonneg {g : List ((E →ₗ[ℝ] E) × ℝ)}
    (hg : ∀ h ∈ g, Gap h.1 h.2) : 0 ≤ toll g := by
  induction g with
  | nil => simp [toll]
  | cons a l ih =>
    have ha := (hg a List.mem_cons_self).1
    have hl := ih (fun h hh => hg h (List.mem_cons_of_mem _ hh))
    simp only [toll, List.map_cons, List.prod_cons]
    exact mul_nonneg (by positivity) hl

theorem iterate (hs : Split S T) {g : List ((E →ₗ[ℝ] E) × ℝ)}
    (hg : ∀ h ∈ g, Gap h.1 h.2) (y : F) :
    ‖walk S T g y‖ ≤ toll g * ‖y‖ := by
  induction g with
  | nil => simp [walk,toll]
  | cons a l ih =>
    have ha := hg a List.mem_cons_self
    have hn := ha.1
    have hl := ih (fun h hh => hg h (List.mem_cons_of_mem _ hh))
    have h1 := gap_step hs ha (walk S T l y)
    change ‖T (a.1 (LinearMap.adjoint S (walk S T l y)))‖ ≤ ((1+a.2)/2*toll l)*‖y‖
    rw [mul_assoc]
    exact h1.trans (mul_le_mul_of_nonneg_left hl (by positivity))

theorem run_bound (hs : Split S T) {g : List ((E →ₗ[ℝ] E) × ℝ)}
    (hg : ∀ h ∈ g, Gap h.1 h.2) {e : E} (he : ‖e‖^2 = 1) :
    |⟪S e,walk S T g (T e)⟫_ℝ| ≤ toll g / 2 := by
  have hprod : ‖S e‖ * ‖T e‖ ≤ 1/2 := by
    linarith only [sq_nonneg (‖S e‖ - ‖T e‖), hs e, he]
  have hi := mul_le_mul_of_nonneg_left (iterate hs hg (T e)) (norm_nonneg (S e))
  have hl := mul_le_mul_of_nonneg_left hprod (toll_nonneg hg)
  exact (abs_real_inner_le_norm (S e) _).trans (hi.trans (by linarith only [hl]))

#print axioms back
#print axioms squared_distance
#print axioms gap_step
#print axioms toll_nonneg
#print axioms iterate
#print axioms run_bound

end
end Bridge378
