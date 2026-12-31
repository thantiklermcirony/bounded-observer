import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Deterministic projection and the margins used in the finite error bound. -/
namespace Window478

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

theorem projection (v p a : V)
    (orth : inner ℝ p (v-p)=0) (candidate : inner ℝ (p-a) (v-p)=0)
    (low cap : ℝ) (hl : low ≤ ‖v‖^2) (hc : ‖v-a‖ ≤ cap) :
    low-cap^2 ≤ ‖p‖^2 := by
  have h := norm_add_sq_real p (v-p)
  have g := norm_add_sq_real (p-a) (v-p)
  rw [show p+(v-p)=v by abel,orth] at h
  rw [show (p-a)+(v-p)=v-a by abel,candidate] at g
  have b : ‖v-a‖^2 ≤ cap^2 := by
    apply sq_le_sq' <;> linarith [norm_nonneg (v-a)]
  nlinarith [sq_nonneg ‖p-a‖]

omit [InnerProductSpace ℝ V] in
theorem residual (v a b : V) (c e : ℝ) (h : ‖v-a‖ ≤ c) (g : ‖a-b‖ ≤ e) :
    ‖v-b‖ ≤ c+e := by
  rw [show v-b=(v-a)+(a-b) by abel]
  exact (norm_add_le _ _).trans (add_le_add h g)

omit [InnerProductSpace ℝ V] in
theorem jitter (p q : V) (d : ℝ) (h : ‖p-q‖ ≤ d) : ‖p‖-d ≤ ‖q‖ := by
  linarith [norm_sub_norm_le p q]

theorem decision (u x : V) (a : ℝ) (hu : ‖u‖=1) (hx : ‖x‖ ≤ a) :
    inner ℝ u x ≤ a := by
  have t := real_inner_le_norm u x
  rw [hu,one_mul] at t
  exact t.trans hx

theorem exponents (x y a b : ℝ) (hx : 0 ≤ x)
    (hb : 0 ≤ b) (l : a^2 ≤ x^2) (u : y^2 ≤ b^2)
    (gap : b < a) (margin : 14 < (a-b)^2) :
    7 < (x-y)^2/2 := by
  have g : a ≤ x := by nlinarith
  have h : y ≤ b := by nlinarith
  nlinarith [mul_nonneg (show 0 ≤ (x-y)-(a-b) by linarith)
    (show 0 ≤ (x-y)+(a-b) by linarith)]

theorem product_bound :
    (107/10:ℚ)^2 ≤ 21504*5349290/10^9 ∧
    (48:ℚ) ≤ (693/100)^2 ∧ (14:ℚ)<(107/10-693/100)^2 := by norm_num

theorem linked_bound :
    (9:ℚ)^2 ≤ 3072*27440410/10^9 ∧
    (9:ℚ)^2 ≤ 7680*11224472/10^9 ∧
    (9:ℚ)^2 ≤ 36864*2230983/10^9 ∧
    (26:ℚ) ≤ (51/10)^2 ∧ (14:ℚ)<(9-51/10)^2 := by norm_num

theorem counts : 768*28=(21504:ℕ) ∧ 384*8=(3072:ℕ) ∧
    384*20=(7680:ℕ) ∧ 384*96=(36864:ℕ) := by decide

theorem square_lag (a b : ℝ) : (a-b)^2=a^2+b^2-2*a*b := by ring

end Window478

#print axioms Window478.projection
#print axioms Window478.residual
#print axioms Window478.jitter
#print axioms Window478.decision
#print axioms Window478.exponents
#print axioms Window478.product_bound
#print axioms Window478.linked_bound
#print axioms Window478.counts
#print axioms Window478.square_lag
