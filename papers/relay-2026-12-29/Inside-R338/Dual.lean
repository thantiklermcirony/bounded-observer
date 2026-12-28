import Mathlib.Analysis.Real.Sqrt
import Mathlib.Analysis.Normed.Group.Real
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-!
R338. A finite tradeoff between a stored path label and a coherent sum.

For path i, component u i j is the part read as guess j. The model
assumes orthogonal pointer outcomes and unit total squared norm per path.
The estimates only need a norm in each component. Real scalar components
already realize the bound.
-/

namespace Dual338
noncomputable section
open Finset Real

variable {ι V : Type*} [Fintype ι] [NormedAddCommGroup V]

def correct (u : ι → ι → V) : ℝ := ∑ j, ‖u j j‖^2

def coherent (u : ι → ι → V) : ℝ := ∑ j, ‖∑ i, u i j‖^2

def success (u : ι → ι → V) : ℝ := correct u / (Fintype.card ι : ℝ)

def fidelity (u : ι → ι → V) : ℝ := coherent u / (Fintype.card ι : ℝ)^2

theorem root_sum (a b : ι → ℝ) :
    √(∑ j, (a j + b j)^2) ≤ √(∑ j, a j^2) + √(∑ j, b j^2) := by
  have ha : 0 ≤ ∑ j, a j^2 := sum_nonneg fun _ _ => sq_nonneg _
  have hb : 0 ≤ ∑ j, b j^2 := sum_nonneg fun _ _ => sq_nonneg _
  have hc : (∑ j, a j * b j) ≤ √(∑ j, a j^2) * √(∑ j, b j^2) := by
    apply le_of_sq_le_sq _ (by positivity)
    rw [mul_pow, Real.sq_sqrt ha, Real.sq_sqrt hb]
    exact sum_mul_sq_le_sq_mul_sq _ a b
  apply Real.sqrt_le_iff.mpr
  refine ⟨by positivity, ?_⟩
  have h (x y : ℝ) : (x+y)^2 = x^2 + 2*(x*y) + y^2 := by ring
  simp only [h, sum_add_distrib, ← Finset.mul_sum, Real.sq_sqrt ha, Real.sq_sqrt hb]
  linarith

variable {u : ι → ι → V}

theorem correct_le (hu : ∀ i, ∑ j, ‖u i j‖^2 = 1) :
    correct u ≤ (Fintype.card ι : ℝ) := by
  calc
    correct u ≤ ∑ _ : ι, (1 : ℝ) := by
      refine sum_le_sum fun i _ => ?_
      rw [← hu i]
      exact single_le_sum (f := fun j => ‖u i j‖^2) (fun j _ => sq_nonneg _) (mem_univ i)
    _ = _ := by simp

theorem other_total [DecidableEq ι] (hu : ∀ i, ∑ j, ‖u i j‖^2 = 1) :
    (∑ j, ∑ i ∈ univ.erase j, ‖u i j‖^2) = (Fintype.card ι : ℝ) - correct u := by
  rw [eq_sub_iff_add_eq, correct, ← Finset.sum_add_distrib]
  calc
    _ = ∑ j, ∑ i, ‖u i j‖^2 := sum_congr rfl fun j _ =>
      sum_erase_add _ (fun i => ‖u i j‖^2) (mem_univ j)
    _ = _ := by rw [Finset.sum_comm]; simp [hu]

theorem other_bound [DecidableEq ι] (hu : ∀ i, ∑ j, ‖u i j‖^2 = 1) :
    (∑ j, (∑ i ∈ univ.erase j, ‖u i j‖)^2) ≤
      ((Fintype.card ι : ℝ) - 1) * (Fintype.card ι - correct u) := by
  rw [← other_total hu, Finset.mul_sum]
  refine sum_le_sum fun j _ => ?_
  have hc : ((univ.erase j).card : ℝ) = (Fintype.card ι : ℝ) - 1 := by
    rw [card_erase_of_mem (mem_univ j), card_univ, Nat.cast_sub (Fintype.card_pos_iff.mpr ⟨j⟩)]
    simp
  simpa only [one_mul, one_pow, sum_const, nsmul_eq_mul, mul_one, hc] using
    (sum_mul_sq_le_sq_mul_sq (univ.erase j) (fun _ => (1 : ℝ)) (fun i => ‖u i j‖))

theorem unscaled (hu : ∀ i, ∑ j, ‖u i j‖^2 = 1) :
    √(coherent u) ≤ √(correct u) +
      √(((Fintype.card ι : ℝ) - 1) * (Fintype.card ι - correct u)) := by
  classical
  let a := fun j => ‖u j j‖
  let b := fun j => ∑ i ∈ univ.erase j, ‖u i j‖
  have h (j : ι) : ‖∑ i, u i j‖ ≤ a j + b j := by
    refine (norm_sum_le _ (fun i => u i j)).trans ?_
    rw [← sum_erase_add _ (fun i => ‖u i j‖) (mem_univ j)]
    exact (add_comm _ _).le
  calc
    _ ≤ √(∑ j, (a j + b j)^2) :=
      Real.sqrt_le_sqrt (sum_le_sum fun j _ => pow_le_pow_left₀ (norm_nonneg _) (h j) 2)
    _ ≤ _ := (root_sum a b).trans
      (add_le_add le_rfl (Real.sqrt_le_sqrt (other_bound hu)))

variable [Nonempty ι]

