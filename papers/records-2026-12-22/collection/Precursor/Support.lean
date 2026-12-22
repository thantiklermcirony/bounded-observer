import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-!
One cell of a continuous sign certificate. Coefficients are in the basis
t^i (1-t)^(n-i), with no binomial factors absorbed into the basis.
The analytic remainder bound and the enclosures of the coefficients are
inputs. The real value f can already include a chosen sign.
-/

namespace Support

open Finset
noncomputable def weight (n i : ℕ) (t : ℝ) : ℝ := t^i * (1-t)^(n-i)

noncomputable def eval (n : ℕ) (c : ℕ → ℝ) (t : ℝ) : ℝ :=
  ∑ i ∈ range (n+1), c i * weight n i t

/-- The finite coefficient update for multiplication by a linear factor. -/
noncomputable def step (n : ℕ) (c : ℕ → ℝ) (a b : ℝ) (i : ℕ) : ℝ :=
  (if i ≤ n then a*c i else 0) + (if i = 0 then 0 else b*c (i-1))

theorem eval_step (n : ℕ) (c : ℕ → ℝ) (a b t : ℝ) :
    eval (n+1) (step n c a b) t = (a*(1-t)+b*t) * eval n c t := by
  unfold eval step
  simp_rw [add_mul]
  rw [sum_add_distrib, sum_range_succ, sum_range_succ' (n := n+1)]
  simp only [Nat.not_succ_le_self, ↓reduceIte, zero_mul, add_zero,
    Nat.succ_ne_zero, Nat.add_sub_cancel]
  rw [mul_sum, mul_sum]
  congr 1
  · refine sum_congr rfl fun i hi => ?_
    have h : i ≤ n := Nat.le_of_lt_succ (mem_range.mp hi)
    rw [ite_eq_left h]
    unfold weight
    rw [show n+1-i = n-i+1 by omega, pow_succ]
    ring
  · refine sum_congr rfl fun i _ => ?_
    unfold weight
    rw [Nat.add_sub_add_right, pow_succ]
    ring

theorem eval_factor (n : ℕ) (c : ℕ → ℝ) (u t : ℝ) :
    eval (n+1) (step n c (-u) (1-u)) t = (t-u) * eval n c t := by
  rw [eval_step]
  ring

theorem eval_raise (n : ℕ) (c : ℕ → ℝ) (t : ℝ) :
    eval (n+1) (step n c 1 1) t = eval n c t := by
  rw [eval_step]
  ring

/-- Stencil rows can be combined before evaluating their interpolant. -/
theorem eval_stencil {ι : Type*} (s : Finset ι) (n : ℕ) (t : ℝ)
    (v : ι → ℝ) (c : ι → ℕ → ℝ) :
    eval n (fun i => ∑ j ∈ s, v j * c j i) t = ∑ j ∈ s, v j * eval n (c j) t := by
  unfold eval
  simp_rw [sum_mul, mul_sum, mul_assoc]
  rw [sum_comm]

theorem weight_nonneg {t : ℝ} (h0 : 0 ≤ t) (h1 : t ≤ 1) (n i : ℕ) :
    0 ≤ weight n i t :=
  mul_nonneg (pow_nonneg h0 _) (pow_nonneg (sub_nonneg.mpr h1) _)

theorem weight_pos {t : ℝ} (h0 : 0 < t) (h1 : t < 1) (n i : ℕ) :
    0 < weight n i t :=
  mul_pos (pow_pos h0 _) (pow_pos (sub_pos.mpr h1) _)

theorem partition (n : ℕ) (t : ℝ) :
    eval n (fun i => (n.choose i : ℝ)) t = 1 := by
  have h := add_pow t (1-t) n
  rw [show t + (1-t) = 1 by ring, one_pow] at h
  unfold eval weight
  exact (sum_congr rfl fun i _ => mul_comm _ _).trans h.symm

variable {n : ℕ} {b r : ℕ → ℝ} {t M f : ℝ}

theorem node_bound (h0 : 0 ≤ t) (h1 : t ≤ 1) :
    |eval n r t| ≤ eval n (fun i => |r i|) t := by
  unfold eval
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => ?_)
  rw [abs_mul, abs_of_nonneg (weight_nonneg h0 h1 n i)]

/-- The residual allowance may be subtracted coefficient by coefficient. -/
theorem lower_bound (h0 : 0 ≤ t) (h1 : t ≤ 1) (hM : 0 ≤ M)
    (herr : |f - eval n b t| ≤ M * |eval n r t|) :
    eval n (fun i => b i - M * |r i|) t ≤ f := by
  have he := (abs_le.mp herr).1
  have hr := mul_le_mul_of_nonneg_left (node_bound (n := n) (r := r) h0 h1) hM
  unfold eval at *
  simp_rw [sub_mul, mul_assoc]
  rw [sum_sub_distrib, ← mul_sum]
  linarith only [he, hr]

