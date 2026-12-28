import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/-!
R335. A finite energy certificate from disjoint sets of edges.
Flux conservation, cut sizes and any upper bound on the energy are
premises. No assumptions about a drawing or embedding enter the proof.
-/

namespace Shell335
noncomputable section
open Finset

variable {E : Type*} {n : ℕ}

def oddSum (n : ℕ) : ℝ := ∑ r : Fin n, 1 / (2*(r.val : ℝ)+1)

/-- Weighted Cauchy on a single cut. Each orientation may be chosen
independently and does not alter the quadratic cost. -/
theorem cut (S : Finset E) (c d σ : E → ℝ)
    (hc : ∀ e ∈ S, 0 ≤ c e) (orient : ∀ e ∈ S, (σ e)^2 = 1) :
    (∑ e ∈ S, σ e * c e * d e)^2 ≤
      (∑ e ∈ S, c e) * ∑ e ∈ S, c e * (d e)^2 := by
  apply sum_sq_le_sum_mul_sum_of_sq_le_mul S hc
  · exact fun e he => mul_nonneg (hc e he) (sq_nonneg _)
  · intro e he
    rw [mul_pow,mul_pow,orient e he]
    exact le_of_eq (by ring)

/-- The cut size enters through an upper bound on total conductance. -/
theorem single (S : Finset E) (c d σ : E → ℝ) (r : ℕ) {b : ℝ}
    (hc : ∀ e ∈ S, 0 ≤ c e) (hu : ∀ e ∈ S, c e ≤ 1)
    (orient : ∀ e ∈ S, (σ e)^2 = 1)
    (flux : |∑ e ∈ S, σ e * c e * d e| = b)
    (size : S.card ≤ 5*(2*r+1)) :
    b^2/5*(1/(2*(r:ℝ)+1)) ≤ ∑ e ∈ S, c e * (d e)^2 := by
  have hcap : ∑ e ∈ S, c e ≤ 5*(2*(r:ℝ)+1) := by
    calc
      _ ≤ ∑ _e ∈ S, (1:ℝ) := sum_le_sum hu
      _ = (S.card : ℝ) := by simp
      _ ≤ _ := by exact_mod_cast size
  have he : 0 ≤ ∑ e ∈ S, c e * (d e)^2 :=
    sum_nonneg fun e h => mul_nonneg (hc e h) (sq_nonneg _)
  have h := (cut S c d σ hc orient).trans (mul_le_mul_of_nonneg_right hcap he)
  rw [← flux,sq_abs]
  field_simp
  linarith only [h]

/-- Disjoint cutsets charge each edge at most once. -/
theorem disjointCost [Fintype E] (C : Fin n → Finset E) (f : E → ℝ)
    (sep : ∀ i j, i ≠ j → Disjoint (C i) (C j)) (hf : ∀ e, 0 ≤ f e) :
    ∑ i, ∑ e ∈ C i, f e ≤ ∑ e, f e := by
  classical
  have h : Set.PairwiseDisjoint (↑(univ : Finset (Fin n))) C :=
    fun i _ j _ hij => sep i j hij
  rw [← sum_biUnion h]
  exact sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun e _ _ => hf e)

/-- The flux may have a different sign on each cut. -/
theorem lower [Fintype E] (C : Fin n → Finset E) (c d : E → ℝ) (σ : Fin n → E → ℝ)
    {b : ℝ} (sep : ∀ i j, i ≠ j → Disjoint (C i) (C j))
    (hc : ∀ e, 0 ≤ c e) (hu : ∀ e, c e ≤ 1)
    (orient : ∀ i, ∀ e ∈ C i, (σ i e)^2 = 1)
    (flux : ∀ i, |∑ e ∈ C i, σ i e * c e * d e| = b)
    (size : ∀ i, (C i).card ≤ 5*(2*i.val+1)) :
    b^2/5 * oddSum n ≤ ∑ e, c e * (d e)^2 := by
  unfold oddSum
  rw [mul_sum]
  refine le_trans ?_ (disjointCost C (fun e => c e * (d e)^2) sep
    (fun e => mul_nonneg (hc e) (sq_nonneg _)))
  exact sum_le_sum fun i _ => single (C i) c d (σ i) i.val
    (fun e _ => hc e) (fun e _ => hu e) (orient i) (flux i) (size i)

/-- Conversion from a total energy budget to the required scale U. -/
theorem required {b U Etotal : ℝ} (hb : 0 < b)
    (cost : b^2/5 * oddSum n ≤ Etotal) (budget : Etotal ≤ 2*b*U) :
    b/10 * oddSum n ≤ U := by
  apply le_of_mul_le_mul_left _ (show 0 < 2*b by positivity)
  linarith

/-- Specialisation when the differences already include the outward signs. -/
theorem outward [Fintype E] (C : Fin n → Finset E) (c d : E → ℝ)
    {b U : ℝ} (hb : 0 < b) (sep : ∀ i j, i ≠ j → Disjoint (C i) (C j))
    (hc : ∀ e, 0 ≤ c e) (hu : ∀ e, c e ≤ 1)
    (flux : ∀ i, |∑ e ∈ C i, c e * d e| = b)
    (size : ∀ i, (C i).card ≤ 5*(2*i.val+1))
    (budget : ∑ e, c e*(d e)^2 ≤ 2*b*U) :
    b^2/5 * oddSum n ≤ ∑ e, c e*(d e)^2 ∧ b/10 * oddSum n ≤ U := by
  have h := lower C c d (fun _ _ => 1) sep hc hu
    (fun _ _ _ => by norm_num) (b:=b) (by simpa only [one_mul] using flux) size
  exact ⟨h,required hb h budget⟩

end

#print axioms cut
#print axioms single
#print axioms disjointCost
#print axioms lower
#print axioms required
#print axioms outward

end Shell335