theorem tradeoff (hu : ∀ i, ∑ j, ‖u i j‖^2 = 1) :
    let k := (Fintype.card ι : ℝ)
    √(fidelity u) ≤ √(success u / k) + √((k-1) * (1-success u) / k) := by
  let k := (Fintype.card ι : ℝ)
  have hk : 0 < k := by unfold k; exact_mod_cast Fintype.card_pos
  have h₁ : success u / k = correct u / k^2 := by unfold success; rw [sq, div_div]
  have h₂ : (k-1) * (1-success u) / k = (k-1) * (k-correct u) / k^2 := by
    change (k-1) * (1-correct u/k) / k = _
    field_simp
  change √(coherent u / k^2) ≤ √(success u / k) + √((k-1) * (1-success u) / k)
  rw [h₁, h₂]
  simp only [Real.sqrt_div' _ (sq_nonneg k), Real.sqrt_sq hk.le, ← add_div]
  exact div_le_div_of_nonneg_right (unscaled hu) hk.le

variable [DecidableEq ι]

def symmetric (a b : ℝ) (i j : ι) : ℝ := if i = j then a else b

omit [Nonempty ι] in
theorem one_special (j : ι) (f : ι → ℝ) {b : ℝ} (hb : ∀ i, i ≠ j → f i = b) :
    ∑ i, f i = f j + ((Fintype.card ι : ℝ)-1)*b := by
  rw [← sum_erase_add _ f (mem_univ j), add_comm]
  congr 1
  calc
    _ = ∑ _ ∈ univ.erase j, b := sum_congr rfl fun i hi => hb i (mem_erase.mp hi).1
    _ = _ := by
      rw [sum_const, nsmul_eq_mul, card_erase_of_mem (mem_univ j),
          card_univ, Nat.cast_sub (Fintype.card_pos_iff.mpr ⟨j⟩), Nat.cast_one]

omit [Nonempty ι] in
theorem symmetric_norm (a b : ℝ) (i : ι) :
    ∑ j, ‖symmetric a b i j‖^2 = a^2 + ((Fintype.card ι : ℝ)-1)*b^2 := by
  rw [one_special i _ (b := b^2) (fun j h => by
    simp [symmetric, Ne.symm h, Real.norm_eq_abs])]
  simp [symmetric, Real.norm_eq_abs]

theorem symmetric_success (a b : ℝ) :
    success (symmetric a b : ι → ι → ℝ) = a^2 := by
  have hk : (0 : ℝ) < Fintype.card ι := by exact_mod_cast Fintype.card_pos
  simp [success, correct, symmetric, Real.norm_eq_abs, mul_div_cancel_left₀ _ hk.ne']

theorem symmetric_fidelity (a b : ℝ) :
    fidelity (symmetric a b : ι → ι → ℝ) =
      (a + ((Fintype.card ι : ℝ)-1)*b)^2 / (Fintype.card ι : ℝ) := by
  have hs (j : ι) : ∑ i, symmetric a b i j = a + ((Fintype.card ι : ℝ)-1)*b := by
    rw [one_special j _ (b := b) (fun i h => by simp [symmetric, h])]
    simp [symmetric]
  have hk : (0 : ℝ) < Fintype.card ι := by exact_mod_cast Fintype.card_pos
  simp only [fidelity, coherent, hs, Real.norm_eq_abs, sq_abs, sum_const,
    card_univ, nsmul_eq_mul]
  field_simp

/-- Every success probability is realized at equality when k is at least two.
Use one real amplitude on the diagonal and another on every other entry. -/
theorem sharp (hk : 1 < (Fintype.card ι : ℝ)) {p : ℝ} (hp : 0 ≤ p) (hp' : p ≤ 1) :
    let k := (Fintype.card ι : ℝ)
    ∃ u : ι → ι → ℝ, (∀ i, ∑ j, ‖u i j‖^2 = 1) ∧ success u = p ∧
      √(fidelity u) = √(p/k) + √((k-1)*(1-p)/k) := by
  let k := (Fintype.card ι : ℝ)
  let a := √p
  let b := √((1-p)/(k-1))
  have ht : 0 < k-1 := sub_pos.mpr hk
  have ht' : 0 < k := by linarith
  have ha : a^2 = p := Real.sq_sqrt hp
  have hb : b^2 = (1-p)/(k-1) := Real.sq_sqrt (div_nonneg (sub_nonneg.mpr hp') ht.le)
  have he : ((k-1)*b)^2 = (k-1)*(1-p) := by
    rw [mul_pow, hb]
    field_simp
  refine ⟨symmetric a b, ?_, ?_, ?_⟩
  · intro i
    rw [symmetric_norm, ha, hb]
    change p + (k-1)*((1-p)/(k-1)) = 1
    rw [mul_div_cancel₀ _ ht.ne', add_sub_cancel]
  · rw [symmetric_success, ha]
  · rw [symmetric_fidelity]
    change √((a + (k-1)*b)^2 / k) = √(p/k) + √((k-1)*(1-p)/k)
    have hab : 0 ≤ (k-1)*b := mul_nonneg ht.le (Real.sqrt_nonneg _)
    rw [← he, Real.sqrt_div' _ ht'.le, Real.sqrt_div' p ht'.le,
        Real.sqrt_div' _ ht'.le, Real.sqrt_sq hab,
        Real.sqrt_sq (add_nonneg (Real.sqrt_nonneg _) hab), add_div]

end

#print axioms root_sum
#print axioms correct_le
#print axioms other_total
#print axioms other_bound
#print axioms unscaled
#print axioms tradeoff
#print axioms one_special
#print axioms symmetric_norm
#print axioms symmetric_success
#print axioms symmetric_fidelity
#print axioms sharp

end Dual338