theorem positive_cell (h0 : 0 < t) (h1 : t < 1) (hM : 0 ≤ M)
    (herr : |f - eval n b t| ≤ M * |eval n r t|)
    (h : ∀ i ≤ n, 0 ≤ b i - M * |r i|)
    (hs : ∃ i ≤ n, 0 < b i - M * |r i|) : 0 < f := by
  refine lt_of_lt_of_le ?_ (lower_bound h0.le h1.le hM herr)
  obtain ⟨k, hk, hpos⟩ := hs
  exact sum_pos' (fun i hi => mul_nonneg (h i (Nat.le_of_lt_succ (mem_range.mp hi)))
    (weight_nonneg h0.le h1.le n i))
    ⟨k, mem_range.mpr (Nat.lt_succ_of_le hk), mul_pos hpos (weight_pos h0 h1 n k)⟩

/-- If every slack normalized by its binomial coefficient is at least d,
then d bounds the function even at the two endpoints. -/
theorem uniform_margin (h0 : 0 ≤ t) (h1 : t ≤ 1) (hM : 0 ≤ M)
    (herr : |f - eval n b t| ≤ M * |eval n r t|) (d : ℝ)
    (h : ∀ i ≤ n, d * (n.choose i : ℝ) ≤ b i - M * |r i|) : d ≤ f := by
  refine le_trans ?_ (lower_bound h0 h1 hM herr)
  calc
    d = d * eval n (fun i => (n.choose i : ℝ)) t := by rw [partition, mul_one]
    _ ≤ _ := by
      unfold eval
      rw [mul_sum]
      refine sum_le_sum fun i hi => ?_
      rw [← mul_assoc]
      exact mul_le_mul_of_nonneg_right (h i (Nat.le_of_lt_succ (mem_range.mp hi)))
        (weight_nonneg h0 h1 n i)

/-- When the endpoint slack may vanish, the middle coefficients alone
give a uniform lower bound after removing the two endpoint factors. -/
theorem interior_margin (h0 : 0 ≤ t) (h1 : t ≤ 1) (hM : 0 ≤ M)
    (herr : |f - eval (n+2) b t| ≤ M * |eval (n+2) r t|) (d : ℝ)
    (ha : 0 ≤ b 0 - M * |r 0|) (hz : 0 ≤ b (n+2) - M * |r (n+2)|)
    (h : ∀ i ≤ n, d * (n.choose i : ℝ) ≤ b (i+1) - M * |r (i+1)|) :
    d*t*(1-t) ≤ f := by
  refine le_trans ?_ (lower_bound h0 h1 hM herr)
  calc
    d*t*(1-t) = d*t*(1-t) * eval n (fun i => (n.choose i : ℝ)) t := by
      rw [partition, mul_one]
    _ ≤ _ := by
      unfold eval
      rw [mul_sum, sum_range_succ (n := n+2), sum_range_succ' (n := n+1)]
      refine le_trans ?_ (le_add_of_nonneg_right (mul_nonneg hz (weight_nonneg h0 h1 _ _)))
      refine le_trans ?_ (le_add_of_nonneg_right (mul_nonneg ha (weight_nonneg h0 h1 _ _)))
      refine sum_le_sum fun i hi => ?_
      have hi' := Nat.le_of_lt_succ (mem_range.mp hi)
      have e := mul_le_mul_of_nonneg_right (h i hi') (weight_nonneg h0 h1 (n+2) (i+1))
      refine le_trans (le_of_eq ?_) e
      unfold weight
      rw [show n+2-(i+1) = n-i+1 by omega, pow_succ, pow_succ]
      ring

/-- Pass from a normalized coefficient test on the cell starting at k
to a lower bound that decays with the continuous coordinate k+t. -/
theorem inverse_square (h0 : 0 ≤ t) (h1 : t ≤ 1) (hM : 0 ≤ M)
    (herr : |f - eval n b t| ≤ M * |eval n r t|) {k d : ℝ}
    (hk : 0 ≤ k) (hd : 0 ≤ d)
    (h : ∀ i ≤ n, d ≤ (b i - M * |r i|) / (n.choose i : ℝ) * (k+1)^2) :
    d / (1+(k+t))^2 ≤ f := by
  have hp : 0 < (k+1)^2 := by positivity
  have hq : (k+1)^2 ≤ (1+(k+t))^2 := by
    exact pow_le_pow_left₀ (by linarith) (by linarith) _
  refine le_trans (div_le_div_of_nonneg_left hd hp hq) ?_
  refine uniform_margin h0 h1 hM herr _ fun i hi => ?_
  have hc : 0 < (n.choose i : ℝ) := by exact_mod_cast Nat.choose_pos hi
  exact (le_div_iff₀ hc).mp ((div_le_iff₀ hp).mpr (h i hi))

end Support

#print axioms Support.eval_step
#print axioms Support.eval_factor
#print axioms Support.eval_raise
#print axioms Support.eval_stencil
#print axioms Support.weight_nonneg
#print axioms Support.weight_pos
#print axioms Support.partition
#print axioms Support.node_bound
#print axioms Support.lower_bound
#print axioms Support.positive_cell
#print axioms Support.uniform_margin
#print axioms Support.interior_margin
#print axioms Support.inverse_square
