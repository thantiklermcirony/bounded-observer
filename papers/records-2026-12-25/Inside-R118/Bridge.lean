import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace BO118
open Finset
variable {ι κ : Type} [Fintype ι] [Fintype κ]

noncomputable def moment (c e : ι → ℝ) (k : ℕ) : ℝ :=
  ∑ i, c i * (e i)^k

theorem next_moment (c e : ι → ℝ) (k : ℕ) (s : ℝ) :
    moment c (fun i => e i+s) (k+1) =
    moment (fun i => c i*e i) (fun i => e i+s) k +
    s*moment c (fun i => e i+s) k := by
  unfold moment
  rw [mul_sum,← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  ring

theorem leading_stays (c e : ι → ℝ) (k : ℕ) (s : ℝ)
    (h : ∀ j < k, moment c e j = 0) :
    moment c (fun i => e i+s) k = moment c e k := by
  induction k generalizing c with
  | zero => simp [moment]
  | succ k ih =>
    have up (j : ℕ) : moment (fun i => c i*e i) e j = moment c e (j+1) := by
      unfold moment
      apply sum_congr rfl
      intro i _
      ring
    rw [next_moment,ih (fun i => c i*e i) (fun j hj => by rw [up]; exact h _ (by omega)),
        ih c (fun j hj => h j (by omega)),h k (by omega),up,mul_zero,add_zero]

theorem monic_test (c e : ι → ℝ) (k : ℕ) (s : ℝ) (a : ℕ → ℝ)
    (h : ∀ j < k, moment c e j = 0) :
    (∑ i, c i * ((e i+s)^k + ∑ j ∈ range k, a j*(e i+s)^j)) = moment c e k := by
  simp only [mul_add,sum_add_distrib]
  have ht : ∑ i, c i * (∑ j ∈ range k, a j * (e i+s)^j) = 0 := by
    simp only [mul_sum]
    rw [sum_comm]
    apply sum_eq_zero
    intro j hj
    have hj' := mem_range.mp hj
    calc
      _ = a j * moment c (fun i => e i+s) j := by
        unfold moment
        rw [mul_sum]
        apply sum_congr rfl
        intro i _
        ring
      _ = 0 := by rw [leading_stays c e j s (fun l hl => h l (by omega)),h j hj',mul_zero]
  rw [ht,add_zero]
  exact leading_stays c e k s h

theorem clock_test (c e : ι → ℝ) (k : ℕ) (a : ℕ → ℝ)
    (h : ∀ j < k, moment c e j = 0) (u d : κ → ℝ) :
    (∑ t, d t * ∑ i, c i * ((e i+u t)^k +
      ∑ j ∈ range k, a j*(e i+u t)^j)) =
    (∑ t, d t) * moment c e k := by
  rw [sum_mul]
  apply sum_congr rfl
  intro t _
  rw [monic_test c e k (u t) a h]

theorem width_floor (A B l err v : ℝ) (ha : 0 ≤ A)
    (hl : l ≤ 1)
    (h : (1-l)*A ≤ B*v) (hv : v^2 ≤ err) :
    (1-l)^2*A^2 ≤ B^2*err := by
  have h0 := mul_nonneg (sub_nonneg.mpr hl) ha
  have hf : ((1-l)*A)^2 ≤ (B*v)^2 := by nlinarith
  rw [mul_pow,mul_pow] at hf
  exact hf.trans (mul_le_mul_of_nonneg_left hv (sq_nonneg _))

theorem sector_deficit (q l y : ℝ) (h : y^2=(1-q)*(1-l^2*q)) :
    (1-l*q-y)*(1-l*q+y) = (1-l)^2*q := by
  linear_combination -h

theorem sector_bound (q l y : ℝ) (hq : 0 ≤ q) (hq' : q ≤ 1)
    (hl : 0 ≤ l) (hl' : l ≤ 1) (hy : 0 ≤ y)
    (h : y^2=(1-q)*(1-l^2*q)) :
    1-(l*q+y) ≤ (1-l)*q := by
  have hm := mul_nonneg (mul_nonneg (sub_nonneg.mpr hq') hq)
    (show 0 ≤ 1-l^2 by nlinarith)
  have : (1-q)^2 ≤ y^2 := by nlinarith only [hm,h]
  nlinarith

theorem positive_dual (u g m : ℝ) (h : m ≤ 2*g-u^2) (hm : 0 < m) :
    0 < g ∧ m*u^2 ≤ g^2 := by
  constructor
  · nlinarith [sq_nonneg u]
  · nlinarith [mul_le_mul_of_nonneg_right h (sq_nonneg u), sq_nonneg (g-u^2)]

theorem three_levels (b t : ℝ) (ht : t^2=2) :
    (12-8*t)*(1+b)-4*b*(1-b)=4*(b-(t-1))^2 := by
  linear_combination -4*ht

/- Bound on relative-speed error from the two accessible rails. -/
theorem access_required {l q p f : ℝ} (hl : l < 1)
    (hf : f ≤ l + (1-l)*q)
    (hp : p*(1-l) = f-l) : p ≤ q := by
  apply le_of_mul_le_mul_right _ (sub_pos.mpr hl)
  linarith

theorem finite_flight {T v D A r y : ℝ} (hr : 0 < r) (hy : r ≤ y)
    (h : y*(T*v-D) ≤ A) :
    r*(T*v-D) ≤ max A 0 := by
  by_cases hv : 0 ≤ T*v-D
  · exact ((mul_le_mul_of_nonneg_right hy hv).trans h).trans (le_max_left _ _)
  · exact (mul_nonpos_of_nonneg_of_nonpos hr.le (le_of_not_ge hv)).trans (le_max_right _ _)

theorem split_cost (x y p : ℝ) :
    p*x^2+(1-p)*y^2-p*(1-p)*(x+y)^2 = (p*x-(1-p)*y)^2 := by ring

end BO118

#print axioms BO118.next_moment
#print axioms BO118.leading_stays
#print axioms BO118.monic_test
#print axioms BO118.clock_test
#print axioms BO118.width_floor
#print axioms BO118.sector_deficit
#print axioms BO118.sector_bound
#print axioms BO118.positive_dual
#print axioms BO118.three_levels
#print axioms BO118.access_required
#print axioms BO118.finite_flight
#print axioms BO118.split_cost
